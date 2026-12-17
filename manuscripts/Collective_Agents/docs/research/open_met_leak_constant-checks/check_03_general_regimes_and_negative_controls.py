"""
check_03_general_regimes_and_negative_controls.py

Comprehensive two-channel numerical verification of C2, C3, C4 across:
  1. Manuscript examples (ex:met-summary-leak, ex:met-reafference, ex:met-channel-memory, ex:col-collider).
  2. 40 random multi-dimensional, anisotropic, non-reversible systems across all 4 violation families
     (unidirectional I'<-E', unidirectional E'<-I', pure collider, simultaneous all-3 violations).
  3. Unstable-but-detectable exteriors (rho(A_E'E') > 1).
  4. Sharpness / attainability sweeps (eps -> 0, delta -> 0, bidirectional orthogonality vs interference).
  5. Six planted-error negative controls (NC1-NC6): each MUST be caught as a failure.
"""

import numpy as np
import scipy.linalg as la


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


def eval_system_two_channel(At, Qt, dI, dB, dE, n_grid=1024):
    sI, sB, sE = slice(0, dI), slice(dI, dI + dB), slice(dI + dB, dI + dB + dE)
    A_II, A_IE = At[sI, sI], At[sI, sE]
    A_BI, A_BE = At[sB, sI], At[sB, sE]
    A_EI, A_EE = At[sE, sI], At[sE, sE]
    Q_I, Q_B, Q_E = Qt[sI, sI], Qt[sB, sB], Qt[sE, sE]
    Q_Iinv, Q_Binv, Q_Einv = la.inv(Q_I), la.inv(Q_B), la.inv(Q_E)

    Lam_IB = A_BI.T @ Q_Binv @ A_BI
    Lam_EB = A_BE.T @ Q_Binv @ A_BE
    Delta_I = A_EI.T @ Q_Einv @ A_EI
    Delta_E = A_IE.T @ Q_Iinv @ A_IE
    Lam_I = Lam_IB + Delta_I
    Lam_E = Lam_EB + Delta_E
    C_col = A_BI.T @ Q_Binv @ A_BE
    D_c = A_II.T @ Q_Iinv @ A_IE + C_col + A_EI.T @ Q_Einv @ A_EE
    D_1 = Q_Iinv @ A_IE
    D_2 = Q_Einv @ A_EI

    A_WW = np.block([[A_II, A_IE], [A_EI, A_EE]])
    Q_WW = la.block_diag(Q_I, Q_E)
    Lam_W = np.hstack([A_BI, A_BE]).T @ Q_Binv @ np.hstack([A_BI, A_BE])

    Pp_I, Pf_I, G_I, Srts_I, Psm_I = ss_rts(A_II, Q_I, Lam_I)
    Pp_E, Pf_E, G_E, Srts_E, Psm_E = ss_rts(A_EE, Q_E, Lam_E)
    Pp_W, _, _, _, _ = ss_rts(A_WW, Q_WW, Lam_W)

    # Channel 1: Exact Riccati rate + Stein quadratic
    rate_ric = 0.5 * (
        np.linalg.slogdet(np.eye(dI) + Pp_I @ Lam_I)[1]
        + np.linalg.slogdet(np.eye(dE) + Pp_E @ Lam_E)[1]
        - np.linalg.slogdet(np.eye(dI + dE) + Pp_W @ Lam_W)[1]
    )
    q_stein = exact_quad_stein(A_II, Q_I, Lam_I, A_EE, Q_E, Lam_E, D_c, D_1, D_2)

    # Thin SVD of C_col for Tier B bound
    U, sv, Vt = la.svd(C_col, full_matrices=False)
    mask = sv > 1e-14
    if np.any(mask):
        G1 = np.diag(np.sqrt(sv[mask])) @ U[:, mask].T
        G2 = np.diag(np.sqrt(sv[mask])) @ Vt[mask, :]
    else:
        G1 = np.zeros((1, dI))
        G2 = np.zeros((1, dE))

    # Channel 2: Frequency-domain Szego integral
    thetas = np.linspace(0, 2 * np.pi, n_grid, endpoint=False)
    II, IE = np.eye(dI), np.eye(dE)
    rate_sz = q_sz = 0.0
    beta_spec = gam1 = gam2 = mu1 = mu2 = 0.0
    for th in thetas:
        w = np.exp(1j * th)
        DI = w * II - A_II
        DE = w * IE - A_EE
        JII = DI.conj().T @ Q_Iinv @ DI + Lam_I
        JEE = DE.conj().T @ Q_Einv @ DE + Lam_E
        JIE = -DI.conj().T @ Q_Iinv @ A_IE - A_EI.T @ Q_Einv @ DE + C_col
        JII_inv = la.inv(JII)
        JEE_inv = la.inv(JEE)
        evs = np.clip(np.real(la.eigvals(JII_inv @ JIE @ JEE_inv @ JIE.conj().T)), 0.0, 1.0 - 1e-15)
        rate_sz += -0.5 * np.sum(np.log(1.0 - evs))
        q_sz += 0.5 * np.sum(evs)
        beta_spec = max(beta_spec, float(np.sqrt(np.max(evs))))
        if la.norm(A_IE) > 0:
            gam1 = max(gam1, float(np.max(np.real(la.eigvals(Q_Iinv @ A_IE @ JEE_inv @ A_IE.T)))))
        if la.norm(A_EI) > 0:
            gam2 = max(gam2, float(np.max(np.real(la.eigvals(Q_Einv @ A_EI @ JII_inv @ A_EI.T)))))
        mu1 = max(mu1, float(np.max(np.real(la.eigvalsh(G1 @ JII_inv @ G1.T)))))
        mu2 = max(mu2, float(np.max(np.real(la.eigvalsh(G2 @ JEE_inv @ G2.T)))))
    rate_sz /= n_grid
    q_sz /= n_grid
    gam1, gam2 = np.sqrt(max(gam1, 0.0)), np.sqrt(max(gam2, 0.0))
    mu1, mu2 = np.sqrt(max(mu1, 0.0)), np.sqrt(max(mu2, 0.0))

    tau1 = float(np.trace(Delta_E @ Psm_E))
    tau2 = float(np.trace(Delta_I @ Psm_I))
    tau3 = min(mu1**2 * float(np.trace(G2 @ Psm_E @ G2.T)), mu2**2 * float(np.trace(G1 @ Psm_I @ G1.T)))
    gam = gam1 + gam2 + mu1 * mu2
    bnd_stein = q_stein / (1.0 - beta_spec**2)
    bnd_tierB = 0.5 * (np.sqrt(tau1) + np.sqrt(tau2) + np.sqrt(tau3)) ** 2 / (1.0 - gam**2) if gam < 1.0 else np.inf

    return {
        "rate_ric": rate_ric,
        "rate_sz": rate_sz,
        "q_stein": q_stein,
        "q_sz": q_sz,
        "beta_spec": beta_spec,
        "bnd_stein": bnd_stein,
        "bnd_tierB": bnd_tierB,
        "gam": gam,
        "Pp_I": Pp_I,
        "Pp_E": Pp_E,
        "G_I": G_I,
        "G_E": G_E,
        "Srts_I": Srts_I,
        "Srts_E": Srts_E,
        "Psm_I": Psm_I,
        "Psm_E": Psm_E,
    }


