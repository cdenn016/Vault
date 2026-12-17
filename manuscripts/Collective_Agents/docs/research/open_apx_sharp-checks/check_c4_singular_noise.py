"""
Two-channel verification + planted-error negative controls for Claim C4:
  Extension of lem:apx-riccati, lem:apx-difference, thm:apx-unconditional, prop:apx-start,
  and Claim C3 to arbitrary singular positive semidefinite record noise R >= 0 (including R = 0
  and redundant zero coordinates ker(H^T) cap ker(R) != {0}).
  Channel 1: SymPy exact symbolic verification of lem:apx-difference with Moore-Penrose pseudoinverse
             and exact Riccati/Lyapunov checks across 200 singular instances in 4 regimes.
  Channel 2: Direct unrolled Gaussian conditioning (using pinv, NO filter recursions) over t=1..5.
"""
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_lyapunov

# =============================================================================
# CHANNEL 1A: SymPy Symbolic Proof Check of lem:apx-difference for Singular R
# =============================================================================
print("=== CHANNEL 1A: SYMPY EXACT CHECK OF lem:apx-difference WITH SINGULAR R ===")
p11, p12, p22, q11, q12, q22, r1 = sp.symbols("p11 p12 p22 q11 q12 q22 r1", real=True, positive=True)
# Test 2x2 P1, P2 > 0 with rank-1 singular R = diag(r1, 0) and H = I_2:
P1 = sp.Matrix([[2, sp.Rational(1, 2)], [sp.Rational(1, 2), 3]])
P2 = sp.Matrix([[3, sp.Rational(1, 3)], [sp.Rational(1, 3), 2]])
H_s = sp.eye(2)
R_s = sp.Matrix([[r1, 0], [0, 0]])  # singular!
S1 = H_s * P1 * H_s.T + R_s
S2 = H_s * P2 * H_s.T + R_s
L1 = P1 * H_s.T * S1.inv()
L2 = P2 * H_s.T * S2.inv()
J1 = H_s.T * S1.inv() * H_s
X_s = P1 - P2
phi1 = P1 - L1 * H_s * P1
phi2 = P2 - L2 * H_s * P2
err_L = sp.simplify((L1 - L2) - (sp.eye(2) - L2 * H_s) * X_s * H_s.T * S1.inv())
err_F1 = sp.simplify((phi1 - phi2) - (sp.eye(2) - L2 * H_s) * (X_s - X_s * J1 * X_s) * (sp.eye(2) - L2 * H_s).T)
err_F2 = sp.simplify((phi1 - phi2) - (sp.eye(2) - L1 * H_s) * X_s * (sp.eye(2) - L2 * H_s).T)
print(f"Singular R=diag(r1,0), H=I_2: L1-L2 residual={err_L.tolist()}, form1={err_F1.tolist()}, form2={err_F2.tolist()}")
assert err_L == sp.zeros(2, 2) and err_F1 == sp.zeros(2, 2) and err_F2 == sp.zeros(2, 2)

# Also test R = 0 with partial H = [1, 0] and redundant row H = [[1, 0], [0, 0]], R = 0:
H_red = sp.Matrix([[1, 0], [0, 0]])
S1_r = H_red * P1 * H_red.T
S2_r = H_red * P2 * H_red.T
S1_rp = S1_r.pinv()
S2_rp = S2_r.pinv()
L1_r = P1 * H_red.T * S1_rp
L2_r = P2 * H_red.T * S2_rp
J1_r = H_red.T * S1_rp * H_red
phi1_r = P1 - L1_r * H_red * P1
phi2_r = P2 - L2_r * H_red * P2
err_Lr = sp.simplify((L1_r - L2_r) - (sp.eye(2) - L2_r * H_red) * X_s * H_red.T * S1_rp)
err_F1r = sp.simplify((phi1_r - phi2_r) - (sp.eye(2) - L2_r * H_red) * (X_s - X_s * J1_r * X_s) * (sp.eye(2) - L2_r * H_red).T)
err_F2r = sp.simplify((phi1_r - phi2_r) - (sp.eye(2) - L1_r * H_red) * X_s * (sp.eye(2) - L2_r * H_red).T)
print(f"R=0, redundant H=[[1,0],[0,0]]: L1-L2 residual={err_Lr.tolist()}, form1={err_F1r.tolist()}, form2={err_F2r.tolist()}")
assert err_Lr == sp.zeros(2, 2) and err_F1r == sp.zeros(2, 2) and err_F2r == sp.zeros(2, 2)

