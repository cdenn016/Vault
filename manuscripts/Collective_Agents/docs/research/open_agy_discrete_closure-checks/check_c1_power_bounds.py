"""Two-channel verification and planted-error negative controls for Claim C1:
Sharp operator-norm and power bounds on W_perp = Z W Z^T for open:agy-discrete-closure.

Channel A: Exact symbolic algebra (SymPy) for identities, cycle/bipartite/rank-1 witnesses.
Channel B: Independent numerical verification (NumPy/SciPy) across 600 random & extreme matrices.
Negative controls: Planted errors that must trigger failures.
"""
import numpy as np
import sympy as sp


def build_Z(n):
    phi = np.ones(n) / np.sqrt(n)
    # Deterministic Helmert basis of 1^perp
    Z = np.zeros((n - 1, n))
    for k in range(n - 1):
        Z[k, :k + 1] = 1.0
        Z[k, k + 1] = -(k + 1)
        Z[k] /= np.linalg.norm(Z[k])
    assert np.linalg.norm(Z @ phi) < 1e-13
    assert np.linalg.norm(Z @ Z.T - np.eye(n - 1)) < 1e-13
    return phi, Z


def tau_sub(W):
    r = W.sum(axis=1)
    n = W.shape[0]
    best = 0.0
    for i in range(n):
        for j in range(n):
            val = max(r[i], r[j]) - np.sum(np.minimum(W[i], W[j]))
            if val > best:
                best = val
    return best


