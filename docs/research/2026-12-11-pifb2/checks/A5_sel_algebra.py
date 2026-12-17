r"""A5 check: exact algebra behind the fixed-temperature pairing-selection proof.

Verifies, with exact rational/polynomial arithmetic (sympy), the finite identities used in
pifb2/36a_selection_proof.tex:

 (1) the 16 multiplicity patterns n_i(sigma) and the good/bad split of Lemma sel_nonvanishing;
 (2) det A_sigma for all 16 assignments against d_M, d_E, d_N, d_C of Lemma sel_landscape(a),
     the orbit sizes 2/8/4/2, and the small-T expansions of r_E, r_N, r_C;
 (3) the Jacobian of Phi at p = 1/2 in the ORIGINAL row coordinates p, its eigenpairs, and the
     closed forms alpha, alpha_alt, alpha_opp;
 (4) the diagonal polynomial Z_diag and the vertex data nu = 1 - r_E, Jacobian -nu I;
 (5) the tied residual system: G, the 3x3 block, the two invariant half-space derivatives,
     z = (-1/14,-4/14,-1/14,0), h(inf) = 6/7, the bound 171/224;
 (6) T_0 := sup{T : max(r_E,r_N,r_C) <= 1/8 on (0,T]} numerically.

Run: OMP_NUM_THREADS=1 python A5_sel_algebra.py   (a few seconds, one thread)
"""
import itertools
import sympy as sp

T = sp.symbols("T", positive=True)


def n_pattern(sig):
    """n_i(sigma) = 1{sigma_i=+1} + 1{sigma_{i+1}=-1}."""
    return tuple(int(sig[i] == 1) + int(sig[(i + 1) % 4] == -1) for i in range(4))


# cyclic difference D = P - I with (P k)_i = k_{i+1}
P = sp.zeros(4, 4)
for i in range(4):
    P[i, (i + 1) % 4] = 1
D = P - sp.eye(4)
I4 = sp.eye(4)
Z4 = sp.zeros(4, 4)


def A_sigma(sig):
    """A_sigma = Hess V_sigma + T*Omega in coordinates x = (k, m, w)."""
    C = sp.diag(*n_pattern(sig))
    # r^b = D k - w, r^m = D m - w ; V = 1/2 sum n_i [(r^b_i)^2 + (r^m_i)^2]
    Rb = sp.Matrix.hstack(D, Z4, -I4)
    Rm = sp.Matrix.hstack(Z4, D, -I4)
    H = Rb.T * C * Rb + Rm.T * C * Rm
    Dfrak = sp.Matrix.hstack(I4, -I4, Z4)  # frak D x = k - m
    Omega = sp.eye(12) + 2 * Dfrak.T * Dfrak
    return H + T * Omega, H


def det_poly(M):
    return sp.factor(M.det(method="berkowitz"))


sigs = list(itertools.product([1, -1], repeat=4))
print("== (1) multiplicity patterns ==")
pats = {s: n_pattern(s) for s in sigs}
eq13 = sorted(p for p in pats.values() if p[1] == p[3])
four = sorted([(1, 1, 2, 0), (1, 0, 2, 1), (2, 0, 1, 1), (2, 1, 1, 0)])
bad = sorted([(1, 2, 0, 1), (1, 2, 1, 0), (0, 1, 1, 2), (0, 2, 1, 1), (1, 0, 1, 2), (1, 1, 0, 2)])
allp = sorted(pats.values())
print("n1==n3 patterns:", eq13)
print("claimed six n1==n3 ok:", eq13 == sorted([(2, 0, 2, 0), (0, 2, 0, 2), (1, 1, 1, 1), (1, 1, 1, 1), (2, 1, 0, 1), (0, 1, 2, 1)]))
print("partition 6+4+6 == all 16:", sorted(eq13 + four + bad) == allp)
v = (1, -1, 1, -1)
print("pattern of sigma=v:", pats[v], " sigma=-v:", pats[tuple(-x for x in v)])
occ_match = [s for s in sigs if set(i for i in range(4) if pats[s][i] > 0) in ({0, 2}, {1, 3})]
print("assignments whose occupied edge set is a perfect matching:", occ_match)

