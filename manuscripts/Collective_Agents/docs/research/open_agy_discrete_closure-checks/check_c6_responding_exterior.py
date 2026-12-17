"""Two-channel verification and planted-error negative controls for Claim C6:
Discrete-time closure when the exterior responds (coupled block-exterior dynamics).

Channel A: Exact symbolic algebra (SymPy) for slow-exterior scalar obstructions
           (symmetric feedback & Jordan one-way) and 3-block coupled decomposition.
Channel B: Independent numerical verification for fast-exterior beta-weighted scalar
           closure AND arbitrary-exterior (slow + singular + non-normal) small-gain
           closed-loop stability, shadowing, and second-order / first-order autocovariance bounds.
Negative controls: Planted errors that must trigger failures.
"""
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_lyapunov


def build_Z(n):
    phi = np.ones(n) / np.sqrt(n)
    Z = np.zeros((n - 1, n))
    for k in range(n - 1):
        Z[k, :k + 1] = 1.0
        Z[k, k + 1] = -(k + 1)
        Z[k] /= np.linalg.norm(Z[k])
    return phi, Z


def channel_a_symbolic():
    print("=== CHANNEL A: SymPy exact symbolic checks (Claim C6) ===")

    # 1. C6(a) Symmetric feedback slow-exterior scalar obstruction
    lam0, b = sp.symbols('lam0 b', positive=True)
    A_sym = sp.Matrix([[lam0, b], [b, lam0]])
    # Eigenvectors (1,1)/sqrt(2) with mu1 = lam0+b, (1,-1)/sqrt(2) with mu2 = lam0-b
    mu1 = lam0 + b
    mu2 = lam0 - b
    # Stationary covariance for Q = I: (1/2)/(1-mu1^2) [[1,1],[1,1]] + (1/2)/(1-mu2^2) [[1,-1],[-1,1]]
    v1 = 1 / (1 - mu1**2)
    v2 = 1 / (1 - mu2**2)
    Sig_sym = sp.Rational(1, 2) * (v1 * sp.Matrix([[1, 1], [1, 1]]) + v2 * sp.Matrix([[1, -1], [-1, 1]]))
    assert sp.simplify(Sig_sym - A_sym * Sig_sym * A_sym.T - sp.eye(2)) == sp.zeros(2)
    # Corr(y_t, y_{t+u}) - mu1^u = (v2 / (v1 + v2)) * (mu2^u - mu1^u)
    w2 = sp.simplify(v2 / (v1 + v2))
    assert sp.simplify(w2 - (1 - mu1**2) / (2 - mu1**2 - mu2**2)) == 0
    # Spot numerical values at lam0 = 0.85, b = 0.1
    w2_val = float(w2.subs({lam0: sp.Rational(85, 100), b: sp.Rational(1, 10)}))
    Xi_val = max(w2_val * abs(0.95**u - 0.75**u) for u in range(1, 100))
    print(f"  [PASS] C6(a) symmetric feedback: weight w2 = {w2}, at (0.85, 0.1) Xi_full = {Xi_val:.6f}")

    # 2. C6(a) One-way slow-exterior Jordan obstruction
    c = sp.Symbol('c', positive=True)
    A_j = sp.Matrix([[c, b], [0, c]])
    # With Q = diag(1, 1) and scaling b_eff = b * sqrt(n) -> inf:
    # Var(y) = 1/(1-c^2) + b^2*(1+c^2)/(1-c^2)^3, Cov(y_t, y_{t+u}) = c^u/(1-c^2) + b^2*c^u*(1+c^2 + u*(1-c^2))/(1-c^2)^3
    Q_j = sp.eye(2)
    s11, s12, s22 = sp.symbols('s11 s12 s22')
    S_j = sp.Matrix([[s11, s12], [s12, s22]])
    sol_j = sp.solve(list(S_j - A_j * S_j * A_j.T - Q_j), [s11, s12, s22])
    S_jsol = sp.simplify(S_j.subs(sol_j))
    corr1_j = sp.simplify((A_j * S_jsol)[0, 0] / S_jsol[0, 0])
    lim_corr1 = sp.simplify(sp.limit(corr1_j, b, sp.oo))
    assert sp.simplify(lim_corr1 - (1 + (1 - c**2) / (1 + c**2)) * c) == 0
    print(f"  [PASS] C6(a) one-way Jordan exterior: lim_{{b->inf}} Corr(1) = {lim_corr1} (exact!)")


