"""
check_01_checked_system_diagnosis.py

Two-channel exact reproduction and gap diagnosis for prop:met-leak-bound
on the 10-dimensional checked system of chk:met-blanket / chk:met-leak-bound.

Channel A: Full (T+1)d x (T+1)d path precision matrix J + Cholesky/SVD.
Channel B: Exact finite-T Riccati recursion + steady-state RTS smoother / Szego integral.
"""

import numpy as np
import scipy.linalg as la


def build_checked_system():
    # Order: mu1, mu2, mu3 (0:3), X1, X2, X3 (3:6), a1, a2 (6:8), eta, xe (8:10)
    A = np.zeros((10, 10))
    A[0:3, 0:3] = [
        [0.3276, 0.0657, 0.0264],
        [-0.1043, 0.3724, 0.0357],
        [-0.0430, 0.0465, 0.3292],
    ]
    A[0:3, 3:6] = [
        [1.2147, 0.0014, 0.0273],
        [-0.0368, 0.5919, -0.0241],
        [0.0299, 0.0020, 0.2854],
    ]
    A[0:3, 6:8] = np.column_stack([[-0.0782, -0.0257, 0.0008]] * 2)
    A[3:6, 8] = [1.0, 1.0, 1.0]
    A[6:8, 0:3] = [
        [-0.1102, 0.5176, 0.4027],
        [-1.0845, -0.7556, -0.0699],
    ]
    A[6, 3] = 0.2
    A[8, 6:8] = [0.15, 0.15]
    A[8, 8] = 0.9
    A[9, 6:8] = [0.3, 0.3]
    A[9, 8] = 0.2
    A[9, 9] = 0.5
    Q = np.diag([0.3, 0.3, 0.3, 0.5, 1.0, 2.0, 0.2, 0.2, 0.25, 0.25])
    return A, Q


def make_transform(h, basis="orthonormal", rng_seed=0):
    P_S = np.array([[2.0 + h, 1.0 - h, 0.5]])
    R_S = np.diag([0.5, 1.0, 2.0])
    Z_S = la.null_space((R_S @ P_S.T).T).T  # 2x3, orthonormal rows
    P_A = np.array([[1.0, 1.0]])
    Q_A = np.diag([0.2, 0.2])
    Z_A = la.null_space((Q_A @ P_A.T).T).T  # 1x2, unit norm

    if basis == "Q_whitened":
        Z_S = la.solve(la.cholesky(Z_S @ R_S @ Z_S.T, lower=True), Z_S)
        Z_A = la.solve(la.cholesky(Z_A @ Q_A @ Z_A.T, lower=True), Z_A)
    elif basis == "random_gl":
        rng = np.random.default_rng(rng_seed)
        M_S = rng.normal(0, 1, (2, 2)) + 2.0 * np.eye(2)
        Z_S = M_S @ Z_S
        Z_A = 2.5 * Z_A

    # Transformed order: I'=(mu(3), r_S(2), r_A(1)) [0:6], B'=(s_C, a_C) [6:8], E'=(eta, xe) [8:10]
    S = np.zeros((10, 10))
    S[0:3, 0:3] = np.eye(3)
    S[3:5, 3:6] = Z_S
    S[5:6, 6:8] = Z_A
    S[6:7, 3:6] = P_S
    S[7:8, 6:8] = P_A
    S[8:10, 8:10] = np.eye(2)
    return S


def build_path_precision(At, Qt, Sig0t, T):
    d = At.shape[0]
    N = (T + 1) * d
    J = np.zeros((N, N))
    Qinv = la.inv(Qt)
    S0inv = la.inv(Sig0t)
    AtQinv = At.T @ Qinv
    AtQinvAt = AtQinv @ At
    for t in range(T + 1):
        sl = slice(t * d, (t + 1) * d)
        J[sl, sl] += S0inv if t == 0 else Qinv
        if t < T:
            J[sl, sl] += AtQinvAt
            sl1 = slice((t + 1) * d, (t + 2) * d)
            J[sl, sl1] -= AtQinv
            J[sl1, sl] -= AtQinv.T
    return J