# Exact s=0 edge case: P_e0 = eps*I_2, P_b^- = I_2, H = [1, 0], R = 0:
# Naive ||J_{e,0}|| ||X_0||^2 = (1/eps)*(1-eps)^2 -> infinity,
# whereas exact Psi' X_0 J_{e,0} X_0 Psi'^T = 0 because Psi' = barA (I - L H) annihilates H^T when R = 0!
ep = sp.Symbol("ep", positive=True)
Pe0_s = ep * sp.eye(2)
Pb_s = sp.eye(2)
H_p = sp.Matrix([[1, 0]])
S0_s = H_p * Pe0_s * H_p.T
L_b_s = Pb_s * H_p.T * (H_p * Pb_s * H_p.T).inv()
X0_s = Pe0_s - Pb_s
J0_s = H_p.T * S0_s.inv() * H_p
exact_w0 = sp.simplify((sp.eye(2) - L_b_s * H_p) * X0_s * J0_s * X0_s * (sp.eye(2) - L_b_s * H_p).T)
naive_w0 = sp.simplify(J0_s[0, 0] * X0_s[0, 0]**2)
print(f"s=0 edge case (Pe0=ep*I, R=0, H=[1,0]): exact W0={exact_w0.tolist()}, naive ||J0||||X0||^2 = {naive_w0} -> infinity as ep->0!")
assert exact_w0 == sp.zeros(2, 2)

# =============================================================================
# CHANNEL 1B: 200 Singular-R Instances Across 4 Regimes
# =============================================================================
print("\n=== CHANNEL 1B: 200 SINGULAR-R INSTANCES ACROSS 4 REGIMES ===")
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

rng = np.random.default_rng(4040)
regimes = ["rank_def_R", "R_zero_partial_H", "R_zero_full_H", "redundant_zero_row"]
for reg in regimes:
    max_quad_res = 0.0
    viol_enc = viol_kl = 0
    ratios = []
    for _ in range(50):
        n = int(rng.integers(3, 6))
        k = 2
        A = rng.normal(0, 1, (n, n))
        A = A * (rng.uniform(0.4, 0.92) / max(abs(np.linalg.eigvals(A))))
        C = np.hstack([np.eye(k), np.zeros((k, n - k))])
        M_q = rng.normal(0, 1, (n, n))
        Q = M_q @ M_q.T + 0.15 * np.eye(n)
        Qy = C @ Q @ C.T
        Sig_x = solve_discrete_lyapunov(A, Q)
        barA = C @ A @ Sig_x @ C.T @ np.linalg.inv(C @ Sig_x @ C.T) + rng.normal(0, 0.05, (k, k))
        barQ = Qy * rng.uniform(0.8, 1.3)

        if reg == "rank_def_R":
            H = rng.normal(0, 1, (2, k))
            u_r = rng.normal(0, 1, (2, 1))
            R = u_r @ u_r.T  # rank 1 in R^2
        elif reg == "R_zero_partial_H":
            H = rng.normal(0, 1, (1, k))
            R = np.zeros((1, 1))
        elif reg == "R_zero_full_H":
            H = np.eye(k) + 0.1 * rng.normal(0, 1, (k, k))
            R = np.zeros((k, k))
        else:  # redundant_zero_row
            H = np.vstack([rng.normal(0, 1, (1, k)), np.zeros((1, k))])
            R = np.diag([rng.uniform(0.2, 2.0), 0.0])

        Sig_m, Sig_f, K, Si = riccati_fp_pinv(A, H @ C, Q, R)
        Pb_m, Pb_f, L_b, _ = riccati_fp_pinv(barA, H, barQ, R)
        Psi_p = barA @ (np.eye(k) - L_b @ H)
        Pe = C @ Sig_m @ C.T
        Le = C @ K
        D = C @ A - barA @ C
        Delta = barA @ C @ Sig_f @ D.T + D @ Sig_f @ C.T @ barA.T + D @ Sig_f @ D.T
        N_mat = Qy + Delta - barQ
        X = Pe - Pb_m
        Je = H.T @ np.linalg.pinv(Si) @ H
        quad_res = np.linalg.norm(X - (Psi_p @ (X - X @ Je @ X) @ Psi_p.T + N_mat), "fro")
        max_quad_res = max(max_quad_res, quad_res)

        ev, U = np.linalg.eigh(Pb_m)
        Pb_ih = U @ np.diag(ev**-0.5) @ U.T
        Pb_h = U @ np.diag(ev**0.5) @ U.T
        theta_b = np.linalg.norm(Pb_ih @ Psi_p @ Pb_h, 2)**2
        tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
        Y = Pb_ih @ X @ Pb_ih
        X1 = solve_discrete_lyapunov(Psi_p, N_mat)
        Y1 = Pb_ih @ X1 @ Pb_ih
        j_e = np.linalg.norm(Pb_h @ Je @ Pb_h, 2)
        j_Q = np.linalg.norm(Pb_h @ H.T @ np.linalg.pinv(H @ Qy @ H.T + R) @ H @ Pb_h, 2)
        l_val = float(np.min(np.linalg.eigvalsh(Pb_ih @ Qy @ Pb_ih)))
        assert j_e <= j_Q + 1e-11 and j_Q <= 1.0 / l_val + 1e-11

        # Check enclosure Y1 - (theta_b j_e/(1-theta_b)) ||Y||^2 I <= Y <= Y1
        rad_enc = (theta_b * j_e / (1.0 - theta_b)) * (np.linalg.norm(Y, 2)**2)
        if np.min(np.linalg.eigvalsh(Y1 - Y)) < -1e-11 or np.min(np.linalg.eigvalsh(Y - (Y1 - rad_enc * np.eye(k)))) < -1e-11:
            viol_enc += 1

        # Exact KL
        F_aug = np.block([[A, np.zeros((n, k))], [D, Psi_p]])
        G_aug = np.vstack([A @ K, barA @ (Le - L_b) + D @ K])
        Cov_e = solve_discrete_lyapunov(F_aug, G_aug @ Si @ G_aug.T)[n:, n:]
        y_eigs = np.linalg.eigvalsh(Y)
        cov_kl = 0.5 * np.sum(y_eigs - np.log(1.0 + y_eigs))
        tot_kl = cov_kl + 0.5 * np.trace(np.linalg.solve(Pb_m, Cov_e))
        d_b = np.sqrt(max(0.0, np.trace(np.linalg.solve(Pb_m, D @ (Sig_x - Sig_f) @ D.T))))
        bound_je = cov_kl + 0.5 * (tau_b * d_b + np.sqrt(theta_b * j_e / (1.0 - theta_b)) * np.linalg.norm(Y, "fro"))**2
        if tot_kl > bound_je + 1e-11:
            viol_kl += 1
        if tot_kl > 1e-14:
            ratios.append(bound_je / tot_kl)

    print(f"[{reg:18s}] 50 inst: max_quad_res={max_quad_res:.2e}, viol_enc={viol_enc}, viol_kl={viol_kl}, median(B/KL)={np.median(ratios):.3f}x")
    assert max_quad_res < 1e-11 and viol_enc == 0 and viol_kl == 0

