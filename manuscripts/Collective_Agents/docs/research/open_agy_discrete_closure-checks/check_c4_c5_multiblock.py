"""Two-channel verification and planted-error negative controls for Claims C4 and C5:
Joint discrete-time closure for M blocks simultaneously (reversible counterpart of
thm:ren-memory and non-reversible block-Riccati + whitened-precision cascade).

Channel A: Exact symbolic algebra (SymPy) for reversible slow/fast identities,
           mixed-sign bipartite 2-block joint exactness, and block-Riccati intertwining.
Channel B: Independent numerical verification across random reversible (PSD and mixed-sign)
           and non-reversible multi-block populations.
Negative controls: Planted errors that must trigger failures.
"""
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_lyapunov, expm


def build_block_frame(block_sizes):
    N = sum(block_sizes)
    M = len(block_sizes)
    Phi = np.zeros((N, M))
    Z_rows = []
    idx = 0
    for j, sz in enumerate(block_sizes):
        Phi[idx:idx + sz, j] = 1.0 / np.sqrt(sz)
        for k in range(sz - 1):
            row = np.zeros(N)
            row[idx:idx + k + 1] = 1.0
            row[idx + k + 1] = -(k + 1)
            row /= np.linalg.norm(row)
            Z_rows.append(row)
        idx += sz
    Z = np.array(Z_rows)
    assert np.linalg.norm(Phi.T @ Phi - np.eye(M)) < 1e-15
    assert np.linalg.norm(Z @ Z.T - np.eye(N - M)) < 1e-15
    assert np.linalg.norm(Z @ Phi) < 1e-15
    return Phi, Z


def sym_eigh_powers(M):
    vals, vecs = np.linalg.eigh(0.5 * (M + M.T))
    half = (vecs * np.sqrt(vals)) @ vecs.T
    mhalf = (vecs / np.sqrt(vals)) @ vecs.T
    return half, mhalf


def channel_a_symbolic():
    print("=== CHANNEL A: SymPy exact symbolic checks (Claims C4 & C5) ===")

    # 1. C4: Bipartite 2-block joint exact closure (mixed-sign spectrum!)
    eta, q = sp.symbols('eta q', positive=True)
    b = (1 - eta) / 2
    A_bip = sp.Matrix([
        [0, 0, b, b],
        [0, 0, b, b],
        [b, b, 0, 0],
        [b, b, 0, 0],
    ])
    Phi2 = sp.Matrix([[1, 0], [1, 0], [0, 1], [0, 1]]) / sp.sqrt(2)
    Z2 = sp.Matrix([[1, -1, 0, 0], [0, 0, 1, -1]]) / sp.sqrt(2)
    Ayy = sp.simplify(Phi2.T * A_bip * Phi2)
    Ayp = sp.simplify(Phi2.T * A_bip * Z2.T)
    assert Ayp == sp.zeros(2)
    assert sp.simplify(Ayy - sp.Matrix([[0, 1 - eta], [1 - eta, 0]])) == sp.zeros(2)
    print("  [PASS] C4 mixed-sign bipartite 2-block: A_{y,perp}=0, joint y=(y1,y2) closes EXACTLY with eigs +/-(1-eta)")

    # 2. C5: Symbolic block-Riccati intertwining identity for M=2, N=4
    # Let A = [[Ayy, Ayp], [Apy, App]], G = Z - P Phi^T, A1 = Ayy + Ayp P, A2 = App - P Ayp.
    # Verify [Phi^T; G] A = [[A1, Ayp]; [0, A2]] [Phi^T; G] whenever Apy + App P - P A1 = 0!
    Ayy_s = sp.Matrix(sp.symbols('ay0:4')).reshape(2, 2)
    Ayp_s = sp.Matrix(sp.symbols('ac0:4')).reshape(2, 2)
    App_s = sp.Matrix(sp.symbols('ap0:4')).reshape(2, 2)
    P_s = sp.Matrix(sp.symbols('p0:4')).reshape(2, 2)
    A1_s = Ayy_s + Ayp_s * P_s
    A2_s = App_s - P_s * Ayp_s
    # Define Apy_s from the Riccati equation Apy_s = P_s * A1_s - App_s * P_s
    Apy_s = P_s * A1_s - App_s * P_s
    A_blk = sp.BlockMatrix([[Ayy_s, Ayp_s], [Apy_s, App_s]]).as_explicit()
    T_blk = sp.BlockMatrix([[sp.eye(2), sp.zeros(2)], [-P_s, sp.eye(2)]]).as_explicit()
    U_blk = sp.BlockMatrix([[A1_s, Ayp_s], [sp.zeros(2), A2_s]]).as_explicit()
    assert sp.simplify(T_blk * A_blk - U_blk * T_blk) == sp.zeros(4)
    # Also verify R = [I; P] satisfies A R = R A1 and Phi^T R = I
    R_blk = sp.BlockMatrix([[sp.eye(2)], [P_s]]).as_explicit()
    assert sp.simplify(A_blk * R_blk - R_blk * A1_s) == sp.zeros(4, 2)
    print("  [PASS] C5 symbolic 2x2 block-Riccati intertwining & right-invariant subspace identities verified identically")