def build_block_J(F, Qp, Lam, P0_inv, T):
    d = F.shape[0]
    N = (T + 1) * d
    J = np.zeros((N, N))
    Qinv = la.inv(Qp)
    FQinv = F.T @ Qinv
    FQinvF = FQinv @ F
    for t in range(T + 1):
        sl = slice(t * d, (t + 1) * d)
        J[sl, sl] += P0_inv if t == 0 else Qinv
        if t < T:
            J[sl, sl] += FQinvF + Lam
            sl1 = slice((t + 1) * d, (t + 2) * d)
            J[sl, sl1] -= FQinv
            J[sl1, sl] -= FQinv.T
    return J


def ss_rts(F, Qp, Lam):
    vals, vecs = la.eigh(0.5 * (Lam + Lam.T))
    vals = np.maximum(vals, 0.0)
    mask = vals > 1e-15 * max(1.0, np.max(vals))
    if np.any(mask):
        C = np.diag(np.sqrt(vals[mask])) @ vecs[:, mask].T
        Pp = la.solve_discrete_are(F.T, C.T, Qp, np.eye(C.shape[0]))
    else:
        Pp = la.solve_discrete_lyapunov(F, Qp)
    Pp = 0.5 * (Pp + Pp.T)
    Pf = la.inv(la.inv(Pp) + Lam)
    Pf = 0.5 * (Pf + Pf.T)
    G = Pf @ F.T @ la.inv(Pp)
    Sig_rts = Pf - G @ Pp @ G.T
    Sig_rts = 0.5 * (Sig_rts + Sig_rts.T)
    Psm = la.solve_discrete_lyapunov(G, Sig_rts)
    Psm = 0.5 * (Psm + Psm.T)
    return Pp, Pf, G, Sig_rts, Psm


def finite_T_riccati_leak(At, Qt, Sig0t, T, dI=6, dB=2, dE=2):
    sI, sB, sE = slice(0, dI), slice(dI, dI + dB), slice(dI + dB, dI + dB + dE)
    A_II, A_IE = At[sI, sI], At[sI, sE]
    A_BI, A_BE = At[sB, sI], At[sB, sE]
    A_EI, A_EE = At[sE, sI], At[sE, sE]
    Q_I, Q_B, Q_E = Qt[sI, sI], Qt[sB, sB], Qt[sE, sE]
    Q_Iinv, Q_Binv, Q_Einv = la.inv(Q_I), la.inv(Q_B), la.inv(Q_E)

    Lam_I = A_BI.T @ Q_Binv @ A_BI + A_EI.T @ Q_Einv @ A_EI
    Lam_E = A_BE.T @ Q_Binv @ A_BE + A_IE.T @ Q_Iinv @ A_IE
    A_WW = np.block([[A_II, A_IE], [A_EI, A_EE]])
    Q_WW = la.block_diag(Q_I, Q_E)
    A_BW = np.hstack([A_BI, A_BE])
    Lam_W = A_BW.T @ Q_Binv @ A_BW

    S0inv = la.inv(Sig0t)
    P0_I = la.inv(S0inv[sI, sI])
    P0_E = la.inv(S0inv[sE, sE])
    idx_W = list(range(dI)) + list(range(dI + dB, dI + dB + dE))
    P0_W = la.inv(S0inv[np.ix_(idx_W, idx_W)])

    def run_f(F, Qp, Lam, P0):
        P = P0.copy()
        tot = 0.0
        for _ in range(T):
            tot += 0.5 * np.linalg.slogdet(np.eye(F.shape[0]) + P @ Lam)[1]
            Pf = la.inv(la.inv(P) + Lam)
            P = F @ Pf @ F.T + Qp
        return tot

    init_cmi = 0.5 * (
        np.linalg.slogdet(S0inv[sI, sI])[1]
        + np.linalg.slogdet(S0inv[sE, sE])[1]
        - np.linalg.slogdet(S0inv[np.ix_(idx_W, idx_W)])[1]
    )
    return init_cmi + run_f(A_II, Q_I, Lam_I, P0_I) + run_f(A_EE, Q_E, Lam_E, P0_E) - run_f(A_WW, Q_WW, Lam_W, P0_W)


