"""A3 checks for 05b_lie_links.tex and 36b_latent_link_proofs.tex (numpy/sympy, one thread)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import expm, expm_frechet, sqrtm, logm
import sympy as sp

rng = np.random.default_rng(11)
K = 3
def rm(n=K): return rng.normal(size=(n, n))
def spd(n=K):
    A = rm(n); return A @ A.T + n * np.eye(n)

Gf = spd()
Gi = np.linalg.inv(Gf)
def ipG(H1, H2, G=Gf): return np.trace(np.linalg.inv(G) @ H1.T @ G @ H2)
def nG(H, G=Gf): return np.sqrt(ipG(H, H, G))
def star(H, G=Gf): return np.linalg.inv(G) @ H.T @ G

print("== lem:llp_trace_form ==")
H1, H2, H3 = rm(), rm(), rm()
print("(a) submult ok:", nG(H1 @ H2) <= nG(H1) * nG(H2), " ||I||^2 =", ipG(np.eye(K), np.eye(K)))
print("(a) <X,HY> = <H*X,Y>:", abs(ipG(H1, H2 @ H3) - ipG(star(H2) @ H1, H3)), " <X,YH> = <XH*,Y>:", abs(ipG(H1, H3 @ H2) - ipG(H1 @ star(H2), H3)))
b, c = rng.normal(size=K), rng.normal(size=K)
print("(b) rank-one norm:", abs(nG(np.outer(b, c))**2 - (b @ Gf @ b) * (c @ Gi @ c)))
R = rm() + 2 * np.eye(K); Ri = np.linalg.inv(R)
print("(c) ||R^-1 D R||_G' = ||D||_{R^-T G' R^-1}:", abs(nG(Ri @ H1 @ R) - nG(H1, Ri.T @ Gf @ Ri)))

print("== prop:llp_loop_defect ==")
def defect(ws, G=Gf):
    Th = np.eye(K)
    for w in ws: Th = Th @ expm(w)
    return 0.5 * nG(np.eye(K) - Th, G)**2
ws = [0.3 * rm() for _ in range(3)]
h = expm(0.5 * rm()); hi = np.linalg.inv(h)
ws_new = [hi @ w @ h for w in ws]
print("(b) carried metric R^T G R: diff =", abs(defect(ws_new, h.T @ Gf @ h) - defect(ws)))
print("(b) fixed G: new =", defect(ws_new), " old =", defect(ws), " old with R^-T G R^-1 =", defect(ws, hi.T @ Gf @ hi))
worst = -1
for _ in range(2000):
    r = rng.integers(1, 5); sc = rng.uniform(0.01, 0.6)
    ws = [sc * rm() / K for _ in range(r)]
    sig = sum(nG(w) for w in ws)
    if sig > 1: continue
    lhs = abs(defect(ws) - 0.5 * nG(sum(ws))**2)
    first = sig * (np.exp(sig) - 1 - sig) + 0.5 * (np.exp(sig) - 1 - sig)**2
    worst = max(worst, lhs / first, first / (2.3 * sig**3))
print("(c) max(lhs/first bound, first/(23/10 s^3)) over samples (must be <=1):", worst)
print("    e/2+e^2/8 =", np.e / 2 + np.e**2 / 8)

print("== prop:llp_class_function: conjugation S_t ==")
T0 = np.triu(rm(), 1)
for t in (1e-1, 1e-3):
    St = np.diag([t**k for k in range(K)])
    print("  t=%g  ||S^-1 T0 S|| = %.3e" % (t, np.linalg.norm(np.linalg.inv(St) @ T0 @ St)))

print("== prop:llp_generator_prior(a): isometry bound Q = n - tr B ==")
Gh = sqrtm(Gf).real; Ghi = np.linalg.inv(Gh)
Sk = rm(); Sk = Sk - Sk.T
Biso = Ghi @ expm(Sk) @ Gh
print("B^T G B = G:", np.allclose(Biso.T @ Gf @ Biso, Gf), " Q - (n - tr B):", abs(0.5 * nG(np.eye(K) - Biso)**2 - (K - np.trace(Biso))))

print("== lem:llp_exp_derivative ==")
B, T, S = rm(), rm(), rm()
def Lop(B, T): return expm_frechet(B, T, compute_expm=False)
# check integral representation by quadrature
us = (np.arange(4000) + 0.5) / 4000
Lq = sum(expm(u * B) @ T @ expm((1 - u) * B) for u in us) / 4000
print("integral form vs scipy Frechet:", np.abs(Lq - Lop(B, T)).max())
print("(b) <S,L(B,T)> = <L(B^T,S),T>:", abs(np.trace(S.T @ Lop(B, T)) - np.trace(Lop(B.T, S).T @ T)))
print("(b) G-version:", abs(ipG(S, Lop(B, T)) - ipG(Lop(star(B), S), T)))
eps = 1e-3 * rm()
rem = np.linalg.norm(expm(B + eps) - expm(B) - Lop(B, eps), 2)
print("(a) remainder %.3e <= bound %.3e" % (rem, 0.5 * np.linalg.norm(eps, 2)**2 * np.exp(np.linalg.norm(B, 2) + np.linalg.norm(eps, 2))))

print("== eq:latent_link_delta_current (Monte Carlo free: exact moments) ==")
W = spd(); mui, muj = rng.normal(size=K), rng.normal(size=K)
# joint covariance of (k_i,k_j)
C = spd(2 * K); Sii, Sij, Sjj = C[:K, :K], C[:K, K:], C[K:, K:]
Me = expm(0.4 * rm())
# E[W (k_i - M k_j) k_j^T]
EkikjT = np.outer(mui, muj) + Sij; EkjkjT = np.outer(muj, muj) + Sjj
J_exact = W @ (EkikjT - Me @ EkjkjT)
J_paper = W @ (np.outer(mui - Me @ muj, muj) + Sij - Me @ Sjj)
print("J_e paper vs direct:", np.abs(J_exact - J_paper).max())
# gradient of E[energy] in omega (gl(K), Frobenius) vs L(B^T, J)
def Eenergy(Bm):
    M = expm(Bm)
    m = mui - M @ muj
    cov = Sii - Sij @ M.T - M @ Sij.T + M @ Sjj @ M.T
    return 0.5 * (m @ W @ m + np.trace(W @ cov))
B0 = 0.4 * rm(); hfd = 1e-6
grad_fd = np.zeros((K, K))
for a in range(K):
    for b_ in range(K):
        E_ = np.zeros((K, K)); E_[a, b_] = 1
        grad_fd[a, b_] = (Eenergy(B0 + hfd * E_) - Eenergy(B0 - hfd * E_)) / (2 * hfd)
M0 = expm(B0)
J0 = W @ (np.outer(mui - M0 @ muj, muj) + Sij - M0 @ Sjj)
print("-grad E[energy] vs L(B^T,J_e):", np.abs(-grad_fd - Lop(B0.T, J0)).max())

print("== prop:llp_linearized: gradient -j and Hessian K-part + N0 for one record (Frobenius metric on gl) ==")
Sig_i = spd()
def EE(Bm):
    M = expm(Bm); m = mui - M @ muj
    return 0.5 * (m @ W @ m + np.trace(W @ Sig_i) + np.trace(W @ M @ Sjj @ M.T))
Ja = W @ (np.outer(mui - muj, muj) - Sjj)
Mj = Sjj + np.outer(muj, muj)
Om = rm()
t = 1e-3
d1 = (EE(t * Om) - EE(-t * Om)) / (2 * t)
d2 = (EE(t * Om) - 2 * EE(0 * Om) + EE(-t * Om)) / t**2
print("first-order: fd %.8f vs -tr(J^T Om) %.8f" % (d1, -np.trace(Ja.T @ Om)))
print("second-order: fd %.6f vs tr(W Om M Om^T) - tr(J^T Om^2) %.6f" % (d2, np.trace(W @ Om @ Mj @ Om.T) - np.trace(Ja.T @ Om @ Om)))

print("== prop:llp_inertia(b): time-like defect gradients (gl(K) with <,>_G, pr = id) ==")
def U_tl(wp, w): return 0.5 * nG(expm(-wp) @ expm(w) - np.eye(K))**2
w, wp = 0.5 * rm(), 0.5 * rm()
Th = expm(-wp) @ expm(w)
g_w = Lop(star(w), star(expm(-wp)) @ (Th - np.eye(K)))
g_wp = -Lop(-star(wp), (Th - np.eye(K)) @ star(expm(w)))
dw = rm(); hfd = 1e-6
fd_w = (U_tl(wp, w + hfd * dw) - U_tl(wp, w - hfd * dw)) / (2 * hfd)
fd_wp = (U_tl(wp + hfd * dw, w) - U_tl(wp - hfd * dw, w)) / (2 * hfd)
print("d/dw: fd %.8f vs <g_w,dw>_G %.8f" % (fd_w, ipG(g_w, dw)))
print("d/dw': fd %.8f vs <g_w',dw>_G %.8f" % (fd_wp, ipG(g_wp, dw)))
dd = 1e-4 * rm()
print("increment tensor: U(w+d,w)=%.6e vs 0.5||L(-w,d)e^w||^2=%.6e" % (U_tl(w + dd, w), 0.5 * nG(Lop(-w, dd) @ expm(w))**2))

print("== prop:llp_history_prior(b): scalar backward normalizer ==")
om, m, x = sp.symbols('omega m x', real=True)
m = sp.Symbol('m', positive=True)
Z0 = sp.integrate(sp.exp(-m * (x - om)**2 / 2) * sp.exp(-x**2 / 2) / sp.sqrt(2 * sp.pi), (x, -sp.oo, sp.oo))
print("Z0 - (1+m)^(-1/2) exp(-m w^2/(2(1+m))) =", sp.simplify(Z0 - (1 + m)**sp.Rational(-1, 2) * sp.exp(-m * om**2 / (2 * (1 + m)))))

print("== prop:llp_nongaussian_marginal ==")
t_ = sp.Symbol('t'); mgf = lambda s: sp.exp(sp.Rational(s**2, 2))
Ek2 = 1 + mgf(2); Ek4 = 3 * (1 + 2 * mgf(2) + mgf(4))
print("E k^2 =", Ek2, " E k^4 =", Ek4, " excess E k^4 - 3 (E k^2)^2 =", sp.simplify(Ek4 - 3 * Ek2**2))

print("== prop:llp_flow(d): BLR step = natural-parameter Euler step (full family, d=3) ==")
d = 3
Q = spd(d); bq = rng.normal(size=d)   # quadratic integrand i = 0.5 w^T Q w - b^T w + quartic to make it non-trivial
c4 = 0.05
mu = rng.normal(size=d); Lam = spd(d); S = np.linalg.inv(Lam)
# i(w) = 0.5 w^T Q w - b^T w + c4 * sum w_k^4 ; E grad, E Hess under N(mu,S) in closed form
Egrad = Q @ mu - bq + c4 * 4 * (mu**3 + 3 * mu * np.diag(S))
EHess = Q + c4 * 12 * np.diag(mu**2 + np.diag(S))
def Fval(mu_, S_):
    # E i + 0.5 log det Lam  (up to const)
    Ei = 0.5 * (mu_ @ Q @ mu_ + np.trace(Q @ S_)) - bq @ mu_ + c4 * np.sum(mu_**4 + 6 * mu_**2 * np.diag(S_) + 3 * np.diag(S_)**2)
    return Ei - 0.5 * np.log(np.linalg.det(S_))
# gradient wrt expectation params (m1=mu, m2=S+mu mu^T) by finite differences
def F_of_m(m1, m2): return Fval(m1, m2 - np.outer(m1, m1))
m1 = mu.copy(); m2 = S + np.outer(mu, mu); hfd = 1e-6
g1 = np.array([(F_of_m(m1 + hfd * e, m2) - F_of_m(m1 - hfd * e, m2)) / (2 * hfd) for e in np.eye(d)])
g2 = np.zeros((d, d))
for a in range(d):
    for b_ in range(d):
        E_ = np.zeros((d, d)); E_[a, b_] += 0.5; E_[b_, a] += 0.5   # symmetric direction
        g2[a, b_] = (F_of_m(m1, m2 + hfd * E_) - F_of_m(m1, m2 - hfd * E_)) / (2 * hfd)
dt = 0.3
th1 = Lam @ mu - dt * g1; th2 = -0.5 * Lam - dt * g2
Lam_nat = -2 * th2; mu_nat = np.linalg.solve(Lam_nat, th1)
Lam_blr = (1 - dt) * Lam + dt * EHess; mu_blr = mu - dt * np.linalg.solve(Lam_blr, Egrad)
print("Lambda' diff:", np.abs(Lam_nat - Lam_blr).max(), " mu' diff:", np.abs(mu_nat - mu_blr).max())

print("== prop:llp_coarse ==")
E = lambda a, b_: np.eye(K)[:, [a]] @ np.eye(K)[[b_], :]
J = E(1, 0) - E(0, 1)
D = expm(np.pi * J) @ expm(np.diag([0.0] + [np.log(k) for k in range(2, K + 1)]))
print("exp(pi J) exp(diag(0,log2,..)) =", np.round(np.diag(D), 10), " offdiag max", np.abs(D - np.diag(np.diag(D))).max())
x1, x2 = 0.1 * rm(), 0.1 * rm()
br = lambda a, b_: a @ b_ - b_ @ a
bch3 = x1 + x2 + 0.5 * br(x1, x2) + (br(x1, br(x1, x2)) + br(x2, br(x2, x1))) / 12
print("BCH to third order residual (should be O(s^4)=~%.1e): %.3e" % ((np.linalg.norm(x1, 2) + np.linalg.norm(x2, 2))**4, np.linalg.norm(logm(expm(x1) @ expm(x2)) - bch3, 2)))
# kappa_4(E12) with G=I and unit precisions by exact Gaussian moments
ups = E(0, 1)
# <ups,[ups,zeta]> = zeta_22 - zeta_11 -> variance 2
coef = np.zeros((K, K))
for a in range(K):
    for b_ in range(K):
        coef[a, b_] = np.trace(ups.T @ br(ups, E(a, b_)))
print("var <E12,[E12,zeta]> =", np.sum(coef**2), " => kappa_4(E12) =", 3 * np.sum(coef**2) * 2)
u1 = E(0, 0) + E(0, 1); u2 = E(0, 0) + 2 * E(0, 1)
print("kappa_3(E11+E12) =", np.trace(u1.T @ br(u1, u2)))
print("-log(2-e^{1/2}) =", -np.log(2 - np.exp(0.5)), " < pi/2 =", np.pi / 2)

print("== prop:llp_induced(c) ==")
s = sp.Symbol('s', positive=True); k1, k2 = sp.symbols('k1 k2', real=True)
val = sp.integrate(sp.integrate(sp.exp(-(k1**2 + k2**2) / 2 + sp.Rational(1, 2) * k1 * k2), (k1, -sp.oo, sp.oo)), (k2, -sp.oo, sp.oo)) / (2 * sp.pi)
print("Z at s=1/2:", sp.simplify(val), " formula (1-s^2)^(-1/2):", (1 - sp.Rational(1, 4))**sp.Rational(-1, 2))

print("== 19: FRW Ricci scalar for gamma=-dt^2+a(t)^2 dx^2 ==")
tt, xx, yy, zz = sp.symbols('t x y z'); a = sp.Function('a')(tt)
co = [tt, xx, yy, zz]; g = sp.diag(-1, a**2, a**2, a**2); ginv = g.inv()
Gam = [[[sum(ginv[r, l] * (sp.diff(g[l, m_], co[n]) + sp.diff(g[l, n], co[m_]) - sp.diff(g[m_, n], co[l])) for l in range(4)) / 2 for n in range(4)] for m_ in range(4)] for r in range(4)]
def Riem(r, s_, m_, n): return sp.diff(Gam[r][n][s_], co[m_]) - sp.diff(Gam[r][m_][s_], co[n]) + sum(Gam[r][m_][l] * Gam[l][n][s_] - Gam[r][n][l] * Gam[l][m_][s_] for l in range(4))
Ric = sp.Matrix(4, 4, lambda s_, n: sum(Riem(r, s_, r, n) for r in range(4)))
Rs = sp.simplify(sum(ginv[i, j] * Ric[i, j] for i in range(4) for j in range(4)))
print("Gamma^0_11 =", sp.simplify(Gam[0][1][1]), " Gamma^1_01 =", sp.simplify(Gam[1][0][1]))
print("R - 6(a''/a + (a'/a)^2) =", sp.simplify(Rs - 6 * (sp.diff(a, tt, 2) / a + (sp.diff(a, tt) / a)**2)))
