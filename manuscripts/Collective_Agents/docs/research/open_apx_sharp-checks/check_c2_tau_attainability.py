"""
Two-channel verification + planted-error negative controls for Claim C2:
  Exact attainability dichotomy for tau_b^2 in the mean part of thm:apx-unconditional:
  tau_b^2 is attainable iff tilde{Psi} is radial (rho(Psi') == ||tilde{Psi}||_2 == sqrt(theta_b)).
"""
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov

# =============================================================================
# CHANNEL 1: SymPy Exact Symbolic Analysis of the 2x2 Nilpotent Declared Filter
# =============================================================================
print("=== CHANNEL 1: SYMPY EXACT 2x2 NILPOTENT DECLARED FILTER ===")
eps = sp.Symbol("eps", positive=True)
# barA = [[0, 1], [0, 0]], barQ = diag(eps, 1), H = I_2, R = (1/eps)*I_2
p2 = sp.Integer(1)
r_s = 1 / eps
p1 = eps + p2 * r_s / (p2 + r_s)  # = eps + 1/(1+eps) = (1 + eps + eps^2)/(1+eps)
psi12 = r_s / (p2 + r_s)          # = 1/(1+eps)
gamma_sq = sp.simplify(psi12**2 * p2 / p1)
gamma = sp.sqrt(gamma_sq)
print(f"p1 = {sp.simplify(p1)}, p2 = {p2}, Psi'_12 = {sp.simplify(psi12)}")
print(f"theta_b = gamma^2 = {gamma_sq}, gamma = {gamma}")
assert sp.simplify(gamma_sq - 1 / ((1 + eps) * (1 + eps + eps**2))) == 0

# Exact H^infty norm of (I - e^{-iw} tilde{Psi})^{-1} = [[1, gamma e^{-iw}], [0, 1]]:
# Singular values squared of [[1, g], [0, 1]]: eigenvalues of [[1, g], [g, 1+g^2]]
g_sym = sp.Symbol("g", positive=True)
M_s = sp.Matrix([[1, g_sym], [g_sym, 1 + g_sym**2]])
lam_hinf = sp.simplify(max(M_s.eigenvals().keys(), key=lambda x: float(x.subs(g_sym, 0.5))))
print(f"tau_Hinf^2(gamma) = {lam_hinf}")
phi_sq = sp.simplify(lam_hinf.subs(g_sym, 1))
print(f"lim_{{gamma->1}} tau_Hinf^2 = {phi_sq} = {float(phi_sq.evalf()):.10f}")
assert sp.simplify(phi_sq - (3 + sp.sqrt(5)) / 2) == 0

# Exact tau_ns = max_{||u||=1} (||u|| + ||tilde{Psi}^T u||) = 1 + gamma (attained at u = e_1)
# Asymptotic expansion of tau_b = 1/(1-gamma) as eps -> 0:
tau_b_series = sp.series(1 / (1 - gamma), eps, 0, 2)
print(f"tau_b(eps) = {tau_b_series}  (diverges as 1/eps while tau_ns = 1+gamma < 2, tau_Hinf < 1.618!)")

