"""
check_02_exact_symbolic_and_identities.py

Exact SymPy symbolic verification of:
1. Exact RTS-Cholesky ULD factorization J = G^T W G and determinant identity det J (C2(a)).
2. Exact steady-state spectral factorization J(w) = (I - w G_bar)^* Sigma_rts^{-1} (I - w G_bar) (C2(c)).
3. Exact finite-T Riccati leak identity for both (Sig0^{-1})_{IE}=0 and !=0 (C2(b)).
4. Exact precision-loss identity Delta_E = Lambda_fine - Lambda_coarse(P_S) (C3(c)).
5. Exact closed-form strong-coarse-leak witness formula as delta -> 0 (C3(d)).
6. Exact symbolic check on ex:met-summary-leak and ex:col-collider (sharpness constant = 1).
"""

import sympy as sp


def check_uld_and_det_1d():
    print("=== 1. Symbolic RTS-Cholesky ULD factorization and det J (T=2, 1D) ===")
    f, q, lam, p0 = sp.symbols("f q lam p0", positive=True)
    # Build T=2 (3x3) tridiagonal precision J
    J = sp.Matrix([
        [1/p0 + lam + f**2/q, -f/q, 0],
        [-f/q, 1/q + lam + f**2/q, -f/q],
        [0, -f/q, 1/q],
    ])
    # Forward Riccati
    pf0 = 1 / (1/p0 + lam)
    p1 = f**2 * pf0 + q
    g0 = pf0 * f / p1
    s0 = pf0 - g0**2 * p1

    pf1 = 1 / (1/p1 + lam)
    p2 = f**2 * pf1 + q
    g1 = pf1 * f / p2
    s1 = pf1 - g1**2 * p2

    G = sp.Matrix([
        [1, -g0, 0],
        [0, 1, -g1],
        [0, 0, 1],
    ])
    W = sp.diag(1/s0, 1/s1, 1/p2)
    diff_J = (J - G.T * W * G).applyfunc(sp.cancel)
    assert diff_J == sp.zeros(3, 3), f"ULD failed: {diff_J}"

    det_direct = sp.cancel(J.det())
    det_riccati = sp.cancel((1 / (p0 * q**2)) * (1 + p0 * lam) * (1 + p1 * lam))
    diff_det = sp.cancel(det_direct - det_riccati)
    assert diff_det == 0, f"det identity failed: {diff_det}"

    # Verify RTS smoother recursion matches diagonal of J^{-1}
    Jinv = J.inv().applyfunc(sp.cancel)
    psm2 = p2
    psm1 = sp.cancel(s1 + g1**2 * psm2)
    psm0 = sp.cancel(s0 + g0**2 * psm1)
    assert sp.cancel(Jinv[2, 2] - psm2) == 0
    assert sp.cancel(Jinv[1, 1] - psm1) == 0
    assert sp.cancel(Jinv[0, 0] - psm0) == 0
    print("  1D T=2 ULD residual = 0, det J residual = 0, RTS diagonal residual = 0 [EXACT]")


def check_spectral_factorization_symbolic():
    print("=== 2. Symbolic spectral factorization J(w) = (I - w G_bar)^* W_bar (I - w G_bar) ===")
    f, q, lam, pp = sp.symbols("f q lam pp", positive=True)
    w = sp.Symbol("w")  # unit circle: w^* = 1/w
    # DARE relation: pp = f^2 * pf + q where pf = pp / (1 + pp * lam)
    pf = pp / (1 + pp * lam)
    g = pf * f / pp  # = f / (1 + pp * lam)
    # W_bar = 1/pf + f^2/q
    Wbar = 1/pf + f**2/q
    # Symbol J(w) = (1/w - f)(w - f)/q + lam
    Jw = (1/w - f) * (w - f) / q + lam
    rhs = (1 - g/w) * Wbar * (1 - w * g)
    # Substitute DARE: q = pp - f^2 * pf
    diff_spec = sp.simplify((Jw - rhs).subs(q, pp - f**2 * pf))
    assert diff_spec == 0, f"Spectral factorization failed: {diff_spec}"
    # Also check Wbar = (1 + pp*lam)/q
    diff_W = sp.simplify((Wbar - (1 + pp * lam) / q).subs(q, pp - f**2 * pf))
    assert diff_W == 0, f"Wbar identity failed: {diff_W}"
    print("  1D steady-state spectral factorization residual = 0, W_bar = (1+P^- Lam)/Q [EXACT]")


