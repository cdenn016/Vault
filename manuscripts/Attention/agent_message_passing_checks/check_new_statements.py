r"""Float64 checks of the two new statements of agent_message_passing.tex.

N1 (Section 8). The receiver's channel likelihood is the Gaussian sum-product message through the
factor \psi(x_i, x_j) = N(S_Q x_i - T x_j; 0, N):
    \int \psi(x_i, x_j) N(x_j; \xi_j, C_j) dx_j = N(S_Q x_i; T \xi_j, T C_j T^T + N),
and with unit weights and independent senders the product of such messages with the prior is the
exact posterior given all records (the node update of Gaussian belief propagation).

N2 (Section 6). A Gaussian belief is fixed by a holonomy H iff H \mu = \mu and H \Sigma H^T = \Sigma;
a positive-definite fixed \Sigma exists iff H is conjugate to an orthogonal matrix, and a shear
admits only degenerate fixed covariances.
"""
from __future__ import annotations

import sys

import numpy as np

rng = np.random.default_rng(0)


def gauss_density(x: np.ndarray, m: np.ndarray, S: np.ndarray) -> float:
    r"""N(x; m, S) for a positive-definite covariance S."""
    d = x - m
    k = x.shape[0]
    return float(np.exp(-0.5 * d @ np.linalg.solve(S, d)) / np.sqrt((2 * np.pi) ** k * np.linalg.det(S)))


def spd(k: int) -> np.ndarray:
    a = rng.standard_normal((k, k))
    return a @ a.T + k * np.eye(k)


def check_n1_message(K: int = 2, s: int = 1, order: int = 80) -> float:
    r"""Gauss-Hermite quadrature of the sum-product integral against the closed form."""
    S_Q, T = rng.standard_normal((s, K)), rng.standard_normal((s, K))   # (s, K)
    N = spd(s) * 0.3
    xi_j, C_j = rng.standard_normal(K), spd(K) * 0.2
    x_i = rng.standard_normal(K)
    nodes, weights = np.polynomial.hermite_e.hermegauss(order)           # weight exp(-z^2/2)
    L = np.linalg.cholesky(C_j)
    total = 0.0
    for a, wa in zip(nodes, weights):
        for b, wb in zip(nodes, weights):
            x_j = xi_j + L @ np.array([a, b])
            total += wa * wb * gauss_density(S_Q @ x_i - T @ x_j, np.zeros(s), N)
    quad = total / (2 * np.pi)
    closed = gauss_density(S_Q @ x_i, T @ xi_j, T @ C_j @ T.T + N)
    return abs(quad - closed) / closed


def check_n1_product(K: int = 4, s: int = 2, n_send: int = 3) -> float:
    r"""Product of messages with the prior against joint conditioning on all records."""
    S_Q, T = rng.standard_normal((s, K)), rng.standard_normal((s, K))
    N = spd(s) * 0.3
    xi_i, C_i = rng.standard_normal(K), spd(K)
    xi = [rng.standard_normal(K) for _ in range(n_send)]
    C = [spd(K) * 0.2 for _ in range(n_send)]
    # information form: sum over senders of S_Q^T R_j^{-1} S_Q and S_Q^T R_j^{-1} T xi_j
    Lam, eta = np.linalg.inv(C_i), np.linalg.solve(C_i, xi_i)
    for xj, Cj in zip(xi, C):
        R = T @ Cj @ T.T + N
        Lam = Lam + S_Q.T @ np.linalg.solve(R, S_Q)
        eta = eta + S_Q.T @ np.linalg.solve(R, T @ xj)
    mean_bp, cov_bp = np.linalg.solve(Lam, eta), np.linalg.inv(Lam)
    # joint conditioning: o = (S_Q X_i - T X_j + eps_j)_j observed at 0
    A = np.vstack([S_Q] * n_send)                                         # (n s, K)
    V = A @ C_i @ A.T
    for j, Cj in enumerate(C):
        V[j * s:(j + 1) * s, j * s:(j + 1) * s] += T @ Cj @ T.T + N
    mo = np.concatenate([S_Q @ xi_i - T @ xj for xj in xi])
    G = C_i @ A.T @ np.linalg.inv(V)
    mean_ex, cov_ex = xi_i - G @ mo, C_i - G @ A @ C_i
    return max(np.abs(mean_bp - mean_ex).max(), np.abs(cov_bp - cov_ex).max())


def check_n2(K: int = 4) -> tuple[float, float, int, float]:
    A = rng.standard_normal((K, K)) + K * np.eye(K)
    Q, _ = np.linalg.qr(rng.standard_normal((K, K)))
    H = A @ Q @ np.linalg.inv(A)
    Sig = A @ A.T
    fixed = np.abs(H @ Sig @ H.T - Sig).max() / np.abs(Sig).max()
    # network: links g_i Q_ij g_j^{-1} with independent orthogonal Q_ij (not flat); Sigma_i = g_i g_i^T
    n = 5
    g = [rng.standard_normal((K, K)) + K * np.eye(K) for _ in range(n)]
    worst = 0.0
    for i in range(n):
        for j in range(i):
            Qij, _ = np.linalg.qr(rng.standard_normal((K, K)))
            Th = g[i] @ Qij @ np.linalg.inv(g[j])
            worst = max(worst, np.abs(Th @ (g[j] @ g[j].T) @ Th.T - g[i] @ g[i].T).max())
    # shear: solve H S H^T = S over symmetric 2x2 S
    Hs = np.array([[1.0, 1.0], [0.0, 1.0]])
    basis = [np.array([[1.0, 0], [0, 0]]), np.array([[0, 1.0], [1.0, 0]]), np.array([[0, 0], [0, 1.0]])]
    M = np.stack([(Hs @ B @ Hs.T - B).ravel() for B in basis], axis=1)   # (4, 3)
    _, sv, Vt = np.linalg.svd(M)
    null_dim = int((sv < 1e-12).sum()) + (3 - len(sv))
    null = sum(c * B for c, B in zip(Vt[-1], basis))
    min_eig = float(np.abs(np.linalg.eigvalsh(null)).min())
    return fixed, worst, null_dim, min_eig


if __name__ == "__main__":
    print("interpreter:", sys.executable, "| numpy", np.__version__)
    print("N1 message, quadrature vs closed form, relative error: %.2e" % check_n1_message())
    print("N1 product of messages vs joint conditioning, max abs error: %.2e" % check_n1_product())
    fixed, worst, null_dim, min_eig = check_n2()
    print("N2 conjugate-orthogonal holonomy fixes A A^T, relative error: %.2e" % fixed)
    print("N2 compatible covariances on a non-flat network, max abs error: %.2e" % worst)
    print("N2 shear: dimension of fixed symmetric matrices = %d, smallest |eigenvalue| of the solution = %.2e"
          % (null_dim, min_eig))