def rand_spd(rng, n):
    M = rng.normal(0, 1, (n, n))
    return M @ M.T + 0.5 * np.eye(n)


def main():
    print("=== 1. Manuscript examples ===")
    # 1a: ex:met-reafference
    A_reaf = np.array([
        [0.5, 0.6, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.4, 0.0, 1.0],
        [0.8, 0.0, 0.0, 0.0, 0.0],
        [-0.5, 0.0, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.3, 0.3, 0.8],
    ])
    Q_reaf = np.diag([0.2, 0.5, 0.3, 0.3, 0.4])
    S_reaf = np.array([[1, 0, 0, 0, 0], [0, 0, 1, -1, 0], [0, 1, 0, 0, 0], [0, 0, 1, 1, 0], [0, 0, 0, 0, 1]], dtype=float)
    r = eval_system_two_channel(S_reaf @ A_reaf @ la.inv(S_reaf), S_reaf @ Q_reaf @ S_reaf.T, 2, 2, 1)
    assert abs(r["rate_ric"] - r["rate_sz"]) < 1e-13
    assert abs(r["q_stein"] - r["q_sz"]) < 1e-13
    assert r["q_stein"] <= r["rate_ric"] + 1e-14 <= r["bnd_stein"] + 1e-14
    assert r["rate_ric"] <= r["bnd_tierB"] + 1e-14
    print(f"  ex:met-reafference(0.4): exact={r['rate_ric']:.6e}, stein_ratio={r['bnd_stein']/r['rate_ric']:.4f}x, tierB_ratio={r['bnd_tierB']/r['rate_ric']:.4f}x, |Ric-Sz|={abs(r['rate_ric']-r['rate_sz']):.2e}")

    # 1b: ex:met-channel-memory (0.2, 0.5, 0.8) and (0, 0, 0.6)
    for mems in [(0.2, 0.5, 0.8), (0.0, 0.0, 0.6)]:
        A = np.zeros((10, 10))
        A[0:3, 0:3] = [[0.3276, 0.0657, 0.0264], [-0.1043, 0.3724, 0.0357], [-0.0430, 0.0465, 0.3292]]
        A[0:3, 3:6] = [[1.2147, 0.0014, 0.0273], [-0.0368, 0.5919, -0.0241], [0.0299, 0.0020, 0.2854]]
        A[0:3, 6:8] = np.column_stack([[-0.0782, -0.0257, 0.0008]] * 2)
        A[3:6, 3:6] = np.diag(mems)
        A[3:6, 8] = [1.0, 1.0, 1.0]
        A[6:8, 0:3] = [[-0.1102, 0.5176, 0.4027], [-1.0845, -0.7556, -0.0699]]
        A[6, 3] = 0.2
        A[8, 6:8] = [0.15, 0.15]; A[8, 8] = 0.9
        A[9, 6:8] = [0.3, 0.3]; A[9, 8] = 0.2; A[9, 9] = 0.5
        Q = np.diag([0.3, 0.3, 0.3, 0.5, 1.0, 2.0, 0.2, 0.2, 0.25, 0.25])
        P_S = np.array([[2.0, 1.0, 0.5]])
        Z_S = la.null_space((np.diag([0.5, 1.0, 2.0]) @ P_S.T).T).T
        Z_A = la.null_space((np.diag([0.2, 0.2]) @ np.array([[1.0], [1.0]])).T).T
        S0 = np.zeros((10, 10))
        S0[0:3, 0:3] = np.eye(3); S0[3:5, 3:6] = Z_S; S0[5:6, 6:8] = Z_A
        S0[6:7, 3:6] = P_S; S0[7:8, 6:8] = [[1.0, 1.0]]; S0[8:10, 8:10] = np.eye(2)
        r = eval_system_two_channel(S0 @ A @ la.inv(S0), S0 @ Q @ S0.T, 6, 2, 2)
        assert abs(r["rate_ric"] - r["rate_sz"]) < 1e-12
        assert abs(r["q_stein"] - r["q_sz"]) < 1e-12
        assert r["q_stein"] <= r["rate_ric"] + 1e-14 <= r["bnd_stein"] + 1e-14
        assert r["rate_ric"] <= r["bnd_tierB"] + 1e-14
        print(f"  ex:met-channel-memory{mems}: exact={r['rate_ric']:.6e}, stein_ratio={r['bnd_stein']/r['rate_ric']:.4f}x, tierB_ratio={r['bnd_tierB']/r['rate_ric']:.4f}x")

    print("\n=== 2. 40 random multi-dimensional, anisotropic, non-reversible systems across 4 families ===")
    rng = np.random.default_rng(2026)
    for fam in ["unidir_IE", "unidir_EI", "pure_collider", "all_three"]:
        max_ric_sz = 0.0
        max_stein_sz = 0.0
        stein_ratios = []
        tierB_ratios = []
        for idx in range(10):
            dI, dB, dE = 3, 2, 2
            d = dI + dB + dE
            At = rng.normal(0, 0.25, (d, d))
            # Stabilize diagonal blocks cleanly
            for sl in [slice(0, dI), slice(dI + dB, d)]:
                ev = np.max(np.abs(la.eigvals(At[sl, sl])))
                if ev > 0.75:
                    At[sl, sl] *= 0.75 / ev
            # Default clean blanket: B=(s, a) with s reading E' and a reading I'
            At[dI:dI + 1, :dI] = 0.0
            At[dI + 1:dI + 2, dI + dB:] = 0.0
            At[:dI, dI + dB:] = 0.0
            At[dI + dB:, :dI] = 0.0
            eps = 0.08
            if fam in ("unidir_IE", "all_three"):
                At[:dI, dI + dB:] = eps * rng.normal(0, 1, (dI, dE))
            if fam in ("unidir_EI", "all_three"):
                At[dI + dB:, :dI] = eps * rng.normal(0, 1, (dE, dI))
            if fam in ("pure_collider", "all_three"):
                At[dI:dI + 1, :dI] = eps * rng.normal(0, 1, (1, dI))
                At[dI + 1:dI + 2, dI + dB:] = eps * rng.normal(0, 1, (1, dE))

            Qt = la.block_diag(rand_spd(rng, dI), rand_spd(rng, dB), rand_spd(rng, dE))
            r = eval_system_two_channel(At, Qt, dI, dB, dE, n_grid=512)
            max_ric_sz = max(max_ric_sz, abs(r["rate_ric"] - r["rate_sz"]))
            max_stein_sz = max(max_stein_sz, abs(r["q_stein"] - r["q_sz"]))
            assert r["q_stein"] <= r["rate_ric"] + 1e-13 <= r["bnd_stein"] + 1e-13
            assert r["rate_ric"] <= r["bnd_tierB"] + 1e-13
            stein_ratios.append(r["bnd_stein"] / r["rate_ric"])
            if np.isfinite(r["bnd_tierB"]):
                tierB_ratios.append(r["bnd_tierB"] / r["rate_ric"])

            # Also check finite-T C4(a) constant bound at T=10 with P0 = P_bar^- (alpha = 1)!
            T = 10
            Sig0_ss = la.block_diag(r["Pp_I"], np.eye(dB), r["Pp_E"])
            J = build_path_precision(At, Qt, Sig0_ss, T)
            iU = [t * d + i for t in range(T + 1) for i in range(dI)]
            iZ = [t * d + i for t in range(T + 1) for i in range(dI + dB, d)]
            norm_U = la.norm(la.inv(J[np.ix_(iU, iU)]), 2)
            norm_Z = la.norm(la.inv(J[np.ix_(iZ, iZ)]), 2)
            s_cl_I = sum(la.norm(np.linalg.matrix_power(r["G_I"], l), 2) for l in range(200))
            s_cl_E = sum(la.norm(np.linalg.matrix_power(r["G_E"], l), 2) for l in range(200))
            assert norm_U <= la.eigvalsh(r["Pp_I"])[-1] * s_cl_I**2 + 1e-10
            assert norm_Z <= la.eigvalsh(r["Pp_E"])[-1] * s_cl_E**2 + 1e-10

        print(
            f"  family={fam:13s} (n=10): max|Ric-Sz|={max_ric_sz:.2e}, max|Stein-Sz|={max_stein_sz:.2e}, "
            f"stein_ratio=[{min(stein_ratios):.4f}, {max(stein_ratios):.4f}], "
            f"tierB_ratio=[{min(tierB_ratios):.4f}, {max(tierB_ratios):.4f}] ({len(tierB_ratios)}/10 finite)"
        )

    print("\n=== 3. Unstable-but-detectable exterior (rho(A_E'E') = 1.25 > 1) ===")
    dI, dB, dE = 2, 2, 2
    At_u = np.zeros((6, 6))
    At_u[0:2, 0:2] = [[0.5, 0.2], [-0.1, 0.4]]
    At_u[0:2, 4:6] = [[0.04, -0.02], [0.01, 0.03]]
    At_u[2:4, 0:2] = [[0.0, 0.0], [0.6, -0.4]]
    At_u[2:4, 4:6] = [[1.2, 0.5], [0.0, 0.0]]  # s_C observes eta1 + 0.5 eta2; make both observable via A_EE!
    At_u[4:6, 0:2] = [[0.02, 0.0], [0.0, -0.02]]
    At_u[4:6, 4:6] = [[1.25, 0.3], [0.0, 1.05]]  # unstable, observable from [1.2, 0.5]!
    Qt_u = la.block_diag(np.diag([0.3, 0.5]), np.diag([0.4, 0.4]), np.diag([0.25, 0.35]))
    ru = eval_system_two_channel(At_u, Qt_u, dI, dB, dE, n_grid=2048)
    assert abs(ru["rate_ric"] - ru["rate_sz"]) < 1e-13
    assert abs(ru["q_stein"] - ru["q_sz"]) < 1e-13
    assert ru["q_stein"] <= ru["rate_ric"] <= ru["bnd_stein"]
    assert ru["rate_ric"] <= ru["bnd_tierB"]
    print(f"  rho(A_EE)=1.25, rho(G_E)={np.max(np.abs(la.eigvals(ru['G_E']))):.4f}: exact={ru['rate_ric']:.6e}, |Ric-Sz|={abs(ru['rate_ric']-ru['rate_sz']):.2e}, stein_ratio={ru['bnd_stein']/ru['rate_ric']:.4f}x, tierB_ratio={ru['bnd_tierB']/ru['rate_ric']:.4f}x")

    print("\n=== 4. Asymptotic sharpness sweep (eps -> 0) ===")
    # 4a: Passive unidirectional witness (A_BI = 0 -> Riccati det EXACT for all eps, smoother-trace -> 1)
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        At_p = np.array([[0.6, 0.0, eps], [0.0, 0.0, 1.0], [0.0, 0.0, 0.85]])
        Qt_p = np.diag([0.4, 0.5, 0.25])
        rp = eval_system_two_channel(At_p, Qt_p, 1, 1, 1, n_grid=1024)
        Lam_EB = np.array([[1.0 / 0.5]])
        Delta_E = np.array([[eps**2 / 0.4]])
        Pp0, Pf0, _, _, Psm0 = ss_rts(np.array([[0.85]]), np.array([[0.25]]), Lam_EB)
        Pp1, _, _, _, _ = ss_rts(np.array([[0.85]]), np.array([[0.25]]), Lam_EB + Delta_E)
        bnd_ric_det = 0.5 * (np.log(1 + Pp1[0, 0] * (Lam_EB[0, 0] + Delta_E[0, 0])) - np.log(1 + Pp0[0, 0] * Lam_EB[0, 0]))
        bnd_sm = 0.5 * Delta_E[0, 0] * Psm0[0, 0]
        assert abs(bnd_ric_det - rp["rate_ric"]) < 1e-15
        print(f"  Passive unidir eps={eps:7.1e}: exact={rp['rate_ric']:.6e}, |ric_det-exact|={abs(bnd_ric_det-rp['rate_ric']):.2e}, sm/exact={bnd_sm/rp['rate_ric']:.8f}")

    # 4b: General all-3-violations Stein-quadratic ratio -> 1
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        At_g = np.array([
            [0.5, 0.2, 0.0, 0.0, eps, -0.5 * eps],
            [-0.1, 0.4, 0.0, 0.0, 0.3 * eps, eps],
            [0.4 * eps, -0.3 * eps, 0.0, 0.0, 1.0, 0.2],
            [0.7, -0.5, 0.0, 0.0, -0.2 * eps, 0.4 * eps],
            [0.5 * eps, 0.2 * eps, 0.0, 0.0, 0.8, 0.1],
            [-0.3 * eps, 0.6 * eps, 0.0, 0.0, 0.2, 0.6],
        ])
        Qt_g = la.block_diag(np.diag([0.3, 0.6]), np.diag([0.5, 0.4]), np.diag([0.25, 0.5]))
        rg = eval_system_two_channel(At_g, Qt_g, 2, 2, 2, n_grid=1024)
        print(f"  All-3-viol     eps={eps:7.1e}: exact={rg['rate_ric']:.6e}, stein_upper/exact={rg['bnd_stein']/rg['rate_ric']:.8f}, exact/q_stein={rg['rate_ric']/rg['q_stein']:.8f}")

    print("\n=== 5. Six planted-error negative controls (ALL MUST BE CAUGHT) ===")
    # NC1: Multiply sharp constant 1 by 0.99 on passive witness at eps=1e-4
    At_p = np.array([[0.6, 0.0, 1e-4], [0.0, 0.0, 1.0], [0.0, 0.0, 0.85]])
    Qt_p = np.diag([0.4, 0.5, 0.25])
    rp = eval_system_two_channel(At_p, Qt_p, 1, 1, 1, n_grid=1024)
    _, _, _, _, Psm0 = ss_rts(np.array([[0.85]]), np.array([[0.25]]), np.array([[2.0]]))
    bad_bound_nc1 = 0.99 * 0.5 * (1e-8 / 0.4) * Psm0[0, 0]
    assert bad_bound_nc1 < rp["rate_ric"], "NC1 failed to catch planted 0.99 constant!"
    print(f"  NC1 CAUGHT (0.99 * smoother bound): bad={bad_bound_nc1:.6e} < exact={rp['rate_ric']:.6e} [VIOLATED]")

    # NC2: Drop (1 - beta^2)^{-1} denominator in C4(b) on ex:met-reafference
    r_reaf = eval_system_two_channel(S_reaf @ A_reaf @ la.inv(S_reaf), S_reaf @ Q_reaf @ S_reaf.T, 2, 2, 1)
    assert r_reaf["q_stein"] < r_reaf["rate_ric"], "NC2 failed to catch dropped denominator!"
    print(f"  NC2 CAUGHT (dropped (1-beta^2)^-1): q_stein={r_reaf['q_stein']:.6e} < exact={r_reaf['rate_ric']:.6e} [VIOLATED]")

    # NC3: Drop cross term (assume 0.5*(tau1+tau2)) when Lam_IB, Lam_EB > 0 with constructive interference
    # a=0.7, b=-0.7, l1=l2=1, A_IE=+eps, A_EI=-eps
    eps = 1e-3
    At_nc3 = np.array([
        [0.7, 0.0, 0.0, eps],
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
        [-eps, 0.0, 0.0, -0.7],
    ])
    Qt_nc3 = np.eye(4)
    r_nc3 = eval_system_two_channel(At_nc3, Qt_nc3, 1, 2, 1, n_grid=2048)
    naive_sum = 0.5 * (eps**2 * r_nc3["Psm_E"][0, 0] + eps**2 * r_nc3["Psm_I"][0, 0])
    # Wait: Psm_I and Psm_E include the L_I contraction (<1), let's check against |M1|^2 + |M2|^2!
    # Check exact rate vs 0.5*(|M1|^2 + |M2|^2) directly!
    thetas = np.linspace(0, 2 * np.pi, 2048, endpoint=False)
    m1_sq = m2_sq = 0.0
    for th in thetas:
        w = np.exp(1j * th)
        jII = abs(w - 0.7) ** 2 + 1.0 + eps**2
        jEE = abs(w + 0.7) ** 2 + 1.0 + eps**2
        m1_sq += (abs(w - 0.7) ** 2 * eps**2) / (jII * jEE)
        m2_sq += (abs(w + 0.7) ** 2 * eps**2) / (jII * jEE)
    sum_only = 0.5 * (m1_sq + m2_sq) / 2048
    assert sum_only < r_nc3["rate_ric"], "NC3 failed to catch constructive interference!"
    print(f"  NC3 CAUGHT (constructive interference): 0.5(|M1|^2+|M2|^2)={sum_only:.6e} < exact={r_nc3['rate_ric']:.6e} (ratio={r_nc3['rate_ric']/sum_only:.4f}x) [VIOLATED]")

    # NC4: Break block-diagonality of Q_tilde -> breaks finite-T Riccati identity C2(b)
    At_nc4 = np.array([[0.5, 0.0, 0.1], [0.0, 0.0, 1.0], [0.0, 0.0, 0.8]])
    Qt_nc4 = np.array([[0.5, 0.0, 0.15], [0.0, 0.5, 0.0], [0.15, 0.0, 0.5]])  # off-block Q_IE = 0.15
    J_nc4 = build_path_precision(At_nc4, Qt_nc4, np.eye(3), 5)
    iU = [3 * t for t in range(6)]
    iZ = [3 * t + 2 for t in range(6)]
    iW = iU + iZ
    cmi_true_nc4 = 0.5 * (
        np.linalg.slogdet(J_nc4[np.ix_(iU, iU)])[1]
        + np.linalg.slogdet(J_nc4[np.ix_(iZ, iZ)])[1]
        - np.linalg.slogdet(J_nc4[np.ix_(iW, iW)])[1]
    )
    # Apply C2(b) ignoring off-diagonal Q
    Qt_diag_only = np.diag(np.diag(Qt_nc4))
    # Compute Riccati formula with diagonal blocks
    J_diag = build_path_precision(At_nc4, Qt_diag_only, np.eye(3), 5)
    cmi_ric_nc4 = 0.5 * (
        np.linalg.slogdet(J_diag[np.ix_(iU, iU)])[1]
        + np.linalg.slogdet(J_diag[np.ix_(iZ, iZ)])[1]
        - np.linalg.slogdet(J_diag[np.ix_(iW, iW)])[1]
    )
    assert abs(cmi_true_nc4 - cmi_ric_nc4) > 0.1, "NC4 failed to catch non-block-diagonal Q!"
    print(f"  NC4 CAUGHT (non-block-diagonal Q): true={cmi_true_nc4:.6f} vs block-diag Riccati={cmi_ric_nc4:.6f} (diff={abs(cmi_true_nc4-cmi_ric_nc4):.4f}) [VIOLATED]")

    # NC5: Break (Sig0^{-1})_{IE} = 0 while omitting initial-slice term -> breaks C3(a)
    Sig0_nc5 = np.array([[1.0, 0.0, 0.8], [0.0, 1.0, 0.0], [0.8, 0.0, 1.0]])
    At_nc5 = np.array([[0.5, 0.0, 0.01], [0.0, 0.0, 1.0], [0.0, 0.0, 0.8]])
    Qt_nc5 = np.diag([0.5, 0.5, 0.5])
    J_nc5 = build_path_precision(At_nc5, Qt_nc5, Sig0_nc5, 3)
    iU5 = [3 * t for t in range(4)]
    iZ5 = [3 * t + 2 for t in range(4)]
    iW5 = iU5 + iZ5
    cmi_nc5 = 0.5 * (
        np.linalg.slogdet(J_nc5[np.ix_(iU5, iU5)])[1]
        + np.linalg.slogdet(J_nc5[np.ix_(iZ5, iZ5)])[1]
        - np.linalg.slogdet(J_nc5[np.ix_(iW5, iW5)])[1]
    )
    # Unidirectional bound without initial-slice term (only sum over t=0..2 of 0.5 * Delta_E * P_f0)
    P = 1.0 / la.inv(Sig0_nc5)[2, 2]
    bnd_nc5 = 0.0
    for _ in range(3):
        Pf = 1.0 / (1.0 / P + 2.0)
        bnd_nc5 += 0.5 * (0.01**2 / 0.5) * Pf
        P = 0.64 * Pf + 0.5
    assert bnd_nc5 < cmi_nc5, "NC5 failed to catch nonzero (Sig0^{-1})_{IE}!"
    print(f"  NC5 CAUGHT ((Sig0^-1)_IE != 0 without init term): bound={bnd_nc5:.6e} < true={cmi_nc5:.6e} [VIOLATED]")

    # NC6: Drop alpha_E in C4(a) when P0_E = 10 * P_bar_E
    F_nc6, Q_nc6, Lam_nc6 = np.array([[0.5]]), np.array([[0.25]]), np.array([[2.0]])
    Pp6, _, G6, _, _ = ss_rts(F_nc6, Q_nc6, Lam_nc6)
    s_cl6 = 1.0 / (1.0 - abs(G6[0, 0]))
    P0_big = 10.0 * Pp6
    J6 = np.zeros((6, 6))
    for t in range(6):
        J6[t, t] += (1.0 / P0_big[0, 0]) if t == 0 else (1.0 / Q_nc6[0, 0])
        if t < 5:
            J6[t, t] += F_nc6[0, 0]**2 / Q_nc6[0, 0] + Lam_nc6[0, 0]
            J6[t, t + 1] -= F_nc6[0, 0] / Q_nc6[0, 0]
            J6[t + 1, t] -= F_nc6[0, 0] / Q_nc6[0, 0]
    norm_J6inv = la.norm(la.inv(J6), 2)
    bad_no_alpha = Pp6[0, 0] * s_cl6**2
    good_with_alpha = 10.0 * bad_no_alpha
    # Wait: check if P0_big=10*Pp6 actually violates bad_no_alpha! At Lam=2, (P0^-1 + Lam)^-1 <= 0.5,
    # so let's set Lam=0.05 so P0_big dominates!
    F_nc6, Q_nc6, Lam_nc6 = np.array([[0.3]]), np.array([[0.25]]), np.array([[0.05]])
    Pp6, _, G6, _, _ = ss_rts(F_nc6, Q_nc6, Lam_nc6)
    s_cl6 = 1.0 / (1.0 - abs(G6[0, 0]))
    P0_big = 20.0 * Pp6
    J6 = np.zeros((6, 6))
    for t in range(6):
        J6[t, t] += (1.0 / P0_big[0, 0]) if t == 0 else (1.0 / Q_nc6[0, 0])
        if t < 5:
            J6[t, t] += F_nc6[0, 0]**2 / Q_nc6[0, 0] + Lam_nc6[0, 0]
            J6[t, t + 1] -= F_nc6[0, 0] / Q_nc6[0, 0]
            J6[t + 1, t] -= F_nc6[0, 0] / Q_nc6[0, 0]
    norm_J6inv = la.norm(la.inv(J6), 2)
    bad_no_alpha = Pp6[0, 0] * s_cl6**2
    good_with_alpha = 20.0 * bad_no_alpha
    assert norm_J6inv > bad_no_alpha and norm_J6inv <= good_with_alpha, "NC6 failed to catch dropped alpha!"
    print(f"  NC6 CAUGHT (dropped alpha when P0 > P_bar): ||J^-1||={norm_J6inv:.4f} > no-alpha={bad_no_alpha:.4f} (with-alpha={good_with_alpha:.4f}) [VIOLATED]")

    print("\nALL GENERAL REGIME CHECKS AND 6/6 NEGATIVE CONTROLS PASSED in check_03_general_regimes_and_negative_controls.py")


if __name__ == "__main__":
    main()
