"""
Two-channel verification + planted-error negative controls for Claim C1:
  - Sharp unconditional closure-defect bound (no k_y, no R^{-1}, no smallness condition)
  - Exact leading-order constant bracket [(1-th0)tau_b^2, (1+sqrt(2)/2)(1-th0)tau_b^2] for k=1
  - Exact two-firm model rebuild and gap anatomy (chk:apx-posterior, chk:apx-firms, chk:apx-unconditional)
  - Planted-error negative controls (NC1, NC2, NC3)
"""
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov

# =============================================================================
# CHANNEL 1: Exact Symbolic Proofs (SymPy)
# =============================================================================
print("=== CHANNEL 1: SYMPY EXACT SYMBOLIC CHECKS ===")
t = sp.Symbol("t", positive=True)
# Scalar universality bound:
# For k=1, |barA|<1, t = sqrt(theta_b) in (0,1):
#   theta_b0 = |barA|*t < t,  j_b = 1 - t/|barA| <= 1 - t
#   c0 / tau_b^2 <= t / (1+t)^2
#   0.5*beta^2 / tau_b^2 <= 2*t^3 / (1+t)^3
#   0.5*tau_b*beta / tau_b^2 <= t^(3/2) / (1+t)^(3/2)
f_c0 = t / (1 + t)**2
f_b2 = 2 * t**3 / (1 + t)**3
f_ab = t**(sp.Rational(3, 2)) / (1 + t)**(sp.Rational(3, 2))
df_c0 = sp.simplify(sp.diff(f_c0, t))
df_b2 = sp.simplify(sp.diff(f_b2, t))
df_ab = sp.simplify(sp.diff(f_ab, t))
print(f"d/dt [t/(1+t)^2]         = {df_c0}  (>0 on (0,1), val at t=1: {f_c0.subs(t,1)})")
print(f"d/dt [2t^3/(1+t)^3]      = {df_b2}  (>0 on (0,1), val at t=1: {f_b2.subs(t,1)})")
print(f"d/dt [t^(3/2)/(1+t)^(3/2)] = {df_ab}  (>0 on (0,1), val at t=1: {f_ab.subs(t,1)})")
M_lim = sp.Matrix([
    [sp.Rational(1, 2), f_ab.subs(t, 1)],
    [f_ab.subs(t, 1), f_c0.subs(t, 1) + f_b2.subs(t, 1)]
])
eigs_lim = list(M_lim.eigenvals().keys())
lam_top = sp.simplify(max(eigs_lim, key=lambda x: float(x.evalf())))
factor_univ = sp.simplify(2 * lam_top)
print(f"Limiting matrix M_lim/tau_b^2 = {M_lim.tolist()}, 2*lam_max = {factor_univ} = {float(factor_univ.evalf()):.10f}")
assert sp.simplify(factor_univ - (1 + sp.sqrt(2)/2)) == 0

# Self-consistent Riccati quadratic root check:
q, sig, s = sp.symbols("q sig s", positive=True)
quad_expr = q * s**2 - 2 * sig * sp.sqrt(1 - q) * s - (q + sig**2)
s_plus_sym = sp.sqrt(1 + sig**2 / q**2) + sig * sp.sqrt(1 - q) / q
res_quad = sp.simplify(quad_expr.subs(s, s_plus_sym))
print(f"Self-consistent quadratic residual at s_+(sig): {res_quad}")
assert res_quad == 0
r_plus_over_sig = sp.simplify((s_plus_sym**2 - 1) / sig)
print(f"(s_+^2 - 1)/sig = {r_plus_over_sig}")

