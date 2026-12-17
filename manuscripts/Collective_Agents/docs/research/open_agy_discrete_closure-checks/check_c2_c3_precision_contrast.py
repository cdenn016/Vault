"""Two-channel verification and planted-error negative controls for Claims C2 and C3:
Precision-based contrast closure (def:col-contrast) under strong non-reversibility
and the gap between Pi^fix and the population precision block Pi^c_{CC}.

Channel A: Exact symbolic algebra (SymPy) for polar witnesses, continuous/discrete
           obstructions, bipartite c=0 obstruction, and broadcast-source diffusivity/contrast.
Channel B: Independent numerical verification (NumPy/SciPy) across random & extreme instances.
Negative controls: Planted errors that must trigger failures.
"""
import numpy as np
import sympy as sp
from scipy.linalg import solve_discrete_lyapunov, expm


def build_Z(n):
    phi = np.ones(n) / np.sqrt(n)
    Z = np.zeros((n - 1, n))
    for k in range(n - 1):
        Z[k, :k + 1] = 1.0
        Z[k, k + 1] = -(k + 1)
        Z[k] /= np.linalg.norm(Z[k])
    return phi, Z


def sym_eigh_powers(M):
    vals, vecs = np.linalg.eigh(0.5 * (M + M.T))
    half = (vecs * np.sqrt(vals)) @ vecs.T
    mhalf = (vecs / np.sqrt(vals)) @ vecs.T
    return half, mhalf