def exact_quad_stein(A_II, Q_I, Lam_I, A_EE, Q_E, Lam_E, D_c, D_1, D_2):
    _, _, G_I, _, Psm_I = ss_rts(A_II, Q_I, Lam_I)
    _, _, G_E, _, Psm_E = ss_rts(A_EE, Q_E, Lam_E)
    dI, dE = G_I.shape[0], G_E.shape[0]
    K_mat = np.eye(dI * dE) - np.kron(G_E, G_I)
    K_mat_T = np.eye(dI * dE) - np.kron(G_E.T, G_I.T)

    def solve_stein(M, tr=False):
        vecX = la.solve(K_mat_T if tr else K_mat, M.reshape(-1, order="F"))
        return vecX.reshape((dI, dE), order="F")

    def RI(k):
        return np.linalg.matrix_power(G_I, k) @ Psm_I if k >= 0 else Psm_I @ np.linalg.matrix_power(G_I.T, -k)

    def RE(k):
        return np.linalg.matrix_power(G_E, k) @ Psm_E if k >= 0 else Psm_E @ np.linalg.matrix_power(G_E.T, -k)

    def sum_shift(M, s):
        k0 = max(0, s)
        part_pos = solve_stein(RI(k0) @ M @ RE(s - k0), tr=False)
        k1 = min(-1, s - 1)
        mid_neg = np.linalg.matrix_power(G_I.T, -k1) @ M @ np.linalg.matrix_power(G_E, s - k1)
        part_neg = Psm_I @ solve_stein(mid_neg, tr=True) @ Psm_E
        part_mid = np.zeros((dI, dE))
        for k in range(k1 + 1, k0):
            part_mid += RI(k) @ M @ RE(s - k)
        return part_pos + part_neg + part_mid

    Cs = {0: D_c, -1: -D_1, 1: -D_2.T}
    tot = 0.0
    for p, Cp in Cs.items():
        for q, Cq in Cs.items():
            tot += np.trace(sum_shift(Cp, q - p) @ Cq.T)
    return 0.5 * tot


