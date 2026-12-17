"""
Two-channel verification + planted-error negative controls for Claim C5:
  Extension of the closure-defect bound (Claim C1 / cor:apx-unconditional-memory) to controlled
  processes WITH INPUT (B != 0, barB != 0), including unstable open-loop A stabilized by feedback
  and singular record noise R >= 0.
  Channel 1: 300 controlled closed-loop instances across 3 families (stable+MM, unstable+MM+singular R,
             non-MM with e_mis > 0).
  Channel 2: Independent direct unrolled Gaussian conditioning over t=1..5 verifying exact
             orthogonal split Sigma_delta = Cov(d_t) + D Sigma^f D^T.
"""
import warnings
warnings.filterwarnings("ignore")
import numpy as np
from scipy.linalg import solve_discrete_lyapunov

def riccati_fp_pinv(A, HC, Q, R, tol=1e-13, max_iter=5000):
    Sig = Q.copy()
    for _ in range(max_iter):
        Si = HC @ Sig @ HC.T + R
        K = Sig @ HC.T @ np.linalg.pinv(Si)
        Sig_f = 0.5 * ((Sig - K @ HC @ Sig) + (Sig - K @ HC @ Sig).T)
        Sig_n = 0.5 * ((A @ Sig_f @ A.T + Q) + (A @ Sig_f @ A.T + Q).T)
        if np.linalg.norm(Sig_n - Sig, "fro") <= tol * max(1.0, np.linalg.norm(Sig, "fro")):
            return Sig_n, Sig_f, K, Si
        Sig = Sig_n
    return Sig, Sig_f, K, Si

def c5_closed_form_bound(Pb_m, Qy, H, R, Psi_p, e_tot_in, k):
    """Exact closed-form bound of Claim C5: lam_max(M(sigma_0)) * mu_Q * (e_cl^in + e_mis)."""
    ev, U = np.linalg.eigh(Pb_m)
    Pb_ih = U @ np.diag(ev**-0.5) @ U.T
    Pb_h = U @ np.diag(ev**0.5) @ U.T
    theta_b = np.linalg.norm(Pb_ih @ Psi_p @ Pb_h, 2)**2
    tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
    eigs_Q = np.linalg.eigvalsh(Pb_ih @ Qy @ Pb_ih)
    q_min, mu_Q = float(eigs_Q[0]), float(eigs_Q[-1])
    theta_b0 = 1.0 - q_min

    sig0 = np.sqrt(max(0.0, mu_Q * e_tot_in))
    if sig0 == 0.0:
        return 0.0
    s_plus = np.sqrt(1.0 + (sig0 / q_min)**2) + sig0 * np.sqrt(theta_b0) / q_min
    r_plus = s_plus**2 - 1.0
    l_minus = max(q_min, 1.0 - 2.0 * sig0 * np.sqrt(theta_b0) / q_min)

    S_l = l_minus * (H @ Pb_m @ H.T) + R
    S_Q = H @ Qy @ H.T + R
    j_minus = min(
        np.linalg.norm(Pb_h @ H.T @ np.linalg.pinv(S_l) @ H @ Pb_h, 2),
        np.linalg.norm(Pb_h @ H.T @ np.linalg.pinv(S_Q) @ H @ Pb_h, 2),
    )

    cf_1 = np.sqrt(k) * r_plus / sig0
    cf_2 = (s_plus**4) * (2.0 * s_plus * np.sqrt(theta_b0) + sig0) / (q_min**1.5 * np.sqrt(l_minus))
    alpha = (theta_b * j_minus / (1.0 - theta_b)) * r_plus
    cf_3 = (2.0 * s_plus * np.sqrt(theta_b0) + sig0) / ((1.0 - theta_b) * (1.0 - alpha)) if alpha < 1.0 else np.inf
    C_F = min(cf_1, cf_2, cf_3)

    c0 = C_F**2 / (4.0 * l_minus)
    beta = np.sqrt(theta_b * j_minus / (1.0 - theta_b)) * C_F
    M = np.array([[0.5 * tau_b**2, 0.5 * tau_b * beta], [0.5 * tau_b * beta, c0 + 0.5 * beta**2]])
    return float(np.linalg.eigvalsh(M)[-1]) * mu_Q * e_tot_in