# =============================================================================
# CHANNEL 2: Exact Numerical Verification (Lyapunov/Riccati + Two-Firm Rebuild)
# =============================================================================
def analyze_zero_input(A, C, Q, H, R, barA=None, barQ=None):
    n, k = A.shape[0], C.shape[0]
    Qy = C @ Q @ C.T
    Sig_x = solve_discrete_lyapunov(A, Q)
    Sig_y = C @ Sig_x @ C.T
    if barA is None:
        barA = C @ A @ Sig_x @ C.T @ np.linalg.inv(Sig_y)
    if barQ is None:
        barQ = Qy.copy()
    D = C @ A - barA @ C
    d_cl = 0.5 * np.log(np.linalg.det(np.eye(k) + np.linalg.solve(Qy, D @ Sig_x @ D.T)))
    e_cl = np.exp(2.0 * d_cl) - 1.0

    HC = H @ C
    Sig_m = solve_discrete_are(A.T, HC.T, Q, R)
    Sig_iota = HC @ Sig_m @ HC.T + R
    K = Sig_m @ HC.T @ np.linalg.inv(Sig_iota)
    Sig_f = Sig_m - K @ HC @ Sig_m
    Pe = C @ Sig_m @ C.T
    Le = C @ K

    Pb_m = solve_discrete_are(barA.T, H.T, barQ, R)
    Pb_iota = H @ Pb_m @ H.T + R
    L = Pb_m @ H.T @ np.linalg.inv(Pb_iota)
    Psi_p = barA @ (np.eye(k) - L @ H)

    ev, U = np.linalg.eigh(Pb_m)
    Pb_inv_half = U @ np.diag(ev**-0.5) @ U.T
    Pb_half = U @ np.diag(ev**0.5) @ U.T
    theta_b = np.linalg.norm(Pb_inv_half @ Psi_p @ Pb_half, 2)**2
    tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
    eigs_Q = np.linalg.eigvalsh(Pb_inv_half @ Qy @ Pb_inv_half)
    q_min, mu_Q = float(eigs_Q[0]), float(eigs_Q[-1])
    theta_b0 = 1.0 - q_min

    X = Pe - Pb_m
    Y = Pb_inv_half @ X @ Pb_inv_half
    y_eigs = np.linalg.eigvalsh(Y)
    cov_kl = 0.5 * np.sum(y_eigs - np.log(1.0 + y_eigs))

    F_aug = np.block([[A, np.zeros((n, k))], [D, Psi_p]])
    G_aug = np.vstack([A @ K, barA @ (Le - L) + D @ K])
    Sig_aug = solve_discrete_lyapunov(F_aug, G_aug @ Sig_iota @ G_aug.T)
    Cov_e = Sig_aug[n:, n:]
    mean_kl = 0.5 * np.trace(np.linalg.solve(Pb_m, Cov_e))
    total_kl = cov_kl + mean_kl

    d_b2 = np.trace(np.linalg.solve(Pb_m, D @ (Sig_x - Sig_f) @ D.T))
    v_unr2 = np.trace(np.linalg.solve(Pb_m, D @ Sig_f @ D.T))
    j_old = np.linalg.norm(Pb_half @ H.T @ np.linalg.solve(R, H) @ Pb_half, 2)
    j_e = np.linalg.norm(Pb_half @ H.T @ np.linalg.inv(Sig_iota) @ H @ Pb_half, 2)
    thm_old = cov_kl + 0.5 * (tau_b * np.sqrt(max(d_b2, 0.0)) + np.sqrt(theta_b * j_old / (1.0 - theta_b)) * np.linalg.norm(Y, "fro"))**2
    thm_je = cov_kl + 0.5 * (tau_b * np.sqrt(max(d_b2, 0.0)) + np.sqrt(theta_b * j_e / (1.0 - theta_b)) * np.linalg.norm(Y, "fro"))**2

    return {
        "d_cl": d_cl, "e_cl": e_cl, "total_kl": total_kl, "cov_kl": cov_kl, "mean_kl": mean_kl,
        "thm_old": thm_old, "thm_je": thm_je, "Pb_m": Pb_m, "Pe": Pe, "Qy": Qy, "Sig_y": Sig_y,
        "Psi_p": Psi_p, "theta_b": theta_b, "theta_b0": theta_b0, "tau_b": tau_b,
        "q_min": q_min, "mu_Q": mu_Q, "Y": Y, "d_b2": d_b2, "v_unr2": v_unr2, "barA": barA,
        "D": D, "Sig_x": Sig_x, "Sig_f": Sig_f
    }

