r"""Checks for the shared-parent (cultural) reading of the probit committee in multi_agent_mlp_vfe.tex, Section 3.

Statements (reference coordinates; h_a = 1[w_a.X + b_a + tau_a eta_a > 0] (u_a.X + d_a), Y = X + b_2 + sum_a h_a v_a + noise):
 (Blocks A to C use the probit gate; block G repeats them for responses of another kind, since the statements hold for
 any response kernel h | X with finite second moments.)
 A  E[Y | O] depends on the law of the effect vectors only through their means vbar_a.
 B  Cov(Y | O) = C^+(vbar) + sum_ab E[h_a h_b | O] Upsilon_ab, Upsilon_ab = Cov(v_a, v_b).
 C  Two tokens that share the effect vectors have Cov(Y_i, Y_j | O) = sum_ab E[h_a|O_i] E[h_b|O_j] Upsilon_ab.
 D  Complete-data posterior precision of vec(W_2) (columns stacked): prior precision + sum_n h_n h_n^T (x) Q_Y^{-1}.
 E  Self-gated unit, sharp belief X = xi, uncertain cue vector w ~ N(wbar, Ups_w): the activation is the covariant
    probit-GELU with xi^T Ups_w xi in the place of w^T C w; its slope along a ray tends to
    rho Phi(rho/sig) + sig phi(rho/sig), rho = wbar.e, sig^2 = e^T Ups_w e.
    General form: a unit sigma(w.x + b) is smoothed by a Gaussian of variance xi^T Ups_w xi, and its slope along a ray
    tends to c_- rho + (c_+ - c_-)(rho Phi(rho/sig) + sig phi(rho/sig)) with c_+- the limits of sigma(t)/t.
 F  Noise floor: B S^+ B^T - B (L+S)^{-1} B^T >= D L D^T with D = B (L+S)^{-1}, also for singular S; the unprojected
    identity (L+S) S^+ (L+S) - (L+S) = L S^+ L + L fails for singular S.
 G  A to C with one norm at a time chosen by a softmax draw, a third norm with response sin(w.X) + skewed noise.
Every block ends with a planted error that must be caught. Run: C:/anaconda/python.exe check_culture_parent.py
"""
import os
for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "4")
import sys
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.special import ndtr
from scipy.integrate import quad

rng = np.random.default_rng(20261222)
K, M = 2, 3
phi = lambda z: np.exp(-z * z / 2) / np.sqrt(2 * np.pi)
spd = lambda n, s=1.0: (lambda A: s * (A @ A.T / n + 0.2 * np.eye(n)))(rng.normal(size=(n, n)))
fails = []


def report(name, ok, text):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {text}")
    if not ok:
        fails.append(name)


W1, U = rng.normal(size=(M, K)), rng.normal(size=(M, K))
b1, d, tau = rng.normal(size=M) * .5, rng.normal(size=M) * .5, np.array([.6, 1., 1.4])
b2, QY, Vbar = rng.normal(size=K), spd(K, .3), rng.normal(size=(K, M))
xi, C = [rng.normal(size=K), rng.normal(size=K)], [spd(K, .5), spd(K, .9)]
R = rng.normal(size=(K * M, K * M)) * .6                        # vec(W_2) = vec(Vbar) + R e, columns stacked
Ups = R @ R.T
blk = lambda a, b: Ups[a * K:(a + 1) * K, b * K:(b + 1) * K]


def gate_moments(x0, P, n=90):
    """E[h], E[h h^T], E[(X - x0) h^T] by Gauss-Hermite quadrature over X, gates summed exactly."""
    t, w = hermegauss(n)
    G = np.stack(np.meshgrid(t, t, indexing="ij"), -1).reshape(-1, 2)
    wt = np.outer(w, w).ravel() / (2 * np.pi)
    X = x0 + G @ np.linalg.cholesky(P).T
    A, p = X @ U.T + d, ndtr((X @ W1.T + b1) / tau)
    H2 = np.einsum("n,na,nb->ab", wt, A * p, A * p)
    np.fill_diagonal(H2, np.einsum("n,na->a", wt, A * A * p))
    return wt @ (A * p), H2, np.einsum("n,nk,na->ka", wt, X - x0, A * p)