def channel_b_numerical():
    print("\n=== CHANNEL B: Numerical verification (Claims C4 & C5) ===")
    rng = np.random.default_rng(20261126)

    # 1. C4: Reversible multi-block closure (M=3 blocks of sizes 3, 4, 3 -> N=10)
    # Test BOTH PSD A (drift-rate + precision-rate) AND mixed-sign A (precision-rate!)
    Phi, Z = build_block_frame([3, 4, 3])
    N, M = Phi.shape
    passed_c4_psd = 0
    passed_c4_mixed = 0
    max_wf_ratio_pi = 0.0
    max_wf_ratio_dr = 0.0
    max_cov_ratio = 0.0

    for mode in ['psd', 'mixed']:
        for trial in range(100):
            # Build block-strong symmetric A
            A = np.zeros((N, N))
            idx = 0
            for sz in [3, 4, 3]:
                W_loc = rng.uniform(0.15, 0.35, size=(sz, sz))
                W_loc = 0.5 * (W_loc + W_loc.T)
                np.fill_diagonal(W_loc, 0.0)
                if mode == 'psd':
                    c_loc = rng.uniform(0.35, 0.5)
                    W_loc = W_loc * (0.45 / max(1e-9, np.max(W_loc.sum(axis=1)))) + c_loc * np.eye(sz)
                else:
                    # Allow negative internal eigenvalues (mixed signs in (-1, 1))!
                    # E.g., strong bipartite-like coupling or negative off-diagonal / small diagonal
                    c_loc = rng.uniform(0.05, 0.15)
                    W_loc = W_loc * (0.8 / max(1e-9, np.max(W_loc.sum(axis=1)))) + c_loc * np.eye(sz)
                A[idx:idx + sz, idx:idx + sz] = W_loc
                idx += sz
            # Weak cross-block symmetric coupling
            C_raw = rng.uniform(0, 0.015, size=(N, N)); C_raw = 0.5 * (C_raw + C_raw.T)
            idx = 0
            for sz in [3, 4, 3]:
                C_raw[idx:idx + sz, idx:idx + sz] = 0.0
                idx += sz
            A = A + C_raw
            # Scale slightly if rho >= 0.96
            eigs_A = np.linalg.eigvalsh(A)
            if np.max(np.abs(eigs_A)) >= 0.96:
                A *= 0.94 / np.max(np.abs(eigs_A))
                eigs_A = np.linalg.eigvalsh(A)
            if mode == 'psd' and np.min(eigs_A) < 0:
                continue
            if mode == 'mixed' and np.min(eigs_A) >= -0.05:
                continue

            q = 1.4
            Pi = (np.eye(N) - A @ A) / q
            Sigma = np.linalg.inv(Pi)
            Pi_Phi = Phi.T @ Pi @ Phi
            Pi_pPhi = Z @ Pi @ Phi
            Pi_pp = Z @ Pi @ Z.T
            D_cal = Pi_pPhi.T @ np.linalg.inv(Pi_pp) @ Pi_pPhi
            Cov_y = Phi.T @ Sigma @ Phi
            # C4(a): static law & kernel bound
            assert np.linalg.norm(np.linalg.inv(Cov_y) - (Pi_Phi - D_cal), 2) < 1e-11
            A_Phi = Phi.T @ A @ Phi
            A_pPhi = Z @ A @ Phi
            A_pp = Z @ A @ Z.T
            for l in [1, 2, 5]:
                Gam_l = A_pPhi.T @ np.linalg.matrix_power(A_pp, l - 1) @ A_pPhi
                assert np.linalg.norm(Gam_l, 2) <= np.linalg.norm(A_pPhi, 2)**2 * np.linalg.norm(A_pp, 2)**(l - 1) + 1e-13

            # C4(b): precision-based slow/fast decomposition
            kp_Phi = float(np.max(np.linalg.eigvalsh(Pi_Phi)))
            kp_perp = float(np.min(np.linalg.eigvalsh(Pi_pp)))
            if kp_perp <= kp_Phi:
                continue
            t_Th = np.linalg.norm(Pi_pPhi, 2) / (kp_perp - kp_Phi)
            if t_Th >= 0.95:
                continue
            # Eigendecomposition of Pi (ordered ascending)
            w_Pi, V_Pi = np.linalg.eigh(Pi)
            Vs = V_Pi[:, :M]; Vf = V_Pi[:, M:]
            Ds = np.diag(np.diag(Vs.T @ A @ Vs)) # A and Pi commute!
            assert np.linalg.norm(Vs.T @ A @ Vs - Ds, 2) < 1e-12
            T_mat = Phi.T @ Vs
            sin_Th = np.linalg.norm(Vf.T @ Phi, 2)
            assert sin_Th <= t_Th + 1e-12
            As = T_mat @ Ds @ np.linalg.inv(T_mat)
            assert np.linalg.norm(As - A_Phi, 2) <= np.linalg.norm(A_pPhi, 2) * t_Th / np.sqrt(1 - t_Th**2) + 1e-12

            Cov_yf = Phi.T @ Vf @ np.diag(1.0 / w_Pi[M:]) @ Vf.T @ Phi
            Covy_half, Covy_mhalf = sym_eigh_powers(Cov_y)
            wf = float(np.max(np.linalg.eigvalsh(Covy_mhalf @ Cov_yf @ Covy_mhalf)))
            wf_bnd = (t_Th**2) * (kp_Phi / kp_perp)
            assert wf <= wf_bnd + 1e-12
            if wf_bnd > 1e-14:
                max_wf_ratio_pi = max(max_wf_ratio_pi, wf / wf_bnd)

            # Check diffusive contrast bounds (when Pi is diffusive)
            if np.max(Pi - np.diag(np.diag(Pi))) <= 1e-12 and np.min(Pi.sum(axis=1)) >= -1e-12:
                # compute xin^min and max_j (2 xout(C_j) - bar_eps_{C_j})
                idx = 0; xins = []; xouts_2 = []
                eps_all = Pi.sum(axis=1)
                for sz in [3, 4, 3]:
                    Pi_blk = Pi[idx:idx + sz, idx:idx + sz]
                    off_b = -Pi_blk.copy(); np.fill_diagonal(off_b, 0.0)
                    Lb = np.diag(off_b.sum(axis=1)) - off_b
                    eps_b = eps_all[idx:idx + sz]
                    phi_b = np.ones(sz) / np.sqrt(sz)
                    Zb = np.linalg.qr(np.hstack([phi_b[:, None], np.eye(sz)[:, 1:]]))[0][:, 1:].T
                    xins.append(float(np.min(np.linalg.eigvalsh(Zb @ (np.diag(eps_b) + Lb) @ Zb.T))))
                    xout_b = float(phi_b @ Pi_blk @ phi_b)
                    xouts_2.append(2 * xout_b - float(np.mean(eps_b)))
                    idx += sz
                assert kp_perp >= min(xins) - 1e-12
                assert kp_Phi <= max(xouts_2) + 1e-12

            if wf < 0.95:
                rho_A = float(np.max(np.abs(eigs_A)))
                Ap = np.eye(N); Asp = np.eye(M)
                for u in range(1, 40):
                    Ap = Ap @ A; Asp = Asp @ As
                    cov_u = Phi.T @ Ap @ Sigma @ Phi
                    err_u = np.linalg.norm(Covy_mhalf @ (cov_u - Asp @ Cov_y) @ Covy_mhalf, 2)
                    bnd_u = ((1 - q * kp_perp)**(u / 2.0) + (rho_A**u) / np.sqrt(1 - wf)) * wf
                    assert err_u <= bnd_u + 1e-12
                    if bnd_u > 1e-14:
                        max_cov_ratio = max(max_cov_ratio, err_u / bnd_u)

            # C4(c): drift-rate form when A >= 0
            if mode == 'psd':
                lam_Phi = float(np.min(np.linalg.eigvalsh(A_Phi)))
                alpha_p = float(np.max(np.linalg.eigvalsh(A_pp)))
                if lam_Phi > alpha_p:
                    t_Th_d = np.linalg.norm(A_pPhi, 2) / (lam_Phi - alpha_p)
                    if t_Th_d < 0.95:
                        assert sin_Th <= t_Th_d + 1e-12
                        wf_dr_bnd = (t_Th_d**2) * (1 - lam_Phi**2) / (1 - alpha_p**2)
                        assert wf <= wf_dr_bnd + 1e-12
                        if wf_dr_bnd > 1e-14:
                            max_wf_ratio_dr = max(max_wf_ratio_dr, wf / wf_dr_bnd)
                passed_c4_psd += 1
            else:
                passed_c4_mixed += 1

    print(f"  [PASS] C4 reversible multi-block: {passed_c4_psd} PSD + {passed_c4_mixed} mixed-sign tested, max(wf/bnd_Pi)={max_wf_ratio_pi:.4f}, max(wf/bnd_dr)={max_wf_ratio_dr:.4f}, max(cov_err/bnd)={max_cov_ratio:.4f}")

    # 2. C5(a)-(c): Non-reversible multi-block block-Riccati & whitened-precision cascade (M=2, N=8)
    Phi2, Z2 = build_block_frame([4, 4])
    N2, M2 = Phi2.shape
    passed_c5_ric = 0
    passed_c5_wh = 0
    max_ric_ratio = 0.0
    max_wh_ratio = 0.0

    for trial in range(150):
        A = np.zeros((N2, N2))
        for start in [0, 4]:
            P_loc = rng.uniform(0.1, 1.0, size=(4, 4)); P_loc /= P_loc.sum(axis=1, keepdims=True)
            W_loc = (0.78 / 4) * np.ones((4, 4)) + 0.22 * P_loc
            rs = rng.uniform(0.87, 0.93, size=4)
            A[start:start + 4, start:start + 4] = W_loc * rs[:, None]
        A[:4, 4:] = rng.uniform(0, 0.018, size=(4, 4))
        A[4:, :4] = rng.uniform(0, 0.018, size=(4, 4))
        Q = np.eye(N2) if trial < 75 else np.diag(rng.uniform(0.6, 1.4, size=N2))

        Ayy = Phi2.T @ A @ Phi2
        Ayp = Phi2.T @ A @ Z2.T
        Apy = Z2 @ A @ Phi2
        App = Z2 @ A @ Z2.T
        sig_col = np.linalg.norm(Ayp, 2)
        sig_row = np.linalg.norm(Apy, 2)
        alpha_p = np.linalg.norm(App, 2)  # M_perp = 1
        sv_y = np.linalg.svd(Ayy, compute_uv=False)
        lam_y, mu_0 = sv_y[-1], sv_y[0]  # M_y = M_1 = 1
        sep0 = lam_y - alpha_p

        if sep0 > 0 and 4 * sig_row * sig_col < sep0**2:
            r_m = 2 * sig_row / (sep0 + np.sqrt(sep0**2 - 4 * sig_row * sig_col))
            alpha2 = alpha_p + r_m * sig_col
            lam1 = lam_y - r_m * sig_col
            mu1 = mu_0 + r_m * sig_col
            if mu1 < 1.0 and lam1 > alpha2:
                # Solve Riccati via Banach fixed point
                P = np.zeros((N2 - M2, M2))
                Ayy_inv = np.linalg.inv(Ayy)
                for _ in range(150):
                    R = Apy - P @ Ayp @ P
                    P_new = np.zeros_like(P)
                    Ap_l = np.eye(N2 - M2); Ay_l = Ayy_inv.copy()
                    for _ in range(60):
                        P_new += Ap_l @ R @ Ay_l
                        Ap_l = Ap_l @ App; Ay_l = Ay_l @ Ayy_inv
                    if np.linalg.norm(P_new - P) < 1e-14:
                        P = P_new; break
                    P = P_new
                assert np.linalg.norm(P, 2) <= r_m + 1e-12
                assert np.linalg.norm(Apy + App @ P - P @ (Ayy + Ayp @ P), 2) < 1e-12
                A1 = Ayy + Ayp @ P
                A2 = App - P @ Ayp
                # Spectral annulus check
                assert np.min(np.abs(np.linalg.eigvals(A1))) >= lam1 - 1e-12
                assert np.max(np.abs(np.linalg.eigvals(A2))) <= alpha2 + 1e-12

                Sigma_x = solve_discrete_lyapunov(A, Q)
                Sigma_y = Phi2.T @ Sigma_x @ Phi2
                q_min = float(np.min(np.linalg.eigvalsh(Q)))
                lmin_bnd = q_min / ((1 + r_m**2) * (1 - lam1**2))
                assert float(np.min(np.linalg.eigvalsh(Sigma_y))) >= lmin_bnd - 1e-12

                Qy = Phi2.T @ Q @ Phi2
                Qpy = Z2 @ Q @ Phi2
                Qp = Z2 @ Q @ Z2.T
                Q1 = np.linalg.norm(Qpy, 2) + r_m * np.linalg.norm(Qy, 2)
                Q2 = np.linalg.norm(Qp, 2) + 2 * r_m * np.linalg.norm(Qpy, 2) + r_m**2 * np.linalg.norm(Qy, 2)
                T2 = max(sum(mu1**(u - 1 - s) * alpha2**s for s in range(u)) for u in range(1, 200))
                cov_bnd = T2 * sig_col / (1 - mu1 * alpha2) * (Q1 + alpha2 * sig_col / (1 - alpha2**2) * Q2)
                Xi_bnd = cov_bnd / lmin_bnd

                Sy_half, Sy_mhalf = sym_eigh_powers(Sigma_y)
                Ap = np.eye(N2); A1p = np.eye(M2)
                max_cov_e = 0.0; max_Xi_e = 0.0
                for u in range(1, 120):
                    Ap = Ap @ A; A1p = A1p @ A1
                    diff_u = Phi2.T @ Ap @ Sigma_x @ Phi2 - A1p @ Sigma_y
                    max_cov_e = max(max_cov_e, np.linalg.norm(diff_u, 2))
                    max_Xi_e = max(max_Xi_e, np.linalg.norm(Sy_mhalf @ diff_u @ Sy_mhalf, 2))
                assert max_cov_e <= cov_bnd + 1e-12
                assert max_Xi_e <= Xi_bnd + 1e-12
                if Xi_bnd > 1e-14:
                    max_ric_ratio = max(max_ric_ratio, max_Xi_e / Xi_bnd)
                passed_c5_ric += 1

                # C5(c): Multi-block whitened-precision check on same instance!
                Pi = np.linalg.inv(Sigma_x)
                Pi_half, Pi_mhalf = sym_eigh_powers(Pi)
                W_hat = Pi_half @ A @ Pi_mhalf
                # Orthonormal basis Psi of range(Pi^{-1/2} Phi2)
                Psi, _ = np.linalg.qr(Pi_mhalf @ Phi2)
                # Orthonormal basis Z_hat of Psi^perp
                Us, _, _ = np.linalg.svd(np.eye(N2) - Psi @ Psi.T)
                Z_hat = Us[:, :N2 - M2].T
                kp_perp = float(np.min(np.linalg.eigvalsh(Z2 @ Pi @ Z2.T)))
                alpha_wh = np.sqrt(1.0 - q_min * kp_perp)
                W_pp_h = Z_hat @ W_hat @ Z_hat.T
                assert np.linalg.norm(W_pp_h, 2) <= alpha_wh + 1e-12

                W_yy_h = Psi.T @ W_hat @ Psi
                W_yp_h = Psi.T @ W_hat @ Z_hat.T
                W_py_h = Z_hat @ W_hat @ Psi
                sc_h = np.linalg.norm(W_yp_h, 2)
                sr_h = np.linalg.norm(W_py_h, 2)
                sv_yh = np.linalg.svd(W_yy_h, compute_uv=False)
                ly_h, m0_h = sv_yh[-1], sv_yh[0]
                sep_h = ly_h - alpha_wh
                if sep_h > 0 and 4 * sr_h * sc_h < sep_h**2:
                    rm_h = 2 * sr_h / (sep_h + np.sqrt(sep_h**2 - 4 * sr_h * sc_h))
                    a2_h = alpha_wh + rm_h * sc_h
                    m1_h = m0_h + rm_h * sc_h
                    if m1_h < 1.0 and ly_h - rm_h * sc_h > a2_h:
                        Ph = np.zeros((N2 - M2, M2))
                        Wy_inv = np.linalg.inv(W_yy_h)
                        for _ in range(150):
                            Rh = W_py_h - Ph @ W_yp_h @ Ph
                            Pn = np.zeros_like(Ph)
                            Apl = np.eye(N2 - M2); Ayl = Wy_inv.copy()
                            for _ in range(60):
                                Pn += Apl @ Rh @ Ayl
                                Apl = Apl @ W_pp_h; Ayl = Ayl @ Wy_inv
                            if np.linalg.norm(Pn - Ph) < 1e-14:
                                Ph = Pn; break
                            Ph = Pn
                        A1_h = W_yy_h + W_yp_h @ Ph
                        A2_h = W_pp_h - Ph @ W_yp_h
                        T2_h = max(sum(m1_h**(u - 1 - s) * a2_h**s for s in range(u)) for u in range(1, 200))
                        bnd_h = T2_h * sc_h * rm_h
                        # Exact identity: Cov(y_hat_{t+u}, y_hat_t) - A1_h^u = -sum A1_h^{u-1-s} W_yp_h A2_h^s Ph
                        Whp = np.eye(N2); A1hp = np.eye(M2); err_h = 0.0
                        for u in range(1, 100):
                            Whp = Whp @ W_hat; A1hp = A1hp @ A1_h
                            cov_uh = Psi.T @ Whp @ Psi
                            if u <= 25:
                                rhs_uh = -sum(np.linalg.matrix_power(A1_h, u - 1 - s) @ W_yp_h @ np.linalg.matrix_power(A2_h, s) @ Ph for s in range(u))
                                assert np.linalg.norm((cov_uh - A1hp) - rhs_uh, 2) < 1e-11
                            err_h = max(err_h, np.linalg.norm(cov_uh - A1hp, 2))
                        assert err_h <= bnd_h + 1e-12
                        if bnd_h > 1e-14:
                            max_wh_ratio = max(max_wh_ratio, err_h / bnd_h)
                        passed_c5_wh += 1

    print(f"  [PASS] C5 non-reversible multi-block: {passed_c5_ric} Riccati + {passed_c5_wh} whitened-precision tested, max(Xi/bnd_ric)={max_ric_ratio:.4f}, max(err/bnd_wh)={max_wh_ratio:.4f}")