def analyze_controlled_loop(A, B, C, Q, H, R, barA, barB, K_u, Q_u):
    """
    Stationary closed loop with policy u_t = K_u hat_eta^-_t + xi_t (xi_t ~ N(0, Q_u) iid, part of omega!).
    Note: u_t is measurable in (s_{1:t}, omega), so separation holds!
    """
    n, k, p = A.shape[0], C.shape[0], B.shape[1]
    Qy = C @ Q @ C.T
    barQ = Qy.copy()
    HC = H @ C

    Sig_m, Sig_f, K_ext, Si = riccati_fp_pinv(A, HC, Q, R)
    Pb_m, _, L_b, _ = riccati_fp_pinv(barA, H, barQ, R)
    Psi_p = barA @ (np.eye(k) - L_b @ H)
    Pe = C @ Sig_m @ C.T

    # Closed-loop state Z_t = (hat_x^-_t, hat_eta^-_t) driven by independent (iota_t, xi_t):
    # hat_x^-_{t+1} = A hat_x^-_t + B K_u hat_eta^-_t + A K_ext iota_t + B xi_t
    # hat_eta^-_{t+1} = barA L_b HC hat_x^-_t + (Psi' + barB K_u) hat_eta^-_t + barA L_b iota_t + barB xi_t
    F_Z = np.block([
        [A, B @ K_u],
        [barA @ L_b @ HC, Psi_p + barB @ K_u]
    ])
    if max(abs(np.linalg.eigvals(F_Z))) >= 0.995:
        return None
    G_iota = np.vstack([A @ K_ext, barA @ L_b])
    G_xi = np.vstack([B, barB])
    Q_Z = G_iota @ Si @ G_iota.T + G_xi @ Q_u @ G_xi.T
    Cov_Z = solve_discrete_lyapunov(F_Z, Q_Z)

    # Full stationary covariance of (x_t, u_t):
    # x_t = hat_x^-_t + (x_t - hat_x^-_t) where prediction error ~ N(0, Sig_m) is indep of (hat_x^-_t, hat_eta^-_t, xi_t)
    # u_t = K_u hat_eta^-_t + xi_t
    Cov_xx = Cov_Z[:n, :n] + Sig_m
    Cov_xu = Cov_Z[:n, n:] @ K_u.T
    Cov_uu = K_u @ Cov_Z[n:, n:] @ K_u.T + Q_u
    Sig_xu = np.block([[Cov_xx, Cov_xu], [Cov_xu.T, Cov_uu]])

    # Controlled closure defect d_cl^in = I(y_{t+1}; x_t | y_t, u_t):
    # Joint cov of (y_t, u_t):
    P_yu = np.block([[C, np.zeros((k, p))], [np.zeros((p, n)), np.eye(p)]])
    Sig_yu = P_yu @ Sig_xu @ P_yu.T
    Cov_xyu = Sig_xu[:n, :] @ P_yu.T
    Sig_x_given_yu = Cov_xx - Cov_xyu @ np.linalg.inv(Sig_yu) @ Cov_xyu.T
    Sig_x_given_yu = 0.5 * (Sig_x_given_yu + Sig_x_given_yu.T)
    Sig_del_star = C @ A @ Sig_x_given_yu @ A.T @ C.T
    d_cl_in = 0.5 * np.log(np.linalg.det(np.eye(k) + np.linalg.solve(Qy, Sig_del_star)))
    e_cl_in = np.exp(2.0 * d_cl_in) - 1.0

    # Jointly moment-matched (barA*, barB*) = Cov(CA x + CB u, (y, u)) Sig_yu^{-1}
    G_full = np.hstack([C @ A, C @ B])
    AB_star = G_full @ Sig_xu @ P_yu.T @ np.linalg.inv(Sig_yu)
    barA_star, barB_star = AB_star[:, :k], AB_star[:, k:]

    # Exact defect covariance Sigma_delta and orthogonal split
    D = C @ A - barA @ C
    E = C @ B - barB
    DE = np.hstack([D, E])
    Sig_delta = DE @ Sig_xu @ DE.T

    # d_t = D hat_x^f_t + E u_t = D hat_x^-_t + E K_u hat_eta^-_t + D K_ext iota_t + E xi_t
    M_d = np.hstack([D, E @ K_u])
    Cov_d = M_d @ Cov_Z @ M_d.T + (D @ K_ext) @ Si @ (D @ K_ext).T + E @ Q_u @ E.T
    split_err = np.linalg.norm(Sig_delta - (Cov_d + D @ Sig_f @ D.T), "fro")

    # Model-mismatch energy e_mis = E || (barA*-barA) y + (barB*-barB) u ||_{Qy^{-1}}^2
    dAB = np.hstack([barA_star - barA, barB_star - barB])
    Sig_mis = dAB @ Sig_yu @ dAB.T
    e_mis = float(np.trace(np.linalg.solve(Qy, Sig_mis)))
    orth_err = abs(np.trace(np.linalg.solve(Qy, Sig_delta)) - (np.trace(np.linalg.solve(Qy, Sig_del_star)) + e_mis))

    # Exact KL
    M_e = np.hstack([C, -np.eye(k)])
    Cov_e = M_e @ Cov_Z @ M_e.T
    ev, U = np.linalg.eigh(Pb_m)
    Pb_ih = U @ np.diag(ev**-0.5) @ U.T
    y_eigs = np.linalg.eigvalsh(Pb_ih @ (Pe - Pb_m) @ Pb_ih)
    cov_kl = 0.5 * np.sum(y_eigs - np.log(1.0 + y_eigs))
    tot_kl = cov_kl + 0.5 * np.trace(np.linalg.solve(Pb_m, Cov_e))

    bound = c5_closed_form_bound(Pb_m, Qy, H, R, Psi_p, e_cl_in + e_mis, k)
    return {
        "tot_kl": tot_kl, "bound": bound, "d_cl_in": d_cl_in, "e_cl_in": e_cl_in,
        "e_mis": e_mis, "split_err": split_err, "orth_err": orth_err,
        "barA_star": barA_star, "barB_star": barB_star
    }