mom = [gate_moments(xi[i], C[i]) for i in range(2)]
# closed form of the manuscript (Eq. probit_mean) with v_a replaced by vbar_a
m, c = W1 @ xi[0] + b1, U @ xi[0] + d
s2, cr = np.einsum("ak,kl,al->a", W1, C[0], W1), np.einsum("ak,kl,al->a", U, C[0], W1)
sg = np.sqrt(tau ** 2 + s2)
hbar = c * ndtr(m / sg) + cr / sg * phi(m / sg)
report("A0 closed form of E[h_a|O] against quadrature", np.abs(hbar - mom[0][0]).max() < 1e-10,
       f"max error {np.abs(hbar - mom[0][0]).max():.1e}")


def sample(N, shared=True, tie=False):
    """Draw (Y_1, Y_2) with W_2 from a skewed non-Gaussian law (centered exponentials); tie=True lets W_2 see eta_1."""
    e = rng.exponential(size=(N, K * M)) - 1
    out = []
    for i in range(2):
        X = xi[i] + rng.standard_normal((N, K)) @ np.linalg.cholesky(C[i]).T
        eta = rng.standard_normal((N, M))
        h = (X @ W1.T + b1 + tau * eta > 0) * (X @ U.T + d)
        if i and not shared:
            e = rng.exponential(size=(N, K * M)) - 1
        E = e + (np.repeat(eta, K, 1) if tie else 0)
        V = Vbar.T.ravel() + E @ R.T                            # rows: (v_1, ..., v_M) stacked
        out.append(X + b2 + np.einsum("nak,na->nk", V.reshape(N, M, K), h)
                   + rng.standard_normal((N, K)) @ np.linalg.cholesky(QY).T)
    return out


def batches(n=40, N=100_000, **kw):
    mean, cov, cross = [], [], []
    for _ in range(n):
        y1, y2 = sample(N, **kw)
        mean.append(y1.mean(0)); cov.append(np.cov(y1.T)); cross.append((y1 - y1.mean(0)).T @ (y2 - y2.mean(0)) / (N - 1))
    z = lambda a, t: ((np.mean(a, 0) - t) / (np.std(a, 0, ddof=1) / n ** .5))
    return mean, cov, cross, z


h1, H1, X1 = mom[0]
mean_t = xi[0] + b2 + Vbar @ h1
point = C[0] + QY + Vbar @ (H1 - np.outer(h1, h1)) @ Vbar.T + X1 @ Vbar.T + Vbar @ X1.T
extra = sum(H1[a, b] * blk(a, b) for a in range(M) for b in range(M))
cross_t = sum(h1[a] * mom[1][0][b] * blk(a, b) for a in range(M) for b in range(M))
mean, cov, cross, z = batches()
report("A mean unchanged by an uncertain non-Gaussian culture", np.abs(z(mean, mean_t)).max() < 4.5, f"max |z| {np.abs(z(mean, mean_t)).max():.2f}")
report("B covariance gains sum E[h_a h_b] Upsilon_ab", np.abs(z(cov, point + extra)).max() < 4.5,
       f"max |z| {np.abs(z(cov, point + extra)).max():.2f}; the extra term has norm {np.linalg.norm(extra):.2f}")
report("C cross-token covariance", np.abs(z(cross, cross_t)).max() < 4.5,
       f"max |z| {np.abs(z(cross, cross_t)).max():.2f}; norm {np.linalg.norm(cross_t):.2f}")
zc = np.abs(z(cov, point)).max(); report("control B (extra term omitted) is caught", zc > 20, f"max |z| {zc:.0f}")
_, _, cr2, z2 = batches(shared=False)
report("C separate cultures give no cross-token covariance", np.abs(z2(cr2, 0 * cross_t)).max() < 4.5, f"max |z| {np.abs(z2(cr2, 0 * cross_t)).max():.2f}")
zc = np.abs(z2(cr2, cross_t)).max(); report("control C (separate cultures against the shared formula) is caught", zc > 20, f"max |z| {zc:.0f}")
mt, _, _, z3 = batches(tie=True)
zc = np.abs(z3(mt, mean_t)).max(); report("control A (effects correlated with the firing noise) is caught", zc > 20, f"max |z| {zc:.0f}")