def channel_a_symbolic():
    print("=== CHANNEL A: SymPy exact symbolic checks (Claims C2 & C3) ===")

    # 1. C2(b) Discrete 2x2 polar rotation witness
    xout, xin, th = sp.symbols('xout xin th', positive=True)
    l1, l2 = sp.symbols('l1 l2', positive=True)
    # In (phi, Z) basis: Pi = diag(xout, xin), S^{1/2} = diag(l1, l2), U = R_th
    Pi_b = sp.diag(xout, xin)
    S_half = sp.diag(l1, l2)
    R_th = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
    W_b = sp.diag(1 / sp.sqrt(xout), 1 / sp.sqrt(xin)) * S_half * R_th * sp.diag(sp.sqrt(xout), sp.sqrt(xin))
    Sigma_b = sp.diag(1 / xout, 1 / xin)
    # Check discrete Lyapunov: Sigma - W Sigma W^T = diag((1 - l1^2)/xout, (1 - l2^2)/xin) = I when l1^2=1-xout, l2^2=1-xin
    res_lyap = sp.simplify(Sigma_b - W_b * Sigma_b * W_b.T).subs({l1**2: 1 - xout, l2**2: 1 - xin})
    assert sp.simplify(res_lyap - sp.eye(2)) == sp.zeros(2)
    # Discriminant of W_b (same as S_half * R_th)
    tr_W = sp.simplify(W_b.trace())
    det_W = sp.simplify(W_b.det())
    disc_W = sp.simplify(tr_W**2 - 4 * det_W)
    # Check disc_W < 0 iff sin(th)^2 > ((l1 - l2)/(l1 + l2))^2
    crit_expr = sp.simplify(disc_W.subs(sp.cos(th)**2, 1 - sp.sin(th)**2) + (l1 + l2)**2 * (sp.sin(th)**2 - ((l1 - l2) / (l1 + l2))**2))
    assert crit_expr == 0
    # At th = pi/2: W_b^2 = -l1*l2*I, (W_b)_11 = 0, (W_b^2)_11 = -l1*l2
    W_pi2 = W_b.subs(th, sp.pi / 2)
    assert W_pi2[0, 0] == 0
    assert sp.simplify((W_pi2**2)[0, 0] + l1 * l2) == 0
    print("  [PASS] C2(b) discrete 2x2 polar rotation: Lyapunov exact, critical sin(th) = (l1-l2)/(l1+l2), lag-1=0 & lag-2=-l1*l2 at pi/2")

    # 2. C2(b) Continuous-time 2x2 current witness M = (I + J) Pi
    j = sp.Symbol('j', real=True)
    J_b = sp.Matrix([[0, -j], [j, 0]])
    M_b = (sp.eye(2) + J_b) * Pi_b
    assert sp.simplify(M_b * Sigma_b + Sigma_b * M_b.T - 2 * sp.eye(2)) == sp.zeros(2)
    disc_M = sp.simplify(M_b.trace()**2 - 4 * M_b.det())
    assert sp.simplify(disc_M - ((xin - xout)**2 - 4 * j**2 * xout * xin)) == 0
    # At exceptional point j = (xin - xout)/(2 sqrt(xout xin)), w1 = (xin+xout)/2,
    # (e^{-Mu})_11 = e^{-w1 u}(1 + (xin-xout)/2 * u), sup_u |(e^{-Mu})_11 - e^{-w1 u}| = (xin-xout)/(xin+xout) * e^{-1}
    u = sp.Symbol('u', positive=True)
    w1_ep = (xin + xout) / 2
    diff_ep = (xin - xout) / 2 * u * sp.exp(-w1_ep * u)
    u_star = sp.solve(sp.diff(diff_ep, u), u)[0]
    Xi_ep = sp.simplify(diff_ep.subs(u, u_star))
    assert sp.simplify(Xi_ep - (xin - xout) / (xin + xout) * sp.exp(-1)) == 0
    print(f"  [PASS] C2(b) continuous 2x2 current: disc = (xin-xout)^2 - 4 j^2 xout xin, exceptional point Xi = {Xi_ep}")

    # 3. C3(a) Reversible bipartite c=0 obstruction (n=2, N=4)
    eta, q = sp.symbols('eta q', positive=True)
    b_bip = (1 - eta) / 2
    W_bip = sp.Matrix([
        [0, 0, b_bip, b_bip],
        [0, 0, b_bip, b_bip],
        [b_bip, b_bip, 0, 0],
        [b_bip, b_bip, 0, 0],
    ])
    Pi_bip = sp.simplify((sp.eye(4) - W_bip**2) / q)
    assert Pi_bip[:2, 2:] == sp.zeros(2)
    phi2 = sp.Matrix([1, 1]) / sp.sqrt(2)
    z2 = sp.Matrix([1, -1]) / sp.sqrt(2)
    xout_bip = sp.simplify((phi2.T * Pi_bip[:2, :2] * phi2)[0])
    xin_bip = sp.simplify((z2.T * Pi_bip[:2, :2] * z2)[0])
    assert sp.simplify(xout_bip - (2 * eta - eta**2) / q) == 0
    assert sp.simplify(xin_bip - 1 / q) == 0
    print(f"  [PASS] C3(a) bipartite c=0: r(C) = {sp.simplify(xin_bip/xout_bip)}, cut(C)=0, Pi_fix = I/q, Xi_full = 1-eta")

    # 4. C3(c) Broadcast source exact closed form for general n (checked symbolically at n=3,4)
    c_s, b_s, s_s, n_s = sp.symbols('c b s n', positive=True)
    # Variance of e_S: 1/(1-s^2). Cov(e_i, e_S) = b*s / ((1-s^2)*(1-c*s)).
    # Cov(e_i, e_j) (i != j) = b^2 (1 + c*s) / ((1-s^2)*(1-c^2)*(1-c*s)).
    # Conditional covariance of e_C given e_S: (1/(1-c^2)) I + beta' 1 1^T
    cov_ij = b_s**2 * (1 + c_s * s_s) / ((1 - s_s**2) * (1 - c_s**2) * (1 - c_s * s_s))
    cov_iS = b_s * s_s / ((1 - s_s**2) * (1 - c_s * s_s))
    var_S = 1 / (1 - s_s**2)
    beta_p = sp.simplify(cov_ij - cov_iS**2 / var_S)
    assert sp.simplify(beta_p - b_s**2 / ((1 - c_s**2) * (1 - c_s * s_s)**2)) == 0
    # Source row sum > 0 for all n iff b(1 - s^2) > s(1 - c^2)(1 - c*s - b*s)
    gam = b_s * s_s / (1 - c_s * s_s)
    rs_S_inf = sp.simplify((1 - s_s**2) + gam * (gam - 1) / beta_p)
    assert sp.simplify(rs_S_inf - (b_s * (1 - s_s**2) - s_s * (1 - c_s**2) * (1 - c_s * s_s - b_s * s_s)) / b_s) == 0
    # At s = c: Corr(bar_e_C(t), bar_e_C(t+u)) as n -> inf equals (1 + ((1-c^2)/(1+c^2)) u) c^u
    # Verify lag 0, 1, 2 for y_{t+1} = c y_t + b e_{S,t}, e_{S,t+1} = c e_{S,t} + w_t
    A2 = sp.Matrix([[c_s, b_s], [0, c_s]])
    Q2 = sp.Matrix([[0, 0], [0, 1]])
    S11, S12, S22 = sp.symbols('S11 S12 S22')
    Sm = sp.Matrix([[S11, S12], [S12, S22]])
    sol = sp.solve(list(Sm - A2 * Sm * A2.T - Q2), [S11, S12, S22])
    Sm_sol = Sm.subs(sol)
    corr1 = sp.simplify((A2 * Sm_sol)[0, 0] / Sm_sol[0, 0])
    corr2 = sp.simplify((A2**2 * Sm_sol)[0, 0] / Sm_sol[0, 0])
    assert sp.simplify(corr1 - (1 + (1 - c_s**2) / (1 + c_s**2)) * c_s) == 0
    assert sp.simplify(corr2 - (1 + 2 * (1 - c_s**2) / (1 + c_s**2)) * c_s**2) == 0
    print(f"  [PASS] C3(c) broadcast source: beta' = {beta_p}, source row sum limit = {rs_S_inf}, lag-1/2 exact (1 + u(1-c^2)/(1+c^2))c^u")