print("=== CHANNEL 1: 300 CONTROLLED CLOSED-LOOP INSTANCES ACROSS 3 FAMILIES ===")
rng = np.random.default_rng(5050)

# Family 1: Stable A, jointly moment-matched (fixed-point iteration for (barA*, barB*) so e_mis = 0)
f1_ratios = []
f1_viol = 0
f1_max_split = 0.0
count = 0
while count < 100:
    n, k, p, m = 4, 2, 1, 2
    A = rng.normal(0, 1, (n, n))
    A = A * (rng.uniform(0.4, 0.88) / max(abs(np.linalg.eigvals(A))))
    B = rng.normal(0, 0.5, (n, p))
    C = np.hstack([np.eye(k), np.zeros((k, n - k))])
    M_q = rng.normal(0, 1, (n, n))
    Q = M_q @ M_q.T + 0.2 * np.eye(n)
    H = rng.normal(0, 1, (m, k))
    R = np.eye(m) * rng.uniform(0.3, 3.0)
    K_u = rng.normal(0, 0.25, (p, k))
    Q_u = np.array([[0.3]])
    # Iterate to jointly moment-matched (barA*, barB*)!
    barA = A[:k, :k].copy()
    barB = (C @ B).copy()
    ok = True
    for _ in range(30):
        out = analyze_controlled_loop(A, B, C, Q, H, R, barA, barB, K_u, Q_u)
        if out is None:
            ok = False
            break
        if np.linalg.norm(out["barA_star"] - barA) + np.linalg.norm(out["barB_star"] - barB) < 1e-11:
            break
        barA, barB = out["barA_star"], out["barB_star"]
    if not ok or out is None or out["e_mis"] > 1e-10:
        continue
    count += 1
    f1_max_split = max(f1_max_split, out["split_err"])
    if out["tot_kl"] > out["bound"] + 1e-11:
        f1_viol += 1
    f1_ratios.append(out["bound"] / out["tot_kl"])

print(f"[F1: Stable A + jointly MM (e_mis=0)] 100 inst: viol={f1_viol}, max_split_err={f1_max_split:.2e}, median(B/KL)={np.median(f1_ratios):.2f}x")
assert f1_viol == 0 and f1_max_split < 1e-11

