"""A1 checks, Sections 5 and 6 of PIFB2: Gibbs rows, envelope identities, record normalizers.

Single thread, float64, finishes in a few seconds. Each block prints a residual or a verdict.
"""
import numpy as np
import sympy as sp
from scipy.stats import multivariate_normal

rng = np.random.default_rng(20261211)
np.set_printoptions(precision=3, suppress=False)


def softmax_row(logpi, E, tau):
    a = logpi - E / tau
    a = a - a.max()
    w = np.exp(a)
    return w / w.sum()


def f_row(beta, E, pi, tau):
    return float(beta @ E + tau * np.sum(beta * np.log(beta / pi)))


def red_row(E, pi, tau):
    return float(-tau * np.log(np.sum(pi * np.exp(-E / tau))))


print("== [5.5] Eq. beta_optimal: f = -tau log Z + tau KL(beta||beta*)")
worst = 0.0
for _ in range(200):
    n = rng.integers(2, 7)
    pi = rng.dirichlet(np.ones(n))
    E = rng.normal(size=n) * 3
    tau = float(rng.uniform(0.2, 3.0))
    beta = rng.dirichlet(np.ones(n))
    bstar = softmax_row(np.log(pi), E, tau)
    lhs = f_row(beta, E, pi, tau)
    rhs = red_row(E, pi, tau) + tau * np.sum(beta * np.log(beta / bstar))
    worst = max(worst, abs(lhs - rhs))
    worst = max(worst, abs(f_row(bstar, E, pi, tau) - red_row(E, pi, tau)))
print("   max |lhs-rhs| over 200 draws:", worst)

print("== [5.7, 6.2] envelope: d(-tau log Z) = sum beta* dE ; prior term -tau sum beta* dlog pi")
n = 5
pi = rng.dirichlet(np.ones(n)); E = rng.normal(size=n); tau = 0.7
dE = rng.normal(size=n); h = 1e-6
fd = (red_row(E + h * dE, pi, tau) - red_row(E - h * dE, pi, tau)) / (2 * h)
bstar = softmax_row(np.log(pi), E, tau)
print("   FD vs sum beta* dE:", fd, float(bstar @ dE), "diff", abs(fd - bstar @ dE))
dlogpi = rng.normal(size=n)
fd = (red_row(E, pi * np.exp(h * dlogpi), tau) - red_row(E, pi * np.exp(-h * dlogpi), tau)) / (2 * h)
print("   FD vs -tau sum beta* dlogpi:", fd, float(-tau * bstar @ dlogpi), "diff", abs(fd + tau * bstar @ dlogpi))

print("== [7.6] Hessian of eliminated row = sum beta* Hess E - Cov_beta*(grad E)/tau")
d = 3
A = [rng.normal(size=(d, d)) for _ in range(n)]
A = [a @ a.T + np.eye(d) for a in A]
c = [rng.normal(size=d) for _ in range(n)]


def Evec(x):
    return np.array([0.5 * (x - c[j]) @ A[j] @ (x - c[j]) for j in range(n)])


def red(x):
    return red_row(Evec(x), pi, tau)


x0 = rng.normal(size=d)
H_fd = np.zeros((d, d)); h = 1e-4
for a in range(d):
    for b in range(d):
        ea = np.eye(d)[a] * h; eb = np.eye(d)[b] * h
        H_fd[a, b] = (red(x0 + ea + eb) - red(x0 + ea - eb) - red(x0 - ea + eb) + red(x0 - ea - eb)) / (4 * h * h)
b0 = softmax_row(np.log(pi), Evec(x0), tau)
g = np.array([A[j] @ (x0 - c[j]) for j in range(n)])
gbar = b0 @ g
cov = sum(b0[j] * np.outer(g[j] - gbar, g[j] - gbar) for j in range(n))
H_formula = sum(b0[j] * A[j] for j in range(n)) - cov / tau
print("   max |H_fd - H_formula|:", np.abs(H_fd - H_formula).max())

print("== surrogate (entropy dropped): d/dx sum beta(x) E(x) = sum beta dE - Cov_beta(E, dE)/tau")


def surr(x):
    Ev = Evec(x)
    return float(softmax_row(np.log(pi), Ev, tau) @ Ev)


h = 1e-6
g_fd = np.array([(surr(x0 + np.eye(d)[a] * h) - surr(x0 - np.eye(d)[a] * h)) / (2 * h) for a in range(d)])
Ev = Evec(x0)
g_env = b0 @ g
g_gap = g_env - (b0 @ (Ev[:, None] * g) - (b0 @ Ev) * (b0 @ g)) / tau
print("   |FD - (envelope form)|:", np.abs(g_fd - g_env).max(), " |FD - (envelope - Cov/tau)|:", np.abs(g_fd - g_gap).max())