def channel_b_numerical():
    print("\n=== CHANNEL B: Numerical verification (Claim C6) ===")
    rng = np.random.default_rng(20261127)

    # 1. C6(b): Fast-exterior beta-weighted block-adapted norm power bound + scalar closure via thm:apx-markov-discrete
    passed_6b = 0
    max_pow_ratio = 0.0
    max_xi_ratio_6b = 0.0
    for trial in range(150):
        nC, nE = 4, 3; N = nC + nE
        phiC, ZC = build_Z(nC)
        # Slow collective average bar_lam ~ 0.90, fast internal W_perp ~ 0.35, fast exterior W_EE ~ 0.45
        P_loc = rng.uniform(0.1, 1.0, size=(nC, nC)); P_loc /= P_loc.sum(axis=1, keepdims=True)
        W_CC = ((0.75 / nC) * np.ones((nC, nC)) + 0.25 * P_loc) * rng.uniform(0.88, 0.92, size=(nC, 1))
        W_EE = rng.normal(scale=0.18, size=(nE, nE))
        if np.linalg.norm(W_EE, 2) >= 0.5:
            W_EE *= 0.45 / np.linalg.norm(W_EE, 2)
        W_CE = rng.normal(scale=0.03, size=(nC, nE))
        W_EC = rng.normal(scale=0.03, size=(nE, nC))
        W = np.block([[W_CC, W_CE], [W_EC, W_EE]])
        W_pp = ZC @ W_CC @ ZC.T

        # Use M_perp = 1, M_E = 1 with alpha_p = ||W_pp||, alpha_E = ||W_EE||
        alpha_p = np.linalg.norm(W_pp, 2)
        alpha_E = np.linalg.norm(W_EE, 2)
        c12 = np.linalg.norm(W_EC @ ZC.T, 2)
        c21 = np.linalg.norm(ZC @ W_CE, 2)
        A_full_pp = np.block([[W_EE, W_EC @ ZC.T], [ZC @ W_CE, W_pp]])

        # Optimal beta when c12*c21 > 0
        if c12 * c21 > 1e-16:
            beta = ((alpha_E - alpha_p) + np.sqrt((alpha_E - alpha_p)**2 + 4 * c12 * c21)) / (2 * c21)
        else:
            beta = 1.0
        alpha_full = max(alpha_E + c12 / beta, alpha_p + beta * c21)
        M_full = np.sqrt(1.0 + beta**(-2)) * max(1.0, beta)

        # Verify power bound ||(A_full_pp)^l|| <= M_full * alpha_full^l for l = 0..15
        Ap = np.eye(nE + nC - 1)
        for l in range(16):
            nrm = np.linalg.norm(Ap, 2)
            bnd = M_full * (alpha_full**l)
            assert nrm <= bnd + 1e-12
            if l >= 1 and bnd > 1e-12:
                max_pow_ratio = max(max_pow_ratio, nrm / bnd)
            Ap = Ap @ A_full_pp

        # Apply thm:apx-markov-discrete to full network with phi_full = (phiC, 0)
        bar_lam = float(phiC @ W_CC @ phiC)
        sig_col_full = np.sqrt(np.linalg.norm(ZC @ W_CC.T @ phiC)**2 + np.linalg.norm(phiC @ W_CE)**2)
        sig_row_full = np.sqrt(np.linalg.norm(ZC @ W_CC @ phiC)**2 + np.linalg.norm(W_EC @ phiC)**2)
        gap_f = bar_lam - alpha_full
        eps_f = M_full * sig_row_full * sig_col_full
        if gap_f > 0 and 4 * eps_f < gap_f**2:
            eigs = np.linalg.eigvals(W)
            mu1 = float(np.real(eigs[np.argmax(np.abs(eigs))]))
            if mu1 < 1.0 and mu1 > alpha_full:
                gap1 = mu1 - alpha_full
                s_row = M_full * sig_row_full / gap1
                alpha2 = alpha_full + eps_f / gap1
                T2 = max(sum(mu1**(u - 1 - s) * alpha2**s for s in range(u)) for u in range(1, 200))
                Xi_bnd = (1 + s_row**2) * (1 - mu1**2) * T2 * sig_col_full / (1 - mu1 * alpha2) * (
                    s_row + alpha2 * M_full * (M_full + s_row**2) * sig_col_full / (1 - alpha2**2)
                )
                Sigma = solve_discrete_lyapunov(W, np.eye(N))
                phi_full = np.zeros(N); phi_full[:nC] = phiC
                vy = float(phi_full @ Sigma @ phi_full)
                ApN = np.eye(N); Xi_true = 0.0
                for u in range(1, 150):
                    ApN = ApN @ W
                    Xi_true = max(Xi_true, abs(float(phi_full @ ApN @ Sigma @ phi_full) / vy - mu1**u))
                assert Xi_true <= Xi_bnd + 1e-12
                if Xi_bnd > 1e-14:
                    max_xi_ratio_6b = max(max_xi_ratio_6b, Xi_true / Xi_bnd)
                passed_6b += 1

    print(f"  [PASS] C6(b) fast-exterior scalar closure: {passed_6b} instances passed, max(||A^l||/bnd)={max_pow_ratio:.4f}, max(Xi/bnd)={max_xi_ratio_6b:.4f}")

    # 2. C6(c): Coupled block-exterior small-gain closure for SLOW + SINGULAR + NON-NORMAL exteriors!
    # Test BOTH isotropic Q = I (Q^{perp, z} = 0 -> second order) AND anisotropic Q (Q^{perp, z} != 0 -> first order)
    passed_6c_iso = 0
    passed_6c_aniso = 0
    max_shad_ratio = 0.0
    max_cov_ratio_iso = 0.0
    max_cov_ratio_aniso = 0.0

    for aniso in [False, True]:
        for trial in range(100):
            nC, nE = 4, 3; N = nC + nE
            phiC, ZC = build_Z(nC)
            P_loc = rng.uniform(0.1, 1.0, size=(nC, nC)); P_loc /= P_loc.sum(axis=1, keepdims=True)
            W_CC = ((0.82 / nC) * np.ones((nC, nC)) + 0.18 * P_loc) * rng.uniform(0.84, 0.87, size=(nC, 1))
            # Exterior has a VERY SLOW mode (0.96 > bar_lam!), a ZERO mode (singular!), and a negative mode (-0.4)!
            # Plus non-normal Jordan shear!
            R_e, _ = np.linalg.qr(rng.normal(size=(nE, nE)))
            J_e = np.array([[0.96, 0.25, 0.0], [0.0, 0.0, 0.3], [0.0, 0.0, -0.4]])
            W_EE = R_e @ J_e @ R_e.T
            w_cy = rng.normal(scale=0.03, size=(nE, 1))
            w_yc = rng.normal(scale=0.03, size=(1, nE))
            W_EC = w_cy @ phiC[None, :] + rng.normal(scale=0.008, size=(nE, nC))
            W_CE = phiC[:, None] @ w_yc + rng.normal(scale=0.008, size=(nC, nE))
            W = np.block([[W_CC, W_CE], [W_EC, W_EE]])
            Q = np.eye(N) if not aniso else np.diag(rng.uniform(0.5, 1.5, size=N))

            Pz = np.block([[phiC[None, :], np.zeros((1, nE))], [np.zeros((nE, nC)), np.eye(nE)]])
            Pp = np.block([[ZC, np.zeros((nC - 1, nE))]])
            Azz = Pz @ W @ Pz.T
            Azp = Pz @ W @ Pp.T
            Apz = Pp @ W @ Pz.T
            App = Pp @ W @ Pp.T

            if np.max(np.abs(np.linalg.eigvals(Azz))) >= 0.985 or np.max(np.abs(np.linalg.eigvals(App))) >= 0.95:
                continue
            # Compute S_z, S_{z,2}, S_perp, S_{perp,2} accurately (tail < 1e-12)
            Azz_l = np.eye(1 + nE); Sz = 0.0; Sz2_sq = 0.0
            for _ in range(1000):
                nrm = np.linalg.norm(Azz_l, 2)
                Sz += nrm; Sz2_sq += nrm**2
                Azz_l = Azz_l @ Azz
                if nrm < 1e-14: break
            Sz2 = np.sqrt(Sz2_sq)
            App_l = np.eye(nC - 1); Sp = 0.0; Sp2_sq = 0.0
            for _ in range(500):
                nrm = np.linalg.norm(App_l, 2)
                Sp += nrm; Sp2_sq += nrm**2
                App_l = App_l @ App
                if nrm < 1e-14: break
            Sp2 = np.sqrt(Sp2_sq)

            gam = Sz * Sp * np.linalg.norm(Azp, 2) * np.linalg.norm(Apz, 2)
            if gam >= 0.95:
                continue

            # C6(c)(i): closed-loop stability guaranteed!
            assert np.max(np.abs(np.linalg.eigvals(W))) < 1.0

            # Solve exact joint covariance of (z, x_perp, z_hat) driven by SAME noise!
            # Joint state X_aug = (z, x_perp, z_hat) of dim (1+nE) + (nC-1) + (1+nE)
            dz = 1 + nE; dp = nC - 1
            A_aug = np.block([
                [Azz, Azp, np.zeros((dz, dz))],
                [Apz, App, np.zeros((dp, dz))],
                [np.zeros((dz, dz)), np.zeros((dz, dp)), Azz]
            ])
            # Noise map L_aug maps fine noise zeta (dim N) to (zeta^z, zeta^perp, zeta^z)
            L_aug = np.vstack([Pz, Pp, Pz])
            Q_aug = L_aug @ Q @ L_aug.T
            Sig_aug = solve_discrete_lyapunov(A_aug, Q_aug)

            Sigma_z = Sig_aug[:dz, :dz]
            Sigma_zhat = Sig_aug[dz + dp:, dz + dp:]
            # Delta = z - z_hat
            P_del = np.hstack([np.eye(dz), np.zeros((dz, dp)), -np.eye(dz)])
            Sigma_del = P_del @ Sig_aug @ P_del.T
            nu_del = np.sqrt(np.linalg.norm(Sigma_del, 2))
            nu_z = np.sqrt(np.linalg.norm(Sigma_z, 2))
            nu_zhat = np.sqrt(np.linalg.norm(Sigma_zhat, 2))

            Qp = Pp @ Q @ Pp.T
            Qpz = Pp @ Q @ Pz.T
            bar_nu_del = (Sz * np.linalg.norm(Azp, 2) / (1 - gam)) * (Sp * np.linalg.norm(Apz, 2) * nu_zhat + Sp2 * np.sqrt(np.linalg.norm(Qp, 2)))
            assert nu_del <= bar_nu_del + 1e-11
            if bar_nu_del > 1e-14:
                max_shad_ratio = max(max_shad_ratio, nu_del / bar_nu_del)

            # C6(c)(ii) shadowing autocovariance bound & C6(c)(iii) coupled Markov error bound
            shad_cov_bnd = 2 * nu_zhat * bar_nu_del + bar_nu_del**2
            markov_cov_bnd = Sz * np.linalg.norm(Azp, 2) * (
                Sp * np.linalg.norm(Apz, 2) * (nu_z**2)
                + Sp2 * np.sqrt(np.linalg.norm(Qp, 2)) * bar_nu_del
                + Sp2 * Sz2 * np.linalg.norm(Qpz, 2)
            )
            Sigma_full = solve_discrete_lyapunov(W, Q)
            ApN = np.eye(N); Azz_u = np.eye(dz)
            max_shad_e = 0.0; max_mk_e = 0.0
            for u in range(0, 100):
                cov_z_u = Pz @ ApN @ Sigma_full @ Pz.T
                max_shad_e = max(max_shad_e, np.linalg.norm(cov_z_u - Azz_u @ Sigma_zhat, 2))
                max_mk_e = max(max_mk_e, np.linalg.norm(cov_z_u - Azz_u @ Sigma_z, 2))
                ApN = ApN @ W; Azz_u = Azz_u @ Azz
            assert max_shad_e <= shad_cov_bnd + 1e-10
            assert max_mk_e <= markov_cov_bnd + 1e-10
            if not aniso:
                passed_6c_iso += 1
                if markov_cov_bnd > 1e-14:
                    max_cov_ratio_iso = max(max_cov_ratio_iso, max_mk_e / markov_cov_bnd)
            else:
                passed_6c_aniso += 1
                if markov_cov_bnd > 1e-14:
                    max_cov_ratio_aniso = max(max_cov_ratio_aniso, max_mk_e / markov_cov_bnd)

    print(f"  [PASS] C6(c) coupled slow/singular exterior: {passed_6c_iso} iso + {passed_6c_aniso} aniso passed, max(nu_del/bnd)={max_shad_ratio:.4f}, max(mk_err/bnd) iso={max_cov_ratio_iso:.4f}, aniso={max_cov_ratio_aniso:.4f}")

    # 3. Verify EXACT second-order scaling O(eps^2) for isotropic Q vs first-order O(eps) for anisotropic Q!
    nC, nE = 4, 2; N = nC + nE
    phiC, ZC = build_Z(nC)
    Pz = np.block([[phiC[None, :], np.zeros((1, nE))], [np.zeros((nE, nC)), np.eye(nE)]])
    Pp = np.block([[ZC, np.zeros((nC - 1, nE))]])
    # Fixed base Azz (with slow mode 0.95 and zero mode 0.0) and App
    Azz0 = np.array([[0.85, 0.06, 0.0], [0.05, 0.95, 0.1], [0.0, 0.0, 0.0]])
    App0 = np.diag([0.3, 0.2, 0.1])
    Azp0 = np.array([[0.2, -0.1, 0.15], [0.1, 0.2, -0.1], [0.0, 0.1, 0.1]])
    Apz0 = np.array([[0.15, 0.1, 0.0], [-0.1, 0.15, 0.1], [0.1, -0.05, 0.1]])
    Q_iso = np.eye(N)
    Q_aniso = np.diag([0.5, 1.5, 0.5, 1.5, 1.0, 1.0])
    errs_iso, errs_aniso = [], []
    eps_list = [1e-1, 1e-2, 1e-3]
    for eps in eps_list:
        W_blk = np.block([[Azz0, eps * Azp0], [eps * Apz0, App0]])
        U_orth = np.vstack([Pz, Pp])
        W_e = U_orth.T @ W_blk @ U_orth
        for Q_cur, store in [(Q_iso, errs_iso), (Q_aniso, errs_aniso)]:
            Sig = solve_discrete_lyapunov(W_e, Q_cur)
            Sz_cur = Pz @ Sig @ Pz.T
            e_max = max(np.linalg.norm(Pz @ np.linalg.matrix_power(W_e, u) @ Sig @ Pz.T - np.linalg.matrix_power(Azz0, u) @ Sz_cur, 2) for u in range(1, 50))
            store.append(e_max)
    slope_iso = np.log10(errs_iso[1] / errs_iso[2])
    slope_aniso = np.log10(errs_aniso[1] / errs_aniso[2])
    assert 1.98 < slope_iso < 2.02, f"Expected slope 2, got {slope_iso}"
    assert 0.98 < slope_aniso < 1.02, f"Expected slope 1, got {slope_aniso}"
    print(f"  [PASS] C6(c)(iii) scaling confirmed: isotropic slope={slope_iso:.4f} (O(eps^2)), anisotropic slope={slope_aniso:.4f} (O(eps))")