# Family 2: Unstable open-loop A (rho(A) in [1.03, 1.22]) stabilized by feedback + jointly MM + singular R = 0!
f2_ratios = []
f2_viol = 0
f2_max_split = 0.0
count = 0
while count < 100:
    n, k, p, m = 3, 2, 1, 1
    a_u = rng.uniform(1.03, 1.22)
    A = np.array([
        [a_u, rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15)],
        [rng.uniform(-0.1, 0.1), rng.uniform(0.3, 0.7), rng.uniform(-0.15, 0.15)],
        [rng.uniform(-0.1, 0.1), rng.uniform(-0.15, 0.15), rng.uniform(0.3, 0.7)]
    ])
    B = np.array([[1.0], [rng.uniform(-0.2, 0.2)], [rng.uniform(-0.2, 0.2)]])
    C = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
    M_q = rng.normal(0, 1, (n, n))
    Q = M_q @ M_q.T + 0.2 * np.eye(n)
    H = np.array([[1.0, rng.uniform(-0.3, 0.3)]])
    R = np.array([[0.0]])  # SINGULAR R = 0!
    K_u = np.array([[-0.65 * a_u, rng.uniform(-0.1, 0.1)]])
    Q_u = np.array([[0.25]])
    barA = A[:k, :k].copy()
    barB = (C @ B).copy()
    ok = True
    for _ in range(30):
        out = analyze_controlled_loop(A, B, C, Q, H, R, barA, barB, K_u, Q_u)
        if out is None:
            ok = False
            break
        if np.linalg.norm(out["barA_star"] - barA) + np.linalg.norm(out["barB_star"] - barB) < 1e-11:
            break
        barA, barB = out["barA_star"], out["barB_star"]
    if not ok or out is None or out["e_mis"] > 1e-10:
        continue
    count += 1
    f2_max_split = max(f2_max_split, out["split_err"])
    if out["tot_kl"] > out["bound"] + 1e-11:
        f2_viol += 1
    f2_ratios.append(out["bound"] / out["tot_kl"])

print(f"[F2: Unstable A + MM + R=0 singular] 100 inst: viol={f2_viol}, max_split_err={f2_max_split:.2e}, median(B/KL)={np.median(f2_ratios):.2f}x")
assert f2_viol == 0 and f2_max_split < 1e-11

# Family 3: Arbitrary non-MM (barA, barB) with e_mis > 0
f3_ratios = []
f3_viol = 0
f3_max_orth = 0.0
count = 0
while count < 100:
    n, k, p, m = 4, 2, 1, 2
    A = rng.normal(0, 1, (n, n))
    A = A * (rng.uniform(0.4, 0.85) / max(abs(np.linalg.eigvals(A))))
    B = rng.normal(0, 0.5, (n, p))
    C = np.hstack([np.eye(k), np.zeros((k, n - k))])
    M_q = rng.normal(0, 1, (n, n))
    Q = M_q @ M_q.T + 0.2 * np.eye(n)
    H = rng.normal(0, 1, (m, k))
    R = np.eye(m) * rng.uniform(0.3, 3.0)
    K_u = rng.normal(0, 0.2, (p, k))
    Q_u = np.array([[0.4]])
    barA = A[:k, :k] + rng.normal(0, 0.15, (k, k))
    barB = C @ B + rng.normal(0, 0.3, (k, p))
    out = analyze_controlled_loop(A, B, C, Q, H, R, barA, barB, K_u, Q_u)
    if out is None:
        continue
    count += 1
    f3_max_orth = max(f3_max_orth, out["orth_err"])
    if out["tot_kl"] > out["bound"] + 1e-11:
        f3_viol += 1
    f3_ratios.append(out["bound"] / out["tot_kl"])

print(f"[F3: Non-MM (barA, barB), e_mis > 0] 100 inst: viol={f3_viol}, max_orth_err={f3_max_orth:.2e}, median(B/KL)={np.median(f3_ratios):.2f}x")
assert f3_viol == 0 and f3_max_orth < 1e-11

# =============================================================================
# CHANNEL 2: Direct Unrolled Conditioning Verification of Orthogonal Split with Input
# =============================================================================
print("\n=== CHANNEL 2: DIRECT UNROLLED CONDITIONING OF ORTHOGONAL SPLIT WITH INPUT ===")
n, k, p, m = 3, 1, 1, 1
A = np.array([[0.8, 0.2, -0.1], [0.1, 0.6, 0.1], [0.0, 0.2, 0.5]])
B = np.array([[1.0], [0.3], [-0.2]])
C = np.array([[1.0, 0.0, 0.0]])
Q = np.eye(3)
H = np.array([[1.0]])
R = np.array([[0.5]])
barA, barB = np.array([[0.75]]), np.array([[0.8]])
K_u, Q_u = np.array([[-0.3]]), np.array([[0.5]])
D, E = C @ A - barA @ C, C @ B - barB
Sig_m_st, Sig_f_st, _, _ = riccati_fp_pinv(A, H @ C, Q, R)
Pb_m_st, _, L_st, _ = riccati_fp_pinv(barA, H, C @ Q @ C.T, R)
Psi_st = barA @ (np.eye(k) - L_st @ H)