print("== [5.5] constant-row value minus conditional-row value >= 0 (Jensen, concave -logsumexp)")
worst = np.inf
for _ in range(200):
    n = rng.integers(2, 6); m = rng.integers(2, 30)
    pi = rng.dirichlet(np.ones(n)); tau = float(rng.uniform(0.2, 3.0))
    w = rng.dirichlet(np.ones(m))
    D = rng.gamma(2.0, 1.0, size=(m, n))
    cond = float(w @ (-np.log(np.exp(-D / tau) @ pi)))
    const = float(-np.log(pi @ np.exp(-(w @ D) / tau)))
    worst = min(worst, const - cond)
print("   min (const - cond) over 200 draws:", worst)
D = np.tile(rng.gamma(2.0, 1.0, size=(1, 4)), (7, 1)) + rng.normal(size=(7, 1)) ** 2
pi = rng.dirichlet(np.ones(4)); w = rng.dirichlet(np.ones(7))
cond = float(w @ (-np.log(np.exp(-D / 0.9) @ pi))); const = float(-np.log(pi @ np.exp(-(w @ D) / 0.9)))
print("   equality case (costs differ by a row-constant only):", const - cond)

print("== [5.4] record density: N(0; A k_i - B k_j, tau Gamma) = c_i exp(-D_ij/tau), c_i=(2 pi tau)^(-d/2)|Gamma|^(-1/2)")
dH, di, dj = 2, 3, 4
A_i = rng.normal(size=(dH, di)); B_ij = rng.normal(size=(dH, dj))
G = rng.normal(size=(dH, dH)); Gam = G @ G.T + np.eye(dH); tau_i = 0.37
ki = rng.normal(size=di); kj = rng.normal(size=dj)
mres = A_i @ ki - B_ij @ kj
pdf = multivariate_normal(mean=mres, cov=tau_i * Gam).pdf(np.zeros(dH))
c_i = (2 * np.pi * tau_i) ** (-dH / 2) * np.linalg.det(Gam) ** (-0.5)
Dij = 0.5 * mres @ np.linalg.solve(Gam, mres)
print("   pdf, c_i exp(-D/tau):", pdf, c_i * np.exp(-Dij / tau_i), "rel diff", abs(pdf / (c_i * np.exp(-Dij / tau_i)) - 1))
hmat = rng.normal(size=(dH, dH)) + 2 * np.eye(dH)
pdf_h = multivariate_normal(mean=hmat @ mres, cov=tau_i * hmat @ Gam @ hmat.T).pdf(np.zeros(dH))
print("   o' = h o: pdf'/pdf =", pdf_h / pdf, " 1/|det h| =", 1 / abs(np.linalg.det(hmat)))

print("== [5.5] row contribution to F_V: KL(beta||pi) - E log l_i = f_i/tau_i - log c_i")
n = 4
pi = rng.dirichlet(np.ones(n)); beta = rng.dirichlet(np.ones(n)); ED = rng.gamma(2.0, 1.0, size=n)
lhs = np.sum(beta * np.log(beta / pi)) - np.sum(beta * (np.log(c_i) - ED / tau_i))
rhs = f_row(beta, ED, pi, tau_i) / tau_i - np.log(c_i)
print("   diff:", abs(lhs - rhs), " (uses tau = tau_i; with another tau the identity fails:",
      abs(lhs - (f_row(beta, ED, pi, 1.0) / 1.0 - np.log(c_i))), ")")

print("== [5.4] Eq. correlated_link_cost against the direct second moment")
S = rng.normal(size=(di + dj, di + dj)); S = S @ S.T + np.eye(di + dj)
mu = rng.normal(size=di + dj)
M = np.hstack([A_i, -B_ij]); Gi = np.linalg.inv(Gam)
direct = (M @ mu) @ Gi @ (M @ mu) + np.trace(Gi @ M @ S @ M.T)
Sii, Sij, Sjj = S[:di, :di], S[:di, di:], S[di:, di:]
formula = (A_i @ mu[:di] - B_ij @ mu[di:]) @ Gi @ (A_i @ mu[:di] - B_ij @ mu[di:]) + np.trace(
    Gi @ (A_i @ Sii @ A_i.T + B_ij @ Sjj @ B_ij.T - A_i @ Sij @ B_ij.T - B_ij @ Sij.T @ A_i.T))
print("   diff:", abs(direct - formula))