def closed_form_c1_bound(Pb_m, Qy, H, R, Psi_p, e_cl, k):
    """Exact closed-form bound of Claim C1(b): lam_max(M(sigma_0)) * mu_Q * e_cl."""
    ev, U = np.linalg.eigh(Pb_m)
    Pb_inv_half = U @ np.diag(ev**-0.5) @ U.T
    Pb_half = U @ np.diag(ev**0.5) @ U.T
    theta_b = np.linalg.norm(Pb_inv_half @ Psi_p @ Pb_half, 2)**2
    tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
    eigs_Q = np.linalg.eigvalsh(Pb_inv_half @ Qy @ Pb_inv_half)
    q_min, mu_Q = float(eigs_Q[0]), float(eigs_Q[-1])
    theta_b0 = 1.0 - q_min

    sig0 = np.sqrt(mu_Q * e_cl)
    if sig0 == 0.0:
        return 0.0, 0.0, 0.0, 0.0
    s_plus = np.sqrt(1.0 + (sig0 / q_min)**2) + sig0 * np.sqrt(theta_b0) / q_min
    r_plus = s_plus**2 - 1.0
    l_minus = max(q_min, 1.0 - 2.0 * sig0 * np.sqrt(theta_b0) / q_min)

    S_l = l_minus * (H @ Pb_m @ H.T) + R
    S_Q = H @ Qy @ H.T + R
    j_minus = min(
        np.linalg.norm(Pb_half @ H.T @ np.linalg.pinv(S_l) @ H @ Pb_half, 2),
        np.linalg.norm(Pb_half @ H.T @ np.linalg.pinv(S_Q) @ H @ Pb_half, 2),
    )

    cf_1 = np.sqrt(k) * r_plus / sig0
    cf_2 = (s_plus**4) * (2.0 * s_plus * np.sqrt(theta_b0) + sig0) / (q_min**1.5 * np.sqrt(l_minus))
    alpha = (theta_b * j_minus / (1.0 - theta_b)) * r_plus
    cf_3 = (2.0 * s_plus * np.sqrt(theta_b0) + sig0) / ((1.0 - theta_b) * (1.0 - alpha)) if alpha < 1.0 else np.inf
    C_F = min(cf_1, cf_2, cf_3)

    c0 = C_F**2 / (4.0 * l_minus)
    beta = np.sqrt(theta_b * j_minus / (1.0 - theta_b)) * C_F
    M = np.array([[0.5 * tau_b**2, 0.5 * tau_b * beta], [0.5 * tau_b * beta, c0 + 0.5 * beta**2]])
    lam_M = float(np.linalg.eigvalsh(M)[-1])
    bound = lam_M * mu_Q * e_cl
    return bound, s_plus**2, l_minus, C_F

def old_cor_bound(Pb_m, Qy, Sig_y, H, R, Psi_p, e_cl, k):
    ev, U = np.linalg.eigh(Pb_m)
    Pb_inv_half = U @ np.diag(ev**-0.5) @ U.T
    Pb_half = U @ np.diag(ev**0.5) @ U.T
    theta_b = np.linalg.norm(Pb_inv_half @ Psi_p @ Pb_half, 2)**2
    tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
    q_min = float(np.min(np.linalg.eigvalsh(Pb_inv_half @ Qy @ Pb_inv_half)))
    theta_b0 = 1.0 - q_min
    j_val = np.linalg.norm(Pb_half @ H.T @ np.linalg.solve(R, H) @ Pb_half, 2)
    k_y = np.linalg.norm(Sig_y, 2) / float(np.min(np.linalg.eigvalsh(Qy)))
    n_bar = 2.0 * np.sqrt(k_y * e_cl) + e_cl
    r_bar = n_bar * (1.0 + n_bar / (1.0 - theta_b))**2 / (1.0 - theta_b0)**2
    cov_b = k * r_bar**2 / (4.0 * min(1.0, max(q_min, 1.0 - r_bar)))
    mean_b = 0.5 * (tau_b * np.sqrt(e_cl) + np.sqrt(theta_b * j_val * k / (1.0 - theta_b)) * r_bar)**2
    return cov_b + mean_b