def check_finite_T_riccati_leak_symbolic():
    print("=== 3. Symbolic finite-T Riccati leak identity (T=1, 3-state I'-B'-E' with all 3 violations + correlated start) ===")
    aII, aIE, aBI, aBE, aEI, aEE = sp.symbols("aII aIE aBI aBE aEI aEE", real=True)
    qI, qB, qE = sp.symbols("qI qB qE", positive=True)
    # Initial precision block on (I', E') given B': [[pI0, c0], [c0, pE0]]
    pI0, pE0 = sp.symbols("pI0 pE0", positive=True)
    c0 = sp.Symbol("c0", real=True)

    # At T=1, build exact 4x4 joint precision J_W on (u0, z0, u1, z1) given y0, y1
    # Terms: [u0, z0]^T [[pI0, c0], [c0, pE0]] [u0, z0]
    #      + (u1 - aII u0 - aIE z0)^2 / qI
    #      + (z1 - aEI u0 - aEE z0)^2 / qE
    #      + (aBI u0 + aBE z0)^2 / qB
    u0, z0, u1, z1 = sp.symbols("u0 z0 u1 z1")
    qf = (
        pI0 * u0**2 + 2 * c0 * u0 * z0 + pE0 * z0**2
        + (u1 - aII * u0 - aIE * z0)**2 / qI
        + (z1 - aEI * u0 - aEE * z0)**2 / qE
        + (aBI * u0 + aBE * z0)**2 / qB
    )
    vars_W = [u0, z0, u1, z1]
    J_W = sp.hessian(qf, vars_W) / 2
    J_U = J_W.extract([0, 2], [0, 2])
    J_Z = J_W.extract([1, 3], [1, 3])
    # Clear denominators with qI*qB*qE to keep pure polynomial algebra (fast & exact)
    det_U = sp.expand(J_U.det(method="berkowitz") * qI * qB * qE)
    det_Z = sp.expand(J_Z.det(method="berkowitz") * qI * qB * qE)
    det_W = sp.expand(J_W.det(method="berkowitz") * (qI * qB * qE) ** 2)

    # Riccati formula at T=1:
    # (J_U.det() * J_Z.det()) / J_W.det() == (pI0*pE0/det(S0_W)) * (1+LamI/pI0)*(1+LamE/pE0) / det(I + S0_W^{-1} LamW)
    # Equivalently: J_U.det() * J_Z.det() * det(S0_W + LamW) == J_W.det() * (pI0 + LamI) * (pE0 + LamE)!
    LamI = aBI**2 / qB + aEI**2 / qE
    LamE = aBE**2 / qB + aIE**2 / qI
    LamW = sp.Matrix([[aBI**2 / qB, aBI * aBE / qB], [aBI * aBE / qB, aBE**2 / qB]])
    S0_W = sp.Matrix([[pI0, c0], [c0, pE0]])
    lhs_poly = sp.expand(det_U * det_Z * sp.expand((S0_W + LamW).det(method="berkowitz") * qB))
    rhs_poly = sp.expand(det_W * sp.expand((pI0 + LamI) * qB * qE) * sp.expand((pE0 + LamE) * qB * qI) / (qB * qI * qE))
    # Multiply both sides by qI*qE to eliminate any remaining denominators
    diff = sp.expand(sp.together(lhs_poly * qI * qE - rhs_poly * qI * qE))
    assert diff == 0, f"Riccati T=1 identity failed: {diff}"
    print("  Symbolic all-3-violations + correlated-start T=1 determinant ratio residual = 0 [EXACT]")


def check_precision_loss_identity():
    print("=== 4. Symbolic precision-loss identity Delta_E = Lambda_fine - Lambda_coarse(P_S) ===")
    r1, r2, r3 = sp.symbols("r1 r2 r3", positive=True)
    p1, p2, p3 = sp.symbols("p1 p2 p3", real=True)
    h1, h2, h3 = sp.symbols("h1 h2 h3", real=True)
    R_S = sp.diag(r1, r2, r3)
    P_S = sp.Matrix([[p1, p2, p3]])
    H = sp.Matrix([[h1], [h2], [h3]])
    # Explicit noise-orthogonal complement Z_S satisfying Z_S R_S P_S^T = 0:
    # Columns of R_S P_S^T are [r1 p1, r2 p2, r3 p3]^T.
    Z_S = sp.Matrix([
        [r2 * p2, -r1 * p1, 0],
        [r3 * p3, 0, -r1 * p1],
    ])
    assert sp.simplify(Z_S * R_S * P_S.T) == sp.zeros(2, 1)
    Delta_from_Z = sp.cancel(((Z_S * H).T * (Z_S * R_S * Z_S.T).inv() * (Z_S * H))[0, 0])
    Lam_fine = (H.T * R_S.inv() * H)[0, 0]
    Lam_coarse = ((P_S * H).T * (P_S * R_S * P_S.T).inv() * (P_S * H))[0, 0]
    diff = sp.cancel(Delta_from_Z - (Lam_fine - Lam_coarse))
    assert diff == 0, f"Precision-loss identity failed: {diff}"
    print("  3-channel symbolic Delta_E - (Lambda_fine - Lambda_coarse) = 0 [EXACT]")