# D: conjugate posterior of vec(W_2) against brute-force Gaussian conditioning on the stacked results
n = 7
Hn, Q0 = rng.normal(size=(n, M)), Ups + .1 * np.eye(K * M)
r = rng.normal(size=(n, K))                                     # r_n = y_n - x_n - b_2
prec = np.linalg.inv(Q0) + np.kron(Hn.T @ Hn, np.linalg.inv(QY))
mean_p = np.linalg.solve(prec, np.linalg.solve(Q0, Vbar.T.ravel()) + sum(np.kron(Hn[k], np.linalg.solve(QY, r[k])) for k in range(n)))
F = np.vstack([np.kron(Hn[k][None], np.eye(K)) for k in range(n)])
S = F @ Q0 @ F.T + np.kron(np.eye(n), QY); G = Q0 @ F.T @ np.linalg.inv(S)
e1 = max(np.abs(np.linalg.inv(prec) - (Q0 - G @ F @ Q0)).max(), np.abs(mean_p - (Vbar.T.ravel() + G @ (r.ravel() - F @ Vbar.T.ravel()))).max())
report("D conjugate posterior of the parent", e1 < 1e-10, f"max error {e1:.1e}")
bad = np.linalg.inv(np.linalg.inv(Q0) + np.kron(np.linalg.inv(QY), Hn.T @ Hn))
report("control D (Kronecker factors exchanged) is caught", np.abs(bad - (Q0 - G @ F @ Q0)).max() > 1e-2, f"error {np.abs(bad - (Q0 - G @ F @ Q0)).max():.2f}")
out = []
for n in (100, 1000, 10000):
    Hn = rng.normal(size=(n, M)) + .3
    lam = np.linalg.eigvalsh(Hn.T @ Hn)[0]
    nr = np.linalg.norm(np.linalg.inv(np.linalg.inv(Q0) + np.kron(Hn.T @ Hn, np.linalg.inv(QY))), 2)
    out.append((n * nr, nr <= np.linalg.norm(QY, 2) / lam * (1 + 1e-12)))
report("D bound ||Upsilon_n|| <= ||Q_Y|| / lambda_min(sum h h^T)", all(o[1] for o in out), "n ||Upsilon_n|| = " + ", ".join(f"{o[0]:.3f}" for o in out))

# E: uncertain cue vector of a self-gated unit at a sharp belief
wbar, Uw, b, ta = rng.normal(size=K), spd(K, .7), .4, .8
act = lambda mm, ss, t0: mm * ndtr(mm / np.sqrt(t0 ** 2 + ss)) + ss / np.sqrt(t0 ** 2 + ss) * phi(mm / np.sqrt(t0 ** 2 + ss))
err, errbad = 0, 0
for _ in range(200):
    x = rng.normal(size=K) * 1.5; mm, ss = wbar @ x + b, x @ Uw @ x
    f = lambda t: (mm + np.sqrt(ss) * t) * ndtr((mm + np.sqrt(ss) * t) / ta) * phi(t)
    val = quad(f, -12, 12, points=[np.clip(-mm / np.sqrt(ss), -11, 11)], epsabs=1e-13, epsrel=1e-13, limit=400)[0]
    err, errbad = max(err, abs(val - act(mm, ss, ta))), max(errbad, abs(val - act(mm, 0., ta)))
report("E uncertain cue vector equals the covariant probit-GELU at s^2 = xi^T Ups_w xi", err < 1e-9, f"max error {err:.1e}")
report("control E (uncertainty ignored) is caught", errbad > 1e-2, f"error {errbad:.2f}")
e = np.array([.6, .8]); rho, sig = wbar @ e, np.sqrt(e @ Uw @ e)
for sgn in (1, -1):
    lim = sgn * rho * ndtr(sgn * rho / sig) + sig * phi(rho / sig)
    val = act(wbar @ (sgn * 1e7 * e) + b, 1e14 * sig ** 2, ta) / 1e7
    report(f"E ray slope {'+' if sgn > 0 else '-'}e", abs(val - lim) < 1e-6 and lim > 0, f"{val:.6f} against {lim:.6f} (a sharp cue would give {max(sgn * rho, 0):.6f})")

leaky = lambda s_: .2 * s_ + .8 * s_ / (1 + np.exp(-np.clip(s_, -700, 700)))      # c_- = 0.2, c_+ = 1
for sgn in (1, -1):
    r_, rs = 1e6, sgn * rho
    lim = .2 * rs + .8 * (rs * ndtr(rs / sig) + sig * phi(rs / sig))
    val = quad(lambda t: leaky(r_ * (rs + sig * t) + b) * phi(t), -12, 12, points=[np.clip(-rs / sig, -11, 11)], epsrel=1e-11, limit=400)[0] / r_
    report(f"E general ray slope {'+' if sgn > 0 else '-'}e", abs(val - lim) < 1e-5, f"{val:.6f} against {lim:.6f}")

