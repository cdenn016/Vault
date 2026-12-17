"""A3 checks for 19_section.tex and 04_section.tex (numpy, one thread)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import expm, sqrtm

rng = np.random.default_rng(7)
s0 = np.eye(2, dtype=complex)
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]])
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
sig = [s0, s1, s2, s3]
ETA = np.diag([-1.0, 1, 1, 1])

def herm(x):
    return sum(x[m] * sig[m] for m in range(4))

def comps(X):
    return np.array([0.5 * np.trace(sig[m] @ X).real for m in range(4)])

def eta(X, Y):
    return 0.5 * (np.trace(X @ Y) - np.trace(X) * np.trace(Y)).real

def rho(A):
    return np.array([[0.5 * np.trace(sig[m] @ A @ sig[n] @ A.conj().T).real for n in range(4)] for m in range(4)])

def rc(n=2):
    return rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))

print("== eq:lor-polarization / eq:lor-determinant ==")
G = np.array([[eta(sig[m], sig[n]) for n in range(4)] for m in range(4)])
print("eta(sigma_mu,sigma_nu) == diag(-1,1,1,1):", np.allclose(G, ETA))
x = rng.normal(size=4); X = herm(x)
print("det X - (x0^2-|x|^2):", abs(np.linalg.det(X).real - (x[0]**2 - x[1:] @ x[1:])))
print("eta(X,X)+det X:", abs(eta(X, X) + np.linalg.det(X).real))

print("== thm:lor-hermitian-cover ==")
worst = 0; worst_h = 0; ok_orth = True
for _ in range(200):
    A = rc(); A = A / np.sqrt(np.linalg.det(A))
    B = rc(); B = B / np.sqrt(np.linalg.det(B))
    L = rho(A)
    worst = max(worst, np.abs(L.T @ ETA @ L - ETA).max())
    worst_h = max(worst_h, np.abs(rho(A @ B) - rho(A) @ rho(B)).max())
    ok_orth &= (L[0, 0] >= 1 - 1e-9) and abs(np.linalg.det(L) - 1) < 1e-8
print("max |L^T eta L - eta| (SL):", worst)
print("max |rho(AB)-rho(A)rho(B)|:", worst_h)
print("all L^0_0>=1 and det L=1:", ok_orth)
A = rc(); x = rng.normal(size=4); y = rng.normal(size=4)
lhs = eta(A @ herm(x) @ A.conj().T, A @ herm(y) @ A.conj().T)
print("GL conformal factor residual:", abs(lhs - abs(np.linalg.det(A))**2 * eta(herm(x), herm(y))))
d = np.sqrt(np.linalg.det(A)); S = A / d
print("A X A^+ = |det A| S X S^+ residual:", np.abs(A @ herm(x) @ A.conj().T - abs(np.linalg.det(A)) * S @ herm(x) @ S.conj().T).max())
print("rho(-A)=rho(A):", np.allclose(rho(-S), rho(S)))
chi = 0.7
Lb = rho(np.diag([np.exp(chi / 2), np.exp(-chi / 2)]).astype(complex))
Lb_exp = np.eye(4); Lb_exp[0, 0] = Lb_exp[3, 3] = np.cosh(chi); Lb_exp[0, 3] = Lb_exp[3, 0] = np.sinh(chi)
print("boost matrix matches eq:lor-explicit-boost:", np.allclose(Lb, Lb_exp))
# rotation
th = 0.9; n = np.array([1.0, 2, -0.5]); n /= np.linalg.norm(n)
U = np.cos(th / 2) * s0 - 1j * np.sin(th / 2) * (n[0] * s1 + n[1] * s2 + n[2] * s3)
Kx = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
Rn = expm(th * Kx)
print("U induces axis-angle rotation by theta about n:", np.allclose(rho(U)[1:, 1:], Rn), "time row fixed:", np.allclose(rho(U)[0], [1, 0, 0, 0]))
# surjectivity step: A=H0^{1/2} sends e0 to u
u3 = rng.normal(size=3); u0 = np.sqrt(1 + u3 @ u3)
H0 = herm(np.r_[u0, u3]); Ah = sqrtm(H0)
print("rho(H0^{1/2}) e0 = u:", np.allclose(rho(Ah)[:, 0], np.r_[u0, u3]))

print("== tomography eq:lor-classical-tomography ==")
M0 = rc(); M = M0 @ M0.conj().T
a, dd, b = M[0, 0].real, M[1, 1].real, M[0, 1]
v1 = np.array([1, 1], dtype=complex); v2 = np.array([1, 1j])
# E|z1+z2|^2 = w^+ M w with w=(1,1); E|z1+i z2|^2 = sum conj(c_a) c_b E[z_a conj z_b]
I1 = (np.array([1, 1]) @ M @ np.array([1, 1])).real
c = np.array([1, 1j]); I2 = (c @ M @ c.conj()).real
print("E|z1+z2|^2 - (a+d+2Re b):", abs(I1 - (a + dd + 2 * b.real)))
print("E|z1+i z2|^2 - (a+d+2Im b):", abs(I2 - (a + dd + 2 * b.imag)))

print("== eq:lor-message-aggregation (Cauchy-Binet) ==")
w = rng.uniform(0.1, 2, size=5); Z = rng.normal(size=(5, 2)) + 1j * rng.normal(size=(5, 2))
Mm = sum(w[r] * np.outer(Z[r], Z[r].conj()) for r in range(5))
rhs = sum(w[r] * w[s] * abs(Z[r, 0] * Z[s, 1] - Z[r, 1] * Z[s, 0])**2 for r in range(5) for s in range(r + 1, 5))
print("det M - sum:", abs(np.linalg.det(Mm).real - rhs))

print("== rank-one channel and depolarizing sum ==")
uu = rc()[:, 0]; vv = rc()[:, 0]; Lr = np.outer(uu, vv.conj())
print("L X L^+ = (v^+ X v) u u^+:", np.allclose(Lr @ X @ Lr.conj().T, (vv.conj() @ X @ vv) * np.outer(uu, uu.conj())))
e = np.eye(2)
Phi = sum((np.outer(e[a_], e[b_]) / np.sqrt(2)) @ X @ (np.outer(e[a_], e[b_]) / np.sqrt(2)).conj().T for a_ in range(2) for b_ in range(2))
print("sum of four rank-one maps = tr(X) I/2:", np.allclose(Phi, 0.5 * np.trace(X) * np.eye(2)))

print("== stabilizer eq:lor-positive-state-stabilizer ==")
M0h = sqrtm(M); V = expm(1j * herm(np.r_[0, rng.normal(size=3)]))
As = M0h @ V @ np.linalg.inv(M0h)
print("A M0 A^+ = M0:", np.allclose(As @ M @ As.conj().T, M), "det A:", np.round(np.linalg.det(As), 12))

print("== D^B M covariance and nabla L covariance (finite differences in one base coordinate) ==")
def path_g(c):  # c-dependent GL(2,C) frame change
    return expm(c * G1 + c**2 * G2)
G1 = rc(); G2 = rc(); Bc = rc(); B1 = rc()
def Bfun(c): return Bc + c * B1
def Mfun(c): return M + c * herm(rng_x)
rng_x = rng.normal(size=4)
h = 1e-6; c0 = 0.3
def d(f): return (f(c0 + h) - f(c0 - h)) / (2 * h)
g = path_g(c0); gi = np.linalg.inv(g)
DM = d(Mfun) + Bfun(c0) @ Mfun(c0) + Mfun(c0) @ Bfun(c0).conj().T
Bp = g @ Bfun(c0) @ gi - d(path_g) @ gi
Mp = lambda c: path_g(c) @ Mfun(c) @ path_g(c).conj().T
DMp = d(Mp) + Bp @ Mp(c0) + Mp(c0) @ Bp.conj().T
print("D^{B'}M' - g (D^B M) g^+:", np.abs(DMp - g @ DM @ g.conj().T).max())
H1 = rc(); H2 = rc(); Bj0 = rc(); Lc0 = rc(); Lc1 = rc()
def gj(c): return expm(c * H1 + c**2 * H2)
def Lf(c): return Lc0 + c * Lc1
nabL = d(Lf) + Bfun(c0) @ Lf(c0) - Lf(c0) @ Bj0
Bjp = gj(c0) @ Bj0 @ np.linalg.inv(gj(c0)) - d(gj) @ np.linalg.inv(gj(c0))
Lp = lambda c: path_g(c) @ Lf(c) @ np.linalg.inv(gj(c))
nabLp = d(Lp) + Bp @ Lp(c0) - Lp(c0) @ Bjp
print("nabla L' - g_i (nabla L) g_j^-1:", np.abs(nabLp - g @ nabL @ np.linalg.inv(gj(c0))).max())
# flat frames: B_i = -dU_i U_i^-1 gives nabla(U_i U_j^-1) = 0
Ui = path_g; Uj = gj
Bi = -d(Ui) @ np.linalg.inv(Ui(c0)); Bjf = -d(Uj) @ np.linalg.inv(Uj(c0))
Om = lambda c: Ui(c) @ np.linalg.inv(Uj(c))
print("nabla Omega_ij with induced flat connections:", np.abs(d(Om) + Bi @ Om(c0) - Om(c0) @ Bjf).max())
# pair trace identity
Ai = np.linalg.inv(Ui(c0)) @ d(Ui); Aj = np.linalg.inv(Uj(c0)) @ d(Uj)
OidO = np.linalg.inv(Om(c0)) @ d(Om)
print("Omega^-1 dOmega - U_j (A_i-A_j) U_j^-1:", np.abs(OidO - Uj(c0) @ (Ai - Aj) @ np.linalg.inv(Uj(c0))).max())
print("counterexample value tr[(dc I_2)(dc I_2)] =", np.trace(np.eye(2) @ np.eye(2)))

print("== 04: composition defect and Maurer-Cartan flatness ==")
K, Hd = 4, 2
Rr = [rng.normal(size=(K, Hd)) for _ in range(3)]; Ss = [rng.normal(size=(Hd, K)) for _ in range(3)]
Lij = Rr[0] @ Ss[1]; Ljk = Rr[1] @ Ss[2]; Lik = Rr[0] @ Ss[2]
print("L_ij L_jk - L_ik - R_i(S_j R_j - I)S_k:", np.abs(Lij @ Ljk - Lik - Rr[0] @ (Ss[1] @ Rr[1] - np.eye(Hd)) @ Ss[2]).max())
P1, P2, P3, P4 = (rng.normal(size=(3, 3)) for _ in range(4))
def Uxy(x_, y_): return expm(x_ * P1 + y_ * P2 + x_ * y_ * P3 + y_**2 * P4)
x0_, y0_, hh = 0.2, -0.4, 1e-4
def Ax(x_, y_): return np.linalg.inv(Uxy(x_, y_)) @ (Uxy(x_ + hh, y_) - Uxy(x_ - hh, y_)) / (2 * hh)
def Ay(x_, y_): return np.linalg.inv(Uxy(x_, y_)) @ (Uxy(x_, y_ + hh) - Uxy(x_, y_ - hh)) / (2 * hh)
F = (Ay(x0_ + hh, y0_) - Ay(x0_ - hh, y0_)) / (2 * hh) - (Ax(x0_, y0_ + hh) - Ax(x0_, y0_ - hh)) / (2 * hh) + Ax(x0_, y0_) @ Ay(x0_, y0_) - Ay(x0_, y0_) @ Ax(x0_, y0_)
print("F_xy for A=U^-1 dU (finite-difference noise ~1e-6):", np.abs(F).max())