T_u = 4
# Stack noises: (x0_std[n], w_0..w_{T-1}[T*n], v_0..v_T[(T+1)*m], xi_0..xi_T[(T+1)*p])
# Note: d_T = E[delta_T | s_{1:T+1}, omega] uses s_{1:T+1} and xi_{0:T}!
dim_xi = n + T_u * n + (T_u + 1) * m + (T_u + 1) * p
L_S0 = np.linalg.cholesky(Sig_m_st)
X_l = [np.zeros((n, dim_xi)) for _ in range(T_u + 1)]
X_l[0][:, :n] = L_S0
Eta_l = [np.zeros((k, dim_xi)) for _ in range(T_u + 1)]
S_l, U_l, Xi_l = [], [], []
off_v = n + T_u * n
off_xi = off_v + (T_u + 1) * m
for t in range(T_u + 1):
    s_t = H @ C @ X_l[t]
    s_t[:, off_v + t * m:off_v + (t + 1) * m] += np.sqrt(R)
    S_l.append(s_t)
    xi_t = np.zeros((p, dim_xi))
    xi_t[:, off_xi + t * p:off_xi + (t + 1) * p] = np.sqrt(Q_u)
    Xi_l.append(xi_t)
    u_t = K_u @ Eta_l[t] + xi_t
    U_l.append(u_t)
    if t < T_u:
        X_l[t + 1] = A @ X_l[t] + B @ u_t
        X_l[t + 1][:, n + t * n:n + (t + 1) * n] += np.eye(n)
        Eta_l[t + 1] = Psi_st @ Eta_l[t] + barA @ L_st @ s_t + barB @ u_t

# At t = T_u, delta_t = D x_t + E u_t; condition on (s_{1:T+1}, xi_{0:T}):
del_l = D @ X_l[T_u] + E @ U_l[T_u]
info_l = np.vstack(S_l + Xi_l)
Cov_ii = info_l @ info_l.T
Cov_di = del_l @ info_l.T
Cov_dd = del_l @ del_l.T
Cov_d_cond_mean = Cov_di @ np.linalg.inv(Cov_ii) @ Cov_di.T
Cov_d_resid = Cov_dd - Cov_d_cond_mean
expected_resid = D @ Sig_f_st @ D.T
err_split_unroll = np.linalg.norm(Cov_d_resid - expected_resid, "fro")
print(f"Direct unrolled Cov(delta_t | s_{{1:t+1}}, omega) vs D Sigma^f D^T: diff = {err_split_unroll:.2e}")
assert err_split_unroll < 1e-12

# =============================================================================
# PLANTED-ERROR NEGATIVE CONTROL: Dropping e_mis when D = 0, E != 0
# =============================================================================
print("\n=== PLANTED-ERROR NEGATIVE CONTROL: DROPPING e_mis WHEN D=0, E!=0 ===")
out_nc = analyze_controlled_loop(
    A=np.array([[0.8]]), B=np.array([[1.0]]), C=np.array([[1.0]]), Q=np.array([[1.0]]),
    H=np.array([[1.0]]), R=np.array([[1.0]]), barA=np.array([[0.8]]), barB=np.array([[0.0]]),
    K_u=np.array([[0.0]]), Q_u=np.array([[1.0]])
)
print(f"D=0, E=1: d_cl^in = {out_nc['d_cl_in']:.2e}, e_mis = {out_nc['e_mis']:.4f}, "
      f"exact KL = {out_nc['tot_kl']:.6f}, C5 bound = {out_nc['bound']:.6f}")
print("Dropping e_mis would predict bound = 0 < exact KL -> REFUTED as expected!")
assert out_nc["d_cl_in"] < 1e-15 and out_nc["tot_kl"] > 0.3 and out_nc["bound"] >= out_nc["tot_kl"]

print("\nALL C5 CHECKS AND NEGATIVE CONTROLS PASSED.")