# G: the same three statements for a response kernel that is not a threshold gate
def soft(X):
    q = np.exp(X @ W1.T + b1); return q / q.sum(1, keepdims=True)
mg, Hg = [], []
t, w = hermegauss(120); G0 = np.stack(np.meshgrid(t, t, indexing="ij"), -1).reshape(-1, 2); wt = np.outer(w, w).ravel() / (2 * np.pi)
for i in range(2):
    X = xi[i] + G0 @ np.linalg.cholesky(C[i]).T; P_, sn = soft(X), np.sin(X @ U[2])
    g = np.column_stack([P_[:, 0], P_[:, 1], sn]); H2 = np.einsum("n,na,nb->ab", wt, g, g)
    H2[0, 0], H2[1, 1], H2[0, 1], H2[1, 0] = wt @ P_[:, 0], wt @ P_[:, 1], 0, 0     # one-hot draw: h_1 h_2 = 0
    H2[2, 2] += .25                                                               # variance of the skewed noise
    mg.append((wt @ g, np.einsum("n,nk,na->ka", wt, X - xi[i], g))); Hg.append(H2)
def draw(N):
    e = rng.exponential(size=(N, K * M)) - 1; V = (Vbar.T.ravel() + e @ R.T).reshape(N, M, K); out = []
    for i in range(2):
        X = xi[i] + rng.standard_normal((N, K)) @ np.linalg.cholesky(C[i]).T
        c_ = soft(X).cumsum(1); a = (rng.random(N)[:, None] > c_).sum(1)
        h = np.column_stack([a == 0, a == 1, np.sin(X @ U[2]) + .5 * (rng.exponential(size=N) - 1)])
        out.append(X + b2 + np.einsum("nak,na->nk", V, h) + rng.standard_normal((N, K)) @ np.linalg.cholesky(QY).T)
    return out
sm, sc, sx = [], [], []
for _ in range(40):
    y1, y2 = draw(100_000); sm.append(y1.mean(0)); sc.append(np.cov(y1.T)); sx.append((y1 - y1.mean(0)).T @ (y2 - y2.mean(0)) / 99_999)
zz = lambda a, tt: np.abs((np.mean(a, 0) - tt) / (np.std(a, 0, ddof=1) / 40 ** .5)).max()
g1, X1g = mg[0]
tm = xi[0] + b2 + Vbar @ g1
tc = C[0] + QY + Vbar @ (Hg[0] - np.outer(g1, g1)) @ Vbar.T + X1g @ Vbar.T + Vbar @ X1g.T
ex = sum(Hg[0][a, b_] * blk(a, b_) for a in range(M) for b_ in range(M))
tx = sum(g1[a] * mg[1][0][b_] * blk(a, b_) for a in range(M) for b_ in range(M))
report("G mean, covariance and cross-token covariance for a softmax draw and a sine", max(zz(sm, tm), zz(sc, tc + ex), zz(sx, tx)) < 4.5,
       f"max |z| {zz(sm, tm):.2f}, {zz(sc, tc + ex):.2f}, {zz(sx, tx):.2f}")
report("control G (extra term omitted) is caught", zz(sc, tc) > 20, f"max |z| {zz(sc, tc):.0f}")

# F: the noise floor and the identity used in its proof
lmin, idsing, idreg = np.inf, 0, 0
for k in range(400):
    n, rk = 4, rng.integers(1, 5)
    B0 = rng.normal(size=(n, rk)); S = B0 @ B0.T; L = spd(n); B = rng.normal(size=(n, n)) @ S    # rows of B in im S
    Sp, LS = np.linalg.pinv(S, rcond=1e-10), np.linalg.inv(L + S); D = B @ LS
    gap = B @ Sp @ B.T - B @ LS @ B.T - D @ L @ D.T
    lmin = min(lmin, np.linalg.eigvalsh((gap + gap.T) / 2)[0] / max(1, np.linalg.norm(gap, 2)))
    dev = np.abs((L + S) @ Sp @ (L + S) - (L + S) - L @ Sp @ L - L).max()
    if rk < 4: idsing = max(idsing, dev)
    elif np.linalg.cond(S) < 1e4: idreg = max(idreg, dev)
report("F floor for singular and regular S", lmin > -1e-9, f"smallest relative eigenvalue {lmin:.1e}")
report("F identity holds for regular S and fails for singular S", idreg < 1e-8 and idsing > .1, f"regular {idreg:.1e}, singular {idsing:.2f}")
print(f"{len(fails)} failures"); sys.exit(bool(fails))