def main():
    A, Q = build_checked_system()
    rho_A = np.max(np.abs(la.eigvals(A)))
    A_EE = A[8:10, 8:10]
    s_E_open = sum(la.norm(np.linalg.matrix_power(A_EE, l), 2) for l in range(500))
    print(f"Checked system: dim=10, rho(A)={rho_A:.6f}, s_E'_open={s_E_open:.6f}")
    assert abs(rho_A - 0.967764) < 1e-5
    assert abs(s_E_open - 10.891376) < 1e-5

    print("\n=== PART 1: Full sweep h in {0.1, 0.03, 0.01, 0.003} (orthonormal residual basis) ===")
    for h in [0.1, 0.03, 0.01, 0.003]:
        S = make_transform(h, "orthonormal")
        At = S @ A @ la.inv(S)
        Qt = S @ Q @ S.T
        offQ = max(la.norm(Qt[0:6, 6:8]), la.norm(Qt[0:6, 8:10]), la.norm(Qt[6:8, 8:10]))
        assert offQ < 4e-16

        A_II, A_IE = At[0:6, 0:6], At[0:6, 8:10]
        A_BI, A_BE = At[6:8, 0:6], At[6:8, 8:10]
        A_EI, A_EE = At[8:10, 0:6], At[8:10, 8:10]
        Q_I, Q_B, Q_E = Qt[0:6, 0:6], Qt[6:8, 6:8], Qt[8:10, 8:10]
        Q_Iinv, Q_Binv, Q_Einv = la.inv(Q_I), la.inv(Q_B), la.inv(Q_E)

        # Verify unidirectional structure: A_EI = 0, C_col = 0
        C_col = A_BI.T @ Q_Binv @ A_BE
        assert la.norm(A_EI) < 1e-15
        assert la.norm(C_col) < 1e-15

        # prop:met-leak-bound constants
        s_I_open = sum(la.norm(np.linalg.matrix_power(A_II, l), 2) for l in range(400))
        v_I = max(1.0, la.eigvalsh(Q_I)[-1])
        v_E = max(1.0, la.eigvalsh(Q_E)[-1])
        c_C = np.sqrt(v_I * v_E) * s_I_open * s_E_open

        D_c = A_II.T @ Q_Iinv @ A_IE + C_col + A_EI.T @ Q_Einv @ A_EE
        D_1 = Q_Iinv @ A_IE
        D_2 = Q_Einv @ A_EI
        k = la.norm(D_c, 2) + la.norm(D_1, 2) + la.norm(D_2, 2)
        k_F2 = la.norm(D_c, "fro") ** 2 + la.norm(D_1, "fro") ** 2 + la.norm(D_2, "fro") ** 2
        bnd_old = 0.5 * c_C**2 * k_F2 / (1.0 - c_C**2 * k**2) if c_C * k < 1.0 else np.inf

        # Channel A: finite-T path precision at T=10, T=20 (Sig0t = I_10)
        J10 = build_path_precision(At, Qt, np.eye(10), 10)
        J20 = build_path_precision(At, Qt, np.eye(10), 20)
        idx_U10 = [t * 10 + i for t in range(11) for i in range(6)]
        idx_Z10 = [t * 10 + i for t in range(11) for i in range(8, 10)]
        idx_U20 = [t * 10 + i for t in range(21) for i in range(6)]
        idx_Z20 = [t * 10 + i for t in range(21) for i in range(8, 10)]

        def cmi_chA(J, iU, iZ):
            JUU = J[np.ix_(iU, iU)]
            JZZ = J[np.ix_(iZ, iZ)]
            JUZ = J[np.ix_(iU, iZ)]
            Lu = la.cholesky(JUU, lower=True)
            Lz = la.cholesky(JZZ, lower=True)
            M = la.solve_triangular(Lu, la.solve_triangular(Lz, JUZ.T, lower=True).T, lower=True)
            sv = la.svdvals(M)
            return -0.5 * np.sum(np.log(1.0 - sv**2)), JUU, JZZ

        cmi10_A, _, _ = cmi_chA(J10, idx_U10, idx_Z10)
        cmi20_A, JUU20, JZZ20 = cmi_chA(J20, idx_U20, idx_Z20)
        rate_chA = (cmi20_A - cmi10_A) / 10.0

        # Strong coarse leak I(X_I; X_E | b_C) via Schur complement of r=(3,4,5)
        def strong_cmi(J, T):
            iI = [t * 10 + i for t in range(T + 1) for i in range(3)]
            ir = [t * 10 + i for t in range(T + 1) for i in range(3, 6)]
            iE = [t * 10 + i for t in range(T + 1) for i in range(8, 10)]
            iIE = iI + iE
            Jb = J[np.ix_(iIE, iIE)] - J[np.ix_(iIE, ir)] @ la.solve(J[np.ix_(ir, ir)], J[np.ix_(iIE, ir)].T)
            nI = len(iI)
            cmi, _, _ = cmi_chA(Jb, list(range(nI)), list(range(nI, len(iIE))))
            return cmi

        rate_strong = (strong_cmi(J20, 20) - strong_cmi(J10, 10)) / 10.0

        # Channel B: finite-T Riccati leak (must match Channel A to 1e-13!)
        cmi10_B = finite_T_riccati_leak(At, Qt, np.eye(10), 10)
        cmi20_B = finite_T_riccati_leak(At, Qt, np.eye(10), 20)
        assert abs(cmi10_A - cmi10_B) < 1e-13, f"T=10 mismatch: {abs(cmi10_A - cmi10_B)}"
        assert abs(cmi20_A - cmi20_B) < 1e-13, f"T=20 mismatch: {abs(cmi20_A - cmi20_B)}"

        # Asymptotic exact Riccati rate
        Lam_IB = A_BI.T @ Q_Binv @ A_BI
        Lam_EB = A_BE.T @ Q_Binv @ A_BE
        Delta_E = A_IE.T @ Q_Iinv @ A_IE
        Lam_I = Lam_IB
        Lam_E = Lam_EB + Delta_E
        A_WW = np.block([[A_II, A_IE], [A_EI, A_EE]])
        Q_WW = la.block_diag(Q_I, Q_E)
        Lam_W = np.hstack([A_BI, A_BE]).T @ Q_Binv @ np.hstack([A_BI, A_BE])

        Pp_I, Pf_I, G_I, Srts_I, Psm_I = ss_rts(A_II, Q_I, Lam_I)
        Pp_E, Pf_E, G_E, Srts_E, Psm_E = ss_rts(A_EE, Q_E, Lam_E)
        Pp_E0, Pf_E0, G_E0, Srts_E0, Psm_E0 = ss_rts(A_EE, Q_E, Lam_EB)
        Pp_W, _, _, _, _ = ss_rts(A_WW, Q_WW, Lam_W)

        rate_exact = 0.5 * (
            np.linalg.slogdet(np.eye(6) + Pp_I @ Lam_I)[1]
            + np.linalg.slogdet(np.eye(2) + Pp_E @ Lam_E)[1]
            - np.linalg.slogdet(np.eye(8) + Pp_W @ Lam_W)[1]
        )
        assert abs(rate_chA - rate_exact) / rate_exact < 1e-5

        # New sharp bounds
        bnd_riccati_det = 0.5 * (
            np.linalg.slogdet(np.eye(2) + Pp_E @ Lam_E)[1]
            - np.linalg.slogdet(np.eye(2) + Pp_E0 @ Lam_EB)[1]
        )
        bnd_smoother = 0.5 * float(np.trace(Delta_E @ Psm_E0))
        bnd_filter = 0.5 * float(np.trace(Delta_E @ Pf_E0))

        # Exact Stein-quadratic + beta_spec
        q_stein = exact_quad_stein(A_II, Q_I, Lam_I, A_EE, Q_E, Lam_E, D_c, D_1, D_2)
        n_grid = 2048
        thetas = np.linspace(0, 2 * np.pi, n_grid, endpoint=False)
        beta_spec = 0.0
        nu_I = nu_E = 0.0
        for th in thetas:
            w = np.exp(1j * th)
            DI = w * np.eye(6) - A_II
            DE = w * np.eye(2) - A_EE
            JII = DI.conj().T @ Q_Iinv @ DI + Lam_I
            JEE = DE.conj().T @ Q_Einv @ DE + Lam_E
            JIE = -DI.conj().T @ Q_Iinv @ A_IE
            nu_I = max(nu_I, float(np.max(np.real(la.eigvalsh(la.inv(JII))))))
            nu_E = max(nu_E, float(np.max(np.real(la.eigvalsh(la.inv(JEE))))))
            evs = np.real(la.eigvals(la.solve(JII, JIE) @ la.solve(JEE, JIE.conj().T)))
            beta_spec = max(beta_spec, float(np.sqrt(max(0.0, np.max(evs)))))
        bnd_stein = q_stein / (1.0 - beta_spec**2)

        c_cond = np.sqrt(la.norm(la.inv(JUU20), 2) * la.norm(la.inv(JZZ20), 2))
        bnd_cond = 0.5 * c_cond**2 * k_F2 / (1.0 - c_cond**2 * k**2)
        c_spec = np.sqrt(nu_I * nu_E)
        s_cl_I = sum(la.norm(np.linalg.matrix_power(G_I, l), 2) for l in range(300))
        s_cl_E = sum(la.norm(np.linalg.matrix_power(G_E, l), 2) for l in range(300))
        c_cl = np.sqrt(la.eigvalsh(Srts_I)[-1] * la.eigvalsh(Srts_E)[-1]) * s_cl_I * s_cl_E

        print(
            f"h={h:5.3f} | exact={rate_exact:.6e} (strong={rate_strong:.6e}) | "
            f"old={bnd_old:.4e} ({bnd_old/rate_exact:7.1f}x) | "
            f"cond={bnd_cond:.4e} ({bnd_cond/rate_exact:5.2f}x) | "
            f"filt={bnd_filter:.4e} ({bnd_filter/rate_exact:.4f}x) | "
            f"sm={bnd_smoother:.4e} ({bnd_smoother/rate_exact:.4f}x) | "
            f"ric_det={bnd_riccati_det:.4e} ({bnd_riccati_det/rate_exact:.4f}x) | "
            f"stein={bnd_stein:.4e} ({bnd_stein/rate_exact:.6f}x)"
        )
        print(
            f"        | s_I={s_I_open:.3f} v_I={v_I:.3f} c_C={c_C:.2f} c_cond={c_cond:.3f} "
            f"c_cl={c_cl:.3f} c_spec={c_spec:.3f} | max|ChA-ChB|={max(abs(cmi10_A-cmi10_B), abs(cmi20_A-cmi20_B)):.2e}"
        )

    print("\n=== PART 2: Exact multiplicative gap factorization at h=0.01 (T=20) ===")
    h = 0.01
    S = make_transform(h, "orthonormal")
    At = S @ A @ la.inv(S)
    Qt = S @ Q @ S.T
    A_II, A_IE = At[0:6, 0:6], At[0:6, 8:10]
    A_BI, A_BE = At[6:8, 0:6], At[6:8, 8:10]
    A_EE = At[8:10, 8:10]
    Q_I, Q_B, Q_E = Qt[0:6, 0:6], Qt[6:8, 6:8], Qt[8:10, 8:10]
    Q_Iinv, Q_Binv, Q_Einv = la.inv(Q_I), la.inv(Q_B), la.inv(Q_E)
    Lam_I = A_BI.T @ Q_Binv @ A_BI
    Lam_EB = A_BE.T @ Q_Binv @ A_BE
    Delta_E = A_IE.T @ Q_Iinv @ A_IE
    Lam_E = Lam_EB + Delta_E

    s_I_open = sum(la.norm(np.linalg.matrix_power(A_II, l), 2) for l in range(400))
    v_I = max(1.0, la.eigvalsh(Q_I)[-1])
    v_E = max(1.0, la.eigvalsh(Q_E)[-1])
    c_C = np.sqrt(v_I * v_E) * s_I_open * s_E_open

    T = 20
    nI_noLam = la.norm(la.inv(build_block_J(A_II, Q_I, np.zeros((6, 6)), np.eye(6), T)), 2)
    nI_full = la.norm(la.inv(build_block_J(A_II, Q_I, Lam_I, np.eye(6), T)), 2)
    nE_noLam = la.norm(la.inv(build_block_J(A_EE, Q_E, np.zeros((2, 2)), np.eye(2), T)), 2)
    nE_full = la.norm(la.inv(build_block_J(A_EE, Q_E, Lam_E, np.eye(2), T)), 2)
    c_cond = np.sqrt(nI_full * nE_full)

    f_E_filt = np.sqrt(nE_noLam / nE_full)
    f_E_var = np.sqrt(v_E) * s_E_open / np.sqrt(nE_noLam)
    f_I_var = np.sqrt(v_I) * s_I_open / np.sqrt(nI_noLam)
    f_I_filt = np.sqrt(nI_noLam / nI_full)
    prod_const = f_E_filt * f_E_var * f_I_var * f_I_filt
    print(f"Constant gap c_C / c_cond = {c_C / c_cond:.6f}")
    print(f"  1) Exterior blanket-filter omission: {f_E_filt:.6f}x")
    print(f"  2) Exterior variance/series bloat:   {f_E_var:.6f}x")
    print(f"  3) Interior variance/series bloat:   {f_I_var:.6f}x")
    print(f"  4) Interior blanket-filter omission: {f_I_filt:.6f}x")
    print(f"  Product check: {prod_const:.6f} (diff={abs(prod_const - c_C/c_cond):.2e})")
    assert abs(prod_const - c_C / c_cond) < 1e-12

    D_c = A_II.T @ Q_Iinv @ A_IE
    D_1 = Q_Iinv @ A_IE
    k = la.norm(D_c, 2) + la.norm(D_1, 2)
    k_F2 = la.norm(D_c, "fro") ** 2 + la.norm(D_1, "fro") ** 2
    _, _, _, _, Psm_E0 = ss_rts(A_EE, Q_E, Lam_EB)
    Pp_I, _, _, _, _ = ss_rts(A_II, Q_I, Lam_I)
    Pp_E, _, _, _, _ = ss_rts(A_EE, Q_E, Lam_E)
    Pp_W, _, _, _, _ = ss_rts(
        np.block([[A_II, A_IE], [np.zeros((2, 6)), A_EE]]),
        la.block_diag(Q_I, Q_E),
        np.hstack([A_BI, A_BE]).T @ Q_Binv @ np.hstack([A_BI, A_BE]),
    )
    rate_exact = 0.5 * (
        np.linalg.slogdet(np.eye(6) + Pp_I @ Lam_I)[1]
        + np.linalg.slogdet(np.eye(2) + Pp_E @ Lam_E)[1]
        - np.linalg.slogdet(np.eye(8) + Pp_W @ (np.hstack([A_BI, A_BE]).T @ Q_Binv @ np.hstack([A_BI, A_BE])))[1]
    )

    r0 = 0.5 * c_C**2 * k_F2 / (1.0 - c_C**2 * k**2)
    r0b = 0.5 * c_C**2 * k_F2
    r1b = 0.5 * c_cond**2 * k_F2
    r2 = 0.5 * nE_full * float(np.trace(Delta_E))
    r3 = 0.5 * float(np.trace(Delta_E @ Psm_E0))
    g1 = r0 / r0b
    g2 = r0b / r1b
    g3 = r1b / r2
    g4 = r2 / r3
    g5 = r3 / rate_exact
    prod_leak = g1 * g2 * g3 * g4 * g5
    print(f"\nFull leak-rate gap at h=0.01: {r0 / rate_exact:.2f}x")
    print(f"  1) Denominator blow-up (1 - c_C^2 k^2)^-1: {g1:.6f}x")
    print(f"  2) Constant-squared (c_C / c_cond)^2:      {g2:.6f}x")
    print(f"  3) Uncanceled D_I / Q_I^-1 scaling:        {g3:.6f}x")
    print(f"  4) Directional anisotropy ||J_ZZ^-1||/Psm: {g4:.6f}x  (||J_ZZ^-1||={nE_full:.4f} vs Psm_eta={Psm_E0[0,0]:.4f})")
    print(f"  5) Interior blanket contraction L_I L_I^T: {g5:.6f}x")
    print(f"  Product check: {prod_leak:.2f}x (rel diff={abs(prod_leak - r0/rate_exact)/(r0/rate_exact):.2e})")
    assert abs(prod_leak - r0 / rate_exact) < 1e-9

    print("\n=== PART 3: Basis dependence of prop:met-leak-bound vs exact invariance of Delta_E ===")
    # Closed-form precision loss: Lambda_fine - Lambda_coarse(P_S)
    P_S = np.array([[2.0 + h, 1.0 - h, 0.5]])
    R_S = np.diag([0.5, 1.0, 2.0])
    ones = np.ones((3, 1))
    prec_loss = float((ones.T @ la.inv(R_S) @ ones - ones.T @ P_S.T @ la.inv(P_S @ R_S @ P_S.T) @ P_S @ ones)[0, 0])
    for basis in ["orthonormal", "Q_whitened", "random_gl"]:
        Sb = make_transform(h, basis, rng_seed=7)
        Atb = Sb @ A @ la.inv(Sb)
        Qtb = Sb @ Q @ Sb.T
        A_IIb, A_IEb = Atb[0:6, 0:6], Atb[0:6, 8:10]
        Q_Ib, Q_Eb = Qtb[0:6, 0:6], Qtb[8:10, 8:10]
        s_Ib = sum(la.norm(np.linalg.matrix_power(A_IIb, l), 2) for l in range(400))
        v_Ib = max(1.0, la.eigvalsh(Q_Ib)[-1])
        c_Cb = np.sqrt(v_Ib * 1.0) * s_Ib * s_E_open
        Delta_Eb = A_IEb.T @ la.inv(Q_Ib) @ A_IEb
        D_1b = la.inv(Q_Ib) @ A_IEb
        D_cb = A_IIb.T @ D_1b
        kb = la.norm(D_cb, 2) + la.norm(D_1b, 2)
        k_F2b = la.norm(D_cb, "fro") ** 2 + la.norm(D_1b, "fro") ** 2
        bnd_old_b = 0.5 * c_Cb**2 * k_F2b / (1.0 - c_Cb**2 * kb**2) if c_Cb * kb < 1.0 else np.inf
        assert abs(Delta_Eb[0, 0] - prec_loss) < 1e-15
        print(f"  basis={basis:11s} | c_C={c_Cb:7.2f} | old_bnd={bnd_old_b:.4e} | Delta_E[0,0]={Delta_Eb[0,0]:.12e} (diff from prec_loss={abs(Delta_Eb[0,0]-prec_loss):.2e})")

    print("\nALL CHECKS PASSED in check_01_checked_system_diagnosis.py")


if __name__ == "__main__":
    main()