print("== (2) determinants ==")
dM = 25 * T**8 * (T + 8) ** 2 * (5 * T + 4) ** 2
dE = 5 * T**6 * (T**3 + 16 * T**2 + 77 * T + 112) * (125 * T**3 + 200 * T**2 + 85 * T + 8)
dN = 5 * T**6 * (T + 4) * (5 * T + 2) * (T**2 + 12 * T + 28) * (25 * T**2 + 30 * T + 4)
dC = 5 * T**5 * (T + 2) * (T + 4) ** 2 * (T + 6) * (5 * T + 2) ** 2 * (5 * T + 4)
claimed = {"M": dM, "E": dE, "N": dN, "C": dC}
cls = {}
counts = {"M": 0, "E": 0, "N": 0, "C": 0}
psd_ok = True
for s in sigs:
    A, H = A_sigma(s)
    d = sp.expand(A.det(method="berkowitz"))
    hit = [k for k, val in claimed.items() if sp.expand(val - d) == 0]
    assert len(hit) == 1, (s, sp.factor(d))
    cls[s] = hit[0]
    counts[hit[0]] += 1
    # Sylvester-form check: det A = T^4 det(T I + C G) det(5T I + D^T C D)
    C = sp.diag(*n_pattern(s))
    G = D * D.T + 2 * I4
    alt = T**4 * (T * I4 + C * G).det() * (5 * T * I4 + D.T * C * D).det()
    assert sp.expand(alt - d) == 0
print("class sizes (M,E,N,C):", counts, "  all 16 determinants match the four displayed formulas")
print("G == 4I - P - P^T:", (D * D.T + 2 * I4) == 4 * I4 - P - P.T)
print("class by pattern:", {pats[s]: cls[s] for s in sigs})
rE, rN, rC = [sp.sqrt(dM / d) for d in (dE, dN, dC)]
print("r_E series:", sp.series(rE, T, 0, 2))
print("r_N series:", sp.series(rN, T, 0, 2))
print("r_C/T^(3/2) at T->0:", sp.limit(rC / T ** sp.Rational(3, 2), T, 0), " (claimed sqrt(5/3))")
print("sqrt(40/7) =", sp.sqrt(sp.Rational(40, 7)), "=", sp.nsimplify(sp.sqrt(sp.Rational(40, 7))))

print("== (3) Jacobian of Phi at p=1/2 in original rows ==")
re_, rn_, rc_ = sp.symbols("r_E r_N r_C", positive=True)
w_cls = {"M": sp.Integer(1), "E": re_, "N": rn_, "C": rc_}
p = sp.symbols("p0:4")
Zp = 0
for s in sigs:
    pi = 1
    for i in range(4):
        pi *= p[i] if s[i] == 1 else (1 - p[i])
    Zp += pi * w_cls[cls[s]]
Phi = [p[i] * (1 - p[i]) * sp.diff(sp.log(Zp), p[i]) for i in range(4)]
half = {pp: sp.Rational(1, 2) for pp in p}
print("Phi(1/2) =", [sp.simplify(f.subs(half)) for f in Phi])
Jac = sp.Matrix(4, 4, lambda i, j: sp.simplify(sp.diff(Phi[i], p[j]).subs(half)))
D0 = 1 + 4 * re_ + 2 * rn_ + rc_
print("Jacobian * D0 =", sp.simplify(Jac * D0).tolist())
print("symmetric:", sp.simplify(Jac - Jac.T) == sp.zeros(4, 4))
vv = sp.Matrix([1, -1, 1, -1])
alpha = (3 - 2 * rn_ - rc_) / D0
a_alt = (-1 - 2 * rn_ + 3 * rc_) / D0
a_opp = (-1 + 2 * rn_ - rc_) / D0
print("J v = alpha v:", sp.simplify(Jac * vv - alpha * vv).T.tolist())
ones = sp.Matrix([1, 1, 1, 1])
print("J 1 = alpha_alt 1 (the 'alt' mode is the uniform shift in p):", sp.simplify(Jac * ones - a_alt * ones).T.tolist())
for e in ([1, 0, -1, 0], [0, 1, 0, -1]):
    ee = sp.Matrix(e)
    print("J e = alpha_opp e for", e, ":", sp.simplify(Jac * ee - a_opp * ee).T.tolist())
# bounds at the corner values
for nm, expr, bound in (("alpha", alpha, sp.Rational(7, 5)), ("alpha_alt", a_alt, -sp.Rational(1, 3)), ("alpha_opp", a_opp, -sp.Rational(2, 5))):
    vals = [expr.subs({re_: a, rn_: b, rc_: c}) for a in (0, sp.Rational(1, 8)) for b in (0, sp.Rational(1, 8)) for c in (0, sp.Rational(1, 8))]
    print(f"{nm}: corner min {min(vals)}, corner max {max(vals)}, claimed bound {bound}")
# oddness: Z(1-p) = Z(p)
print("Z(1-p) == Z(p):", sp.expand(Zp.subs({pp: 1 - pp for pp in p}, simultaneous=True) - Zp) == 0)