def negative_controls():
    print("\n=== PLANTED-ERROR NEGATIVE CONTROLS (Claim C6) ===")
    # Control 1: Drop the Q^{perp, z} term in C6(c)(iii) for anisotropic noise -> violated as eps -> 0!
    nC, nE = 4, 2; N = nC + nE
    phiC, ZC = build_Z(nC)
    Pz = np.block([[phiC[None, :], np.zeros((1, nE))], [np.zeros((nE, nC)), np.eye(nE)]])
    Pp = np.block([[ZC, np.zeros((nC - 1, nE))]])
    U_orth = np.vstack([Pz, Pp])
    Azz0 = np.array([[0.85, 0.06, 0.0], [0.05, 0.95, 0.1], [0.0, 0.0, 0.0]])
    App0 = np.diag([0.3, 0.2, 0.1])
    Azp0 = np.array([[0.2, -0.1, 0.15], [0.1, 0.2, -0.1], [0.0, 0.1, 0.1]])
    Apz0 = np.array([[0.15, 0.1, 0.0], [-0.1, 0.15, 0.1], [0.1, -0.05, 0.1]])
    eps = 1e-4
    W_e = U_orth.T @ np.block([[Azz0, eps * Azp0], [eps * Apz0, App0]]) @ U_orth
    Q_aniso = np.diag([0.5, 1.5, 0.5, 1.5, 1.0, 1.0])
    Sig = solve_discrete_lyapunov(W_e, Q_aniso)
    Sz_cur = Pz @ Sig @ Pz.T
    err_actual = max(np.linalg.norm(Pz @ np.linalg.matrix_power(W_e, u) @ Sig @ Pz.T - np.linalg.matrix_power(Azz0, u) @ Sz_cur, 2) for u in range(1, 50))
    # Bound WITHOUT the Q^{perp, z} term is O(eps^2) ~ 1e-6, whereas err_actual is O(eps) ~ 1e-4!
    Sz = sum(np.linalg.norm(np.linalg.matrix_power(Azz0, l), 2) for l in range(400))
    Sp = sum(np.linalg.norm(np.linalg.matrix_power(App0, l), 2) for l in range(100))
    Sp2 = np.sqrt(sum(np.linalg.norm(np.linalg.matrix_power(App0, l), 2)**2 for l in range(100)))
    nu_z = np.sqrt(np.linalg.norm(Sz_cur, 2))
    nu_zhat = np.sqrt(np.linalg.norm(solve_discrete_lyapunov(Azz0, Pz @ Q_aniso @ Pz.T), 2))
    gam = Sz * Sp * (eps * np.linalg.norm(Azp0, 2)) * (eps * np.linalg.norm(Apz0, 2))
    Qp_nrm = np.linalg.norm(Pp @ Q_aniso @ Pp.T, 2)
    bar_nu_del = (Sz * eps * np.linalg.norm(Azp0, 2) / (1 - gam)) * (Sp * eps * np.linalg.norm(Apz0, 2) * nu_zhat + Sp2 * np.sqrt(Qp_nrm))
    bnd_no_Qpz = Sz * eps * np.linalg.norm(Azp0, 2) * (Sp * eps * np.linalg.norm(Apz0, 2) * nu_z**2 + Sp2 * np.sqrt(Qp_nrm) * bar_nu_del)
    assert err_actual > 5 * bnd_no_Qpz, "Negative control 1 failed!"
    print(f"  [CONTROL TRIGGERED] Dropping Q^{{perp,z}} term for anisotropic Q at eps=1e-4: actual={err_actual:.2e} > dropped_bnd={bnd_no_Qpz:.2e}")

    # Control 2: Violate small-gain condition gam_loop < 1 -> full coupled W becomes UNSTABLE even though rho(Azz) < 1 and rho(App) < 1!
    Azz_u = np.array([[0.9]]); App_u = np.array([[0.9]])
    W_unstab = np.array([[0.9, 0.2], [0.2, 0.9]])  # rho(Azz)=0.9 < 1, rho(App)=0.9 < 1, gam = 10*10*0.04 = 4 > 1
    rho_u = float(np.max(np.abs(np.linalg.eigvals(W_unstab))))
    assert rho_u > 1.05, "Negative control 2 failed!"
    print(f"  [CONTROL TRIGGERED] Violating gam_loop < 1 (gam=4): rho(Azz)=rho(App)=0.9 < 1, yet rho(W)={rho_u:.4f} > 1 (unstable!)")

    # Control 3: Drop Jordan-block guard in C6(b) (setting M_full = 1, alpha = max(alpha_E, alpha_p) when c12 > 0, c21 = 0, alpha_E = alpha_p)
    A_jord = np.array([[0.5, 0.8], [0.0, 0.5]])
    # ||A_jord^l|| grows as 0.8 * l * 0.5^{l-1} > 1 * 0.5^l for l >= 1!
    nrm_l5 = np.linalg.norm(np.linalg.matrix_power(A_jord, 5), 2)
    naive_l5 = 0.5**5
    assert nrm_l5 > 5 * naive_l5, "Negative control 3 failed!"
    print(f"  [CONTROL TRIGGERED] Naive M=1, alpha=max(aE,ap) on Jordan block fails at l=5: ||A^5||={nrm_l5:.4f} > 0.5^5={naive_l5:.4f}")


if __name__ == "__main__":
    channel_a_symbolic()
    channel_b_numerical()
    negative_controls()
    print("\nALL CLAIM C6 CHECKS AND NEGATIVE CONTROLS PASSED.")