# =============================================================================
# CHANNEL 2: Numerical Verification Across All Four Regimes
# =============================================================================
print("\n=== CHANNEL 2A: RADIAL REAL (k=1) — EXACT INPUT + ZERO-INPUT ATTAINMENT ===")
for a, sgn_label in [(0.8, "Psi'>0"), (-0.8, "Psi'<0")]:
    H, R, Qy = np.array([[1.0]]), np.array([[1.0]]), np.array([[1.0]])
    Pb_m = solve_discrete_are(np.array([[a]]), H.T, Qy, R)[0, 0]
    L = Pb_m / (Pb_m + 1.0)
    Psi_p = a * (1.0 - L)
    tau_b = 1.0 / (1.0 - abs(Psi_p))
    # 1. Exact attainment with deterministic bounded input u_t = (sgn Psi')^t, D=0, E=1
    sgn = 1.0 if Psi_p >= 0 else -1.0
    e_val = 0.0
    for t_step in range(200):
        u_t = sgn**t_step
        e_val = Psi_p * e_val + u_t
    d_b = 1.0 / np.sqrt(Pb_m)
    ratio_in = (e_val**2 / Pb_m) / (tau_b**2 * d_b**2)
    # 2. Zero-input moment-matched slow-mode witness (1-|rho| = 1e-6, d_cl ~ 1e-4)
    rho = sgn * (1.0 - 1e-6)
    Vz = 1.0 / (1.0 - rho**2)
    eps_c = np.sqrt(2.0 * 1e-4 / Vz)
    A = np.array([[a, eps_c], [0.0, rho]])
    C = np.array([[1.0, 0.0]])
    Q = np.eye(2)
    Sig_x = solve_discrete_lyapunov(A, Q)
    barA_mm = C @ A @ Sig_x @ C.T / (C @ Sig_x @ C.T)
    D = C @ A - barA_mm @ C
    Sig_m = solve_discrete_are(A.T, (H @ C).T, Q, R)
    Si = H @ C @ Sig_m @ C.T @ H.T + R
    K = Sig_m @ (H @ C).T / Si[0, 0]
    Sig_f = Sig_m - K @ H @ C @ Sig_m
    Pb_mm = solve_discrete_are(barA_mm.T, H.T, Qy, R)[0, 0]
    L_mm = Pb_mm / (Pb_mm + 1.0)
    Psi_mm = barA_mm[0, 0] * (1.0 - L_mm)
    tau_mm = 1.0 / (1.0 - abs(Psi_mm))
    F_aug = np.block([[A, np.zeros((2, 1))], [D, np.array([[Psi_mm]])]])
    G_aug = np.vstack([A @ K, np.array([[barA_mm[0, 0] * (K[0, 0] - L_mm) + (D @ K)[0, 0]]])])
    Cov_e = solve_discrete_lyapunov(F_aug, G_aug @ G_aug.T * Si[0, 0])[2, 2]
    d_b2 = (D @ (Sig_x - Sig_f) @ D.T)[0, 0] / Pb_mm
    ratio_zi = (Cov_e / Pb_mm) / (tau_mm**2 * d_b2)
    print(f"[{sgn_label}] Psi'={Psi_p:+.4f}, tau_b^2={tau_b**2:.4f} | "
          f"input_ratio={ratio_in:.12f} | zero-input_ratio={ratio_zi:.6f}")
    assert abs(ratio_in - 1.0) < 1e-12 and abs(ratio_zi - 1.0) < 1e-3

print("\n=== CHANNEL 2B: RADIAL COMPLEX (k=2) — ROTATING INPUT + 2D OSCILLATOR ATTAINMENT ===")
w0 = 0.7
alpha_rot = 0.85
Rot = np.array([[np.cos(w0), -np.sin(w0)], [np.sin(w0), np.cos(w0)]])
barA_c = alpha_rot * Rot
barQ_c, H_c, R_c = np.eye(2), np.eye(2), np.eye(2)
Pb_c = solve_discrete_are(barA_c.T, H_c.T, barQ_c, R_c)
# By rotational symmetry, Pb_c = p * I_2 and tilde_Psi = Psi' = r_psi * Rot!
L_c = Pb_c @ H_c.T @ np.linalg.inv(H_c @ Pb_c @ H_c.T + R_c)
Psi_c = barA_c @ (np.eye(2) - L_c @ H_c)
p_c = Pb_c[0, 0]
r_psi = np.linalg.norm(Psi_c, 2)
tau_c = 1.0 / (1.0 - r_psi)
# 1. Exact rotating input u_t = R(w0*t) e_1 (constant norm ||u_t||_2 = 1)
e_vec = np.zeros(2)
for t_step in range(300):
    u_t = np.array([np.cos(w0 * t_step), np.sin(w0 * t_step)])
    e_vec = Psi_c @ e_vec + u_t