print("\n=== CHANNEL 2A: 500 RANDOM INSTANCES (n=3..6, k=1..3, m=1..3) ===")
rng = np.random.default_rng(20261124)
ratios_new, ratios_old, ratios_thm = [], [], []
viol_u = viol_l = viol_yF = viol_kl = 0
for _ in range(500):
    n = int(rng.integers(3, 7))
    k = int(rng.integers(1, min(4, n)))
    m = int(rng.integers(1, 4))
    A = rng.normal(0, 1, (n, n))
    A = A * (rng.uniform(0.3, 0.96) / max(abs(np.linalg.eigvals(A))))
    C = np.hstack([np.eye(k), np.zeros((k, n - k))])
    M_q = rng.normal(0, 1, (n, n))
    Q = M_q @ M_q.T + 0.1 * np.eye(n)
    H = rng.normal(0, 1, (m, k))
    M_r = rng.normal(0, 1, (m, m))
    R = M_r @ M_r.T + 10**rng.uniform(-1, 2) * np.eye(m)

    res = analyze_zero_input(A, C, Q, H, R)
    new_b, u_b, l_b, C_F = closed_form_c1_bound(res["Pb_m"], res["Qy"], H, R, res["Psi_p"], res["e_cl"], k)
    old_b = old_cor_bound(res["Pb_m"], res["Qy"], res["Sig_y"], H, R, res["Psi_p"], res["e_cl"], k)

    y_eigs = np.linalg.eigvalsh(res["Y"])
    if 1.0 + y_eigs[-1] > u_b + 1e-11:
        viol_u += 1
    if 1.0 + y_eigs[0] < l_b - 1e-11:
        viol_l += 1
    if np.linalg.norm(res["Y"], "fro") > C_F * np.sqrt(max(res["v_unr2"], 0.0)) + 1e-11:
        viol_yF += 1
    if new_b < res["total_kl"] * (1.0 - 1e-11):
        viol_kl += 1
    ratios_new.append(new_b / res["total_kl"])
    ratios_old.append(old_b / res["total_kl"])
    ratios_thm.append(res["thm_old"] / res["total_kl"])

print(f"Violations (u_b, l_b, yF, KL): ({viol_u}, {viol_l}, {viol_yF}, {viol_kl}) / 500")
print(f"Median ratio to exact KL: thm={np.median(ratios_thm):.2f}x, C1_NEW={np.median(ratios_new):.2f}x, OLD_cor={np.median(ratios_old):.2e}x")
print(f"Median improvement OLD/NEW: {np.median(np.array(ratios_old)/np.array(ratios_new)):.2e}x")
print(f"Min ratio to exact KL:    thm={np.min(ratios_thm):.4f}x, C1_NEW={np.min(ratios_new):.4f}x, OLD_cor={np.min(ratios_old):.1f}x")
assert viol_u == 0 and viol_l == 0 and viol_yF == 0 and viol_kl == 0

print("\n=== CHANNEL 2B: SCALING FAMILY (n=5, k=2, m=2) ===")
n, k, m = 5, 2, 2
A_base = rng.normal(0, 1, (n, n))
A_base = A_base * (0.85 / max(abs(np.linalg.eigvals(A_base))))
C = np.hstack([np.eye(k), np.zeros((k, n - k))])
M_q = rng.normal(0, 1, (n, n))
Q = M_q @ M_q.T + 0.2 * np.eye(n)
H = rng.normal(0, 1, (m, k))
R = np.eye(m) * 2.0
for eps in [0.3, 0.1, 0.03, 0.01, 0.003]:
    A = A_base.copy()
    A[:k, k:] *= eps
    res = analyze_zero_input(A, C, Q, H, R)
    new_b, *_ = closed_form_c1_bound(res["Pb_m"], res["Qy"], H, R, res["Psi_p"], res["e_cl"], k)
    old_b = old_cor_bound(res["Pb_m"], res["Qy"], res["Sig_y"], H, R, res["Psi_p"], res["e_cl"], k)
    print(f"eps={eps:5.3f}: d_cl={res['d_cl']:.2e}, KL={res['total_kl']:.2e} | "
          f"thm={res['thm_old']/res['total_kl']:5.2f}x | C1_NEW={new_b/res['total_kl']:6.2f}x | "
          f"OLD_cor={old_b/res['total_kl']:9.1f}x | gain={old_b/new_b:7.1f}x")

