"""A2 checks for pifb2/33_section.tex (conditional representation appendix).
Single thread, finishes in a few seconds."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
import sympy as sp
from scipy.special import lambertw

rng = np.random.default_rng(0)
x = np.linspace(-40.0, 40.0, 400001)
dx = x[1] - x[0]

def npdf(x, m, v):
    return np.exp(-0.5 * (x - m) ** 2 / v) / np.sqrt(2 * np.pi * v)

def kl_grid(q, p):
    mask = q > 1e-300
    return float(np.sum(q[mask] * (np.log(q[mask]) - np.log(p[mask]))) * dx)

print("== 1. Lemma lem:kl_sum_identity (grid quadrature, 1D Gaussians) ==")
for trial in range(3):
    n = 3
    beta = rng.uniform(0.1, 1.5, size=n)
    B = beta.sum()
    p = npdf(x, rng.normal(), rng.uniform(0.5, 2))
    r = [npdf(x, rng.normal(), rng.uniform(0.5, 2)) for _ in range(n)]
    logg = np.log(p) / (1 + B) + sum(b * np.log(rj) for b, rj in zip(beta, r)) / (1 + B)
    Zg = float(np.sum(np.exp(logg)) * dx)
    g = np.exp(logg) / Zg
    q = npdf(x, rng.normal(), rng.uniform(0.5, 2))
    lhs = kl_grid(q, p) + sum(b * kl_grid(q, rj) for b, rj in zip(beta, r))
    rhs = (1 + B) * kl_grid(q, g) - (1 + B) * np.log(Zg)
    val_at_g = kl_grid(g, p) + sum(b * kl_grid(g, rj) for b, rj in zip(beta, r))
    print(f" trial {trial}: lhs-rhs = {lhs - rhs:+.2e}; Z_g = {Zg:.6f} (<=1); "
          f"objective(g) + (1+B) log Z_g = {val_at_g + (1 + B) * np.log(Zg):+.2e}")

print("== 2. Zero-weight template: admissible class of the lemma excludes the minimizer ==")
# p = r_1 = N(0,1), beta_1 = 1; r_2 = Uniform[0,1], beta_2 = 0.  g = N(0,1).
# D_KL(g || r_2) = +inf because g is not absolutely continuous w.r.t. r_2.
mass_outside = 1.0 - (sp.erf(1 / sp.sqrt(2)) / 2)
print(" g = N(0,1) puts mass", sp.N(mass_outside, 6), "outside supp(r_2)=[0,1] -> D_KL(g||r_2)=+inf,")
print(" so g fails 'every D_KL(q||r_j) finite' although beta_2 = 0 and g minimizes the objective.")

print("== 3. Two-agent witness (33_section.tex:120), exact ==")
m1, m2, v1, v2 = sp.symbols("m1 m2 v1 v2", positive=True)
def klg(ma, va, mb, vb):
    return sp.Rational(1, 2) * (va / vb + (ma - mb) ** 2 / vb - 1 + sp.log(vb / va))
E = klg(m1, v1, 0, 1) + klg(m2, v2, 3, sp.Rational(1, 4)) + klg(m1, v1, m2, v2) + klg(m2, v2, m1, v1)
pt = {m1: 2, v1: sp.Rational(1, 2), m2: sp.Rational(8, 3), v2: sp.Rational(1, 3)}
# pool equations
prec1 = sp.Rational(1, 2) * 1 + sp.Rational(1, 2) * 3
mean1 = (sp.Rational(1, 2) * 0 + sp.Rational(1, 2) * 3 * sp.Rational(8, 3)) / prec1
prec2 = sp.Rational(1, 2) * 4 + sp.Rational(1, 2) * 2
mean2 = (sp.Rational(1, 2) * 4 * 3 + sp.Rational(1, 2) * 2 * 2) / prec2
print(" pool response 1: mean", mean1, "var", 1 / prec1, "| pool response 2: mean", mean2, "var", 1 / prec2)
rec1 = sp.diff(klg(m1, v1, 0, 1) + klg(m1, v1, m2, v2), m1).subs(pt)
rec2 = sp.diff(klg(m2, v2, 3, sp.Rational(1, 4)) + klg(m2, v2, m1, v1), m2).subs(pt)
print(" receiver mean derivatives:", rec1, rec2)
print(" full-scalar mean derivatives:", sp.diff(E, m1).subs(pt), sp.diff(E, m2).subs(pt), "(claimed -4/3, 2)")

print("== 4. Slotwise criterion (33_section.tex:118) ==")
t, a, b, c, d = sp.symbols("t a b c d", real=True)
f = sp.Function("f")
fsol = sp.integrate(a * sp.log(t) + b, t)  # f up to constant
second_slot = sp.diff(fsol - t * (a * sp.log(t) + b), t)
print(" d/dt[f - t f'] with f' = a log t + b :", sp.simplify(second_slot), " must equal c/t  => a = c = 0")
fkl = t * sp.log(t) - t + 1
print(" KL generator: f - t f' =", sp.simplify(fkl - t * sp.diff(fkl, t)))

print("== 5. Dual cost: d/d beta_j [-(1+B) log Z_g] = D_KL(g || r_j) ==")
def gauss_pool(pm, pv, rm, rv, beta):
    B = beta.sum()
    prec = (1 / pv + np.sum(beta / rv)) / (1 + B)
    mean = (pm / pv + np.sum(beta * rm / rv)) / (1 + B) / prec
    return mean, 1 / prec
def ebr(pm, pv, rm, rv, beta):
    B = beta.sum()
    p = npdf(x, pm, pv)
    logg = np.log(p) / (1 + B) + sum(bj * np.log(npdf(x, m_, v_)) for bj, m_, v_ in zip(beta, rm, rv)) / (1 + B)
    return -(1 + B) * np.log(np.sum(np.exp(logg)) * dx)
pm, pv = 0.3, 1.2
rm = np.array([1.0, -0.7]); rv = np.array([0.8, 1.9]); beta = np.array([0.6, 0.9])
gm, gv = gauss_pool(pm, pv, rm, rv, beta)
for j in range(2):
    h = 1e-5
    bp = beta.copy(); bp[j] += h
    bm = beta.copy(); bm[j] -= h
    fd = (ebr(pm, pv, rm, rv, bp) - ebr(pm, pv, rm, rv, bm)) / (2 * h)
    klj = 0.5 * (gv / rv[j] + (gm - rm[j]) ** 2 / rv[j] - 1 + np.log(rv[j] / gv))
    print(f" j={j}: finite difference {fd:.8f}  vs  D_KL(g||r_j) {klj:.8f}")

print("== 6. Lemma lem:richness_app: ratio q*/r and the gamma != 1 case ==")
Bv = 1.7; aa = 0.9
ratio = npdf(x, aa / (1 + Bv), 1) / npdf(x, 0, 1)
ok = np.isfinite(ratio) & (ratio > 0)
print(f" q*/r on the grid spans [{ratio[ok].min():.3e}, {ratio[ok].max():.3e}] (all of (0,inf) as x ranges over R)")
gam = 2.0
print(" D = gamma*KL with gamma=2, B=1.7: stationary mean a/(1+gamma B) =", aa / (1 + gam * Bv),
      " vs target a/(1+B) =", aa / (1 + Bv), " (so the stated exponents pin gamma = 1)")

print("== 7. Corollary cor:closure_forces_kl: chi-square generator f=(t-1)^2 is not Gaussian-closed ==")
# stationarity: log(q/p) + 1 + B*2*(q/r - 1) = lam  ->  q = (r/(2B)) W(2B C p / r)
Bc = 1.0; avar = 3.0
p = npdf(x, 0, avar); r = npdf(x, 0, 1)
def qC(C):
    arg = 2 * Bc * C * p / np.maximum(r, 1e-300)
    w = np.where(arg < 1e300, np.real(lambertw(np.minimum(arg, 1e300))), np.log(np.maximum(arg, 1e-300)))
    return r / (2 * Bc) * w
lo, hi = 1e-6, 1e6
for _ in range(200):
    mid = np.sqrt(lo * hi)
    if np.sum(qC(mid)) * dx > 1: hi = mid
    else: lo = mid
q = qC(np.sqrt(lo * hi))
sel = (np.abs(x) < 4)
coef = np.polyfit(x[sel] ** 2, np.log(q[sel]), 1)
resid = np.log(q[sel]) - np.polyval(coef, x[sel] ** 2)
print(f" mass = {np.sum(q) * dx:.6f}; max |log q - best quadratic fit| on |x|<4 = {np.abs(resid).max():.3f} (nonzero => not Gaussian)")
