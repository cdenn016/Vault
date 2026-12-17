r"""R5 check 1: conventions for the half-density (Hellinger) embedding.

Conventions under test
----------------------
xi = sqrt(dq/dnu) in L^2(nu), ||xi|| = 1.
H^2(P,Q) = ||xi_P - xi_Q||^2 = 2 (1 - \int sqrt(p q) dnu), range [0, 2] (no factor 1/2).
Fisher information of a one-parameter family: G = 4 ||d xi/dc||^2.
Relative entropy in nats, D(P||Q) = \int p log(p/q).

Declared expectations (each can fail)
-------------------------------------
E1 (exact, sympy)   H^2(N(m,1), N(0,1)) = 2 (1 - exp(-m^2/8)); at m = 1 this is 0.2350061948...
E2 (exact, sympy)   4 ||d_c xi||^2 = 1 for N(c,1).
E3 (exact, sympy)   D(N(m,1)||N(0,1)) = m^2/2 and H^2 <= m^2/4 <= D for all m (series sign + grid).
E4 (sampled)        H^2 <= min(D(P||Q), D(Q||P)) on 20000 random discrete pairs: 0 violations.
E5 (tightness)      for P = Q(.|A), Q(A^c) = q: D(P||Q)/H^2 -> 1 as q -> 0, so the constant 1 in H^2 <= D is optimal.
NEGATIVE CONTROL N1 the false claim H^2 <= D/2 (the local ratio) must be violated by the pair in E5.
NEGATIVE CONTROL N2 the false convention G = ||d xi||^2 (without the factor 4) must give 1/4, not 1, on N(c,1).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp

x, c, m = sp.symbols("x c m", real=True)


def half_density(mean):
    return (2 * sp.pi) ** sp.Rational(-1, 4) * sp.exp(-(x - mean) ** 2 / 4)


ok = True

# E1
xi_m, xi_0 = half_density(m), half_density(0)
H2 = sp.simplify(sp.integrate((xi_m - xi_0) ** 2, (x, -sp.oo, sp.oo)))
E1 = sp.simplify(H2 - 2 * (1 - sp.exp(-m ** 2 / 8))) == 0
print("E1 H^2(N(m,1),N(0,1)) =", H2, "| matches 2(1-exp(-m^2/8)):", E1,
      "| value at m=1:", sp.N(H2.subs(m, 1), 12))
ok &= bool(E1)

# E2 and N2
xi_c = half_density(c)
norm_dxi_sq = sp.simplify(sp.integrate(sp.diff(xi_c, c) ** 2, (x, -sp.oo, sp.oo)))
print("E2 ||d_c xi||^2 for N(c,1) =", norm_dxi_sq, "| Fisher 4||d xi||^2 =", 4 * norm_dxi_sq,
      "| equals 1:", 4 * norm_dxi_sq == 1)
ok &= (4 * norm_dxi_sq == 1)
print("N2 negative control: convention without factor 4 gives", norm_dxi_sq,
      "-> equals the true Fisher information 1?", norm_dxi_sq == 1, "(expected False)")
ok &= (norm_dxi_sq != 1)

# E3
p_m = xi_m ** 2
p_0 = xi_0 ** 2
KL = sp.simplify(sp.integrate(p_m * sp.log(p_m / p_0), (x, -sp.oo, sp.oo)))
print("E3 D(N(m,1)||N(0,1)) =", KL)
ok &= sp.simplify(KL - m ** 2 / 2) == 0
ms = np.linspace(0.0, 12.0, 2401)
H2n = 2 * (1 - np.exp(-ms ** 2 / 8))
print("E3 max over grid of H^2 - m^2/4 =", float(np.max(H2n - ms ** 2 / 4)),
      "(expected <= 0);  max of m^2/4 - m^2/2 <= 0 trivially")
ok &= bool(np.max(H2n - ms ** 2 / 4) <= 1e-15)

# E4
rng = np.random.default_rng(20261211)
viol = 0
worst = -np.inf
for _ in range(20000):
    n = int(rng.integers(2, 9))
    p = rng.dirichlet(np.ones(n) * rng.uniform(0.2, 3.0))
    q = rng.dirichlet(np.ones(n) * rng.uniform(0.2, 3.0))
    p = np.clip(p, 1e-300, None); p /= p.sum()
    q = np.clip(q, 1e-300, None); q /= q.sum()
    h2 = float(np.sum((np.sqrt(p) - np.sqrt(q)) ** 2))
    d1 = float(np.sum(p * np.log(p / q)))
    d2 = float(np.sum(q * np.log(q / p)))
    gap = h2 - min(d1, d2)
    worst = max(worst, gap)
    if gap > 1e-12:
        viol += 1
print("E4 random discrete pairs: violations of H^2 <= min(D(P||Q),D(Q||P)) =", viol,
      "| max(H^2 - min D) =", worst, "(expected 0 violations)")
ok &= (viol == 0)

# E5 and N1: P = Q(.|A), Q(A^c) = q
print("E5/N1 truncation pair P = Q(.|A), Q(A^c) = q:")
n1_fail_seen = False
last_ratio = None
for qv in [1e-1, 1e-2, 1e-3, 1e-4]:
    D = -np.log1p(-qv)                       # D(P||Q) = -log(1-q)
    h2 = 2 * (1 - np.sqrt(1 - qv))           # H^2 = 2(1 - sqrt(1-q))
    last_ratio = D / h2
    n1 = h2 <= D / 2
    n1_fail_seen |= (not n1)
    print(f"   q={qv:8.1e}  D={D:.10e}  H^2={h2:.10e}  D/H^2={D / h2:.8f}  [H^2<=D: {h2 <= D}]"
          f"  [false claim H^2<=D/2: {n1}]")
ok &= abs(last_ratio - 1) < 1e-4
ok &= n1_fail_seen
print("N1 negative control violated as expected:", n1_fail_seen)

print("ALL EXPECTATIONS MET:", bool(ok))