print("\n=== CHANNEL 2C: REGIME A ATTAINMENT OF (1-th0)*tau_b^2 (k=1) ===")
a, H1, R1, C1 = 0.8, np.array([[1.0]]), np.array([[1.0]]), np.array([[1.0, 0.0]])
for one_minus_rho in [1e-2, 1e-4, 1e-6]:
    rho = 1.0 - one_minus_rho
    Vz = 1.0 / (1.0 - rho**2)
    eps = np.sqrt(2.0 * 1e-4 / Vz)
    res = analyze_zero_input(np.array([[a, eps], [0.0, rho]]), C1, np.eye(2), H1, R1)
    new_b, *_ = closed_form_c1_bound(res["Pb_m"], res["Qy"], H1, R1, res["Psi_p"], res["e_cl"], 1)
    c_low = (1.0 - res["theta_b0"]) * res["tau_b"]**2
    print(f"1-rho={one_minus_rho:.0e}: KL/d_cl={res['total_kl']/res['d_cl']:.5f}, "
          f"(1-th0)tau_b^2={c_low:.5f}, C1_NEW/d_cl={new_b/res['d_cl']:.5f}, C1_NEW/KL={new_b/res['total_kl']:.4f}x")

print("\n=== CHANNEL 2D: EXACT TWO-FIRM REBUILD & GAP ANATOMY (chk:apx-firms) ===")
f_p, b_p, q_p, Lam1, Lam2, g_u = 0.9, 0.2, 0.05, 3.75, 3.0, 0.15
q_act, q_comp = 0.04, 1e-3 / 4.0
barA_f = np.array([[f_p]])
barQ_f = np.array([[0.1]])
Pb2_m = solve_discrete_are(barA_f.T, np.array([[Lam2]]), barQ_f, np.array([[Lam2]]))[0, 0]
barP2 = 1.0 / (1.0 / Pb2_m + Lam2)
Pb1_m = solve_discrete_are(barA_f.T, np.array([[Lam1]]), barQ_f, np.array([[Lam1]]))[0, 0]
barP1 = 1.0 / (1.0 / Pb1_m + Lam1)
K1 = f_p * (1.0 - Lam1 * barP1)
A_ext = np.array([
    [f_p, 0.0, 0.0, 0.0, b_p],
    [Lam2, 0.0, 0.0, 0.0, 0.0],
    [0.0, f_p * barP2, f_p * (1.0 - Lam2 * barP2), b_p, 0.0],
    [0.0, 0.0, 0.0, 0.0, 1.0],
    [0.0, 0.0, -4.0 * g_u, 0.0, 0.0],
])
Q_ext = np.diag([q_p, Lam2, q_comp, q_comp, q_act])
C_p = np.array([[1.0, 0.0, 0.0, 0.0, 0.0]])
Sig_m_f = solve_discrete_are(A_ext.T, (np.array([[Lam1]]) @ C_p).T, Q_ext, np.array([[Lam1]]))
Sig_i_f = Lam1**2 * (C_p @ Sig_m_f @ C_p.T) + Lam1
K_ext_f = Sig_m_f @ C_p.T * Lam1 / Sig_i_f[0, 0]
Sig_f_f = Sig_m_f - K_ext_f @ (Lam1 * C_p) @ Sig_m_f
Pe_f = (C_p @ Sig_m_f @ C_p.T)[0, 0]
Pf_f = (C_p @ Sig_f_f @ C_p.T)[0, 0]