ratio_rot_in = (np.linalg.norm(e_vec)**2 / p_c) / (tau_c**2 * (1.0 / p_c))
# 2. Zero-input moment-matched 4D system with 2D hidden oscillator r*Rot (1-r = 1e-6)
r_osc = 1.0 - 1e-6
Vz_osc = 1.0 / (1.0 - r_osc**2)
eps_osc = np.sqrt(1e-4 / Vz_osc)
A4 = np.block([[barA_c, eps_osc * np.eye(2)], [np.zeros((2, 2)), r_osc * Rot]])
C4 = np.hstack([np.eye(2), np.zeros((2, 2))])
Q4 = np.eye(4)
Sig_x4 = solve_discrete_lyapunov(A4, Q4)
barA4 = C4 @ A4 @ Sig_x4 @ C4.T @ np.linalg.inv(C4 @ Sig_x4 @ C4.T)
D4 = C4 @ A4 - barA4 @ C4
Sig_m4 = solve_discrete_are(A4.T, (H_c @ C4).T, Q4, R_c)
Si4 = H_c @ C4 @ Sig_m4 @ C4.T @ H_c.T + R_c
K4 = Sig_m4 @ (H_c @ C4).T @ np.linalg.inv(Si4)
Sig_f4 = Sig_m4 - K4 @ H_c @ C4 @ Sig_m4
Pb4 = solve_discrete_are(barA4.T, H_c.T, barQ_c, R_c)
L4 = Pb4 @ H_c.T @ np.linalg.inv(H_c @ Pb4 @ H_c.T + R_c)
Psi4 = barA4 @ (np.eye(2) - L4 @ H_c)
ev4, U4 = np.linalg.eigh(Pb4)
Pb4_ih = U4 @ np.diag(ev4**-0.5) @ U4.T
Pb4_h = U4 @ np.diag(ev4**0.5) @ U4.T
th4 = np.linalg.norm(Pb4_ih @ Psi4 @ Pb4_h, 2)**2
tau4 = 1.0 / (1.0 - np.sqrt(th4))
F4 = np.block([[A4, np.zeros((4, 2))], [D4, Psi4]])
G4 = np.vstack([A4 @ K4, barA4 @ (C4 @ K4 - L4) + D4 @ K4])
Cov_e4 = solve_discrete_lyapunov(F4, G4 @ Si4 @ G4.T)[4:, 4:]
d_b4_sq = np.trace(np.linalg.solve(Pb4, D4 @ (Sig_x4 - Sig_f4) @ D4.T))
ratio_rot_zi = np.trace(np.linalg.solve(Pb4, Cov_e4)) / (tau4**2 * d_b4_sq)
print(f"[Complex radial k=2] rho(Psi')=||tilde Psi||={r_psi:.4f}, tau_b^2={tau_c**2:.4f} | "
      f"rot_input_ratio={ratio_rot_in:.12f} | zero-input_2D_osc_ratio={ratio_rot_zi:.6f}")
assert abs(ratio_rot_in - 1.0) < 1e-12 and abs(ratio_rot_zi - 1.0) < 1e-3

