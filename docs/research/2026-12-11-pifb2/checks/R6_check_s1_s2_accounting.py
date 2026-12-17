r"""R6 check S1/S2: exact information accounting for the chain I -> M -> O.

Three-variable law: I ~ w, M | I=i ~ s_i, O | M=m ~ K(m, .).

Identities under test (all in nats):
  (A) I(M;O) = I(I;O) + I(M;O|I)                    [chain rule + I(I;O|M)=0]
  (B) I(I;M) = I(I;O) + I(I;M|O)                    [chain rule + I(I;O|M)=0]
  (C) I(I;O) <= eta_KL(K) I(I;M),  eta_KL(BSC_eta) = (1-2 eta)^2
  (D) binary closed forms with h(p) = binary entropy
  (E) Gaussian location closed forms and bounds
  (F) W = -1/2 log det(I - G^{-1} J) for the linear-Gaussian record kernel

Expected outcome declared before running: every PASS line passes; every
NEGATIVE CONTROL line reports that the planted error was detected.
Single thread, exact finite enumeration plus small quadratures.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import math
import numpy as np
import sympy as sp
from scipy import integrate

TOL = 1e-11
results = []


def report(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def xlogx_ratio(p: float, q: float) -> float:
    if p == 0.0:
        return 0.0
    if q == 0.0:
        return math.inf
    return p * math.log(p / q)


def mi2(P: np.ndarray) -> float:
    r"""Mutual information of a 2-D joint table P[a,b]."""
    pa = P.sum(1)
    pb = P.sum(0)
    tot = 0.0
    for a in range(P.shape[0]):
        for b in range(P.shape[1]):
            tot += xlogx_ratio(P[a, b], pa[a] * pb[b])
    return tot


def joint(w: np.ndarray, S: np.ndarray, K: np.ndarray) -> np.ndarray:
    r"""P[i,m,o] = w_i s_i(m) K(m,o).  Shapes: w (n,), S (n,|M|), K (|M|,|O|)."""
    return w[:, None, None] * S[:, :, None] * K[None, :, :]


def atoms(P: np.ndarray) -> dict:
    r"""All information quantities of the three-variable table P[i,m,o]."""
    n = P.shape[0]
    w = P.sum((1, 2))
    I_MO = mi2(P.sum(0))
    I_IO = mi2(P.sum(1))
    I_IM = mi2(P.sum(2))
    I_MO_given_I = sum(w[i] * mi2(P[i] / w[i]) for i in range(n) if w[i] > 0)
    po = P.sum((0, 1))
    I_IM_given_O = sum(po[o] * mi2(P[:, :, o] / po[o]) for o in range(P.shape[2]) if po[o] > 0)
    pm = P.sum((0, 2))
    I_IO_given_M = sum(pm[m] * mi2(P[:, m, :] / pm[m]) for m in range(P.shape[1]) if pm[m] > 0)
    return dict(I_MO=I_MO, L=I_IO, I_IM=I_IM, W=I_MO_given_I, C=I_IM_given_O, I_IO_given_M=I_IO_given_M)


def h(p: float) -> float:
    r"""Binary entropy in nats."""
    return -sum(x * math.log(x) for x in (p, 1.0 - p) if x > 0.0)


def d_bin(a: float, b: float) -> float:
    r"""Binary relative entropy d(a||b) in nats."""
    return xlogx_ratio(a, b) + xlogx_ratio(1.0 - a, 1.0 - b)


def bsc(eta: float) -> np.ndarray:
    return np.array([[1.0 - eta, eta], [eta, 1.0 - eta]])


def ber_rows(a: np.ndarray) -> np.ndarray:
    r"""Rows s_i = (P(M=0), P(M=1)) = (1/2 - a_i, 1/2 + a_i)."""
    return np.stack([0.5 - a, 0.5 + a], axis=1)


print("=== Part 1: binary channel example, exact enumeration ===")
points = [
    ("generic", np.array([0.5, 0.3, 0.2]), np.array([0.1, -0.2, 0.3])),
    ("equal members", np.array([0.5, 0.3, 0.2]), np.array([0.2, 0.2, 0.2])),
    ("certain members (edge a=+-1/2)", np.array([0.25, 0.25, 0.5]), np.array([0.5, -0.5, 0.0])),
    ("two members", np.array([0.5, 0.5]), np.array([0.25, -0.25])),
]
etas = [0.0, 0.1, 0.3, 0.5, 1.0]
for label, w, a in points:
    for eta in etas:
        lam = 1.0 - 2.0 * eta
        P = joint(w, ber_rows(a), bsc(eta))
        A = atoms(P)
        abar = float(w @ a)
        # closed forms; record O=1 has probability 1/2 + lam a
        L_cf = h(0.5 + lam * abar) - sum(w[i] * h(0.5 + lam * a[i]) for i in range(len(w)))
        W_cf = sum(w[i] * (h(0.5 + lam * a[i]) - h(eta)) for i in range(len(w)))
        IM_cf = h(0.5 + abar) - sum(w[i] * h(0.5 + a[i]) for i in range(len(w)))
        MO_cf = h(0.5 + lam * abar) - h(eta)
        okA = abs(A["I_MO"] - A["L"] - A["W"]) < TOL
        okB = abs(A["I_IM"] - A["L"] - A["C"]) < TOL and abs(A["I_IO_given_M"]) < TOL
        okD = (abs(A["L"] - L_cf) < TOL and abs(A["W"] - W_cf) < TOL
               and abs(A["I_IM"] - IM_cf) < TOL and abs(A["I_MO"] - MO_cf) < TOL)
        okC = A["L"] <= lam ** 2 * A["I_IM"] + TOL and A["L"] <= A["I_IM"] + TOL
        HM = sum(w[i] * h(0.5 + a[i]) for i in range(len(w)))
        okW = A["W"] <= lam ** 2 * HM + TOL and A["I_MO"] <= lam ** 2 * h(0.5 + abar) + TOL
        report(f"{label:32s} eta={eta:3.1f}", okA and okB and okC and okD and okW,
               f"L={A['L']:.6f} W={A['W']:.6f} C={A['C']:.6f} I(I;M)={A['I_IM']:.6f} lam^2={lam**2:.2f}")

print("\n=== Part 2: erasure versus informative agreement (binary) ===")
w, a = points[0][1], points[0][2]
A_er = atoms(joint(w, ber_rows(a), bsc(0.5)))
report("erasure eta=1/2: L=W=I(M;O)=0 and C=I(I;M)>0",
       A_er["L"] < TOL and A_er["W"] < TOL and A_er["I_MO"] < TOL and abs(A_er["C"] - A_er["I_IM"]) < TOL and A_er["C"] > 1e-3,
       f"C={A_er['C']:.6f}")
A_ag = atoms(joint(points[1][1], ber_rows(points[1][2]), bsc(0.1)))
report("equal members, eta=0.1: L=0, C=0, W>0", A_ag["L"] < TOL and A_ag["C"] < TOL and A_ag["W"] > 0.1,
       f"W={A_ag['W']:.6f}")
A_ct = atoms(joint(np.array([0.5, 0.5]), ber_rows(np.array([0.5, 0.5])), bsc(0.0)))
report("agreeing CERTAIN members, noiseless kernel: W=0 although K is injective (criterion is relative to s_i)",
       A_ct["W"] < TOL and A_ct["L"] < TOL, f"W={A_ct['W']:.2e}")
# small-lambda asymptotics: both atoms vanish at the common rate lam^2
var_a = float(w @ a ** 2 - (w @ a) ** 2)
lead_L = 2.0 * var_a
lead_W = 2.0 * (0.25 - float(w @ a ** 2))
for eta in (0.45, 0.495, 0.4995):
    lam = 1 - 2 * eta
    A = atoms(joint(w, ber_rows(a), bsc(eta)))
    print(f"    eta={eta}: L/lam^2={A['L']/lam**2:.6f} (limit {lead_L:.6f}), W/lam^2={A['W']/lam**2:.6f} (limit {lead_W:.6f}),"
          f" identity share L/(L+W)={A['L']/(A['L']+A['W']):.6f} (limit {var_a/(0.25-float(w@a)**2):.6f})")
lam = 1 - 2 * 0.4995
A = atoms(joint(w, ber_rows(a), bsc(0.4995)))
report("small-lambda rates: L ~ 2 lam^2 Var_w(a), W ~ 2 lam^2 (1/4 - sum w a^2)",
       abs(A["L"] / lam ** 2 - lead_L) < 1e-4 and abs(A["W"] / lam ** 2 - lead_W) < 1e-4)
report("identity share has a finite nonzero limit under erasure (a ratio alone cannot detect erasure)",
       abs(A["L"] / (A["L"] + A["W"]) - var_a / (0.25 - float(w @ a) ** 2)) < 1e-4)

print("\n=== Part 3: contraction coefficient of the binary symmetric kernel ===")
grid = np.linspace(0.0, 1.0, 201)
for eta in (0.0, 0.1, 0.3, 0.45, 0.5):
    lam = 1 - 2 * eta
    worst = 0.0
    viol = 0
    for x in grid:
        for y in grid[1:-1]:
            if abs(x - y) < 1e-12:
                continue
            den = d_bin(x, y)
            num = d_bin(eta + lam * x, eta + lam * y)
            r = num / den
            worst = max(worst, r)
            if r > lam ** 2 + 1e-12:
                viol += 1
    # supremum approached at x -> y = 1/2
    near = d_bin(eta + lam * 0.501, eta + lam * 0.5) / d_bin(0.501, 0.5)
    report(f"eta={eta}: sup ratio <= lam^2 and approached near 1/2", viol == 0 and abs(near - lam ** 2) < 1e-5,
           f"grid sup={worst:.8f} lam^2={lam**2:.8f} near-1/2 ratio={near:.8f}")
# integral representation d(a||b) = int_0^1 (1-t) (a-b)^2 / (b_t (1-b_t)) dt, b_t = b + t (a-b)
ok = True
for (x, y) in [(0.9, 0.2), (0.3, 0.6), (1.0, 0.4), (0.0, 0.7)]:
    val, _ = integrate.quad(lambda t: (1 - t) * (x - y) ** 2 / ((y + t * (x - y)) * (1 - y - t * (x - y))), 0, 1)
    ok = ok and abs(val - d_bin(x, y)) < 1e-8
report("Taylor integral representation of binary relative entropy", ok)
# chi-square contraction of BSC: ratio = lam^2 b(1-b)/(b'(1-b')) <= lam^2 with equality at b=1/2
ok = True
for eta in (0.1, 0.3):
    lam = 1 - 2 * eta
    for b in (0.1, 0.5, 0.8):
        bp = eta + lam * b
        r = lam ** 2 * b * (1 - b) / (bp * (1 - bp))
        ok = ok and r <= lam ** 2 + 1e-15 and (abs(b - 0.5) > 1e-12 or abs(r - lam ** 2) < 1e-15)
report("chi-square contraction ratio of BSC equals lam^2 exactly at b=1/2 and is smaller elsewhere", ok)

print("\n=== Part 4: general finite kernels (random instances, seeds 0..4) ===")
for seed in range(5):
    rng = np.random.default_rng(seed)
    n, nm, no = 3, 4, 3
    w = rng.dirichlet(np.ones(n))
    S = rng.dirichlet(np.ones(nm), size=n)
    K = rng.dirichlet(np.ones(no), size=nm)
    A = atoms(joint(w, S, K))
    ok = (abs(A["I_MO"] - A["L"] - A["W"]) < TOL and abs(A["I_IM"] - A["L"] - A["C"]) < TOL
          and abs(A["I_IO_given_M"]) < TOL and A["L"] <= A["I_IM"] + TOL)
    report(f"seed {seed}: (A),(B), I(I;O|M)=0, DPI", ok, f"L={A['L']:.5f} W={A['W']:.5f} C={A['C']:.5f}")

print("\n=== Part 5: negative controls (planted errors must be detected) ===")
w, a, eta = points[0][1], points[0][2], 0.1
lam = 1 - 2 * eta
A = atoms(joint(w, ber_rows(a), bsc(eta)))
W_wrong = sum(w[i] * (h(0.5 + lam * a[i]) - h(2 * eta * (1 - eta))) for i in range(len(w)))
report("NEGATIVE CONTROL planted closed form W with h(2 eta (1-eta)) is rejected", abs(A["W"] - W_wrong) > 1e-3,
       f"brute={A['W']:.6f} planted={W_wrong:.6f}")
ratio = d_bin(eta + lam * 0.51, eta + lam * 0.5) / d_bin(0.51, 0.5)
report("NEGATIVE CONTROL planted coefficient lam^2/2 is violated on the grid", ratio > lam ** 2 / 2 + 1e-3,
       f"ratio={ratio:.6f} planted bound={lam**2/2:.6f}")
ratio_tv = abs(lam)
report("NEGATIVE CONTROL eta_KL is not the Dobrushin coefficient |lam| (strictly smaller for 0<|lam|<1)",
       lam ** 2 < ratio_tv - 1e-3, f"lam^2={lam**2:.4f} |lam|={ratio_tv:.4f}")
# non-Markov joint: record depends on the member label directly
rng = np.random.default_rng(7)
P_bad = np.zeros((2, 2, 2))
for i in range(2):
    for m in range(2):
        P_bad[i, m] = 0.5 * ber_rows(np.array([0.1, -0.2]))[i, m] * bsc(0.1 + 0.3 * i)[m]
Ab = atoms(P_bad)
report("NEGATIVE CONTROL member-dependent kernel breaks identity (A) by exactly I(I;O|M)>0",
       abs(Ab["I_MO"] - Ab["L"] - Ab["W"]) > 1e-3 and abs(Ab["I_MO"] + Ab["I_IO_given_M"] - Ab["L"] - Ab["W"]) < TOL,
       f"defect={Ab['L']+Ab['W']-Ab['I_MO']:.6f} I(I;O|M)={Ab['I_IO_given_M']:.6f}")

print("\n=== Part 6: Gaussian location example ===")
g, sig, nu, tau = sp.symbols("g sigma nu tau", positive=True)
lhs = (1 + g**2 * tau**2 / (g**2 * sig**2 + nu**2)) * (1 + g**2 * sig**2 / nu**2)
rhs = 1 + g**2 * (sig**2 + tau**2) / nu**2
report("sympy: Gaussian-population identity exp(2L) exp(2W) = exp(2 I(M;O))", sp.simplify(lhs - rhs) == 0)
C_expr = sp.Rational(1, 2) * sp.log((1 + tau**2 / sig**2) / (1 + g**2 * tau**2 / (g**2 * sig**2 + nu**2)))
report("sympy: concealment C -> I(I;M) as g -> 0", sp.simplify(sp.limit(C_expr, g, 0) - sp.Rational(1, 2) * sp.log(1 + tau**2 / sig**2)) == 0)


def gauss_pdf(x: float, mu: float, var: float) -> float:
    return math.exp(-(x - mu) ** 2 / (2 * var)) / math.sqrt(2 * math.pi * var)


def mixture_leakage(wv: np.ndarray, means: np.ndarray, var: float) -> float:
    r"""I(I;O) = h(mixture) - h(component) for equal-variance Gaussian components, by quadrature."""
    lo, hi = means.min() - 12 * math.sqrt(var), means.max() + 12 * math.sqrt(var)

    def integrand(x: float) -> float:
        p = sum(wv[i] * gauss_pdf(x, means[i], var) for i in range(len(wv)))
        return -p * math.log(p) if p > 1e-300 else 0.0

    hmix, _ = integrate.quad(integrand, lo, hi, limit=400, points=list(means))
    return hmix - 0.5 * math.log(2 * math.pi * math.e * var)


gauss_points = [
    ("generic", np.array([0.5, 0.3, 0.2]), np.array([0.0, 1.0, -1.5]), 1.0, 0.8, 0.5),
    ("two members", np.array([0.5, 0.5]), np.array([1.0, -1.0]), 1.0, 1.0, 1.0),
    ("equal members", np.array([0.5, 0.3, 0.2]), np.array([0.7, 0.7, 0.7]), 1.0, 0.8, 0.5),
    ("near erasure g=1e-3", np.array([0.5, 0.3, 0.2]), np.array([0.0, 1.0, -1.5]), 1e-3, 0.8, 0.5),
    ("erasure g=0", np.array([0.5, 0.3, 0.2]), np.array([0.0, 1.0, -1.5]), 0.0, 0.8, 0.5),
]
for label, wv, mu, gv, sv, nv in gauss_points:
    v = gv**2 * sv**2 + nv**2
    W = 0.5 * math.log(v / nv**2)
    L = mixture_leakage(wv, gv * mu, v)
    varmu = float(wv @ mu**2 - (wv @ mu) ** 2)
    ub_maxent = 0.5 * math.log(1 + gv**2 * varmu / v)
    D = gv**2 * (mu[:, None] - mu[None, :]) ** 2 / (2 * v)
    ub_pair = float(wv @ D @ wv)
    ub_lse = float(-(wv * np.log(np.exp(-D) @ wv)).sum())
    lb_bd = float(-(wv * np.log(np.exp(-D / 4) @ wv)).sum())
    ok = (lb_bd - 1e-9 <= L <= min(ub_maxent, ub_lse) + 1e-9 and ub_lse <= ub_pair + 1e-12
          and abs(ub_pair - gv**2 * varmu / v) < 1e-12)
    report(f"{label:22s}", ok,
           f"W={W:.6f} L={L:.6f} in [{lb_bd:.6f}, min(maxent {ub_maxent:.6f}, lse {ub_lse:.6f})] pairwise={ub_pair:.6f}")
    if label == "equal members":
        report("   equal means: L=0 and W>0", abs(L) < 1e-9 and W > 0.1)
    if label == "erasure g=0":
        report("   g=0: L=W=0", abs(L) < 1e-9 and abs(W) < 1e-15)
# within-member W by direct quadrature of I(M;O) for one parameter point
gv, sv, nv = 1.3, 0.7, 0.9


def joint_integrand(o: float, m: float) -> float:
    pm = gauss_pdf(m, 0.0, sv**2)
    pom = gauss_pdf(o, gv * m, nv**2)
    po = gauss_pdf(o, 0.0, gv**2 * sv**2 + nv**2)
    val = pm * pom
    return val * math.log(pom / po) if val > 1e-300 else 0.0


num, _ = integrate.dblquad(joint_integrand, -6 * sv, 6 * sv, lambda m: gv * m - 8 * nv, lambda m: gv * m + 8 * nv,
                           epsabs=1e-9, epsrel=1e-9)
report("quadrature: W = 1/2 log(1 + g^2 sigma^2/nu^2)", abs(num - 0.5 * math.log(1 + gv**2 * sv**2 / nv**2)) < 1e-6,
       f"quad={num:.8f} closed={0.5*math.log(1+gv**2*sv**2/nv**2):.8f}")

print("\n=== Part 7: W = -1/2 log det(I - G^{-1} J), linear-Gaussian kernel, location family ===")
for seed in range(3):
    rng = np.random.default_rng(100 + seed)
    d, r = 4, 3
    Am = rng.normal(size=(r, d))
    if seed == 2:
        Am[:, 0] = 0.0  # one erased model direction
    B = rng.normal(size=(d, d)); Sigma = B @ B.T + 0.5 * np.eye(d)
    Cn = rng.normal(size=(r, r)); N = Cn @ Cn.T + 0.3 * np.eye(r)
    G = np.linalg.inv(Sigma)                      # Fisher tensor of theta -> N(mu+theta, Sigma)
    V = Am @ Sigma @ Am.T + N                     # record covariance
    J = Am.T @ np.linalg.inv(V) @ Am              # Fisher tensor of theta -> N(A(mu+theta), V)
    W_direct = 0.5 * (np.linalg.slogdet(V)[1] - np.linalg.slogdet(N)[1])
    evals = np.sort(np.linalg.eigvals(Sigma @ J).real)
    W_pencil = -0.5 * np.sum(np.log(1 - evals))
    ok = abs(W_direct - W_pencil) < 1e-9 and evals.min() > -1e-10 and evals.max() < 1 and (d - r) <= np.sum(evals < 1e-10)
    report(f"seed {100+seed}: pencil eigenvalues in [0,1), {int(np.sum(evals<1e-10))} null direction(s)", ok,
           f"W={W_direct:.8f} pencil={W_pencil:.8f} eig={np.round(evals,4)}")
# planted error: using 1 - lambda replaced by 1 + lambda
W_bad = 0.5 * np.sum(np.log(1 + evals))
report("NEGATIVE CONTROL planted formula +1/2 sum log(1+lambda) is rejected", abs(W_bad - W_direct) > 1e-3)

print(f"\nSUMMARY: {sum(results)} of {len(results)} checks passed")