A_cl = np.zeros((9, 9))
A_cl[:5, :5] = A_ext
A_cl[0, 8] = b_p
A_cl[5, 0] = Lam1
A_cl[6, 5] = f_p * barP1
A_cl[6, 6] = K1
A_cl[6, 7] = b_p
A_cl[7, 8] = 1.0
A_cl[8, 6] = -4.0 * g_u
Q_cl = np.diag([q_p, Lam2, q_comp, q_comp, q_act, Lam1, 0.0, 0.0, q_act])
Sig_cl = solve_discrete_lyapunov(A_cl, Q_cl)
v_q = np.zeros(9)
v_q[0], v_q[5], v_q[6], v_q[7] = 1.0, -f_p * barP1, -K1, -b_p
var_q = float(v_q @ Sig_cl @ v_q)
var_e = var_q - Pe_f
cov_kl_f = 0.5 * (Pe_f / Pb1_m - 1.0 - np.log(Pe_f / Pb1_m))
mean_kl_f = 0.5 * var_e / Pb1_m
tot_kl_f = cov_kl_f + mean_kl_f
D_f = C_p @ A_ext - barA_f @ C_p
Delta_f = (barA_f @ C_p @ Sig_f_f @ D_f.T + D_f @ Sig_f_f @ C_p.T @ barA_f.T + D_f @ Sig_f_f @ D_f.T)[0, 0]
E_del2 = (D_f @ Sig_cl[:5, :5] @ D_f.T)[0, 0]
E_d2 = (D_f @ (Sig_cl[:5, :5] - Sig_f_f) @ D_f.T)[0, 0]
c_m = (q_p + Delta_f) / 0.1
g_val = np.sqrt(Lam1**2 * Pb1_m + Lam1)
thm_post = 0.5 * (c_m - 1.0 - np.log(c_m)) + 0.5 * (np.sqrt(E_del2) / (1 - K1) + (1 - c_m) * barP1 * g_val * f_p / np.sqrt(1 - K1**2))**2 / Pb1_m
Y_f = (Pe_f - Pb1_m) / Pb1_m
th_b_f, tau_b_f = K1**2, 1.0 / (1.0 - K1)
j_old_f = Pb1_m * Lam1
j_e_f = Pb1_m * Lam1**2 / (Lam1**2 * Pe_f + Lam1)
d_b_f = np.sqrt(E_d2 / Pb1_m)
unc_old = cov_kl_f + 0.5 * (tau_b_f * d_b_f + np.sqrt(th_b_f * j_old_f / (1 - th_b_f)) * abs(Y_f))**2
unc_je = cov_kl_f + 0.5 * (tau_b_f * d_b_f + np.sqrt(th_b_f * j_e_f / (1 - th_b_f)) * abs(Y_f))**2
print(f"Exact: KL={tot_kl_f:.5f} = {cov_kl_f:.5f} + {mean_kl_f:.5f} (Pe={Pe_f:.5f}, Pb-={Pb1_m:.5f}, var_q={var_q:.5f})")
print(f"thm:apx-posterior (exact Delta={Delta_f:.5f}): {thm_post:.5f} ({thm_post/tot_kl_f:.3f}x)")
print(f"thm:apx-unconditional (old j={j_old_f:.4f}):   {unc_old:.5f} ({unc_old/tot_kl_f:.3f}x)")
print(f"thm:apx-unconditional (new j_e={j_e_f:.4f}):   {unc_je:.5f} ({unc_je/tot_kl_f:.3f}x)")
assert abs(tot_kl_f - 0.07432) < 1e-4 and abs(thm_post - 0.2790) < 1e-3

# =============================================================================
# PLANTED-ERROR NEGATIVE CONTROLS
# =============================================================================
print("\n=== PLANTED-ERROR NEGATIVE CONTROLS ===")
# NC1: Claim Delta F <= 0.5 * (1-th0) * tau_b^2 * e_cl at finite d_cl
A_nc1 = np.array([[0.95, 1e-3 / np.sqrt(4.756 / (1 - 0.990192**2))], [7.561, 0.990192]])
Q_nc1 = np.array([[1.0, 0.999 * np.sqrt(4.756)], [0.999 * np.sqrt(4.756), 4.756]])
res_nc1 = analyze_zero_input(A_nc1, np.array([[1.0, 0.0]]), Q_nc1, np.array([[1.0]]), np.array([[100.0]]))
nc1_cand = 0.5 * (1.0 - res_nc1["theta_b0"]) * res_nc1["tau_b"]**2 * res_nc1["e_cl"]
print(f"NC1 (finite d_cl={res_nc1['d_cl']:.4e}): exact KL={res_nc1['total_kl']:.5e} > 0.5(1-th0)tau^2 e_cl={nc1_cand:.5e} (ratio={res_nc1['total_kl']/nc1_cand:.4f} > 1) -> REFUTED as expected!")
assert res_nc1["total_kl"] > nc1_cand