def negative_controls():
    print("\n=== PLANTED-ERROR NEGATIVE CONTROLS (Claims C4 & C5) ===")
    # Control 1: Apply C4(c) drift-rate bound to mixed-sign A where lambda_max(A_pp) < lambda_min(A_Phi)
    # YET A_pp has a HUGE negative eigenvalue -0.95 (so ||A_pp|| = 0.95 > lambda_min(A_Phi) = 0.8)!
    A = np.diag([0.8, -0.95])
    # Phi = [1, 0]^T, Z = [0, 1]^T; perturb by small off-diagonal coupling 0.05
    A = np.array([[0.8, 0.05], [0.05, -0.95]])
    Phi = np.array([[1.0], [0.0]]); Z = np.array([[0.0, 1.0]])
    lam_Phi = 0.8; alpha_signed = -0.95
    # Naive signed drift bound ignores negative eigenvalue: t_Th_naive = 0.05 / (0.8 - (-0.95)) = 0.0286, wf_naive ~ 0.003
    # True Pi = I - A^2 has Pi_Phi = 1 - 0.6425 = 0.3575, Pi_pp = 1 - 0.905 = 0.095 < Pi_Phi! (fast mode is actually SLOWER in modulus!)
    Pi = np.eye(2) - A @ A
    w_Pi, V_Pi = np.linalg.eigh(Pi)
    # Slowest mode of Pi is near e_2 (eigenvalue -0.95 of A), so sin(Theta) between Phi=e_1 and slow mode V_s is ~ 1.0!!
    sin_Th_true = float(np.linalg.norm(V_Pi[:, 1:].T @ Phi, 2))
    t_Th_naive = 0.05 / (lam_Phi - alpha_signed)
    assert sin_Th_true > 0.95 and t_Th_naive < 0.03, "Negative control 1 failed!"
    print(f"  [CONTROL TRIGGERED] Dropping A >= 0 in C4(c): naive signed t_Th={t_Th_naive:.4f} vs true sin(Theta)={sin_Th_true:.4f} (Pi_pp={Pi[1,1]:.4f} < Pi_Phi={Pi[0,0]:.4f})")

    # Control 2: Violate Stewart separation 4*sig_row*sig_col < sep_0^2 in C5(a) -> complex eigenvalues collide!
    Ayy = np.array([[0.8, 0.0], [0.0, 0.7]])
    App = np.array([[0.5, 0.0], [0.0, 0.4]])
    # sep_0 = 0.7 - 0.5 = 0.2; take Ayp = [[0, 0], [0.2, 0]], Apy = [[0, -0.2], [0, 0]] -> 4*0.04 = 0.16 > 0.04 = sep_0^2
    A_bad = np.array([
        [0.8, 0.0, 0.0, 0.0],
        [0.0, 0.7, 0.2, 0.0],
        [0.0, -0.2, 0.5, 0.0],
        [0.0, 0.0, 0.0, 0.4],
    ])
    eigs_bad = np.linalg.eigvals(A_bad)
    # The (0.7, 0.5) 2x2 block has trace 1.2, det 0.35 + 0.04 = 0.39, disc = 1.44 - 1.56 = -0.12 < 0 -> complex conjugate pair!
    imag_max = float(np.max(np.abs(np.imag(eigs_bad))))
    assert imag_max > 0.15, "Negative control 2 failed!"
    print(f"  [CONTROL TRIGGERED] Violating 4*sig_row*sig_col < sep_0^2 collapses spectral annulus: max |Im(eig)| = {imag_max:.4f} > 0")


if __name__ == "__main__":
    channel_a_symbolic()
    channel_b_numerical()
    negative_controls()
    print("\nALL CLAIMS C4 & C5 CHECKS AND NEGATIVE CONTROLS PASSED.")