print("== [5.6] Eq. mixture_free_energy and Eq. observation_typing_ledger on finite tables")
nk, nj = 5, 3
qi = rng.dirichlet(np.ones(nk)); templ = rng.dirichlet(np.ones(nk), size=nj)
pi = rng.dirichlet(np.ones(nj)); beta = rng.dirichlet(np.ones(nj))
Q = np.outer(beta, qi); P = pi[:, None] * templ
lhs = np.sum(Q * np.log(Q / P))
Ek = np.array([np.sum(qi * np.log(qi / templ[j])) for j in range(nj)])
print("   mixture identity diff:", abs(lhs - (beta @ Ek + np.sum(beta * np.log(beta / pi)))))
zeta = rng.dirichlet(np.ones(12)).reshape(4, 3); p = rng.dirichlet(np.ones(4)); r = rng.dirichlet(np.ones(3))
q = zeta.sum(1); s = zeta.sum(0)
lhs = np.sum(zeta * np.log(zeta / np.outer(p, r)))
rhs = np.sum(q * np.log(q / p)) + np.sum(s * np.log(s / r)) + np.sum(zeta * np.log(zeta / np.outer(q, s)))
print("   ledger identity diff:", abs(lhs - rhs))

print("== [6.1, 6.2] adaptive gain, Gamma normalizer, MAP gain (sympy)")
al, D, b0, c0, K, Qd = sp.symbols('alpha D b_0 c_0 K Q', positive=True)
Eobj = al * D + b0 * al - c0 * sp.log(al)
astar = sp.solve(sp.diff(Eobj, al), al)[0]
print("   alpha* - c0/(b0+D):", sp.simplify(astar - c0 / (b0 + D)))
print("   E* - (c0 + c0 log((b0+D)/c0)):", sp.simplify(sp.expand_log(Eobj.subs(al, astar) - (c0 + c0 * sp.log((b0 + D) / c0)), force=True)))
print("   d alpha*/dD + alpha*^2/c0:", sp.simplify(sp.diff(astar, D) + astar ** 2 / c0))
print("   d(alpha* D)/dD - b0 alpha*^2/c0:", sp.simplify(sp.diff(astar * D, D) - b0 * astar ** 2 / c0))
print("   d(E*)/dD - alpha*:", sp.simplify(sp.diff(Eobj.subs(al, astar), D) - astar))
nlp = b0 * al - c0 * sp.log(al) + sp.loggamma(c0 + 1) - (c0 + 1) * sp.log(b0)
print("   int of Gamma density (c0=5/2, b0=7/3):", sp.N(sp.integrate(sp.exp(-nlp.subs({c0: sp.Rational(5, 2), b0: sp.Rational(7, 3)})), (al, 0, sp.oo))))
print("   d/db0:", sp.simplify(sp.diff(nlp, b0) - (al - (c0 + 1) / b0)), " d/dc0:", sp.simplify(sp.diff(nlp, c0) - (-sp.log(al) + sp.polygamma(0, c0 + 1) - sp.log(b0))))
obj = al * (b0 + Qd / 2) - (c0 + K / 2) * sp.log(al)
print("   MAP gain - (c0+K/2)/(b0+Q/2):", sp.simplify(sp.solve(sp.diff(obj, al), al)[0] - (c0 + K / 2) / (b0 + Qd / 2)))

print("== [6.3] Gaussian-sensor proposition: covariance gradients Lambda_o/2 and (Lambda_o - Sigma^-1)/2")
dk, do = 3, 5
Hs = rng.normal(size=(do, dk)); Rn = rng.normal(size=(do, do)); Rn = Rn @ Rn.T + np.eye(do)
o = rng.normal(size=do); Lam = Hs.T @ np.linalg.solve(Rn, Hs); m_o = np.linalg.solve(Lam, Hs.T @ np.linalg.solve(Rn, o))


def nll(mu, Sig):
    r = o - Hs @ mu
    return 0.5 * (r @ np.linalg.solve(Rn, r) + np.trace(np.linalg.solve(Rn, Hs @ Sig @ Hs.T)))


def kl(mu, Sig):
    return 0.5 * (np.trace(Lam @ Sig) + (mu - m_o) @ Lam @ (mu - m_o) - dk - np.log(np.linalg.det(Lam @ Sig)))


mu = rng.normal(size=dk); Sg = rng.normal(size=(dk, dk)); Sg = Sg @ Sg.T + np.eye(dk)
h = 1e-6
gm = [(f(mu + np.eye(dk)[a] * h, Sg) - f(mu - np.eye(dk)[a] * h, Sg)) / (2 * h) for f in (nll, kl) for a in range(dk)]
print("   mean-gradient difference:", np.abs(np.array(gm[:dk]) - np.array(gm[dk:])).max())
V = rng.normal(size=(dk, dk)); V = V + V.T
dn = (nll(mu, Sg + h * V) - nll(mu, Sg - h * V)) / (2 * h); dkk = (kl(mu, Sg + h * V) - kl(mu, Sg - h * V)) / (2 * h)
print("   directional cov-derivative: nll - tr(Lam V)/2 =", dn - 0.5 * np.trace(Lam @ V),
      " kl - tr((Lam - Sig^-1) V)/2 =", dkk - 0.5 * np.trace((Lam - np.linalg.inv(Sg)) @ V))