# NC2: Claim lim_{eps->0} KL / (0.5 E||delta||^2/Qy) <= (1-th0)*tau_b^2 without moment matching (1D drift witness)
a_nc2, R_nc2 = 0.9999, 0.05 / (1.0 - 0.9999)**2
Pb_nc2 = solve_discrete_are(np.array([[a_nc2]]), np.array([[1.0]]), np.array([[1.0]]), np.array([[R_nc2]]))[0, 0]
Si_nc2 = Pb_nc2 + R_nc2
L_nc2 = Pb_nc2 / Si_nc2
Psi_nc2 = a_nc2 * (1.0 - L_nc2)
cand_nc2 = (1.0 / Pb_nc2) / (1.0 - Psi_nc2)**2
X1_nc2 = 2.0 * a_nc2 * Pb_nc2 * (1.0 - L_nc2) / (1.0 - Psi_nc2**2)
Y1_nc2 = X1_nc2 / Pb_nc2
S11 = (a_nc2 * L_nc2)**2 * Si_nc2 / (1.0 - a_nc2**2)
g2 = Psi_nc2 * X1_nc2 / Si_nc2 + L_nc2
S12 = (a_nc2 * S11 + a_nc2 * L_nc2 * g2 * Si_nc2) / (1.0 - a_nc2 * Psi_nc2)
S22 = (S11 + 2.0 * Psi_nc2 * S12 + g2**2 * Si_nc2) / (1.0 - Psi_nc2**2)
ratio_nc2 = (0.25 * Y1_nc2**2 + 0.5 * S22 / Pb_nc2) / (0.5 / (1.0 - a_nc2**2))
print(f"NC2 (1D drift without MM, a=0.9999): ratio={ratio_nc2:.5f} > (1-th0)tau^2={cand_nc2:.5f} (rel={ratio_nc2/cand_nc2:.5f} > 1) -> REFUTED as expected!")
assert ratio_nc2 > 1.07 * cand_nc2

# NC3: Claim Delta F <= 0.5 E||d_frak||_b^2 at O(eps^2) with moment matching
A_nc3 = np.array([[0.95, 0.0], [-4382.265, 0.77257]])
q2_nc3 = 1e-4
Q_nc3 = np.array([[1.0, -0.9986 * np.sqrt(q2_nc3)], [-0.9986 * np.sqrt(q2_nc3), q2_nc3]])
Sig_x3 = solve_discrete_lyapunov(A_nc3, Q_nc3)
D0_3 = np.array([[-Sig_x3[0, 1] / Sig_x3[0, 0], 1.0]])
Sig_m3 = solve_discrete_are(A_nc3.T, np.array([[1.0], [0.0]]), Q_nc3, np.array([[10.0]]))
Si_3 = Sig_m3[0, 0] + 10.0
K0_3 = Sig_m3[:, [0]] / Si_3
Sig_f3 = Sig_m3 - K0_3 @ Sig_m3[[0], :]
Pb_3, L_3 = Sig_m3[0, 0], K0_3[0, 0]
Psi_3 = 0.95 * (1.0 - L_3)
X1_3 = 2.0 * 0.95 * (Sig_f3[0, :] @ D0_3.T)[0] / (1.0 - Psi_3**2)
Y1_3 = X1_3 / Pb_3
F3 = np.block([[A_nc3, np.zeros((2, 1))], [D0_3, np.array([[Psi_3]])]])
G3 = np.vstack([A_nc3 @ K0_3, np.array([[Psi_3 * X1_3 / Si_3 + (D0_3 @ K0_3)[0, 0]]])])
S_e3 = solve_discrete_lyapunov(F3, G3 @ G3.T * Si_3)
kl2_3 = 0.25 * Y1_3**2 + 0.5 * S_e3[2, 2] / Pb_3
Q_d3 = np.block([[Q_nc3, np.zeros((2, 1))], [np.zeros((1, 2)), np.zeros((1, 1))]])
S_d3 = solve_discrete_lyapunov(F3, Q_d3)
hd2_3 = 0.5 * S_d3[2, 2] / Pb_3
print(f"NC3 (O(eps^2) KL vs 0.5 E||d_frak||_b^2): ratio={kl2_3/hd2_3:.6f} > 1 -> REFUTED as expected!")
assert kl2_3 > 1.05 * hd2_3

print("\nALL C1 CHECKS AND NEGATIVE CONTROLS PASSED.")