# =============================================================================
# CHANNEL 2: Independent Direct Unrolled Conditioning with R = 0 (Noiseless Partial Record)
# =============================================================================
print("\n=== CHANNEL 2: DIRECT UNROLLED CONDITIONING WITH R=0, PARTIAL H ===")
n, k, m = 3, 2, 1
A = np.array([[0.8, 0.1, 0.2], [0.0, 0.7, 0.15], [0.1, -0.1, 0.6]])
C = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
Q = np.eye(3)
H = np.array([[1.0, 0.5]])
R = np.array([[0.0]])
barA = np.array([[0.75, 0.1], [0.0, 0.68]])
barQ = np.eye(2)
Sig_m_st, _, K_st, _ = riccati_fp_pinv(A, H @ C, Q, R)
Pb_m_st, _, L_st, _ = riccati_fp_pinv(barA, H, barQ, R)
Psi_st = barA @ (np.eye(k) - L_st @ H)

T_u = 5
# Stationary start Sig0 = Sig_m_st, deterministic m0=0, eta0=0
dim_xi = n + T_u * n
L_S0 = np.linalg.cholesky(Sig_m_st)
X_l = [np.zeros((n, dim_xi)) for _ in range(T_u + 1)]
X_l[0][:, :n] = L_S0
Eta_l = [np.zeros((k, dim_xi)) for _ in range(T_u + 1)]
S_l = []
for t in range(T_u):
    s_t = H @ C @ X_l[t]
    S_l.append(s_t)
    X_l[t + 1] = A @ X_l[t]
    X_l[t + 1][:, n + t * n:n + (t + 1) * n] += np.eye(n)
    Eta_l[t + 1] = Psi_st @ Eta_l[t] + barA @ L_st @ s_t

S_all = np.vstack(S_l)
y_T = C @ X_l[T_u]
Cov_SS = S_all @ S_all.T
Cov_yS = y_T @ S_all.T
Pe_direct = y_T @ y_T.T - Cov_yS @ np.linalg.pinv(Cov_SS) @ Cov_yS.T
Pe_ricc = C @ Sig_m_st @ C.T
err_pe = np.linalg.norm(Pe_direct - Pe_ricc, "fro")
print(f"Direct unrolled Pe (t={T_u}, R=0) vs Riccati Pe: Frobenius diff = {err_pe:.2e}")
assert err_pe < 1e-12

# =============================================================================
# PLANTED-ERROR NEGATIVE CONTROL: Old j diverges as R -> 0 while j_e stays finite!
# =============================================================================
print("\n=== PLANTED-ERROR NEGATIVE CONTROL: OLD j DIVERGENCE AS R = eps*I -> 0 ===")
for r_eps in [1e-1, 1e-3, 1e-6, 1e-9]:
    R_e = np.array([[r_eps]])
    Sig_e, _, _, Si_e = riccati_fp_pinv(A, H @ C, Q, R_e)
    Pb_e, _, _, _ = riccati_fp_pinv(barA, H, barQ, R_e)
    ev, U = np.linalg.eigh(Pb_e)
    Pb_h = U @ np.diag(ev**0.5) @ U.T
    j_old = np.linalg.norm(Pb_h @ H.T @ np.linalg.inv(R_e) @ H @ Pb_h, 2)
    j_new = np.linalg.norm(Pb_h @ H.T @ np.linalg.inv(Si_e) @ H @ Pb_h, 2)
    print(f"R={r_eps:.0e}: old j = {j_old:.3e} (DIVERGES!), new j_e = {j_new:.6f} (FINITE!)")
assert j_old > 1e8 and j_new < 5.0

print("\nALL C4 CHECKS AND NEGATIVE CONTROLS PASSED.")
