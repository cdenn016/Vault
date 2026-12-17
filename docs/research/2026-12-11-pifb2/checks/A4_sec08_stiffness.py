"""A4 check: Section 08 (stiffness and friction). float64, K=3, N=3 agents, one thread.
Finite-difference verification of every displayed gradient and Hessian block."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from numpy.linalg import inv, slogdet, eigvalsh, eigvals, norm

rng = np.random.default_rng(20261211)
K, N = 3, 3

def spd(k=K, scale=1.0):
    A = rng.normal(size=(k, k))
    return scale * (A @ A.T + k * np.eye(k)) / k

def sym(k=K):
    A = rng.normal(size=(k, k))
    return (A + A.T) / 2

def kl(mq, Sq, mp, Sp):
    d = mp - mq
    k = len(mq)
    return 0.5 * (slogdet(Sp)[1] - slogdet(Sq)[1] + np.trace(inv(Sp) @ Sq) + d @ inv(Sp) @ d - k)

def vec(X):
    return X.reshape(-1, order="F")

results = []
def report(name, err, scale=1.0, tol=1e-6):
    rel = err / max(scale, 1e-300)
    ok = rel < tol or err < 5e-6          # 5e-6 = FD noise floor of the 4-point stencil at these energies
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: abs_err={err:.3e}  scale={scale:.3e}  rel={rel:.3e}")

# ---------- configuration ----------
U = [np.eye(K) + 0.4 * rng.normal(size=(K, K)) for _ in range(N)]
for u in U:
    assert np.linalg.det(u) != 0
Om = [[U[i] @ inv(U[j]) for j in range(N)] for i in range(N)]
mu = [rng.normal(size=K) for _ in range(N)]
Sg = [spd() for _ in range(N)]
mup = [rng.normal(size=K) for _ in range(N)]
Sp = [spd() for _ in range(N)]
So = [spd() for _ in range(N)]
obs = [rng.normal(size=K) for _ in range(N)]
beta = rng.uniform(0.1, 1.0, size=(N, N))
np.fill_diagonal(beta, 0.0)   # distinct endpoints; deliberately non-reciprocal

def E_total(mu, Sg):
    tot = 0.0
    for i in range(N):
        tot += kl(mu[i], Sg[i], mup[i], Sp[i])
        Lo = inv(So[i])
        tot += 0.5 * (obs[i] - mu[i]) @ Lo @ (obs[i] - mu[i]) + 0.5 * np.trace(Lo @ Sg[i])
        for k in range(N):
            if k == i:
                continue
            O = Om[i][k]
            tot += beta[i, k] * kl(mu[i], Sg[i], O @ mu[k], O @ Sg[k] @ O.T)
    return tot

h = 1e-5
def dmu(i, v, f=E_total):
    mp_ = [m.copy() for m in mu]; mm_ = [m.copy() for m in mu]
    mp_[i] = mp_[i] + h * v; mm_[i] = mm_[i] - h * v
    return (f(mp_, Sg) - f(mm_, Sg)) / (2 * h)

def dSg(i, V, f=E_total):
    sp_ = [s.copy() for s in Sg]; sm_ = [s.copy() for s in Sg]
    sp_[i] = sp_[i] + h * V; sm_[i] = sm_[i] - h * V
    return (f(mu, sp_) - f(mu, sm_)) / (2 * h)

Lam = [inv(s) for s in Sg]
def tLam(i, k):  # precision of q_k transported into frame i
    O = Om[i][k]
    return inv(O @ Sg[k] @ O.T)

# ---- total mean gradient, Eq. (total_gradient_mu) ----
print("== first variations ==")
for i in range(N):
    g = inv(Sp[i]) @ (mu[i] - mup[i]) + inv(So[i]) @ (mu[i] - obs[i])
    for k in range(N):
        if k == i: continue
        g += beta[i, k] * tLam(i, k) @ (mu[i] - Om[i][k] @ mu[k])
        # sender term: beta_ji Lam_i Om_ji^{-1} (Om_ji mu_i - mu_j), j = k
        g += beta[k, i] * Lam[i] @ inv(Om[k][i]) @ (Om[k][i] @ mu[i] - mu[k])
    v = rng.normal(size=K)
    report(f"total mean gradient agent {i}", abs(dmu(i, v) - g @ v), abs(g @ v))

# ---- total covariance gradient (prior + receiver + sender + sensory) ----
for i in range(N):
    G = 0.5 * (inv(Sp[i]) - Lam[i]) + 0.5 * inv(So[i])
    for k in range(N):
        if k == i: continue
        G += beta[i, k] * 0.5 * (tLam(i, k) - Lam[i])
        O = Om[k][i]                      # i is the sender of row k
        tL = inv(O @ Sg[i] @ O.T)
        d = O @ mu[i] - mu[k]
        G += beta[k, i] * 0.5 * O.T @ (tL - tL @ (Sg[k] + np.outer(d, d)) @ tL) @ O
    V = sym()
    report(f"total covariance gradient agent {i}", abs(dSg(i, V) - np.trace(G @ V)), abs(np.trace(G @ V)))

# ---- second variations: generic FD helpers ----
def d2(fa, fb):
    """mixed second directional derivative; fa, fb are (kind, agent, direction)"""
    def shifted(sa, sb):
        m = [x.copy() for x in mu]; s = [x.copy() for x in Sg]
        for (kind, i, D), sgn in ((fa, sa), (fb, sb)):
            if kind == "mu": m[i] = m[i] + sgn * hh * D
            else: s[i] = s[i] + sgn * hh * D
        return E_total(m, s)
    vals = []
    for hh in (2e-4, 1e-4):
        vals.append((shifted(1, 1) - shifted(1, -1) - shifted(-1, 1) + shifted(-1, -1)) / (4 * hh * hh))
    return (4 * vals[1] - vals[0]) / 3          # Richardson: removes the O(h^2) truncation term

print("== mean-sector Hessian, Eqs. (mass_mu_diagonal), (mass_mu_offdiagonal) ==")
for i in range(N):
    M = inv(Sp[i]) + inv(So[i])
    for k in range(N):
        if k == i: continue
        M += beta[i, k] * tLam(i, k) + beta[k, i] * Lam[i]
    a, b = rng.normal(size=K), rng.normal(size=K)
    report(f"[M_mumu]_{i}{i}", abs(d2(("mu", i, a), ("mu", i, b)) - a @ M @ b), abs(a @ M @ b), tol=1e-5)
for i in range(N):
    for k in range(N):
        if k == i: continue
        M = -beta[i, k] * inv(Om[i][k]).T @ Lam[k] - beta[k, i] * Lam[i] @ inv(Om[k][i])
        a, b = rng.normal(size=K), rng.normal(size=K)
        report(f"[M_mumu]_{i}{k}", abs(d2(("mu", i, a), ("mu", k, b)) - a @ M @ b), abs(a @ M @ b), tol=1e-5)

print("== covariance off-diagonal block, Eq. (mass_sigma_offdiagonal), generic (non-consensus) point ==")
for i in range(N):
    for k in range(N):
        if k == i: continue
        A = inv(Om[i][k]).T @ Lam[k]
        B = inv(Om[k][i]).T @ Lam[i]
        M = -0.5 * beta[i, k] * np.kron(A, A) - 0.5 * beta[k, i] * np.kron(B, B).T
        V, W = sym(), sym()
        val = vec(V) @ M @ vec(W)
        report(f"[M_SS]_{i}{k}", abs(d2(("S", i, V), ("S", k, W)) - val), abs(val), tol=1e-5)

print("== cross mean-covariance block (displayed receiver formula) ==")
i, k = 0, 1
save_beta = beta.copy()
beta[:] = 0.0; beta[i, k] = 1.0            # isolate D_KL(q_i || q~_k)
a, V = rng.normal(size=K), sym()
O = Om[i][k]
val = -a @ inv(O).T @ Lam[k] @ V @ Lam[k] @ inv(O) @ (mu[i] - O @ mu[k])
# remove prior / sensory which have zero cross block anyway
report("d2 KL(q_i||q~_k)/dmu_i dSigma_k [V]", abs(d2(("mu", i, a), ("S", k, V)) - val), abs(val), tol=1e-5)
beta[:] = save_beta

# ---------- consensus point (Regime I, cocycle), priors = native beliefs, no sensory ----------
print("== reciprocal/global consensus point ==")
mu_ref = rng.normal(size=K); S_ref = spd()
mu_c = [U[i] @ mu_ref for i in range(N)]
Sg_c = [U[i] @ S_ref @ U[i].T for i in range(N)]
mu_bak, Sg_bak, mup_bak, Sp_bak, So_bak = mu, Sg, mup, Sp, So
mu, Sg = [m.copy() for m in mu_c], [s.copy() for s in Sg_c]
mup, Sp = [m.copy() for m in mu_c], [s.copy() for s in Sg_c]
BIG = 1e12
So = [BIG * np.eye(K) for _ in range(N)]      # sensory precision ~ 0
Lam = [inv(s) for s in Sg]
for i in range(N):
    c = 1.0 + sum(beta[i, k] for k in range(N) if k != i) + sum(beta[k, i] for k in range(N) if k != i)
    V, W = sym(), sym()
    val = 0.5 * c * np.trace(Lam[i] @ V @ Lam[i] @ W)
    report(f"[M_SS]_{i}{i} at consensus, factor (1+sum_k beta_ik+sum_j beta_ji)", abs(d2(("S", i, V), ("S", i, W)) - val), abs(val), tol=1e-4)

# assemble the covariance-sector operator from the boxed Kronecker blocks
def assemble_boxed():
    M = np.zeros((N * K * K, N * K * K))
    for i in range(N):
        c = 1.0 + sum(beta[i, k] for k in range(N) if k != i) + sum(beta[k, i] for k in range(N) if k != i)
        M[i*K*K:(i+1)*K*K, i*K*K:(i+1)*K*K] = 0.5 * c * np.kron(Lam[i], Lam[i])
        for k in range(N):
            if k == i: continue
            A = inv(Om[i][k]).T @ Lam[k]
            B = inv(Om[k][i]).T @ Lam[i]
            M[i*K*K:(i+1)*K*K, k*K*K:(k+1)*K*K] = -0.5 * beta[i, k] * np.kron(A, A) - 0.5 * beta[k, i] * np.kron(B, B).T
    return M
M = assemble_boxed()
# exact congruence identity: M = T^T [ (1/2)(I + Lap_sym) (x) (Lam_ref (x) Lam_ref) ] T,  T = blockdiag(U_i^{-1} (x) U_i^{-1})
Lref = inv(S_ref)
Lap = np.diag(beta.sum(1) + beta.sum(0)) - (beta + beta.T)
Mref = 0.5 * np.kron(np.eye(N) + Lap, np.kron(Lref, Lref))
T = np.zeros((N*K*K, N*K*K))
for i in range(N):
    Ui = inv(U[i]); T[i*K*K:(i+1)*K*K, i*K*K:(i+1)*K*K] = np.kron(Ui, Ui)
report("boxed blocks at consensus = T^T [(I+Lap_sym)/2 (x) Lam_ref(x)Lam_ref] T", norm(M - T.T @ Mref @ T), norm(M), tol=1e-10)
print(f"   min eig of the congruent reference operator on all of R^(N K^2): {eigvalsh(Mref).min():+.6e}  (= lambda_min(Lam_ref)^2/2 = {eigvalsh(Lref).min()**2/2:+.6e})")
results.append(("reference operator (I+Lap)/2 (x) Lam(x)Lam is positive definite on the whole vec space", eigvalsh(Mref).min() > 0))
report("Schwarz block-transpose symmetry of assembled M_SS (non-reciprocal beta)", norm(M - M.T), norm(M), tol=1e-10)
# commutation matrix and symmetric / antisymmetric projectors on vec space
Kc = np.zeros((K*K, K*K))
for a_ in range(K):
    for b_ in range(K):
        Kc[a_ + b_*K, b_ + a_*K] = 1.0
Ps = 0.5 * (np.eye(K*K) + Kc); Pa = 0.5 * (np.eye(K*K) - Kc)
PS = np.kron(np.eye(N), Ps); PA = np.kron(np.eye(N), Pa)
def min_eig_on(P, M):
    w, Q = np.linalg.eigh(P)
    Qr = Q[:, w > 0.5]
    return eigvalsh(Qr.T @ ((M + M.T) / 2) @ Qr).min()
print(f"   min eig of boxed-Kronecker operator on symmetric tangents     : {min_eig_on(PS, M):+.6e}")
print(f"   min eig of boxed-Kronecker operator on antisymmetric complement: {min_eig_on(PA, M):+.6e}")
print(f"   min eig of boxed-Kronecker operator on all of R^(N K^2)        : {eigvalsh((M+M.T)/2).min():+.6e}")
# trace-form extension  (1/2) tr(Lam V Lam W)  =  vec(V)^T Kc (Lam x Lam) vec(W)
Mtr = np.kron(np.eye(N), Kc) @ M
print(f"   min/max eig of trace-form extension on antisymmetric complement: {min_eig_on(PA, Mtr):+.6e} / {-min_eig_on(PA, -Mtr):+.6e}")
results.append(("M_SS positive definite on symmetric tangents at Regime-I consensus", min_eig_on(PS, M) > 0))
# repeat over 200 random draws: is the boxed-Kronecker operator ever indefinite on the full space at consensus?
worst = np.inf
for trial in range(200):
    U2 = [np.eye(K) + 0.8 * rng.normal(size=(K, K)) for _ in range(N)]
    if min(abs(np.linalg.det(u)) for u in U2) < 1e-2: continue
    Om = [[U2[i] @ inv(U2[j]) for j in range(N)] for i in range(N)]
    S_ref = spd(scale=rng.uniform(0.2, 5))
    Sg = [U2[i] @ S_ref @ U2[i].T for i in range(N)]
    Lam = [inv(s) for s in Sg]
    beta = rng.uniform(0.0, 3.0, size=(N, N)); np.fill_diagonal(beta, 0.0)
    Mt = assemble_boxed()
    lam = eigvalsh((Mt + Mt.T) / 2)
    worst = min(worst, lam.min() / lam.max())
print(f"   200 random Regime-I consensus points: min over draws of lambda_min/lambda_max on R^(N K^2) = {worst:+.3e}")
results.append(("boxed Kronecker operator is PD on the whole vec space at consensus (so 'can be indefinite' fails for it)", worst > 0))

# restore generic configuration
mu, Sg, mup, Sp, So = mu_bak, Sg_bak, mup_bak, Sp_bak, So_bak
Om = [[U[i] @ inv(U[j]) for j in range(N)] for i in range(N)]
beta = save_beta
Lam = [inv(s) for s in Sg]

# ---------- sender diagonal covariance block off mean-consensus: the Mahalanobis term ----------
print("== remark on the consensus simplification: sender diagonal block off consensus ==")
j, i = 1, 0                                   # D_KL(q_j || Om_ji q_i), vary Sigma_i twice
def Esend(S_i):
    O = Om[j][i]
    return kl(mu[j], Sg[j], O @ mu[i], O @ S_i @ O.T)
V, W = sym(), sym(); hh = 1e-4
fd = (Esend(Sg[i]+hh*V+hh*W) - Esend(Sg[i]+hh*V-hh*W) - Esend(Sg[i]-hh*V+hh*W) + Esend(Sg[i]-hh*V-hh*W)) / (4*hh*hh)
O = Om[j][i]; tS = O @ Sg[i] @ O.T; tL = inv(tS); d = O @ mu[i] - mu[j]
tV, tW = O @ V @ O.T, O @ W @ O.T
logdet_part = -0.5 * np.trace(tL @ tV @ tL @ tW)
trace_part = 0.5 * (np.trace(tL @ tV @ tL @ tW @ tL @ Sg[j]) + np.trace(tL @ tW @ tL @ tV @ tL @ Sg[j]))
maha_part = 0.5 * (d @ tL @ tV @ tL @ tW @ tL @ d + d @ tL @ tW @ tL @ tV @ tL @ d)
report("sender d2/dSigma_i^2 = logdet + trace + Mahalanobis parts", abs(fd - (logdet_part + trace_part + maha_part)), abs(fd), tol=1e-5)
print(f"   logdet part {logdet_part:+.5f}, trace part {trace_part:+.5f}, Mahalanobis part {maha_part:+.5f} (the remark lists only the first two)")
print(f"   relative size of the omitted Mahalanobis part: {abs(maha_part)/abs(fd):.3f}")

# ---------- state-dependent self-coupling ----------
print("== state-dependent prior weight ==")
b0, c0 = 0.7, 1.3
Lp = spd(); mbar = rng.normal(size=K)
def red(m):   # reduced adaptive penalty at matched covariance
    D = 0.5 * (m - mbar) @ Lp @ (m - mbar)
    return c0 + c0 * np.log((b0 + D) / c0)
def unreg(m):
    D = 0.5 * (m - mbar) @ Lp @ (m - mbar)
    return c0 * D / (b0 + D)
def hess(f, m, hh=1e-4):
    H = np.zeros((K, K))
    for a_ in range(K):
        for b_ in range(K):
            ea, eb = np.eye(K)[a_], np.eye(K)[b_]
            H[a_, b_] = (f(m+hh*ea+hh*eb) - f(m+hh*ea-hh*eb) - f(m-hh*ea+hh*eb) + f(m-hh*ea-hh*eb)) / (4*hh*hh)
    return H
m = mbar + rng.normal(size=K) * 0.6
D = 0.5 * (m - mbar) @ Lp @ (m - mbar); al = c0 / (b0 + D)
Hf = al * Lp - al**2 / c0 * np.outer(Lp @ (m - mbar), Lp @ (m - mbar))
report("prior block alpha* Lam - (alpha*)^2/c0 (Lam dmu)(Lam dmu)^T", norm(hess(red, m) - Hf), norm(Hf), tol=1e-5)
dirn = rng.normal(size=K); dirn /= np.sqrt(0.5 * dirn @ Lp @ dirn)   # D = s^2 along this ray
for name, f, thr in (("regularized", red, b0), ("unregularized alpha* D", unreg, b0 / 3)):
    lo = min(eigvalsh(hess(f, mbar + np.sqrt(0.98 * thr) * dirn)))
    hi = min(eigvalsh(hess(f, mbar + np.sqrt(1.02 * thr) * dirn)))
    ok = lo > 0 > hi
    results.append((f"definiteness threshold {name} at D={thr:.4f}", ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: min eig at 0.98*thr = {lo:+.3e}, at 1.02*thr = {hi:+.3e} (thr D = {thr:.4f})")

# ---------- selective communication stiffness ----------
print("== selective links, Eqs. (selective_stiffness_derivatives/blocks/positive) ==")
Hd = 2                                         # message dimension < K: rank-deficient L
R_ = [rng.normal(size=(K, Hd)) for _ in range(N)]
S_ = [rng.normal(size=(Hd, K)) for _ in range(N)]
L = [[R_[i] @ S_[j] for j in range(N)] for i in range(N)]
Dn = [[spd() for j in range(N)] for i in range(N)]
def Esel(mu, Sg):
    tot = 0.0
    for i in range(N):
        tot += kl(mu[i], Sg[i], mup[i], Sp[i])
        Lo = inv(So[i]); tot += 0.5 * (obs[i]-mu[i]) @ Lo @ (obs[i]-mu[i]) + 0.5 * np.trace(Lo @ Sg[i])
        for j in range(N):
            if j == i: continue
            C = L[i][j] @ Sg[j] @ L[i][j].T + Dn[i][j]
            tot += beta[i, j] * kl(mu[i], Sg[i], L[i][j] @ mu[j], C)
    return tot
i, j = 0, 2
sb = beta.copy(); beta[:] = 0; beta[i, j] = 1.0
def Eedge(mu_, Sg_):
    C = L[i][j] @ Sg_[j] @ L[i][j].T + Dn[i][j]
    return kl(mu_[i], Sg_[i], L[i][j] @ mu_[j], C)
C = L[i][j] @ Sg[j] @ L[i][j].T + Dn[i][j]; Wm = inv(C); dd = mu[i] - L[i][j] @ mu[j]
v = rng.normal(size=K); V = sym()
report("grad_mu_i E_ij = W d", abs(dmu(i, v, Eedge) - (Wm @ dd) @ v), abs((Wm @ dd) @ v))
report("grad_mu_j E_ij = -L^T W d", abs(dmu(j, v, Eedge) - (-L[i][j].T @ Wm @ dd) @ v), abs((L[i][j].T @ Wm @ dd) @ v))
G1 = 0.5 * (Wm - inv(Sg[i])); G2 = 0.5 * L[i][j].T @ (Wm - Wm @ (Sg[i] + np.outer(dd, dd)) @ Wm) @ L[i][j]
report("grad_Sigma_i E_ij", abs(dSg(i, V, Eedge) - np.trace(G1 @ V)), abs(np.trace(G1 @ V)))
report("grad_Sigma_j E_ij", abs(dSg(j, V, Eedge) - np.trace(G2 @ V)), abs(np.trace(G2 @ V)))
beta[:] = sb
# full mean Hessian of the selective potential
Hfull = np.zeros((N*K, N*K))
for i in range(N):
    blk = inv(Sp[i]) + inv(So[i])
    for j in range(N):
        if j == i: continue
        Wij = inv(L[i][j] @ Sg[j] @ L[i][j].T + Dn[i][j])
        Wji = inv(L[j][i] @ Sg[i] @ L[j][i].T + Dn[j][i])
        blk += beta[i, j] * Wij + beta[j, i] * L[j][i].T @ Wji @ L[j][i]
        Hfull[i*K:(i+1)*K, j*K:(j+1)*K] = -beta[i, j] * Wij @ L[i][j] - beta[j, i] * L[j][i].T @ Wji
    Hfull[i*K:(i+1)*K, i*K:(i+1)*K] = blk
Hfd = np.zeros_like(Hfull); hh = 1e-4
flat = np.concatenate(mu)
def Eflat(x):
    return Esel([x[a*K:(a+1)*K] for a in range(N)], Sg)
for a_ in range(N*K):
    for b_ in range(N*K):
        ea = np.zeros(N*K); eb = np.zeros(N*K); ea[a_] = hh; eb[b_] = hh
        Hfd[a_, b_] = (Eflat(flat+ea+eb) - Eflat(flat+ea-eb) - Eflat(flat-ea+eb) + Eflat(flat-ea-eb)) / (4*hh*hh)
report("selective mean Hessian blocks", norm(Hfd - Hfull), norm(Hfull), tol=1e-5)
vv = rng.normal(size=N*K)
q = sum(vv[a*K:(a+1)*K] @ (inv(Sp[a]) + inv(So[a])) @ vv[a*K:(a+1)*K] for a in range(N))
for a in range(N):
    for b in range(N):
        if a == b: continue
        Wab = inv(L[a][b] @ Sg[b] @ L[a][b].T + Dn[a][b]); r = vv[a*K:(a+1)*K] - L[a][b] @ vv[b*K:(b+1)*K]
        q += beta[a, b] * r @ Wab @ r
report("quadratic form identity (selective_stiffness_positive)", abs(vv @ Hfull @ vv - q), abs(q), tol=1e-10)
results.append(("selective mean Hessian positive definite", eigvalsh(Hfull).min() > 0))
print(f"   min eig of selective mean Hessian: {eigvalsh(Hfull).min():.4e}")

# ---------- reduced (softmax) Hessian correction as a Schur complement ----------
print("== reduced-Hessian correction -Cov/tau ==")
tau = 0.8; nx, nj = 4, 5
Q = [spd(nx) for _ in range(nj)]; cvec = [rng.normal(size=nx) for _ in range(nj)]; e0 = rng.normal(size=nj)
pi = rng.uniform(0.2, 1, size=nj); pi /= pi.sum()
x0 = rng.normal(size=nx)
Ej = lambda x: np.array([0.5 * x @ Q[j] @ x + cvec[j] @ x + e0[j] for j in range(nj)])
red_f = lambda x: -tau * np.log(np.sum(pi * np.exp(-Ej(x) / tau)))
Hn = np.zeros((nx, nx)); hh = 1e-4
for a_ in range(nx):
    for b_ in range(nx):
        ea, eb = np.eye(nx)[a_] * hh, np.eye(nx)[b_] * hh
        Hn[a_, b_] = (red_f(x0+ea+eb) - red_f(x0+ea-eb) - red_f(x0-ea+eb) + red_f(x0-ea-eb)) / (4*hh*hh)
w = pi * np.exp(-Ej(x0) / tau); w /= w.sum()
g = np.array([Q[j] @ x0 + cvec[j] for j in range(nj)]); gbar = w @ g
Cov = sum(w[j] * np.outer(g[j] - gbar, g[j] - gbar) for j in range(nj))
Hfrozen = sum(w[j] * Q[j] for j in range(nj))
report("Hess(reduced) = frozen - Cov/tau", norm(Hn - (Hfrozen - Cov / tau)), norm(Hn), tol=1e-5)
Dmax = max(norm(g[a] - g[b]) for a in range(nj) for b in range(nj))
ok = norm(Cov, 2) / tau <= Dmax**2 / (2 * tau) + 1e-12
results.append(("spectral bound ||Cov||/tau <= D^2/(2 tau)", ok))
print(f"{'PASS' if ok else 'FAIL'}  ||Cov/tau||_2 = {norm(Cov,2)/tau:.4f} <= D^2/(2 tau) = {Dmax**2/(2*tau):.4f}")

# ---------- friction / relaxation ----------
print("== friction, relaxation, kinetic postulate ==")
Sbar = spd(); eta = 0.37
# isolated agent at q = p: linearised natural-gradient rates
def ng_field(m, S, mb=np.zeros(K)):
    gm = inv(Sbar) @ (m - mb); gS = 0.5 * (inv(Sbar) - inv(S))
    return -eta * S @ gm, -eta * 2 * S @ gS @ S
dm = rng.normal(size=K) * 1e-6; dS = sym() * 1e-6
vm, vS = ng_field(dm, Sbar + dS)
report("isolated matched-prior mean rate = eta", norm(vm + eta * dm), norm(eta * dm), tol=1e-4)
report("isolated matched-prior covariance rate = eta", norm(vS + eta * dS), norm(eta * dS), tol=1e-4)
# dissipation identity dE/dt = -2R along one explicit Euler-evaluated velocity
m0, S0 = rng.normal(size=K), spd()
f0 = lambda m, S: kl(m, S, np.zeros(K), Sbar)
gm = inv(Sbar) @ m0; gS = 0.5 * (inv(Sbar) - inv(S0))
etam, etaS = 0.3, 1.1
vm, vS = -etam * S0 @ gm, -etaS * 2 * S0 @ gS @ S0
dEdt = gm @ vm + np.trace(gS @ vS)
Rr = (vm @ inv(S0) @ vm) / (2 * etam) + 0.5 * np.trace(inv(S0) @ vS @ inv(S0) @ vS) / (2 * etaS)
report("dE/dt = -2R (unequal block rates)", abs(dEdt + 2 * Rr), abs(dEdt), tol=1e-12)
for e_ in (0.49, 0.51, 0.01):
    r = np.roots([1, 1 / e_, 1])
    print(f"   eta={e_}: roots of s^2+s/eta+1: {r}, slow rate/eta = {(-max(r.real))/e_ if abs(r.imag).max()<1e-12 else float('nan'):.5f}")

nfail = sum(1 for _, ok in results if not ok)
print(f"\nSUMMARY: {len(results)} checks, {nfail} failed")
for name, ok in results:
    if not ok: print("  FAILED:", name)