print("== (4) diagonal and vertex ==")
z = sp.symbols("z")
diag = {p[0]: z, p[1]: 1 - z, p[2]: z, p[3]: 1 - z}  # p = 1/2 + (z-1/2) v
Zd = sp.expand(Zp.subs(diag))
varpi = z * (1 - z)
Zd_claim = 1 + 4 * (re_ - 1) * varpi + (2 - 8 * re_ + 4 * rn_ + 2 * rc_) * varpi**2
print("Z_diag matches:", sp.expand(Zd - Zd_claim) == 0)
perp = [sp.simplify((Phi[i] * v[i] - Phi[0] * v[0]).subs(diag)) for i in range(4)]
print("diagonal invariant (v_i Phi_i all equal on the line):", perp)
zdot = sp.simplify(Phi[0].subs(diag))
print("zdot == z(1-z) Z'/(4Z):", sp.simplify(zdot - z * (1 - z) * sp.diff(Zd_claim, z) / (4 * Zd_claim)) == 0)
vert = {p[0]: 1, p[1]: 0, p[2]: 1, p[3]: 0}
gv = [sp.simplify(sp.diff(sp.log(Zp), p[i]).subs(vert)) for i in range(4)]
print("g at vertex sigma=v:", gv, " (claimed +-(1-r_E), toward the vertex)")
Jv = sp.Matrix(4, 4, lambda i, j: sp.simplify(sp.diff(Phi[i], p[j]).subs(vert)))
print("Jacobian at vertex:", Jv.tolist())

print("== (5) tied residual system ==")
G = 4 * I4 - P - P.T
rho0 = sp.Matrix([0, -1, 0, 1])
print("G rho0 = 4 rho0:", (G * rho0 - 4 * rho0).T.tolist())
a, b, d, h = sp.symbols("a b d h")
rho = sp.Matrix([-a, -b, -d, h])
C = sp.diag(1, 1, 2, 0)
rd = -G * C * rho
print("(adot,bdot,ddot,hdot) =", [sp.expand(-rd[0]), sp.expand(-rd[1]), sp.expand(-rd[2]), sp.expand(rd[3])])
adot, bdot, ddot = -rd[0], -rd[1], -rd[2]
f1 = adot - sp.Rational(3, 4) * bdot - sp.Rational(11, 25) * ddot
print("boundary derivative 1:", sp.expand(f1.subs(a, sp.Rational(3, 4) * b + sp.Rational(11, 25) * d)), " (claimed -b/400 - 7d/100)")
f2 = ddot - sp.Rational(1, 4) * bdot
print("boundary derivative 2:", sp.expand(f2.subs(d, b / 4)), " (claimed -a/4 - b/8)")
z0, z1, z2 = sp.symbols("z0 z1 z2")
zz = sp.Matrix([z0, z1, z2, 0])
sol = sp.solve(list((rho0 - G * zz)[:3]), [z0, z1, z2])
print("z =", sol, " h(inf) =", (rho0 - G * zz)[3].subs(sol))
print("171/224 == 6/7 - (1/4)(1/4+1/8):", sp.Rational(6, 7) - sp.Rational(1, 4) * (sp.Rational(1, 4) + sp.Rational(1, 8)) == sp.Rational(171, 224))
C0 = sp.diag(2, 0, 2, 0)
rd0 = -G * C0 * rho
print("hold J0: (adot,bdot,ddot,hdot) =", [sp.expand(-rd0[0]), sp.expand(-rd0[1]), sp.expand(-rd0[2]), sp.expand(rd0[3])])
# symmetry maps on residual coordinates
S13 = sp.Matrix([[1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0]])
R2 = P * P
print("S13, R2 commute with G:", S13 * G == G * S13, R2 * G == G * R2, "; S13 rho0 =", (S13 * rho0).T.tolist(), " R2 rho0 =", (R2 * rho0).T.tolist())

print("== (6) T_0 ==")
import mpmath as mp
fE = sp.lambdify(T, rE, "mpmath")
fN = sp.lambdify(T, rN, "mpmath")
fC = sp.lambdify(T, rC, "mpmath")
for nm, f in (("r_E", fE), ("r_N", fN), ("r_C", fC)):
    root = mp.findroot(lambda t: f(t) - mp.mpf(1) / 8, 0.05)
    print(f"{nm}(T) = 1/8 at T = {mp.nstr(root, 8)}")
# monotonicity on (0, 0.3] sampled
import numpy as np
ts = np.linspace(1e-4, 0.3, 3000)
for nm, f in (("r_E", fE), ("r_N", fN), ("r_C", fC)):
    vals = np.array([float(f(t)) for t in ts])
    print(f"{nm} increasing on sampled (0,0.3]:", bool(np.all(np.diff(vals) > 0)), " value at T=0.05:", float(f(0.05)))
for Tv in (0.02, 0.05):
    sub = {re_: float(fE(Tv)), rn_: float(fN(Tv)), rc_: float(fC(Tv))}
    print(f"T={Tv}: alpha={float(alpha.subs(sub)):.4f} alpha_alt={float(a_alt.subs(sub)):.4f} alpha_opp={float(a_opp.subs(sub)):.4f} nu={1-sub[re_]:.4f}")