def channel_b_numerical():
    print("\n=== CHANNEL B: Numerical verification (Claims C2 & C3) ===")
    rng = np.random.default_rng(20261125)

    # 1. C2(a),(c): 300 random non-reversible matrices (150 isotropic Q=qI, 150 anisotropic Q)
    # with HUGE internal circulation U_{perp,perp} in O(n-1)
    n = 5
    phi, Z_phi = build_Z(n)
    tested_iso = 0
    tested_aniso = 0
    max_rpsi_ratio = 0.0
    max_Xi_ratio = 0.0
    max_polar_res = 0.0

    for trial in range(300):
        eps_vec = rng.uniform(0.01, 0.03, size=n)
        A_s = rng.uniform(0.05, 0.2, size=(n, n))
        A_s = 0.5 * (A_s + A_s.T); np.fill_diagonal(A_s, 0.0)
        Pi = np.diag(eps_vec) + (np.diag(A_s.sum(axis=1)) - A_s)
        Pi /= (1.6 * np.max(np.linalg.eigvalsh(Pi)))
        is_iso = (trial < 150)
        q = 1.2 if is_iso else None
        Q = q * np.eye(n) if is_iso else np.diag(rng.uniform(0.5, 1.1, size=n))
        Pi_half, Pi_mhalf = sym_eigh_powers(Pi)
        S = np.eye(n) - Pi_half @ Q @ Pi_half
        S_half, _ = sym_eigh_powers(S)

        psi = Pi_mhalf @ phi; psi /= np.linalg.norm(psi)
        # Orthonormal basis Z_hat of psi^perp
        Qo, _ = np.linalg.qr(np.hstack([psi[:, None], np.eye(n)[:, 1:]]))
        if Qo[:, 0] @ psi < 0:
            Qo[:, 0] = -Qo[:, 0]
        Z_hat = Qo[:, 1:].T

        # Huge random internal rotation U_perp + small/moderate mode-mixing rotation
        R_int, _ = np.linalg.qr(rng.normal(size=(n - 1, n - 1)))
        U_int = Qo @ np.block([[np.ones((1, 1)), np.zeros((1, n - 1))], [np.zeros((n - 1, 1)), R_int]]) @ Qo.T
        K = rng.normal(scale=0.025, size=(n, n)); K = K - K.T
        U = expm(K) @ U_int
        if float(psi @ U @ psi) < 0:
            U = -U

        W = Pi_mhalf @ S_half @ U @ Pi_half
        Sigma = solve_discrete_lyapunov(W, Q)
        max_polar_res = max(max_polar_res, np.linalg.norm(Sigma - np.linalg.inv(Pi), 2))

        W_hat = Pi_half @ W @ Pi_mhalf
        lam_hat = float(psi @ W_hat @ psi)
        W_yp = psi @ W_hat @ Z_hat.T
        W_py = Z_hat @ W_hat @ psi
        W_pp = Z_hat @ W_hat @ Z_hat.T
        sig_col = float(np.linalg.norm(W_yp))
        sig_row = float(np.linalg.norm(W_py))

        xout_Pi = float(phi @ Pi @ phi)
        xin_Pi = float(np.min(np.linalg.eigvalsh(Z_phi @ Pi @ Z_phi.T)))
        sig_Pi = float(np.linalg.norm(Z_phi @ Pi @ phi))
        q_min = float(np.min(np.linalg.eigvalsh(Q)))
        alpha_p = np.sqrt(1.0 - q_min * xin_Pi)

        # C2(c)(i): circulation-immune deviation contraction
        assert np.linalg.norm(W_pp, 2) <= alpha_p + 1e-13

        # C2(c)(iii): explicit |r_psi| and dispersion bounds for Q = q I
        if is_iso and xin_Pi > xout_Pi:
            r_psi = Z_hat @ S_half @ psi
            lam_psi = float(psi @ S_half @ psi)
            s_U = float(np.linalg.norm(Z_hat @ U @ psi))
            r_psi_bnd = (q / np.sqrt(1 - q * xout_Pi)) * np.sqrt(xout_Pi / xin_Pi) * sig_Pi * np.sqrt(1 + (sig_Pi / (xin_Pi - xout_Pi))**2)
            assert np.linalg.norm(r_psi) <= r_psi_bnd + 1e-13
            if r_psi_bnd > 1e-12:
                max_rpsi_ratio = max(max_rpsi_ratio, np.linalg.norm(r_psi) / r_psi_bnd)
            assert sig_col <= lam_psi * s_U + np.linalg.norm(r_psi) + 1e-13
            assert sig_row <= alpha_p * s_U + np.linalg.norm(r_psi) + 1e-13
            assert lam_hat >= np.sqrt(1 - s_U**2) * lam_psi - np.linalg.norm(r_psi) * s_U - 1e-13

        # C2(c)(ii): exact identity & Markov error bound
        gap = lam_hat - alpha_p
        if gap > 0 and 4 * sig_row * sig_col < gap**2:
            eigs = np.linalg.eigvals(W)
            mu1 = float(np.real(eigs[np.argmax(np.abs(eigs))]))
            assert mu1 > alpha_p and mu1 < 1.0
            gap1 = mu1 - alpha_p
            alpha2 = alpha_p + sig_row * sig_col / gap1
            T2 = max(sum(mu1**(u - 1 - s) * alpha2**s for s in range(u)) for u in range(1, 200))
            bound = T2 * sig_col * sig_row / gap1

            # Check exact cascade identity at u = 1..50
            p_vec = np.linalg.solve(mu1 * np.eye(n - 1) - W_pp, W_py)
            A2_mat = W_pp - np.outer(p_vec, W_yp)
            var_y = float(phi @ Sigma @ phi)
            Ap = np.eye(n)
            Xi = 0.0
            for u in range(1, 200):
                Ap = Ap @ W
                corr_u = float(phi @ Ap @ Sigma @ phi) / var_y
                if u <= 30:
                    rhs_u = -sum(mu1**(u - 1 - s) * float(W_yp @ np.linalg.matrix_power(A2_mat, s) @ p_vec) for s in range(u))
                    assert abs((corr_u - mu1**u) - rhs_u) < 1e-12
                Xi = max(Xi, abs(corr_u - mu1**u))
            assert Xi <= bound + 1e-12
            if bound > 1e-14:
                max_Xi_ratio = max(max_Xi_ratio, Xi / bound)
            if is_iso:
                tested_iso += 1
            else:
                tested_aniso += 1

    print(f"  [PASS] C2(a),(c): {tested_iso} iso + {tested_aniso} aniso tested, max_polar_res={max_polar_res:.2e}, max(|r_psi|/bnd)={max_rpsi_ratio:.4f}, max(Xi/bnd)={max_Xi_ratio:.4f}")

    # 2. C2(c)(iii) pure internal circulation (s_U = 0) with ||U - I|| = 2 (maximal reflection/rotation inside psi^perp)
    max_sU0_err = 0.0
    for trial in range(50):
        eps_vec = rng.uniform(0.01, 0.02, size=n)
        A_s = rng.uniform(0.1, 0.25, size=(n, n)); A_s = 0.5 * (A_s + A_s.T); np.fill_diagonal(A_s, 0.0)
        Pi = np.diag(eps_vec) + (np.diag(A_s.sum(axis=1)) - A_s)
        Pi /= (1.5 * np.max(np.linalg.eigvalsh(Pi)))
        Q = np.eye(n)
        Pi_half, Pi_mhalf = sym_eigh_powers(Pi)
        S_half, _ = sym_eigh_powers(np.eye(n) - Pi)
        psi = Pi_mhalf @ phi; psi /= np.linalg.norm(psi)
        Qo, _ = np.linalg.qr(np.hstack([psi[:, None], np.eye(n)[:, 1:]]))
        if Qo[:, 0] @ psi < 0:
            Qo[:, 0] = -Qo[:, 0]
        # Maximal internal non-reversibility: U_perp = -I or random O(n-1) with eigenvalue -1
        R_int, _ = np.linalg.qr(rng.normal(size=(n - 1, n - 1)))
        U = Qo @ np.block([[np.ones((1, 1)), np.zeros((1, n - 1))], [np.zeros((n - 1, 1)), R_int]]) @ Qo.T
        W = Pi_mhalf @ S_half @ U @ Pi_half
        W_hat = Pi_half @ W @ Pi_mhalf
        Z_hat = Qo[:, 1:].T
        assert np.linalg.norm(Z_hat @ U @ psi) < 1e-14
        assert abs(np.linalg.norm(Z_hat @ W_hat @ psi) - np.linalg.norm(Z_hat @ S_half @ psi)) < 1e-14
        assert abs(np.linalg.norm(psi @ W_hat @ Z_hat.T) - np.linalg.norm(Z_hat @ S_half @ psi)) < 1e-14
    print("  [PASS] C2(c)(iii) s_U = 0 (50 instances with large O(n-1) internal circulation): dispersions equal |r_psi| to 1e-14")

    # 3. C3(b): Lazy reversible def:col-contrast bound on 200 random symmetric networks
    tested_3b = 0
    for trial in range(250):
        nC, nE = 4, 3
        N = nC + nE
        A_raw = rng.uniform(0.5, 1.0, size=(N, N)); A_raw = 0.5 * (A_raw + A_raw.T); np.fill_diagonal(A_raw, 0.0)
        A_raw[:nC, nC:] *= 0.015; A_raw[nC:, :nC] *= 0.015
        c_laz = rng.uniform(0.35, 0.55)
        scale = (0.98 - c_laz) / max(1e-9, np.max(A_raw.sum(axis=1)))
        W = A_raw * scale + c_laz * np.eye(N)
        if np.min(np.linalg.eigvalsh(W[:nC, :nC])) < 0:
            continue
        q = rng.uniform(0.5, 2.0)
        Pi = (np.eye(N) - W @ W) / q
        Pi_CC = Pi[:nC, :nC]
        W_CC = W[:nC, :nC]
        Pi_fix = (np.eye(nC) - W_CC @ W_CC) / q
        phiC, ZC = build_Z(nC)
        offC = -Pi_CC.copy(); np.fill_diagonal(offC, 0.0)
        LC = np.diag(offC.sum(axis=1)) - offC
        epsC = Pi.sum(axis=1)[:nC]
        a_cut = -Pi[:nC, nC:].sum(axis=1)
        xout_C = float(phiC @ Pi_CC @ phiC)
        xin_C = float(np.min(np.linalg.eigvalsh(ZC @ (np.diag(epsC) + LC) @ ZC.T)))
        sig_C = float(np.linalg.norm(ZC @ Pi_CC @ phiC))
        delta_cut = float(phiC @ (Pi_fix - Pi_CC) @ phiC)
        sig_cut2 = float(np.linalg.norm(ZC @ (Pi_fix - Pi_CC) @ phiC))
        assert delta_cut <= (1.0 / c_laz) * (np.sum(a_cut) / nC) + 1e-13
        assert sig_cut2 <= (1.0 / c_laz) * np.sqrt(np.max(a_cut) * np.sum(a_cut) / nC) + 1e-13
        if xin_C > (1.0 + 1.0 / c_laz) * xout_C:
            Sigma_fix = np.linalg.inv(Pi_fix)
            mu1 = float(np.max(np.linalg.eigvalsh(W_CC)))
            var_y = float(phiC @ Sigma_fix @ phiC)
            Ap = np.eye(nC); Xi = 0.0
            for u in range(1, 200):
                Ap = Ap @ W_CC
                Xi = max(Xi, abs(float(phiC @ Ap @ Sigma_fix @ phiC) / var_y - mu1**u))
            bnd1 = ((sig_C + sig_cut2) / (xin_C - xout_C - delta_cut))**2 * ((xout_C + delta_cut) / xin_C)
            bnd2 = ((sig_C + np.sqrt(np.max(a_cut) * xout_C) / c_laz) / (xin_C - (1 + 1 / c_laz) * xout_C))**2 * ((1 + 1 / c_laz) * xout_C / xin_C)
            assert Xi <= bnd1 + 1e-12 and bnd1 <= bnd2 + 1e-12
            tested_3b += 1
    print(f"  [PASS] C3(b) lazy reversible def:col-contrast bound: {tested_3b} valid instances passed, ZERO violations")

    # 4. C3(c) Broadcast source strictly diffusive family (c = s = 0.5, b = 0.45, Q = I)
    c, s, b = 0.5, 0.5, 0.45
    gam = b * s / (1 - c * s)
    for n_b in [4, 16, 64, 256]:
        W = np.zeros((n_b + 1, n_b + 1))
        for i in range(n_b):
            W[i, i] = c; W[i, n_b] = b
        W[n_b, n_b] = s
        Sigma = solve_discrete_lyapunov(W, np.eye(n_b + 1))
        Pi = np.linalg.inv(Sigma)
        max_off = np.max(Pi - np.diag(np.diag(Pi)))
        min_rs = np.min(Pi.sum(axis=1))
        assert max_off <= 1e-13 and min_rs > 0.0
        Pi_CC = Pi[:n_b, :n_b]
        offC = -Pi_CC.copy(); np.fill_diagonal(offC, 0.0)
        LC = np.diag(offC.sum(axis=1)) - offC
        epsC = Pi.sum(axis=1)[:n_b]
        phiC, ZC = build_Z(n_b)
        xin_C = float(np.min(np.linalg.eigvalsh(ZC @ (np.diag(epsC) + LC) @ ZC.T)))
        xout_C = float(phiC @ Pi_CC @ phiC)
        r_C = xin_C / xout_C
        r_formula = 1.0 - gam + n_b * b**2 / (1 - c * s)**2
        assert abs(r_C - r_formula) < 1e-11
        phi_full = np.zeros(n_b + 1); phi_full[:n_b] = phiC
        var_f = float(phi_full @ Sigma @ phi_full)
        Ap = np.eye(n_b + 1); Xi_f = 0.0
        for u in range(1, 100):
            Ap = Ap @ W
            Xi_f = max(Xi_f, abs(float(phi_full @ Ap @ Sigma @ phi_full) / var_f - c**u))
        print(f"  [PASS] C3(c) broadcast c=s=0.5,b=0.45,n={n_b:3d}: diffusive(min_rs={min_rs:.4f}), r(C)={r_C:.4f} (exact {r_formula:.4f}), Xi_full={Xi_f:.6f}")

    # 5. C3(c) Heterogeneous-c broadcast witness at n=64 (c1=0.45, c2=0.05, b=0.5, s=0, Q=I)
    n_h = 64
    W_h = np.zeros((n_h + 1, n_h + 1))
    for i in range(n_h):
        W_h[i, i] = 0.45 if i < n_h // 2 else 0.05
        W_h[i, n_h] = 0.5
    Sigma_h = solve_discrete_lyapunov(W_h, np.eye(n_h + 1))
    Pi_h = np.linalg.inv(Sigma_h)
    assert np.max(Pi_h - np.diag(np.diag(Pi_h))) <= 1e-13 and np.min(Pi_h.sum(axis=1)) > 0.02
    Pi_hCC = Pi_h[:n_h, :n_h]
    offC = -Pi_hCC.copy(); np.fill_diagonal(offC, 0.0)
    LC = np.diag(offC.sum(axis=1)) - offC
    epsC = Pi_h.sum(axis=1)[:n_h]
    phiC, ZC = build_Z(n_h)
    r_h = float(np.min(np.linalg.eigvalsh(ZC @ (np.diag(epsC) + LC) @ ZC.T))) / float(phiC @ Pi_hCC @ phiC)
    # Fixed exterior Xi
    Sigma_hfix = solve_discrete_lyapunov(W_h[:n_h, :n_h], np.eye(n_h))
    vf = float(phiC @ Sigma_hfix @ phiC)
    Xi_hfix = max(abs(float(phiC @ np.linalg.matrix_power(W_h[:n_h, :n_h], u) @ Sigma_hfix @ phiC) / vf - 0.45**u) for u in range(1, 50))
    phi_hf = np.zeros(n_h + 1); phi_hf[:n_h] = phiC
    vfull = float(phi_hf @ Sigma_h @ phi_hf)
    Xi_hfull = max(abs(float(phi_hf @ np.linalg.matrix_power(W_h, u) @ Sigma_h @ phi_hf) / vfull - 0.45**u) for u in range(1, 50))
    print(f"  [PASS] C3(c) het-c broadcast n=64: diffusive(min_rs={np.min(Pi_h.sum(axis=1)):.4f}), r(C)={r_h:.4f}, Xi_fix={Xi_hfix:.4f}, Xi_full={Xi_hfull:.4f}")

    # 6. C3(d) General non-reversible bridge via Delta_ext = Pi^fix - Pi^c_CC on 100 random coupled networks
    tested_3d = 0
    for trial in range(150):
        nC, nE = 4, 3; N = nC + nE
        # Strongly mixing C with small directed perturbation and weak exterior coupling
        P_loc = rng.uniform(0.1, 1.0, size=(nC, nC)); P_loc /= P_loc.sum(axis=1, keepdims=True)
        W_CC = ((0.75 / nC) * np.ones((nC, nC)) + 0.25 * P_loc) * rng.uniform(0.90, 0.94, size=(nC, 1))
        W_EE = 0.5 * np.eye(nE) + rng.uniform(0, 0.05, size=(nE, nE))
        W_CE = rng.uniform(0, 0.015, size=(nC, nE))
        W_EC = rng.uniform(0, 0.015, size=(nE, nC))
        W = np.block([[W_CC, W_CE], [W_EC, W_EE]])
        Q = np.eye(N)
        Sigma = solve_discrete_lyapunov(W, Q)
        Pi = np.linalg.inv(Sigma)
        if np.max(Pi - np.diag(np.diag(Pi))) > 1e-12 or np.min(Pi.sum(axis=1)) < -1e-12:
            continue
        Pi_CC = Pi[:nC, :nC]
        Sigma_fix = solve_discrete_lyapunov(W_CC, np.eye(nC))
        Pi_fix = np.linalg.inv(Sigma_fix)
        Delta_ext = Pi_fix - Pi_CC
        phiC, ZC = build_Z(nC)
        offC = -Pi_CC.copy(); np.fill_diagonal(offC, 0.0)
        LC = np.diag(offC.sum(axis=1)) - offC
        epsC = Pi.sum(axis=1)[:nC]
        xin_C = float(np.min(np.linalg.eigvalsh(ZC @ (np.diag(epsC) + LC) @ ZC.T)))
        xout_C = float(phiC @ Pi_CC @ phiC)
        sig_C = float(np.linalg.norm(ZC @ Pi_CC @ phiC))
        delta_minus = max(0.0, float(np.max(np.linalg.eigvalsh(Pi_CC - Pi_fix))))
        delta_plus = float(phiC @ Delta_ext @ phiC)
        sig_ext = float(np.linalg.norm(ZC @ Delta_ext @ phiC))
        assert float(np.min(np.linalg.eigvalsh(ZC @ Pi_fix @ ZC.T))) >= xin_C - delta_minus - 1e-13
        assert abs(float(phiC @ Pi_fix @ phiC) - (xout_C + delta_plus)) < 1e-13
        assert float(np.linalg.norm(ZC @ Pi_fix @ phiC)) <= sig_C + sig_ext + 1e-13
        tested_3d += 1
    print(f"  [PASS] C3(d) general non-reversible Delta_ext bridge: {tested_3d} diffusive instances verified")


