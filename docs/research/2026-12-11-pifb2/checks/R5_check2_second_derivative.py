r"""R5 check 2: the intrinsic second-order quantity M = ||d^2 xi/dc^2||_{L^2(nu)}.

Claims under test
-----------------
C1 (exact)  For a one-parameter family with log density l, xi = sqrt(p):
            d^2 xi = xi [ l''/2 + l'^2/4 ],  ||d^2 xi||^2 = (1/4) E[(l'' + l'^2/2)^2],
            and <xi, d^2 xi> = -||d xi||^2 = -G/4, hence ||d^2 xi|| >= G/4.
            Tested exactly on a 3-state categorical family with polynomial logits.
C2 (exact)  Gaussian location N(m(c),1):  ||d^2 xi||^2 = m''^2/4 + 3 m'^4/16.
C3 (exact)  Gaussian K=1, N(m(c), s(c)), a = m'/sqrt(s), S = s'/s, b = m''/sqrt(s), T = s''/s:
            ||d^2 xi||^2 = (1/4)(b - S a)^2 + (1/8)(T - S^2 + a^2)^2 + (1/16)(a^2 + S^2/2)^2
                           + (1/8) a^2 S^2 + (1/4) S^2 a^2 + (1/32) S^4 + (1/16) S^4.
C4 (numerical, K=2) the matrix version
            ||d^2 xi||^2 = (1/4)|b - S a|^2 + (1/8) tr[(T - S^2 + a a^T)^2] + (1/16)(|a|^2 + tr S^2/2)^2
                           + (1/8)|a|^2 tr S^2 + (1/4)|S a|^2 + (1/32)(tr S^2)^2 + (1/16) tr S^4
            against a direct grid quadrature of the second c-difference of the half-density.
C5 (exact / numerical) exponential family p = h exp(theta.t - psi), parameter curve theta(c):
            ||d^2 xi||^2 = (1/4) k2(th'',th'') + (1/4) k3(th'',th',th') + (1/16) k4(th'^4) + (3/16) k2(th',th')^2.
            Tested on Poisson (all cumulants = lambda) and on a 3-state categorical family (exact).
C6 (sampled) Gaussian sections: ||II||^2 := ||d^2 xi||^2 - (1/4)|acc|_F^2 <= (7/16) G^2, K in {1,2,3},
            with equality for the K=1 pure scale family.
NEGATIVE CONTROLS
N1  C2 with coefficient 1/16 instead of 3/16 must fail.
N2  C6 with 6/16 instead of 7/16 must be violated (K=1 pure scale family).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp

ok = True
c, x = sp.symbols("c x", real=True)

# ---------------------------------------------------------------- C1: categorical, exact
t1, t2 = sp.Rational(3, 10) + sp.Rational(7, 10) * c - sp.Rational(2, 5) * c ** 2, \
         -sp.Rational(1, 5) + sp.Rational(1, 2) * c + sp.Rational(3, 5) * c ** 2
w = [sp.exp(t1), sp.exp(t2), sp.Integer(1)]
Z = sum(w)
p = [wi / Z for wi in w]
xi = [sp.sqrt(pi) for pi in p]
l = [sp.log(pi) for pi in p]
at0 = lambda e: sp.simplify(e.subs(c, 0))
lhs = sum(sp.diff(xi[k], c, 2) ** 2 for k in range(3))
rhs = sp.Rational(1, 4) * sum(p[k] * (sp.diff(l[k], c, 2) + sp.diff(l[k], c) ** 2 / 2) ** 2 for k in range(3))
d1 = sp.N(at0(lhs - rhs), 30)
G = sum(p[k] * sp.diff(l[k], c) ** 2 for k in range(3))
inner = sum(xi[k] * sp.diff(xi[k], c, 2) for k in range(3))
d2 = sp.N(at0(inner + G / 4), 30)
M2_cat = sp.N(at0(lhs), 20)
G_cat = sp.N(at0(G), 20)
print("C1 categorical: ||d2 xi||^2 - (1/4)E[(l''+l'^2/2)^2] =", d1, "| <xi,d2 xi> + G/4 =", d2,
      "| ||d2 xi|| =", sp.sqrt(M2_cat), ">= G/4 =", G_cat / 4)
ok &= abs(d1) < 1e-25 and abs(d2) < 1e-25 and sp.sqrt(M2_cat) >= G_cat / 4

# ---------------------------------------------------------------- C2, C3: Gaussian K=1, exact
m0, m1, m2 = sp.symbols("m0 m1 m2", real=True)
s0 = sp.symbols("s0", positive=True)
s1, s2 = sp.symbols("s1 s2", real=True)


def gauss_half(mean, var):
    return (2 * sp.pi * var) ** sp.Rational(-1, 4) * sp.exp(-(x - mean) ** 2 / (4 * var))


mean_c = m0 + m1 * c + m2 * c ** 2 / 2
xi_loc = gauss_half(mean_c, 1)
d2xi = sp.diff(xi_loc, c, 2).subs(c, 0)
val = sp.simplify(sp.integrate(sp.expand(d2xi ** 2), (x, -sp.oo, sp.oo)))
C2 = sp.simplify(val - (m2 ** 2 / 4 + 3 * m1 ** 4 / 16)) == 0
N1 = sp.simplify(val - (m2 ** 2 / 4 + 1 * m1 ** 4 / 16)) == 0
print("C2 Gaussian location: ||d2 xi||^2 =", sp.expand(val), "| equals m''^2/4 + 3 m'^4/16:", C2)
print("N1 negative control (coefficient 1/16):", N1, "(expected False)")
ok &= bool(C2) and not bool(N1)

var_c = s0 + s1 * c + s2 * c ** 2 / 2
xi_g = gauss_half(mean_c, var_c)
d2xi = sp.diff(xi_g, c, 2).subs(c, 0)
y = sp.symbols("y", real=True)
# substitute x = m0 + sqrt(s0) y to integrate a polynomial against exp(-y^2/2)
expr = sp.simplify((d2xi ** 2).subs(x, m0 + sp.sqrt(s0) * y) * sp.sqrt(s0))
val = sp.simplify(sp.integrate(sp.expand(sp.simplify(expr * sp.exp(y ** 2 / 2))) * sp.exp(-y ** 2 / 2),
                               (y, -sp.oo, sp.oo)))
a_, S_, b_, T_ = m1 / sp.sqrt(s0), s1 / s0, m2 / sp.sqrt(s0), s2 / s0
closed = (sp.Rational(1, 4) * (b_ - S_ * a_) ** 2 + sp.Rational(1, 8) * (T_ - S_ ** 2 + a_ ** 2) ** 2
          + sp.Rational(1, 16) * (a_ ** 2 + S_ ** 2 / 2) ** 2 + sp.Rational(1, 8) * a_ ** 2 * S_ ** 2
          + sp.Rational(1, 4) * S_ ** 2 * a_ ** 2 + sp.Rational(1, 32) * S_ ** 4 + sp.Rational(1, 16) * S_ ** 4)
C3 = sp.simplify(val - closed) == 0
print("C3 Gaussian K=1 mean+variance: direct integral minus closed form =", sp.simplify(val - closed), "->", C3)
ok &= bool(C3)


# ---------------------------------------------------------------- C4: Gaussian K=2, numerical
def closed_form(a, S, b, T):
    I = a @ a + 0.5 * np.trace(S @ S)
    acc = (b - S @ a) @ (b - S @ a) + 0.5 * np.trace(np.linalg.matrix_power(T - S @ S + np.outer(a, a), 2))
    II = I ** 2 / 16 + (a @ a) * np.trace(S @ S) / 8 + (S @ a) @ (S @ a) / 4 \
        + np.trace(S @ S) ** 2 / 32 + np.trace(np.linalg.matrix_power(S, 4)) / 16
    return 0.25 * acc + II, acc, II, I


def whiten(mu1, mu2, Sig, Sig1, Sig2):
    lam, V = np.linalg.eigh(Sig)
    Wm = V @ np.diag(lam ** -0.5) @ V.T
    return Wm @ mu1, Wm @ Sig1 @ Wm, Wm @ mu2, Wm @ Sig2 @ Wm


rng = np.random.default_rng(7)
n = 481
g = np.linspace(-11.0, 11.0, n)
X1, X2 = np.meshgrid(g, g, indexing="ij")
dA = (g[1] - g[0]) ** 2
maxrel = 0.0
for trial in range(3):
    mu0, mu1, mu2 = rng.normal(size=2) * 0.3, rng.normal(size=2), rng.normal(size=2)
    A = rng.normal(size=(2, 2)); Sig0 = A @ A.T + 1.2 * np.eye(2)
    B1 = rng.normal(size=(2, 2)) * 0.6; Sig1 = B1 + B1.T
    B2 = rng.normal(size=(2, 2)) * 0.6; Sig2 = B2 + B2.T

    def xi_at(cv):
        mu = mu0 + mu1 * cv + mu2 * cv ** 2 / 2
        Sg = Sig0 + Sig1 * cv + Sig2 * cv ** 2 / 2
        P = np.linalg.inv(Sg)
        z1, z2 = X1 - mu[0], X2 - mu[1]
        quad = P[0, 0] * z1 * z1 + 2 * P[0, 1] * z1 * z2 + P[1, 1] * z2 * z2
        return (4 * np.pi ** 2 * np.linalg.det(Sg)) ** -0.25 * np.exp(-quad / 4)

    h = 2e-3
    d2 = (-xi_at(2 * h) + 16 * xi_at(h) - 30 * xi_at(0.0) + 16 * xi_at(-h) - xi_at(-2 * h)) / (12 * h * h)
    direct = float(np.sum(d2 ** 2) * dA)
    a, S, b, T = whiten(mu1, mu2, Sig0, Sig1, Sig2)
    cf = closed_form(a, S, b, T)[0]
    rel = abs(direct - cf) / cf
    maxrel = max(maxrel, rel)
    print(f"C4 K=2 trial {trial}: direct quadrature = {direct:.10f}   closed form = {cf:.10f}   rel.diff = {rel:.2e}")
ok &= maxrel < 1e-6

# ---------------------------------------------------------------- C5: exponential families
# Poisson, natural parameter theta(c) = th0 + th1 c + th2 c^2/2; all cumulants equal lambda = exp(th0)
th0, th1, th2 = 0.4, 0.9, -0.7
lam = np.exp(th0)
ks = np.arange(0, 80)
from scipy.special import gammaln


def xi_pois(cv):
    th = th0 + th1 * cv + th2 * cv ** 2 / 2
    return np.exp(0.5 * (ks * th - np.exp(th) - gammaln(ks + 1)))


h = 2e-3
d2 = (-xi_pois(2 * h) + 16 * xi_pois(h) - 30 * xi_pois(0.0) + 16 * xi_pois(-h) - xi_pois(-2 * h)) / (12 * h * h)
direct = float(np.sum(d2 ** 2))
cf = lam * th2 ** 2 / 4 + lam * th2 * th1 ** 2 / 4 + lam * th1 ** 4 / 16 + 3 * lam ** 2 * th1 ** 4 / 16
print(f"C5 Poisson: direct = {direct:.10f}   cumulant formula = {cf:.10f}   rel.diff = {abs(direct - cf) / cf:.2e}")
ok &= abs(direct - cf) / cf < 1e-7

# categorical with natural parameters (t1, t2) from C1: exact cumulants of (1{k=0}, 1{k=1})
p0 = [at0(pi) for pi in p]
stat = [sp.Matrix([1, 0]), sp.Matrix([0, 1]), sp.Matrix([0, 0])]
mean_t = sum((p0[k] * stat[k] for k in range(3)), sp.zeros(2, 1))
thp = sp.Matrix([sp.diff(t1, c).subs(c, 0), sp.diff(t2, c).subs(c, 0)])
thpp = sp.Matrix([sp.diff(t1, c, 2).subs(c, 0), sp.diff(t2, c, 2).subs(c, 0)])
u = [(thp.T * (stat[k] - mean_t))[0] for k in range(3)]     # u = theta'.tau
v = [(thpp.T * (stat[k] - mean_t))[0] for k in range(3)]    # w = theta''.tau
E = lambda f: sum(p0[k] * f[k] for k in range(3))
k2_pp = E([vk ** 2 for vk in v])
k3 = E([v[k] * u[k] ** 2 for k in range(3)])
k2_p = E([uk ** 2 for uk in u])
k4 = E([uk ** 4 for uk in u]) - 3 * k2_p ** 2
cf = k2_pp / 4 + k3 / 4 + k4 / 16 + sp.Rational(3, 16) * k2_p ** 2
d5 = sp.N(at0(lhs) - cf, 30)
print("C5 categorical: direct - cumulant formula =", d5)
ok &= abs(d5) < 1e-25

# ---------------------------------------------------------------- C6: second fundamental form bound
worst = 0.0
for K in (1, 2, 3):
    for _ in range(4000):
        a = rng.normal(size=K) * rng.uniform(0, 2)
        Bm = rng.normal(size=(K, K)) * rng.uniform(0, 2); S = (Bm + Bm.T) / 2
        b = rng.normal(size=K); Cm = rng.normal(size=(K, K)); T = (Cm + Cm.T) / 2
        tot, acc, II, I = closed_form(a, S, b, T)
        if I > 1e-12:
            worst = max(worst, II / I ** 2)
tot, acc, II, I = closed_form(np.zeros(1), np.array([[2.0]]), np.zeros(1), np.array([[4.0]]))
print(f"C6 sup over samples of ||II||^2 / G^2 = {worst:.6f}  (claimed <= 7/16 = {7 / 16:.6f})")
print(f"C6 K=1 pure scale Sigma = exp(2c): ||d2 xi||^2 = {tot:.6f} (expected 7/4), acc = {acc:.3e}, "
      f"||II||^2/G^2 = {II / I ** 2:.6f} (expected equality 0.4375)")
ok &= worst <= 7 / 16 + 1e-12 and abs(II / I ** 2 - 7 / 16) < 1e-12 and abs(tot - 1.75) < 1e-12
print("N2 negative control: is ||II||^2 <= (6/16) G^2 on the scale family?", II <= 6 / 16 * I ** 2, "(expected False)")
ok &= not (II <= 6 / 16 * I ** 2)

print("ALL EXPECTATIONS MET:", bool(ok))
