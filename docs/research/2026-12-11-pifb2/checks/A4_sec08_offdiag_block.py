"""A4 check: Eq. (mass_sigma_offdiagonal) entrywise, by exact differentiation of the gradient formula
(no second differences): d/dSigma_k of grad_{Sigma_i} and comparison with the Kronecker block. K=3."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from numpy.linalg import inv, norm
rng = np.random.default_rng(7)
K = 3
def spd():
    A = rng.normal(size=(K, K)); return (A @ A.T + K * np.eye(K)) / K
def sym():
    A = rng.normal(size=(K, K)); return (A + A.T) / 2
vec = lambda X: X.reshape(-1, order="F")
Oik = np.eye(K) + 0.5 * rng.normal(size=(K, K)); Oki = np.eye(K) + 0.5 * rng.normal(size=(K, K))  # independent links (Regime II without reversal)
Si, Sk = spd(), spd(); mi, mk = rng.normal(size=K), rng.normal(size=K)
bik, bki = 0.7, 1.9
def grad_Si(Si, Sk):
    """d/dSigma_i of  b_ik KL(q_i || O_ik q_k) + b_ki KL(q_k || O_ki q_i)  (symmetric matrix gradient)"""
    g = bik * 0.5 * (inv(Oik @ Sk @ Oik.T) - inv(Si))
    tL = inv(Oki @ Si @ Oki.T); d = Oki @ mi - mk
    g += bki * 0.5 * Oki.T @ (tL - tL @ (Sk + np.outer(d, d)) @ tL) @ Oki
    return g
A = inv(Oik).T @ inv(Sk); B = inv(Oki).T @ inv(Si)
M = -0.5 * bik * np.kron(A, A) - 0.5 * bki * np.kron(B, B).T
worst = 0.0
for _ in range(20):
    V, W = sym(), sym(); h = 1e-6
    fd = np.trace(V @ (grad_Si(Si, Sk + h * W) - grad_Si(Si, Sk - h * W))) / (2 * h)
    worst = max(worst, abs(fd - vec(V) @ M @ vec(W)) / abs(fd))
print(f"max relative error of the boxed off-diagonal block over 20 symmetric direction pairs: {worst:.3e}")
# the same block with the transpose on the second factor removed (to show that the transpose matters)
M2 = -0.5 * bik * np.kron(A, A) - 0.5 * bki * np.kron(B, B)
V, W = sym(), sym(); h = 1e-6
fd = np.trace(V @ (grad_Si(Si, Sk + h * W) - grad_Si(Si, Sk - h * W))) / (2 * h)
print(f"without the transpose: relative error {abs(fd - vec(V) @ M2 @ vec(W)) / abs(fd):.3e}")