def check_strong_leak_witness_and_examples():
    print("=== 5. Symbolic strong-coarse-leak witness (C3(d)) & ex:met-summary-leak / ex:col-collider ===")
    # 5a: Strong coarse leak witness symbol Schur complement
    delta, qr, cr, j0 = sp.symbols("delta qr cr j0", positive=True)
    th = sp.Symbol("th", real=True)
    w = sp.exp(sp.I * th)
    wb = sp.exp(-sp.I * th)
    # 3x3 Hermitian symbol J_W(w) on (mu, r, eta)
    J_W = sp.Matrix([
        [1/delta, -wb/delta, 0],
        [-w/delta, 1/qr + 1/delta, -wb * cr / qr],
        [0, -w * cr / qr, j0 + cr**2 / qr],
    ])
    # Marginalize r (index 1) -> 2x2 J^b on (mu, eta)
    J_rr = J_W[1, 1]
    J_IE_r = sp.Matrix([[J_W[0, 1]], [J_W[2, 1]]])
    J_b = (J_W.extract([0, 2], [0, 2]) - J_IE_r * J_IE_r.H / J_rr).applyfunc(sp.cancel)
    ratio_b = sp.cancel((J_b[0, 0] * J_b[1, 1]) / J_b.det())
    expected = 1 + cr**2 / ((qr + delta) * j0)
    assert sp.cancel(ratio_b - expected) == 0, f"Strong witness failed: {ratio_b} vs {expected}"
    print("  Strong-coarse-leak witness J^b determinant ratio = 1 + Delta_E / ((1+delta/q_r) J_0) [EXACT]")

    # 5b: ex:met-summary-leak with R_S = (1/2, 2), s = X1 + X2, eta ~ N(0,1)
    R1, R2 = sp.Rational(1, 2), sp.Integer(2)
    Lam_fine = 1/R1 + 1/R2  # 5/2
    Lam_coarse = sp.Integer(4) / (R1 + R2)  # 8/5
    Delta_E = Lam_fine - Lam_coarse  # 9/10
    P_sm0 = 1 / (1 + Lam_coarse)  # 5/13
    riccati_det_exact = sp.Rational(1, 2) * sp.log(1 + Delta_E * P_sm0)
    assert sp.simplify(riccati_det_exact - sp.Rational(1, 2) * sp.log(sp.Rational(35, 26))) == 0
    print(f"  ex:met-summary-leak: exact aug leak = 1/2 ln(35/26) = {float(riccati_det_exact):.9f} [EXACT]")

    # 5c: ex:col-collider (alpha_1 = alpha_2 = 1, unit noises, memoryless)
    a1, a2 = sp.symbols("a1 a2", positive=True)
    # u, z ~ N(0,1), y = a1 u + a2 z + v (v ~ N(0,1))
    # J_UU = 1 + a1^2, J_ZZ = 1 + a2^2, C_col = a1 a2
    tau3 = (a1**2 / (1 + a1**2)) * (a2**2 / (1 + a2**2))
    beta2 = tau3
    exact_col = -sp.Rational(1, 2) * sp.log(1 - beta2)
    bnd_col = tau3 / (2 * (1 - beta2))
    # Verify at a1=a2=1: exact = 1/2 ln(4/3)
    assert sp.simplify(exact_col.subs({a1: 1, a2: 1}) - sp.Rational(1, 2) * sp.log(sp.Rational(4, 3))) == 0
    # Verify asymptotic ratio as a1 -> 0: bnd_col / exact_col -> 1
    lim_ratio = sp.limit(bnd_col / exact_col, a1, 0)
    assert lim_ratio == 1
    print("  ex:col-collider: exact = 1/2 ln(4/3) at a1=a2=1, lim_{a1->0} bnd/exact = 1 [EXACT]")


if __name__ == "__main__":
    check_uld_and_det_1d()
    check_spectral_factorization_symbolic()
    check_finite_T_riccati_leak_symbolic()
    check_precision_loss_identity()
    check_strong_leak_witness_and_examples()
    print("\nALL SYMBOLIC CHECKS PASSED in check_02_exact_symbolic_and_identities.py")