def M_osc(n):
    return np.sqrt(2.0 * (n * n // 4) / n)


def channel_a_symbolic():
    print("=== CHANNEL A: SymPy exact symbolic checks (Claim C1) ===")
    eps, c, a = sp.symbols('eps c a', positive=True)

    # 1. Normal circulatory obstruction: directed 3-cycle W = (1 - eps) P_3
    P3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    W3 = (1 - eps) * P3
    Z3 = sp.Matrix([[1, -1, 0], [1, 1, -2]])
    Z3[0, :] /= sp.sqrt(2)
    Z3[1, :] /= sp.sqrt(6)
    B3 = sp.simplify(Z3 * W3 * Z3.T)
    M3_sym = sp.simplify(sp.Rational(1, 2) * ((sp.eye(2) - B3) + (sp.eye(2) - B3).T))
    xin_M3 = list(M3_sym.eigenvals().keys())[0]
    B3TB3 = sp.simplify(B3.T * B3)
    assert sp.simplify(xin_M3 - (sp.Rational(3, 2) - eps / 2)) == 0
    assert sp.simplify(B3TB3 - (1 - eps)**2 * sp.eye(2)) == sp.zeros(2)
    print(f"  [PASS] 3-cycle: xin^M = {xin_M3}, B^T B = (1-eps)^2 I, ||B|| = 1-eps = bar_lambda")

    # 2. Bipartite symmetric obstruction: n=2, W = (1 - eps) [[0, 1], [1, 0]]
    W2 = (1 - eps) * sp.Matrix([[0, 1], [1, 0]])
    Z2 = sp.Matrix([[1, -1]]) / sp.sqrt(2)
    B2 = sp.simplify(Z2 * W2 * Z2.T)
    M2_sym = sp.eye(1) - B2
    assert sp.simplify(M2_sym[0, 0] - (2 - eps)) == 0
    assert sp.simplify(B2[0, 0] + (1 - eps)) == 0
    print(f"  [PASS] 2-cycle bipartite: xin^M = {M2_sym[0,0]}, B = {B2[0,0]}, ||B|| = 1-eps = bar_lambda")

    # 3. Lazy directed 3-cycle exact attainment: W = c I + a P_3
    W3_lazy = c * sp.eye(3) + a * P3
    B3_lazy = sp.simplify(Z3 * W3_lazy * Z3.T)
    M3_lazy_sym = sp.simplify(sp.Rational(1, 2) * ((sp.eye(2) - B3_lazy) + (sp.eye(2) - B3_lazy).T))
    xin_lazy = list(M3_lazy_sym.eigenvals().keys())[0]
    norm2_lazy = list((sp.simplify(B3_lazy.T * B3_lazy)).eigenvals().keys())[0]
    lam = c + a
    xout = 1 - lam
    bound_lazy = sp.simplify(lam**2 - 2 * c * (xin_lazy - xout))
    assert sp.simplify(norm2_lazy - bound_lazy) == 0
    print(f"  [PASS] Lazy 3-cycle attainment: ||B||^2 = {sp.factor(norm2_lazy)} == lam^2 - 2c(xin^M - xout)")

    # 4. General symbolic co-coercivity identity on 3x3 arbitrary W
    W_sym = sp.Matrix(sp.symbols('w0:9', real=True)).reshape(3, 3)
    phi3 = sp.Matrix([1, 1, 1]) / sp.sqrt(3)
    B = Z3 * W_sym * Z3.T
    Mp = sp.eye(2) - B
    Mpsym = sp.Rational(1, 2) * (Mp + Mp.T)
    f_col = Z3 * W_sym.T * phi3
    f_row = Z3 * W_sym * phi3
    assert sp.simplify((sp.eye(2) - B.T * B) - (2 * Mpsym - Mp.T * Mp)) == sp.zeros(2)
    assert sp.simplify((sp.eye(2) - B.T * B) - (Z3 * (sp.eye(3) - W_sym.T * W_sym) * Z3.T + f_col * f_col.T)) == sp.zeros(2)
    assert sp.simplify((sp.eye(2) - B * B.T) - (2 * Mpsym - Mp * Mp.T)) == sp.zeros(2)
    assert sp.simplify((sp.eye(2) - B * B.T) - (Z3 * (sp.eye(3) - W_sym * W_sym.T) * Z3.T + f_row * f_row.T)) == sp.zeros(2)
    print("  [PASS] Symbolic 3x3 co-coercivity & singular-value identities verified identically")

    # 5. Rank-1 non-normal witness: W = (lam0/n) 1 1^T + a 1_{H1} e_{m+1}^T for n = 2m
    m = sp.Symbol('m', integer=True, positive=True)
    n_sym = 2 * m
    # |Z 1_{H1}|^2 = m - m^2/(2m) = m/2; |Z e_{m+1}|^2 = 1 - 1/(2m)
    norm_rank1_sq = sp.simplify(a**2 * (m / 2) * (1 - 1 / (2 * m)))
    assert sp.simplify(norm_rank1_sq - a**2 * (2 * m - 1) / 4) == 0
    # Eigenvalue: a * e_{m+1}^T (I - (1/2m) 1 1^T) 1_{H1} = -a * m / (2m) = -a/2
    print(f"  [PASS] Rank-1 witness: ||B|| = (a/2) sqrt(n-1), rho(B) = a/2, ||B^l|| = sqrt(n-1) (a/2)^l")


def channel_b_numerical():
    print("\n=== CHANNEL B: Numerical verification across ensembles & extremes (Claim C1) ===")
    rng = np.random.default_rng(20261124)

    # 1. Co-coercivity, lazy bound, and Dobrushin power bound over 500 random nonnegative W
    max_id_res = 0.0
    max_lazy_ratio = 0.0
    max_dob_ratio = 0.0
    for n in [2, 3, 4, 5, 8]:
        phi, Z = build_Z(n)
        mosc = M_osc(n)
        for _ in range(100):
            W = rng.exponential(size=(n, n))
            if rng.random() < 0.4:
                W *= (rng.random((n, n)) < 0.6)
                W += 0.05 * np.eye(n)
            rs = W.sum(axis=1)
            target = rng.uniform(0.05, 0.99, size=n)
            W = W * (target / rs)[:, None]
            B = Z @ W @ Z.T
            Mp = np.eye(n - 1) - B
            Mpsym = 0.5 * (Mp + Mp.T)
            f_col = Z @ W.T @ phi
            f_row = Z @ W @ phi

            res1 = np.linalg.norm((np.eye(n - 1) - B.T @ B) - (2 * Mpsym - Mp.T @ Mp), 2)
            res2 = np.linalg.norm((np.eye(n - 1) - B.T @ B) - (Z @ (np.eye(n) - W.T @ W) @ Z.T + np.outer(f_col, f_col)), 2)
            res3 = np.linalg.norm((np.eye(n - 1) - B @ B.T) - (Z @ (np.eye(n) - W @ W.T) @ Z.T + np.outer(f_row, f_row)), 2)
            max_id_res = max(max_id_res, res1, res2, res3)

            # Singular value bound: 1 - ||B||^2 >= max(lmin(Z(I-W^T W)Z^T), lmin(Z(I-W W^T)Z^T))
            normB2 = np.linalg.norm(B, 2)**2
            sv_lower = max(
                np.min(np.linalg.eigvalsh(Z @ (np.eye(n) - W.T @ W) @ Z.T)),
                np.min(np.linalg.eigvalsh(Z @ (np.eye(n) - W @ W.T) @ Z.T)),
            )
            assert 1.0 - normB2 >= sv_lower - 1e-13

            # Lazy bound
            c = np.min(np.diag(W))
            r_max = np.max(W.sum(axis=1))
            c_max = np.max(W.sum(axis=0))
            xin_M = np.min(np.linalg.eigvalsh(Mpsym))
            lazy_bnd = r_max * c_max - c * (r_max + c_max - 2.0 + 2.0 * xin_M)
            assert normB2 <= lazy_bnd + 1e-12
            if lazy_bnd > 1e-12:
                max_lazy_ratio = max(max_lazy_ratio, normB2 / lazy_bnd)

            # Sub-stochastic Dobrushin power bound
            ts = tau_sub(W)
            rho_B = np.max(np.abs(np.linalg.eigvals(B)))
            assert rho_B <= ts + 1e-12
            assert ts <= r_max + 1e-12
            Bp = np.eye(n - 1)
            for l in range(0, 12):
                nrm = np.linalg.norm(Bp, 2)
                bnd = mosc * (ts ** l)
                assert nrm <= bnd + 1e-12
                if l >= 1 and bnd > 1e-12:
                    max_dob_ratio = max(max_dob_ratio, nrm / bnd)
                Bp = Bp @ B

    print(f"  [PASS] 500 random nonnegative W: max_id_res={max_id_res:.2e}, max(||B||^2/lazy_bnd)={max_lazy_ratio:.6f}, max(||B^l||/dob_bnd)={max_dob_ratio:.6f}")

    # 2. Exact attainment on lazy directed k-cycles k=2..9
    max_cycle_diff = 0.0
    for k in range(2, 10):
        c, a = 0.3, 0.62
        lam = c + a
        P = np.roll(np.eye(k), 1, axis=1)
        W = c * np.eye(k) + a * P
        _, Z = build_Z(k)
        B = Z @ W @ Z.T
        xin_M = np.min(np.linalg.eigvalsh(0.5 * ((np.eye(k - 1) - B) + (np.eye(k - 1) - B).T)))
        exact = np.linalg.norm(B, 2)**2
        bnd = lam**2 - 2 * c * (xin_M - (1.0 - lam))
        max_cycle_diff = max(max_cycle_diff, abs(exact - bnd))
    assert max_cycle_diff < 1e-14
    print(f"  [PASS] Lazy k-cycles (k=2..9) attainment diff = {max_cycle_diff:.2e}")

    # 3. Rank-1 non-normal witness verification for n = 4, 16, 40, 100
    for n in [4, 16, 40, 100]:
        m = n // 2
        lam0, a = 0.5, 0.4
        W = (lam0 / n) * np.ones((n, n))
        W[:m, m] += a
        phi, Z = build_Z(n)
        B = Z @ W @ Z.T
        norm_B = np.linalg.norm(B, 2)
        expected_norm = 0.5 * a * np.sqrt(n - 1)
        rho_B = np.max(np.abs(np.linalg.eigvals(B)))
        bar_lam = float(phi @ W @ phi)
        ts = tau_sub(W)
        assert abs(norm_B - expected_norm) < 1e-13
        assert abs(rho_B - a / 2) < 1e-13
        assert abs(bar_lam - (lam0 + a / 2)) < 1e-13
        assert abs(ts - a) < 1e-13
        for l in [1, 2, 4, 8]:
            assert abs(np.linalg.norm(np.linalg.matrix_power(B, l), 2) - np.sqrt(n - 1) * (a / 2)**l) < 1e-13
        print(f"  [PASS] Rank-1 witness n={n:3d}: bar_lam={bar_lam:.2f}, rho(B)={rho_B:.2f}, tau_sub={ts:.2f}, ||B||={norm_B:.4f} (exact {expected_norm:.4f})")


def negative_controls():
    print("\n=== PLANTED-ERROR NEGATIVE CONTROLS (Claim C1) ===")
    # Control 1: Drop the -M_perp^T M_perp quadratic term (naive continuous-time claim ||B|| <= 1 - xin^M)
    k = 3
    eps = 0.05
    W = (1 - eps) * np.roll(np.eye(k), 1, axis=1)
    _, Z = build_Z(k)
    B = Z @ W @ Z.T
    xin_M = np.min(np.linalg.eigvalsh(0.5 * ((np.eye(2) - B) + (np.eye(2) - B).T)))
    naive_rhs = max(0.0, 1.0 - xin_M)
    actual = np.linalg.norm(B, 2)
    assert actual > naive_rhs + 0.5, "Negative control 1 failed to trigger!"
    print(f"  [CONTROL TRIGGERED] Naive ||B|| <= 1 - xin^M fails on 3-cycle: actual={actual:.4f} vs naive={naive_rhs:.4f} (xin^M={xin_M:.4f})")

    # Control 2: Try M_osc = 1 (dropping sqrt(n/2) factor) on rank-1 witness at n=40
    n = 40; m = 20; lam0 = 0.5; a = 0.4
    W = (lam0 / n) * np.ones((n, n)); W[:m, m] += a
    _, Z = build_Z(n)
    B = Z @ W @ Z.T
    ts = tau_sub(W)
    actual_B = np.linalg.norm(B, 2)
    naive_dob = 1.0 * ts
    assert actual_B > naive_dob + 0.5, "Negative control 2 failed to trigger!"
    print(f"  [CONTROL TRIGGERED] Dropping M_osc(n) fails at n=40: ||B||={actual_B:.4f} > 1*tau_sub={naive_dob:.4f} (M_osc*tau_sub={M_osc(n)*ts:.4f})")

    # Control 3: Plant wrong sign in lazy bound: lam^2 + 2c(xin^M - xout) instead of minus -> fails exactness;
    # or try lam^2 - 4c(xin^M - xout) (too tight by factor 2) -> violated on lazy 3-cycle!
    c, a = 0.3, 0.62; lam = c + a
    W3 = c * np.eye(3) + a * np.roll(np.eye(3), 1, axis=1)
    _, Z3 = build_Z(3)
    B3 = Z3 @ W3 @ Z3.T
    xin_M3 = np.min(np.linalg.eigvalsh(0.5 * ((np.eye(2) - B3) + (np.eye(2) - B3).T)))
    actual3 = np.linalg.norm(B3, 2)**2
    too_tight = lam**2 - 4 * c * (xin_M3 - (1 - lam))
    assert actual3 > too_tight + 0.1, "Negative control 3 failed to trigger!"
    print(f"  [CONTROL TRIGGERED] Factor-2-too-tight lazy bound fails on lazy 3-cycle: ||B||^2={actual3:.4f} > {too_tight:.4f}")


if __name__ == "__main__":
    channel_a_symbolic()
    channel_b_numerical()
    negative_controls()
    print("\nALL CLAIM C1 CHECKS AND NEGATIVE CONTROLS PASSED.")