print("\n=== CHANNEL 2C: NON-RADIAL 2x2 NILPOTENT DECLARED FILTER (STRICT UNATTAINABILITY) ===")
for eps_v in [0.2, 0.05, 0.01]:
    barA_n = np.array([[0.0, 1.0], [0.0, 0.0]])
    barQ_n = np.diag([eps_v, 1.0])
    H_n = np.eye(2)
    R_n = (1.0 / eps_v) * np.eye(2)
    Pb_n = solve_discrete_are(barA_n.T, H_n.T, barQ_n, R_n)
    L_n = Pb_n @ np.linalg.inv(Pb_n + R_n)
    Psi_n = barA_n @ (np.eye(2) - L_n)
    evn, Un = np.linalg.eigh(Pb_n)
    Pb_nih = Un @ np.diag(evn**-0.5) @ Un.T
    Pb_nh = Un @ np.diag(evn**0.5) @ Un.T
    tPsi_n = Pb_nih @ Psi_n @ Pb_nh
    g_num = np.linalg.norm(tPsi_n, 2)
    g_sym_val = 1.0 / np.sqrt((1.0 + eps_v) * (1.0 + eps_v + eps_v**2))
    assert abs(g_num - g_sym_val) < 1e-13
    assert np.linalg.norm(tPsi_n @ tPsi_n) < 1e-15  # strictly nilpotent!

    tau_b2 = (1.0 / (1.0 - g_num))**2
    tau_ns2 = (1.0 + g_num)**2
    tau_hinf2 = 1.0 + 0.5 * g_num**2 + g_num * np.sqrt(1.0 + 0.25 * g_num**2)

    # Simulate period-2 policy achieving tau_ns^2 exactly: tilde d_{2m}=e_2, tilde d_{2m+1}=e_1
    e_sim = np.zeros(2)
    e_even_norms = []
    for t_step in range(20):
        td = np.array([0.0, 1.0]) if (t_step % 2 == 0) else np.array([1.0, 0.0])
        e_sim = tPsi_n @ e_sim + td
        if t_step >= 4 and (t_step % 2 == 1):
            e_even_norms.append(np.linalg.norm(e_sim)**2)
    attained_ns2 = max(e_even_norms)

    # Simulate stationary narrowband witness achieving tau_Hinf^2:
    # For (I - tPsi)^{-1} = [[1, g], [0, 1]], top right singular vector v_h of [[1, g], [0, 1]]:
    _, svals, Vt = np.linalg.svd(np.eye(2) + tPsi_n)
    v_h = Vt[0, :]
    assert abs(svals[0]**2 - tau_hinf2) < 1e-13
    # Constant deterministic stationary tilde d_t = v_h gives e_t = (I + tPsi) v_h, ||e_t||^2 = tau_Hinf^2!
    attained_hinf2 = np.linalg.norm((np.eye(2) + tPsi_n) @ v_h)**2
    print(f"eps={eps_v:4.2f}: gamma={g_num:.6f} | tau_Hinf^2={tau_hinf2:.5f} (att={attained_hinf2:.5f}) | "
          f"tau_ns^2={tau_ns2:.5f} (att={attained_ns2:.5f}) | tau_b^2={tau_b2:10.2f} (gap={tau_b2/tau_ns2:7.2f}x)")
    assert abs(attained_ns2 - tau_ns2) < 1e-12 and abs(attained_hinf2 - tau_hinf2) < 1e-12

# =============================================================================
# PLANTED-ERROR NEGATIVE CONTROL
# =============================================================================
print("\n=== PLANTED-ERROR NEGATIVE CONTROL ===")
# Claim: tau_b^2 is universally attainable for all detectable 2x2 filters.
# At eps = 0.05, tau_b^2 = 179.92 while proved universal cap tau_l1^2 = (1+gamma)^2 = 3.711!
eps_nc = 0.05
g_nc = 1.0 / np.sqrt((1.0 + eps_nc) * (1.0 + eps_nc + eps_nc**2))
tau_b2_nc = (1.0 / (1.0 - g_nc))**2
tau_l1_2_nc = (1.0 + g_nc)**2
print(f"NC (eps=0.05 nilpotent filter): tau_b^2={tau_b2_nc:.4f} > universal cap tau_l1^2={tau_l1_2_nc:.4f} "
      f"(unattainable by factor {tau_b2_nc/tau_l1_2_nc:.2f}x) -> REFUTED as expected!")
assert tau_b2_nc > 40.0 * tau_l1_2_nc

print("\nALL C2 CHECKS AND NEGATIVE CONTROLS PASSED.")