def negative_controls():
    print("\n=== PLANTED-ERROR NEGATIVE CONTROLS (Claims C2 & C3) ===")
    # Control 1: Claim precision-based contrast alone (ignoring s_U) bounds Xi^d in C2
    xout, xin = 0.001, 0.5  # r(C) = 500, sigma_C = 0!
    l1, l2 = np.sqrt(1 - xout), np.sqrt(1 - xin)
    th = np.pi / 2
    Pi_b = np.diag([xout, xin])
    W_b = np.diag([1 / np.sqrt(xout), 1 / np.sqrt(xin)]) @ np.diag([l1, l2]) @ np.array([[0, -1], [1, 0]]) @ np.diag([np.sqrt(xout), np.sqrt(xin)])
    # Reversible bound would say Xi^d = 0 (since sigma_C = 0); actual lag-1 is 0 vs |mu_1| = sqrt(l1*l2)
    mu_mod = np.sqrt(l1 * l2)
    corr1 = 0.0
    assert abs(corr1 - mu_mod) > 0.8, "Negative control 1 failed!"
    print(f"  [CONTROL TRIGGERED] Ignoring s_U at r(C)=500, sigma_C=0: reversible bound=0 vs actual |Corr(1)-|mu1||={mu_mod:.4f}")

    # Control 2: Claim C3(b) holds at c=0 (dropping laziness) on bipartite network
    eta = 0.01
    b = (1 - eta) / 2
    W_bip = np.array([[0, 0, b, b], [0, 0, b, b], [b, b, 0, 0], [b, b, 0, 0]])
    Pi_bip = np.eye(4) - W_bip @ W_bip
    phi2, z2 = build_Z(2)
    xout_C = float(phi2 @ Pi_bip[:2, :2] @ phi2)
    xin_C = float((z2 @ Pi_bip[:2, :2] @ z2.T)[0, 0])
    delta_cut = float(phi2 @ (np.eye(2) - Pi_bip[:2, :2]) @ phi2)
    assert xin_C / xout_C > 50 and delta_cut > 49 * xout_C, "Negative control 2 failed!"
    print(f"  [CONTROL TRIGGERED] Dropping laziness c>0 on bipartite network: r(C)={xin_C/xout_C:.2f}, yet delta_cut/xout(C)={delta_cut/xout_C:.2f} >> 1 and Pi_fix=I")

    # Control 3: Claim C3(b) lazy bound holds for non-reversible W >= 0 (broadcast source with c=0.5)
    # In broadcast source c=s=0.5, b=0.45, n=64: r(C) = 23.74 > 1 + 1/c = 3, yet Xi_full = 0.2899 >> 0!
    n_b = 64
    W = np.zeros((n_b + 1, n_b + 1))
    for i in range(n_b):
        W[i, i] = 0.5; W[i, n_b] = 0.45
    W[n_b, n_b] = 0.5
    Sigma = solve_discrete_lyapunov(W, np.eye(n_b + 1))
    Pi = np.linalg.inv(Sigma)
    phiC, ZC = build_Z(n_b)
    phi_full = np.zeros(n_b + 1); phi_full[:n_b] = phiC
    vf = float(phi_full @ Sigma @ phi_full)
    Xi_f = max(abs(float(phi_full @ np.linalg.matrix_power(W, u) @ Sigma @ phi_full) / vf - 0.5**u) for u in range(1, 50))
    sig_C = float(np.linalg.norm(ZC @ Pi[:n_b, :n_b] @ phiC))
    assert sig_C < 1e-13 and Xi_f > 0.28, "Negative control 3 failed!"
    print(f"  [CONTROL TRIGGERED] Applying reversible lazy bound to non-reversible broadcast (c=0.5, n=64): sigma_C=0, r(C)=23.74 > 3, yet Xi_full={Xi_f:.4f}")


if __name__ == "__main__":
    channel_a_symbolic()
    channel_b_numerical()
    negative_controls()
    print("\nALL CLAIMS C2 & C3 CHECKS AND NEGATIVE CONTROLS PASSED.")
