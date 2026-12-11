# History and derivations for open_coh_amplification_noisy

This file holds material moved verbatim out of `open_coh_amplification_noisy.md` on 2026-12-11 to keep the record within its size budget.

## Derivations (moved verbatim from the `## Derivations` section of `open_coh_amplification_noisy.md`)


### Part (a): Noisy Circulation — Single-Agent Round-Trip Map $\bar A_{\mathfrak c}$ and Full $N$-Agent Persistent Circulation (Claims C1, C2, C3)

#### Proposition 1 (Direct-sum decomposition and rank-1 spectrum of the noisy round-trip map — Claim C1)

Let $\mathfrak c = (1 \to 2 \to \dots \to N \to 1)$ be a directed cycle of $N \ge 2$ agents with prior covariances $P_j \in \mathbb S_{++}^K$, effective codes $H_i \in \mathbb R^{r_i \times K}$ of full row rank $r_i \le K$, and assigned noise covariances $\hat R_i \in \mathbb S_+^{r_i}$ such that $S_{ji} = X_{ji} + \hat R_i \in \mathbb S_{++}^{r_i}$, where $X_{ji} = H_i P_j H_i^\top$ and $X_{ii} = H_i P_i H_i^\top$. Let $A_{ji} = \mathrm K_{ji} H_i = P_j H_i^\top S_{ji}^{-1} H_i$ be the edge gain-code map, $A_{\mathfrak c} = A_{1N} A_{N,N-1} \cdots A_{21}$ the cycle product, and
$$\bar A_{\mathfrak c} = (I_K - A_{1N}) + A_{\mathfrak c}$$
the round-trip map at base agent $1$ (`thm:coh-amplification`(b)).

1. (**Invariant subspace and unit eigenvalues** — Identity): Define $V_1 := \operatorname{col}(P_1 H_N^\top) \subseteq \mathbb R^K$. Since $H_N$ has full row rank $r_N$ and $P_1, S_{1N} \succ 0$, $\dim V_1 = r_N$ and $\dim \ker(H_N) = K - r_N$. If $v \in V_1 \cap \ker(H_N)$, then $v = P_1 H_N^\top u$ for some $u \in \mathbb R^{r_N}$ and $0 = H_N v = H_N P_1 H_N^\top u = X_{1N} u$; since $X_{1N} \succ 0$, $u = 0$ and $v = 0$. Hence
   $$\mathbb R^K = V_1 \oplus \ker(H_N).$$
   Because $A_{1N} = P_1 H_N^\top S_{1N}^{-1} H_N$ and $A_{\mathfrak c} = A_{1N}(A_{N,N-1}\cdots A_{21})$, every vector $x \in \mathbb R^K$ satisfies $A_{1N} x \in V_1$ and $A_{\mathfrak c} x \in V_1$, so $\bar A_{\mathfrak c}(V_1) \subseteq V_1$, while for $w \in \ker(H_N)$, $(I_K - A_{1N})w = w$ and $A_{\mathfrak c} w \in V_1$. In any basis adapted to $V_1 \oplus \ker(H_N)$, $\bar A_{\mathfrak c}$ is block upper triangular with diagonal blocks $\bar A_{\mathfrak c}\big|_{V_1} = (I_{V_1} - A_{1N}\big|_{V_1}) + A_{\mathfrak c}\big|_{V_1}$ on $V_1$ and $I_{\ker(H_N)}$ on $\ker(H_N)$. Consequently,
   $$\operatorname{spec}(\bar A_{\mathfrak c}) = \operatorname{spec}\bigl(\bar A_{\mathfrak c}\big|_{V_1}\bigr) \cup \{1\text{ with algebraic multiplicity }K - r_N\}.$$

2. (**Exact rank-1 formula** — Identity): When all codes have rank $r_i = 1$, write $H_i = \bm h_i^\top$ ($\bm h_i \in \mathbb R^K \setminus \{0\}$). Then $V_1 = \operatorname{span}(P_1 \bm h_N)$ is one-dimensional. On $V_1$:
   - $A_{1N}(P_1 \bm h_N) = P_1 \bm h_N (\bm h_N^\top P_1 \bm h_N + \hat R_N)^{-1} (\bm h_N^\top P_1 \bm h_N) = s_{1N} (P_1 \bm h_N)$, where
     $$s_{1N} := \frac{\|\bm h_N\|_{P_1}^2}{\|\bm h_N\|_{P_1}^2 + \hat R_N} = \frac{\mathrm{snr}_{N\to 1}}{1 + \mathrm{snr}_{N\to 1}} \in (0, 1].$$
   - Since $\operatorname{ran}(A_{\mathfrak c}) \subseteq V_1$ and $\dim V_1 = 1$, $A_{\mathfrak c}$ acts on $V_1$ as multiplication by its trace $\operatorname{tr}(A_{\mathfrak c})$.
   Therefore $\bar A_{\mathfrak c}\big|_{V_1}$ is multiplication by the scalar
   $$\lambda_{\mathrm{rt}}^{(1)} = (1 - s_{1N}) + \operatorname{tr}(A_{\mathfrak c}).$$
   When $K > 1$, $\operatorname{spec}(\bar A_{\mathfrak c}) = \{\lambda_{\mathrm{rt}}^{(1)}, 1,\dots,1\}$, so $\rho(\bar A_{\mathfrak c}) = \max\{|\lambda_{\mathrm{rt}}^{(1)}|, 1\}$, and $\rho(\bar A_{\mathfrak c}) > 1$ if and only if
   $$\operatorname{tr}(A_{\mathfrak c}) > s_{1N} \qquad \text{or} \qquad \operatorname{tr}(A_{\mathfrak c}) < -(2 - s_{1N}).$$
   By `lem:coh-rank-one`, $\operatorname{tr}(A_{\mathfrak c}) = \tau^\circ \prod_{i=1}^N s_{i^+,i}$ where $\tau^\circ := \prod_{j=1}^N \cos_{P_j}(\bm h_j, \bm h_{j^-}) \cdot \mathfrak M_{\mathfrak c}$ and $\mathfrak M_{\mathfrak c} = \prod_{i=1}^N \frac{\|\bm h_i\|_{P_i}}{\|\bm h_i\|_{P_{i^+}}}$, so the threshold $\operatorname{tr}(A_{\mathfrak c}) > s_{1N}$ is equivalently
   $$\frac{\operatorname{tr}(A_{\mathfrak c})}{s_{1N}} = \tau^\circ \prod_{i=1}^{N-1} s_{i+1, i} > 1,$$
   which is independent of $\hat R_N$.

3. (**Exact rational counterexamples refuting $\rho(\bar A_{\mathfrak c}) = \max\{\rho(A_{\mathfrak c}), 1\}$ and base-point invariance** — Proposition):
   Take $K = 2, N = 2$, $\bm h_1 = (0, 1)^\top$, and $\bm h_2 = (1, 0)^\top$.
   - *Counterexample C1(a) ($\rho(A_{\mathfrak c}) < 1 < \rho(\bar A_{\mathfrak c}^{(1)})$ and base-point asymmetry $\rho(\bar A_{\mathfrak c}^{(2)}) = 1$)*:
     Let $P_1 = \begin{pmatrix} 1 & 3/2 \\ 3/2 & 4 \end{pmatrix} \succ 0$ ($\det P_1 = 7/4$), $P_2 = \begin{pmatrix} 4 & 3/2 \\ 3/2 & 1 \end{pmatrix} \succ 0$, $\hat R_1 = 1/2$, and $\hat R_2 = 2$. Then $\|\bm h_1\|_{P_2}^2 = (P_2)_{22} = 1$, $\|\bm h_2\|_{P_1}^2 = (P_1)_{11} = 1$, so $s_{21} = \frac{1}{1 + 1/2} = \frac{2}{3}$ and $s_{12} = \frac{1}{1 + 2} = \frac{1}{3}$. By `lem:coh-rank-one`,
     $$\operatorname{tr}(A_{\mathfrak c}) = \frac{(P_1)_{21}(P_2)_{12}}{(1 + \hat R_1)(1 + \hat R_2)} = \frac{(3/2)(3/2)}{(3/2)(3)} = \frac{1}{2},$$
     so $\rho(A_{\mathfrak c}) = 1/2 < 1$. At base agent $1$, $\lambda_{\mathrm{rt}}^{(1)} = (1 - s_{12}) + \operatorname{tr}(A_{\mathfrak c}) = \frac{2}{3} + \frac{1}{2} = \frac{7}{6} > 1$, so $\rho(\bar A_{\mathfrak c}^{(1)}) = 7/6 > 1$. At base agent $2$, $\lambda_{\mathrm{rt}}^{(2)} = (1 - s_{21}) + \operatorname{tr}(A_{\mathfrak c}) = \frac{1}{3} + \frac{1}{2} = \frac{5}{6} < 1$, so $\rho(\bar A_{\mathfrak c}^{(2)}) = 1$.
   - *Counterexample C1(a') ($\rho(A_{\mathfrak c}) < 1 < \rho(\bar A_{\mathfrak c}^{(1)})$ even when $\hat R_i \succeq X_{ii}$ on every edge as in `prop:coh-no-amplification`(c))*:
     Let $P_1 = \begin{pmatrix} 1 & 3 \\ 3 & 10 \end{pmatrix} \succ 0$ ($\det P_1 = 1$), $P_2 = \begin{pmatrix} 100 & 25 \\ 25 & 7 \end{pmatrix} \succ 0$ ($\det P_2 = 75$), $\hat R_1 = 10 = X_{11}$, and $\hat R_2 = 100 = X_{22}$. Then $s_{21} = \frac{7}{7+10} = \frac{7}{17}$, $s_{12} = \frac{1}{1+100} = \frac{1}{101}$, and $\operatorname{tr}(A_{\mathfrak c}) = \frac{3 \times 25}{17 \times 101} = \frac{75}{1717} < 1$, yet $\lambda_{\mathrm{rt}}^{(1)} = \frac{100}{101} + \frac{75}{1717} = \frac{1775}{1717} > 1$.
   - *Counterexample C1(b) ($\rho(A_{\mathfrak c}) > 1 = \rho(\bar A_{\mathfrak c}^{(1)})$)*:
     Let $P_1 = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix} \succ 0$ ($\det P_1 = 1$), $P_2 = \begin{pmatrix} 5 & -2 \\ -2 & 1 \end{pmatrix} \succ 0$ ($\det P_2 = 1$), $\hat R_1 = 2/3$, and $\hat R_2 = 1$. Then $s_{21} = \frac{1}{1 + 2/3} = \frac{3}{5}$, $s_{12} = \frac{1}{1 + 1} = \frac{1}{2}$, and $\operatorname{tr}(A_{\mathfrak c}) = \frac{(2)(-2)}{(5/3)(2)} = -\frac{6}{5}$, so $\rho(A_{\mathfrak c}) = 6/5 > 1$. Yet $\lambda_{\mathrm{rt}}^{(1)} = (1 - \frac{1}{2}) - \frac{6}{5} = -\frac{7}{10} \in (-1, 1)$, so $\rho(\bar A_{\mathfrak c}^{(1)}) = 1$ and $\bar A_{\mathfrak c}^{(1)}$ has a simple spectrum on the unit circle, so $\|(\bar A_{\mathfrak c}^{(1)})^n\|$ remains bounded as $n \to \infty$. $\square$

*Checkpoint 1 (after Proposition 1)*:
1. Signs: $(I - A_{1N}) + A_{\mathfrak c}$ adds positive retention $1 - s_{1N} \in [0, 1)$ to $\operatorname{tr}(A_{\mathfrak c})$, shifting positive eigenvalues upward and negative eigenvalues toward zero.
2. Factors: No factors of 2 or $\pi$; $s_{1N}$ divides out of $\operatorname{tr}(A_{\mathfrak c})$ in the ratio $\operatorname{tr}(A_{\mathfrak c})/s_{1N}$.
3. Conventions: Matches `thm:coh-amplification`(b) at $\hat R_N = 0$, where $s_{1N} = 1$ gives $\lambda_{\mathrm{rt}}^{(1)} = \operatorname{tr}(A_{\mathfrak c})$.
4. Type: $\bar A_{\mathfrak c} \in \mathbb R^{K \times K}$ is a linear operator on world-coordinate belief perturbations; $\lambda_{\mathrm{rt}}^{(1)} \in \mathbb R$ is its eigenvalue on $V_1$.

---

#### Theorem 1 (Exact coded reduction and sharp return-noiseless bound for $\bar A_{\mathfrak c}$ — Claim C2)

Under the hypotheses of Proposition 1, define $\Phi_1 := P_1 H_N^\top X_{1N}^{-1/2} \in \mathbb R^{K \times r_N}$ and $\Phi_1^+ := X_{1N}^{-1/2} H_N \in \mathbb R^{r_N \times K}$, where $X_{1N} = H_N P_1 H_N^\top \in \mathbb S_{++}^{r_N}$.

1. (**Exact coded similarity on $V_1$** — Identity): Direct multiplication gives
   $$\Phi_1^+ \Phi_1 = X_{1N}^{-1/2} (H_N P_1 H_N^\top) X_{1N}^{-1/2} = I_{r_N}, \qquad \Phi_1 \Phi_1^+ = P_1 H_N^\top X_{1N}^{-1} H_N = \mathcal P_{1N},$$
   where $\mathcal P_{1N}$ is the noiseless projector onto $V_1 = \operatorname{col}(P_1 H_N^\top)$ along $\ker(H_N)$. Thus $\Phi_1 : \mathbb R^{r_N} \to V_1$ is a linear isomorphism with inverse $\Phi_1^+\big|_{V_1}$. Moreover,
   $$\Phi_1^+ A_{1N} = X_{1N}^{-1/2} (H_N P_1 H_N^\top) S_{1N}^{-1} H_N = (X_{1N}^{1/2} S_{1N}^{-1} X_{1N}^{1/2})(X_{1N}^{-1/2} H_N) = \Sigma_{1N} \Phi_1^+,$$
   where $\Sigma_{1N} := X_{1N}^{1/2} S_{1N}^{-1} X_{1N}^{1/2} \in \mathbb S_{++}^{r_N}$. Since $S_{1N} = X_{1N} + \hat R_N \succeq X_{1N} \succ 0$, we have $X_{1N}^{-1/2} S_{1N} X_{1N}^{-1/2} = I_{r_N} + X_{1N}^{-1/2}\hat R_N X_{1N}^{-1/2} \succeq I_{r_N}$, and inverting gives $0 \prec \Sigma_{1N} \preceq I_{r_N}$. Conjugating $\bar A_{\mathfrak c}\big|_{V_1}$ by $\Phi_1$ yields
   $$M_{\mathrm{rt}}^{(1)} := \Phi_1^+ \bar A_{\mathfrak c}\big|_{V_1} \Phi_1 = I_{r_N} - \Sigma_{1N} + \Sigma_{1N} \tilde{\mathcal C}_{\mathfrak c},$$
   where
   $$\tilde{\mathcal C}_{\mathfrak c} := \Phi_1^+ A_{N,N-1}\cdots A_{21} \Phi_1 = \Phi_1^+ \bigl(\mathcal P_{1N} A_{N,N-1}\cdots A_{21}\bigr) \Phi_1.$$

2. (**Cauchy--Schwarz matrix-convexity bound** — Proposition): Conjugate $M_{\mathrm{rt}}^{(1)}$ by $\Sigma_{1N}^{-1/2}$:
   $$\widehat M_{\mathrm{rt}}^{(1)} := \Sigma_{1N}^{-1/2} M_{\mathrm{rt}}^{(1)} \Sigma_{1N}^{1/2} = (I_{r_N} - \Sigma_{1N}) + \Sigma_{1N}^{1/2} \tilde{\mathcal C}_{\mathfrak c} \Sigma_{1N}^{1/2}.$$
   Since $0 \prec \Sigma_{1N} \preceq I_{r_N}$, both $I_{r_N} - \Sigma_{1N} \succeq 0$ and $\Sigma_{1N} \succ 0$ have symmetric square roots. For any vectors $u, v \in \mathbb R^{r_N}$,
   $$\begin{aligned}
   \bigl|u^\top \widehat M_{\mathrm{rt}}^{(1)} v\bigr| &\le \bigl|u^\top (I_{r_N} - \Sigma_{1N}) v\bigr| + \bigl|(\Sigma_{1N}^{1/2} u)^\top \tilde{\mathcal C}_{\mathfrak c} (\Sigma_{1N}^{1/2} v)\bigr| \\
   &\le \|(I_{r_N} - \Sigma_{1N})^{1/2} u\|_2 \, \|(I_{r_N} - \Sigma_{1N})^{1/2} v\|_2 + \|\tilde{\mathcal C}_{\mathfrak c}\|_2 \, \|\Sigma_{1N}^{1/2} u\|_2 \, \|\Sigma_{1N}^{1/2} v\|_2 \\
   &\le \max\bigl\{1, \|\tilde{\mathcal C}_{\mathfrak c}\|_2\bigr\} \sqrt{\|(I_{r_N} - \Sigma_{1N})^{1/2} u\|_2^2 + \|\Sigma_{1N}^{1/2} u\|_2^2} \sqrt{\|(I_{r_N} - \Sigma_{1N})^{1/2} v\|_2^2 + \|\Sigma_{1N}^{1/2} v\|_2^2} \\
   &= \max\bigl\{1, \|\tilde{\mathcal C}_{\mathfrak c}\|_2\bigr\} \|u\|_2 \|v\|_2,
   \end{aligned}$$
   where the third line uses the two-term Cauchy--Schwarz inequality $a_1 b_1 + a_2 b_2 \le \sqrt{a_1^2 + a_2^2}\sqrt{b_1^2 + b_2^2}$ and the last line uses $\|(I_{r_N} - \Sigma_{1N})^{1/2} u\|_2^2 + \|\Sigma_{1N}^{1/2} u\|_2^2 = u^\top (I_{r_N} - \Sigma_{1N} + \Sigma_{1N}) u = \|u\|_2^2$. Taking the supremum over $\|u\|_2 = \|v\|_2 = 1$ gives
   $$\rho(M_{\mathrm{rt}}^{(1)}) \le \|\widehat M_{\mathrm{rt}}^{(1)}\|_2 \le \max\bigl\{1, \|\tilde{\mathcal C}_{\mathfrak c}\|_2\bigr\}.$$

3. (**Return-noiseless edge-ratio bound** — Proposition): Insert $P_k^{1/2} P_k^{-1/2} = I_K$ between consecutive factors of $\tilde{\mathcal C}_{\mathfrak c} = X_{1N}^{-1/2} H_N A_{N,N-1}\cdots A_{21} P_1 H_N^\top X_{1N}^{-1/2}$:
   $$\tilde{\mathcal C}_{\mathfrak c} = \bigl[X_{1N}^{-1/2} H_N P_N^{1/2}\bigr] \tilde A_{(N-1\to N)} \cdots \tilde A_{(1\to 2)} \bigl[P_1^{1/2} H_N^\top X_{1N}^{-1/2}\bigr],$$
   where $\tilde A_e = P_j^{-1/2} A_{ji} P_i^{1/2}$ is the scaled edge map of `thm:coh-amplification`(a), satisfying $\|\tilde A_e\|_2 \le \bigl(\mathfrak r_e \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}\bigr)^{1/2}$. The right-hand bracket $U_{1N} := P_1^{1/2} H_N^\top X_{1N}^{-1/2}$ satisfies $U_{1N}^\top U_{1N} = X_{1N}^{-1/2} (H_N P_1 H_N^\top) X_{1N}^{-1/2} = I_{r_N}$, so $\|U_{1N}\|_2 = 1$. The left-hand bracket has squared spectral norm
   $$\bigl\|X_{1N}^{-1/2} H_N P_N^{1/2}\bigr\|_2^2 = \lambda_{\max}\bigl(X_{1N}^{-1/2} H_N P_N H_N^\top X_{1N}^{-1/2}\bigr) = \lambda_{\max}\bigl(X_{1N}^{-1} X_{NN}\bigr) = \mathfrak r_{N\to 1}^\circ.$$
   Submultiplicativity of $\|\cdot\|_2$ yields $\|\tilde{\mathcal C}_{\mathfrak c}\|_2 \le (\mathfrak r_{N\to 1}^\circ)^{1/2} \prod_{e\neq(N\to 1)} \bigl(\mathfrak r_e \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}\bigr)^{1/2}$, and combining with Proposition 1(1) proves C2. Under a common prior $P_j = P$, $\mathfrak r_{N\to 1}^\circ = 1$ and $\mathfrak r_e = \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e} \le 1$, so $(\mathfrak r_{N\to 1}^\circ)^{1/2}\prod_{e\neq(N\to 1)}(\mathfrak r_e \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e})^{1/2} \le 1$, which implies $\rho(\bar A_{\mathfrak c}) \le 1$ (with equality $\rho(\bar A_{\mathfrak c}) = 1$ whenever $r_N < K$, since $1 \in \operatorname{spec}(\bar A_{\mathfrak c})$ with multiplicity $K - r_N \ge 1$). Under heterogeneous priors, $X_{ii} \preceq e^{\operatorname{sp}(P_i\Vert P_j)} X_{ji}$ gives $\mathfrak r_{N\to 1}^\circ \le e^{\operatorname{sp}(P_N\Vert P_1)}$ and $\mathfrak r_e \le e^{\operatorname{sp}(P_i\Vert P_j)} \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}$, so $\rho(\bar A_{\mathfrak c}) \le 1$ (with equality when $r_N < K$) whenever $\sum_{(i\to j)\in\mathfrak c}\operatorname{sp}(P_i\Vert P_j) \le 2\sum_{e\neq(N\to 1)}\ln(1+\mathrm{snr}_e^{-1})$. $\square$

---

#### Theorem 2 (Full $N$-agent persistent noisy circulation — Claim C3)

Consider the $N$-agent state $x = (x_1,\dots,x_N) \in (\mathbb R^K)^N$ updated along the cycle $\mathfrak c$ by $x_k^+ = (I_K - A_{k,k-1})x_k + A_{k,k-1} x_{k-1}$ (indices modulo $N$), either synchronously ($x_k(t+1) = (I_K - A_{k,k-1})x_k(t) + A_{k,k-1}x_{k-1}(t)$, operator $\mathcal T_{\mathrm{sync}}$) or sequentially in the sweep order $k = 2, 3, \dots, N, 1$ ($x_k^{(n)} = (I_K - A_{k,k-1})x_k^{(n-1)} + A_{k,k-1}x_{k-1}^{\mathrm{curr}}$, operator $\mathcal T_{\mathrm{seq}}$).

1. (**Coded dynamics and quadratic Lyapunov energy dissipation under $\mathfrak r_e^\circ \le 1$** — Proposition): For each $k \in \{1,\dots,N\}$, decompose $\mathbb R^K = V_k \oplus \ker(H_{k-1})$ with $V_k = \operatorname{col}(P_k H_{k-1}^\top)$, $\Phi_k = P_k H_{k-1}^\top X_{k,k-1}^{-1/2}$, and $\Phi_k^+ = X_{k,k-1}^{-1/2} H_{k-1}$. On $\ker(H_{k-1})$, $I_K - A_{k,k-1}$ acts as the identity and $A_{k,k-1}$ maps all of $\mathbb R^K$ into $V_k$, so every eigenvalue of $\mathcal T_{\mathrm{sync}}$ or $\mathcal T_{\mathrm{seq}}$ outside $\operatorname{spec}(\mathcal T\big|_{\bigoplus_k V_k})$ equals $1$. On the invariant subspace $\bigoplus_{k=1}^N V_k$, setting $z_k = \Phi_k^+ x_k \in \mathbb R^{r_{k-1}}$ ($x_k = \Phi_k z_k$) and using $\Phi_k^+ A_{k,k-1} = \Sigma_{k,k-1} \Phi_k^+$ from Theorem 1(1) gives
   $$z_k^+ = (I_{r_{k-1}} - \Sigma_{k,k-1}) z_k + \Sigma_{k,k-1} y_k, \qquad y_k := \tilde C_{k,k-1} z_{k-1},$$
   where $\Sigma_{k,k-1} = X_{k,k-1}^{1/2} S_{k,k-1}^{-1} X_{k,k-1}^{1/2}$ ($0 \prec \Sigma_{k,k-1} \preceq I_{r_{k-1}}$) and
   $$\tilde C_{k,k-1} := \Phi_k^+ \Phi_{k-1} = \bigl[X_{k,k-1}^{-1/2} H_{k-1} P_{k-1}^{1/2}\bigr]\bigl[P_{k-1}^{1/2} H_{k-2}^\top X_{k-1,k-2}^{-1/2}\bigr].$$
   The right factor of $\tilde C_{k,k-1}$ is an isometry ($\|P_{k-1}^{1/2} H_{k-2}^\top X_{k-1,k-2}^{-1/2}\|_2 = 1$) and the left factor has norm $(\mathfrak r_{k-1\to k}^\circ)^{1/2} = \lambda_{\max}(X_{k,k-1}^{-1} X_{k-1,k-1})^{1/2}$, so $\|y_k\|_2^2 \le \mathfrak r_{k-1\to k}^\circ \|z_{k-1}\|_2^2$.
   Put $R_k := \Sigma_{k,k-1}^{-1} - I_{r_{k-1}} = X_{k,k-1}^{-1/2} \hat R_{k-1} X_{k,k-1}^{-1/2} \succeq 0$ and $\Delta z_k := z_k^+ - z_k$. Multiplying the update by $\Sigma_{k,k-1}^{-1} = I_{r_{k-1}} + R_k$ gives $(I_{r_{k-1}} + R_k) z_k^+ = R_k z_k + y_k$, which rearranges into the two equivalent forms
   $$y_k = z_k + (I_{r_{k-1}} + R_k)\Delta z_k, \qquad y_k = z_k^+ + R_k \Delta z_k.$$
   - Taking the squared Euclidean norm of $y_k = z_k + (I_{r_{k-1}} + R_k)\Delta z_k$ and using the polarization identity $2 z_k^\top (I + R_k)\Delta z_k = (z_k^+)^\top(I + R_k)z_k^+ - z_k^\top(I + R_k)z_k - (\Delta z_k)^\top(I + R_k)\Delta z_k$ yields
     $$(z_k^+)^\top(I + R_k)z_k^+ - z_k^\top(I + R_k)z_k = \|y_k\|_2^2 - \|z_k\|_2^2 - (\Delta z_k)^\top(R_k + R_k^2)\Delta z_k \le \mathfrak r_{k-1\to k}^\circ \|z_{k-1}\|_2^2 - \|z_k\|_2^2,$$
     since $R_k \succeq 0 \implies R_k + R_k^2 \succeq 0$.
   - Taking the squared Euclidean norm of $y_k = z_k^+ + R_k \Delta z_k$ and using the polarization identity $2(z_k^+)^\top R_k \Delta z_k = (z_k^+)^\top R_k z_k^+ - z_k^\top R_k z_k + (\Delta z_k)^\top R_k \Delta z_k$ yields
     $$(z_k^+)^\top R_k z_k^+ - z_k^\top R_k z_k = \|y_k\|_2^2 - \|z_k^+\|_2^2 - (\Delta z_k)^\top(R_k + R_k^2)\Delta z_k \le \mathfrak r_{k-1\to k}^\circ \|z_{k-1}\|_2^2 - \|z_k^+\|_2^2.$$
   Assume $\mathfrak r_e^\circ \le 1$ on every edge $e \in \mathfrak c$.
   - Under $\mathcal T_{\mathrm{sync}}$, $z_k^+ = z_k(t+1)$ and $z_{k-1} = z_{k-1}(t)$. Summing the first dissipation inequality over $k = 1,\dots,N$ telescopes $\sum_{k=1}^N (\|z_{k-1}(t)\|_2^2 - \|z_k(t)\|_2^2) = 0$, so the positive-definite quadratic norm $\mathcal E_{\mathrm{sync}}(z) := \sum_{k=1}^N z_k^\top (I + R_k) z_k = \sum_{k=1}^N z_k^\top \Sigma_{k,k-1}^{-1} z_k$ satisfies $\mathcal E_{\mathrm{sync}}(\mathcal T_{\mathrm{sync}} z) \le \mathcal E_{\mathrm{sync}}(z)$ for all $z$, which implies $\rho(\mathcal T_{\mathrm{sync}}) \le 1$.
   - Under $\mathcal T_{\mathrm{seq}}$ (sweep order $k = 2, 3, \dots, N, 1$), at step $k = 2$ the input is $z_1^{(n-1)}$ and at steps $k = 3,\dots,N, 1$ the input is the newly updated $z_{k-1}^{(n)}$. Summing the second dissipation inequality over $k = 2, 3, \dots, N, 1$ telescopes $\sum_{k=2}^N (\|z_{k-1}^{\mathrm{curr}}\|_2^2 - \|z_k^{(n)}\|_2^2) + (\|z_N^{(n)}\|_2^2 - \|z_1^{(n)}\|_2^2) = \|z_1^{(n-1)}\|_2^2 - \|z_1^{(n)}\|_2^2$, giving
     $$\sum_{k=1}^N (z_k^{(n)})^\top R_k z_k^{(n)} - \sum_{k=1}^N (z_k^{(n-1)})^\top R_k z_k^{(n-1)} \le \|z_1^{(n-1)}\|_2^2 - \|z_1^{(n)}\|_2^2.$$
     Moving $\|z_1^{(n)}\|_2^2 - \|z_1^{(n-1)}\|_2^2$ to the left side combines with $(z_1^{(n)})^\top R_1 z_1^{(n)} - (z_1^{(n-1)})^\top R_1 z_1^{(n-1)}$ to show that $\mathcal E_{\mathrm{seq}}(z) := z_1^\top(I + R_1) z_1 + \sum_{k=2}^N z_k^\top R_k z_k = z_1^\top \Sigma_{1N}^{-1} z_1 + \sum_{k=2}^N z_k^\top (\Sigma_{k,k-1}^{-1} - I_{r_{k-1}}) z_k$ satisfies $\mathcal E_{\mathrm{seq}}(\mathcal T_{\mathrm{seq}} z) \le \mathcal E_{\mathrm{seq}}(z)$ for all $z$. When $\hat R_i \succ 0$ for all $i$, every $R_k \succ 0$, so $\mathcal E_{\mathrm{seq}}$ is a positive-definite quadratic norm on $\bigoplus_{k=1}^N V_k$, proving $\rho(\mathcal T_{\mathrm{seq}}) \le 1$; for arbitrary $\hat R_i \succeq 0$, replacing $\hat R_i$ by $\hat R_i + \varepsilon I_{r_i} \succ 0$ and sending $\varepsilon \to 0^+$ yields $\rho(\mathcal T_{\mathrm{seq}}) \le 1$ by continuity of the spectral radius.

2. (**Exact rank-1 characteristic polynomials and noise-invariance of instability** — Proposition): When $r_i = 1$ ($H_i = \bm h_i^\top$), $\dim V_k = 1$, $\Sigma_{k,k-1} = s_{k,k-1} \in (0, 1]$, and $\prod_{k=1}^N (s_{k,k-1}\tilde C_{k,k-1}) = \operatorname{tr}(A_{\mathfrak c}) = \tau^\circ \prod_{k=1}^N s_{k,k-1}$ with $\tau^\circ = \operatorname{tr}(A_{\mathfrak c}^{\mathrm{noiseless}})$.
   - On $\bigoplus_{k=1}^N V_k \cong \mathbb R^N$ (ordered as $(z_1, z_2, \dots, z_N)$), $\mathcal T_{\mathrm{sync}}$ has diagonal entries $1 - s_{k,k-1}$, cyclic subdiagonal entries $c_k := s_{k,k-1}\tilde C_{k,k-1}$ at $(k, k-1)$, and zeros elsewhere. Expanding $\det(\lambda I_N - \mathcal T_{\mathrm{sync}}\big|_{\bigoplus_k V_k})$ along the first row gives the exact characteristic polynomial
     $$P_{\mathrm{sync}}(\lambda) = \det\bigl(\lambda I_N - \mathcal T_{\mathrm{sync}}\big|_{\bigoplus_k V_k}\bigr) = \prod_{k=1}^N \bigl(\lambda - (1 - s_{k,k-1})\bigr) - \prod_{k=1}^N c_k = \prod_{k=1}^N \bigl(\lambda - (1 - s_{k,k-1})\bigr) - \tau^\circ \prod_{k=1}^N s_{k,k-1}.$$
   - For $\mathcal T_{\mathrm{seq}}$ (sweep order $k = 2, 3, \dots, N, 1$), re-order the basis as $(z_2, z_3, \dots, z_N, z_1)$. In one sweep, $z^{(n)}$ satisfies $L z^{(n)} = U z^{(n-1)}$, where $L \in \mathbb R^{N \times N}$ is unit lower bidiagonal with $1$'s on the diagonal and $-c_k$ on the subdiagonal at rows $k \in \{3,\dots,N, 1\}$, and $U \in \mathbb R^{N \times N}$ has diagonal entries $1 - s_{k,k-1}$ and $(1, N)$ entry $c_2$ (all other entries zero). Since $\det L = 1$, $\mathcal T_{\mathrm{seq}}\big|_{\bigoplus_k V_k} = L^{-1} U$ has the exact characteristic polynomial
     $$P_{\mathrm{seq}}(\lambda) = \det\bigl(\lambda I_N - L^{-1} U\bigr) = \det(\lambda L - U) = \prod_{k=1}^N \bigl(\lambda - (1 - s_{k,k-1})\bigr) - \lambda^{N-1}\prod_{k=1}^N c_k = \prod_{k=1}^N \bigl(\lambda - (1 - s_{k,k-1})\bigr) - \lambda^{N-1}\tau^\circ \prod_{k=1}^N s_{k,k-1},$$
     where the determinant of $\lambda L - U$ (which has diagonal $\lambda - (1 - s_{k,k-1})$, subdiagonal $-\lambda c_k$, and $(1, N)$ entry $-c_2$) follows by Laplace expansion along the first row. Thus the eigenvalues of $\mathcal T_{\mathrm{sync}}\big|_{\bigoplus_k V_k}$ and $\mathcal T_{\mathrm{seq}}\big|_{\bigoplus_k V_k}$ are the exact roots of $P_{\mathrm{sync}}(\lambda) = 0$ and $P_{\mathrm{seq}}(\lambda) = 0$ for every $\tau^\circ \in \mathbb R$ (including $\tau^\circ = 0$).
   - *Case $|\tau^\circ| \le 1$*: For any $\lambda \in \mathbb C$ with $|\lambda| > 1$ and any $s_k \in (0, 1]$, since $1 - s_k \ge 0$, the reverse triangle inequality gives
     $$|\lambda - (1 - s_k)| \ge |\lambda| - (1 - s_k) > 1 - (1 - s_k) = s_k > 0, \qquad \left|\frac{\lambda - (1 - s_k)}{\lambda}\right| \ge 1 - \frac{1 - s_k}{|\lambda|} > s_k > 0.$$
     Multiplying over $k=1,\dots,N$ yields $\prod_{k=1}^N |\lambda - (1 - s_k)| > \prod_{k=1}^N s_k \ge |\tau^\circ|\prod_{k=1}^N s_k$ and $|\lambda|^{-(N-1)}\prod_{k=1}^N |\lambda - (1 - s_k)| > \prod_{k=1}^N s_k \ge |\tau^\circ|\prod_{k=1}^N s_k$. Thus neither $P_{\mathrm{sync}}$ nor $P_{\mathrm{seq}}$ has any root with $|\lambda| > 1$, so $\rho(\mathcal T_{\mathrm{sync}}) \le 1$ and $\rho(\mathcal T_{\mathrm{seq}}) \le 1$.
   - *Case $\tau^\circ > 1$*: At $\lambda = 1$, both polynomials evaluate to
     $$P_{\mathrm{sync}}(1) = P_{\mathrm{seq}}(1) = \prod_{k=1}^N \bigl(1 - (1 - s_{k,k-1})\bigr) - \tau^\circ \prod_{k=1}^N s_{k,k-1} = (1 - \tau^\circ)\prod_{k=1}^N s_{k,k-1} < 0,$$
     because every $s_{k,k-1} > 0$ and $\tau^\circ > 1$, whereas $\lim_{\lambda\to+\infty} P_{\mathrm{sync}}(\lambda) = \lim_{\lambda\to+\infty} P_{\mathrm{seq}}(\lambda) = +\infty$. By the intermediate value theorem, both $P_{\mathrm{sync}}$ and $P_{\mathrm{seq}}$ have a real root $\lambda > 1$ for every choice of finite assigned noises $\hat R_1,\dots,\hat R_N \ge 0$. $\square$

*Checkpoint 2 (after Theorems 1 and 2)*:
1. Signs: $P_{\mathrm{sync}}(1) = P_{\mathrm{seq}}(1) = (1 - \tau^\circ)\prod_k s_{k,k-1}$ flips sign from $\ge 0$ to $< 0$ as $\tau^\circ$ crosses $1$.
2. Factors: All $N$ noise factors $\prod_{k=1}^N s_{k,k-1}$ cancel at $\lambda = 1$ in $N$-agent persistent circulation, whereas only the single return factor $s_{1N}$ cancels in the single-agent round-trip map $\bar A_{\mathfrak c}$.
3. Conventions: At $\hat R_i = 0$, $s_{k,k-1} = 1$, so $P_{\mathrm{seq}}(\lambda) = \lambda^N - \lambda^{N-1}\tau^\circ = \lambda^{N-1}(\lambda - \tau^\circ)$, recovering the noiseless eigenvalue $\lambda = \tau^\circ$.
4. Type: $\mathcal T_{\mathrm{sync}}, \mathcal T_{\mathrm{seq}} \in \mathbb R^{NK \times NK}$ act on stacked world-coordinate perturbations $(x_1,\dots,x_N)$.

---

### Part (b): Dynamic Cycles with Posted Posterior Covariances (Claims C4 and C5)

#### Theorem 3 (Posterior Edge-Ratio Theorem — Claim C4)

Let $\mathfrak c$ be a directed cycle of $N \ge 2$ agents with reception prior covariances $P_1,\dots,P_N \in \mathbb S_{++}^K$, codes $H_i \in \mathbb R^{r_i \times K}$, and assigned noise covariances $\hat R_i \in \mathbb S_{++}^{r_i}$. For each agent $i$, let $i^-$ be its predecessor and $i^+$ its successor on $\mathfrak c$, and let
$$\widetilde P_i^+ := P_i - P_i H_{i^-}^\top S_{i,i^-}^{-1} H_{i^-} P_i, \qquad \widetilde X_{ii}^+ := H_i \widetilde P_i^+ H_i^\top, \qquad \mathfrak r_{i\to i^+}^+ := \lambda_{\max}\bigl(\hat R_i^{-1} \widetilde X_{ii}^+\bigr)$$
be agent $i$'s post-reception posterior covariance after reading $i^-$ (`prop:fw-update-subspace`), its coded posterior covariance along its outgoing code $H_i$, and the posterior edge ratio on $e = (i \to i^+)$.

1. (**Kalman posterior-gain identity** — Identity): Define $\Lambda_i^+ := P_i^{-1} + H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} \in \mathbb S_{++}^K$. Multiplying $\Lambda_i^+$ on the left by $P_i$ and on the right by $P_i H_{i^-}^\top$ gives
   $$P_i \Lambda_i^+ P_i H_{i^-}^\top = P_i H_{i^-}^\top + P_i H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} P_i H_{i^-}^\top = P_i H_{i^-}^\top \hat R_{i^-}^{-1} \bigl(\hat R_{i^-} + H_{i^-} P_i H_{i^-}^\top\bigr) = P_i H_{i^-}^\top \hat R_{i^-}^{-1} S_{i,i^-}.$$
   Also,
   $$\begin{aligned}
   \widetilde P_i^+ \Lambda_i^+ P_i &= \bigl(P_i - P_i H_{i^-}^\top S_{i,i^-}^{-1} H_{i^-} P_i\bigr)\bigl(I_K + H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} P_i\bigr) \\
   &= P_i + P_i H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} P_i - P_i H_{i^-}^\top S_{i,i^-}^{-1} \bigl(I_{r_{i^-}} + H_{i^-} P_i H_{i^-}^\top \hat R_{i^-}^{-1}\bigr) H_{i^-} P_i \\
   &= P_i + P_i H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} P_i - P_i H_{i^-}^\top S_{i,i^-}^{-1} \bigl(S_{i,i^-} \hat R_{i^-}^{-1}\bigr) H_{i^-} P_i = P_i,
   \end{aligned}$$
   so $\widetilde P_i^+ = (\Lambda_i^+)^{-1} \in \mathbb S_{++}^K$. Multiplying $P_i \Lambda_i^+ P_i H_{i^-}^\top = P_i H_{i^-}^\top \hat R_{i^-}^{-1} S_{i,i^-}$ on the left by $\widetilde P_i^+ P_i^{-1}$ and on the right by $S_{i,i^-}^{-1}$ yields the exact identity
   $$\mathrm K_{i,i^-} = P_i H_{i^-}^\top S_{i,i^-}^{-1} = \widetilde P_i^+ H_{i^-}^\top \hat R_{i^-}^{-1}.$$

2. (**Coded posterior telescope and norm factorization** — Proposition): Write each edge map as $A_{i,i^-} = \mathrm K_{i,i^-} H_{i^-}$. Because $\operatorname{spec}(UV)\setminus\{0\} = \operatorname{spec}(VU)\setminus\{0\}$, the cycle product $A_{\mathfrak c} = A_{1N} \cdots A_{21} = \mathrm K_{1N} B_{N,N-1} \cdots B_{21} H_1$ has the same nonzero spectrum as the coded cycle product $B_{\mathfrak c} := B_{1N} B_{N,N-1} \cdots B_{21}$, where $B_{i,i^-} := H_i \mathrm K_{i,i^-} = H_i P_i H_{i^-}^\top S_{i,i^-}^{-1}$. Conjugating $B_{i,i^-}$ on the left by $\hat R_i^{-1/2}$ and on the right by $\hat R_{i^-}^{1/2}$ gives
   $$\widehat B_{i,i^-} := \hat R_i^{-1/2} B_{i,i^-} \hat R_{i^-}^{1/2} = \Bigl[\hat R_i^{-1/2} H_i (\widetilde P_i^+)^{1/2}\Bigr]\Bigl[(\widetilde P_i^+)^{-1/2} \mathrm K_{i,i^-} \hat R_{i^-}^{1/2}\Bigr].$$
   Around the cycle $\mathfrak c$, the factors $\hat R_i^{\pm 1/2}$ telescope: $\hat R_1^{-1/2} B_{\mathfrak c} \hat R_1^{1/2} = \widehat B_{1N} \widehat B_{N,N-1} \cdots \widehat B_{21}$.
   - The first bracket of $\widehat B_{i,i^-}$ has squared spectral norm
     $$\bigl\|\hat R_i^{-1/2} H_i (\widetilde P_i^+)^{1/2}\bigr\|_2^2 = \lambda_{\max}\bigl(\hat R_i^{-1/2} H_i \widetilde P_i^+ H_i^\top \hat R_i^{-1/2}\bigr) = \lambda_{\max}\bigl(\hat R_i^{-1} \widetilde X_{ii}^+\bigr) = \mathfrak r_{i\to i^+}^+.$$
   - For the second bracket $W_i := (\widetilde P_i^+)^{-1/2} \mathrm K_{i,i^-} \hat R_{i^-}^{1/2}$, using $\mathrm K_{i,i^-} = P_i H_{i^-}^\top S_{i,i^-}^{-1}$ in $W_i^\top$ and $\mathrm K_{i,i^-} = \widetilde P_i^+ H_{i^-}^\top \hat R_{i^-}^{-1}$ in $W_i$ gives
     $$\begin{aligned}
     W_i^\top W_i &= \hat R_{i^-}^{1/2} S_{i,i^-}^{-1} H_{i^-} P_i (\widetilde P_i^+)^{-1} \bigl(\widetilde P_i^+ H_{i^-}^\top \hat R_{i^-}^{-1}\bigr) \hat R_{i^-}^{1/2} \\
     &= \hat R_{i^-}^{1/2} S_{i,i^-}^{-1} X_{i,i^-} \hat R_{i^-}^{-1/2} = (I_{r_{i^-}} + Y_{i,i^-})^{-1} Y_{i,i^-},
     \end{aligned}$$
     where $Y_{i,i^-} := \hat R_{i^-}^{-1/2} X_{i,i^-} \hat R_{i^-}^{-1/2} \succeq 0$. Since $\lambda_{\max}(Y_{i,i^-}) = \mathrm{snr}_{i^-\to i}$, we have
     $$\|W_i\|_2^2 = \lambda_{\max}(W_i^\top W_i) = \frac{\mathrm{snr}_{i^-\to i}}{1 + \mathrm{snr}_{i^-\to i}} < 1.$$
   Multiplying the bounds over $i = 1,\dots,N$ gives
   $$\rho(A_{\mathfrak c}) = \rho(B_{\mathfrak c}) \le \prod_{i=1}^N \|\widehat B_{i,i^-}\|_2 \le \prod_{e\in\mathfrak c}\Bigl(\mathfrak r_e^+ \frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}\Bigr)^{1/2} \le \prod_{e\in\mathfrak c}(\mathfrak r_e^+)^{1/2}.$$

3. (**Exclusion of amplification under post-reception posterior headers, with or without external sensing** — Corollary):
   - When sender $i$ posts a covariance header $P_i^+ \succeq \widetilde P_i^+$ (in particular, its exact post-reception posterior covariance $P_i^+ = \widetilde P_i^+$) and receiver $i^+$ reads at level 1 with $\hat R_i = H_i P_i^+ H_i^\top + R_{c,i}$ ($R_{c,i} \succeq 0, \hat R_i \succ 0$), we have $\hat R_i \succeq \widetilde X_{ii}^+$, so $\mathfrak r_{i\to i^+}^+ = \lambda_{\max}(\hat R_i^{-1}\widetilde X_{ii}^+) \le 1$ on every edge (with $\mathfrak r_{i\to i^+}^+ < 1$ whenever $R_{c,i} \succ 0$) and $\rho(A_{\mathfrak c}) \le \prod_{e\in\mathfrak c}\bigl(\frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}\bigr)^{1/2} < 1$. To verify that this holds even when $\hat R_i \not\succeq X_{ii}$ and $\mathfrak r_e > 1$, take $K = 2, N = 2$, $P_1 = \bigl(\begin{smallmatrix}1 & 19/10\\19/10 & 4\end{smallmatrix}\bigr) \succ 0$, $P_2 = \bigl(\begin{smallmatrix}1/10 & 9/100\\9/100 & 1/10\end{smallmatrix}\bigr) \succ 0$, $H_1 = (0\ 1)$, $H_2 = (1\ 0)$, and $\hat R_2 = 1/10 \ge \widetilde X_{22}^+$: then $S_{12} = 11/10$, $\widetilde X_{11}^+ = 4 - \frac{(19/10)^2}{11/10} = \frac{79}{110}$, and with $R_{c,1} = \frac{1}{110}$, sender $1$'s posterior header gives $\hat R_1 = \widetilde X_{11}^+ + R_{c,1} = \frac{8}{11} < X_{11} = 4$ and $S_{21} = \frac{1}{10} + \frac{8}{11} = \frac{91}{110}$, so the prior edge ratio is $\mathfrak r_{1\to 2} = \frac{4}{91/110} = \frac{440}{91} > 1$, whereas $\mathfrak r_{1\to 2}^+ = \frac{79}{80} < 1$, $\mathfrak r_{2\to 1}^+ = \frac{8209}{9100} < 1$, and $\rho(A_{\mathfrak c}) = \frac{171}{910} < 1$.
   - If agent $i$ also fuses an external/sensory signal of precision $\Gamma^{\mathrm{ext}}_i \succeq 0$, let $P_i^{\mathrm{ext}} := (P_i^{-1} + \Gamma^{\mathrm{ext}}_i)^{-1} \preceq P_i$ be its prior covariance after the external signal alone. Then its full posterior precision after both the external signal and predecessor $i^-$'s message is $(P_i^+)^{-1} = P_i^{-1} + \Gamma^{\mathrm{ext}}_i + H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} = (P_i^{\mathrm{ext}})^{-1} + H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-}$, and the linear response of its full posterior mean $m_i^+$ to $m_{i^-}^+$ is $A_{i,i^-}^{\mathrm{post}} = P_i^+ H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-} = P_i^{\mathrm{ext}} H_{i^-}^\top (H_{i^-} P_i^{\mathrm{ext}} H_{i^-}^\top + \hat R_{i^-})^{-1} H_{i^-}$. Applying Part 2 with $P_i^{\mathrm{ext}}$ in place of $P_i$ shows that $\widetilde P_i^+ = P_i^+$, so posting $H_i P_i^+ H_i^\top$ again gives $\rho(A_{\mathfrak c}^{\mathrm{post}}) \le \prod_{e\in\mathfrak c}\bigl(\frac{\mathrm{snr}_e^{\mathrm{ext}}}{1+\mathrm{snr}_e^{\mathrm{ext}}}\bigr)^{1/2} < 1$. $\square$

---

#### Proposition 2 (Amplification under lagged pre-prediction filtered posterior headers in a dynamic world — Claim C5)

In the dynamic world $\eta_{t+1} = F\eta_t + w_t$ (`def:fw-level0`), suppose each agent $i$ starts round $t$ with predicted prior covariance $P_i^-(t) = F P_i^+(t-1) F^\top + Q_i$, forms its reception gain $\mathrm K_{i,i^-} = P_i^-(t) H_{i^-}^\top (H_{i^-} P_i^-(t) H_{i^-}^\top + \hat R_{i^-})^{-1}$ using $P_i^-(t)$, and reads sender $i^-$ with the lagged filtered posterior header $\hat R_{i^-} = H_{i^-} P_{i^-}^+(t-1) H_{i^-}^\top + R_{c,i^-}$ from the filtering step of round $t-1$ (before the prediction step $P_{i^-}^-(t) = F P_{i^-}^+(t-1) F^\top + Q_{i^-}$).

1. (**General threshold $\mathfrak r_e^+ > 1$ whenever $F P_i^+(t-1) F^\top + Q_i \not\preceq P_i^+(t-1)$** — Proposition): Suppose $P_i^-(t) = F P_i^+(t-1) F^\top + Q_i \not\preceq P_i^+(t-1)$. Then there exists a vector $v \in \mathbb R^K \setminus \{0\}$ such that $v^\top P_i^-(t) v > v^\top P_i^+(t-1) v > 0$. Choose sender $i$'s code to be $H_i = v^\top$ (or any full-row-rank $H_i$ whose first row is $v^\top$). As $\hat R_{i^-} \to \infty$ (or for any incoming code $H_{i^-}$ with $H_{i^-} P_i^-(t) v = 0$), $\widetilde P_i^+(t) = P_i^-(t) - P_i^-(t) H_{i^-}^\top S_{i,i^-}^{-1} H_{i^-} P_i^-(t)$ satisfies $v^\top \widetilde P_i^+(t) v \to v^\top P_i^-(t) v$. Hence for sufficiently large $\hat R_{i^-}$ and any channel noise $R_{c,i}$ with $0 \le (R_{c,i})_{11} < v^\top (\widetilde P_i^+(t) - P_i^+(t-1)) v$, the posted lagged header $\hat R_i = H_i P_i^+(t-1) H_i^\top + R_{c,i}$ has $(\hat R_i)_{11} < (\widetilde X_{ii}^+(t))_{11}$, so $\mathfrak r_{i\to i^+}^+ = \lambda_{\max}(\hat R_i^{-1} \widetilde X_{ii}^+(t)) > 1$.

2. (**Unbounded cycle amplification** — Proposition): Take $K = 2, N = 2$, $F = \frac{1}{2} I_2$, $P_a^+(t-1) = P_b^+(t-1) = \frac{1}{5} I_2$, $R_c = \frac{1}{10}$, $\bm h_a = (0, 1)^\top$, $\bm h_b = (1, 0)^\top$, and process noise covariances
   $$Q_a = P_a^- - \frac{1}{20} I_2 = \begin{pmatrix} 19/20 & \alpha\sqrt{x} \\ \alpha\sqrt{x} & x - 1/20 \end{pmatrix}, \qquad Q_b = P_b^- - \frac{1}{20} I_2 = \begin{pmatrix} x - 1/20 & \alpha\sqrt{x} \\ \alpha\sqrt{x} & 19/20 \end{pmatrix}.$$
   For any $x \ge 1$ and $\alpha \in (0, \sqrt{\frac{19}{20}(1 - \frac{1}{20x})})$, both $Q_a \succ 0$ and $Q_b \succ 0$, while the predicted priors are $P_a^-, P_b^-$ of `ex:coh-amplification`(i) and the posted filtered posterior headers give $\hat R_a = \hat R_b = \frac{1}{5} + \frac{1}{10} = \frac{3}{10}$. By `lem:coh-rank-one`, the cycle product has spectral radius
   $$\rho(A_{\mathfrak c}) = \frac{\alpha^2 x}{(1 + 3/10)^2} = \frac{100\,\alpha^2 x}{169},$$
   which equals $\frac{324}{169} \approx 1.917160 > 1$ at $\alpha = 0.9, x = 4$ (where $\det Q_a = \det Q_b = \frac{19}{20}\cdot\frac{79}{20} - 3.24 = 0.5125 > 0$) and grows without bound as $x \to \infty$. $\square$

*Checkpoint 3 (after Theorem 3 and Proposition 2)*:
1. Signs: $\widetilde P_i^+ = P_i - P_i H_{i^-}^\top S_{i,i^-}^{-1} H_{i^-} P_i \preceq P_i$ has a minus sign from precision addition, which cancels against $+H_{i^-}^\top \hat R_{i^-}^{-1} H_{i^-}$ in $\Lambda_i^+$.
2. Factors: Both brackets of $\widehat B_{i,i^-}$ carry exponent $1/2$, matching the exponent $1/2$ in `eq:coh-edge-ratio` of `thm:coh-amplification`(a).
3. Conventions: When $\hat R_i = X_{ii} + R_{c,i} \succeq X_{ii} \succeq \widetilde X_{ii}^+$, $\mathfrak r_e^+ \le 1$ recovers `prop:coh-no-amplification`(c).
4. Type: $\widetilde P_i^+ \in \mathbb S_{++}^K$ is a state-space covariance; $\widehat B_{i,i^-} \in \mathbb R^{r_i \times r_{i^-}}$ is a dimensionless coded transfer operator.

---

### Part (c): Common Code of Rank $\ge 2$ with Sender-Specific Noise Covariances (Claims C6 and C7)

#### Lemma 1 (Self-contained Kantorovich dilation bound for $0 \preceq E \preceq s I_{r_c}$)

For every symmetric positive-definite matrix $M \in \mathbb S_{++}^{r_c}$ with condition number $\kappa(M) = \lambda_{\max}(M)/\lambda_{\min}(M) \ge 1$ and every symmetric matrix $E \in \mathbb S^{r_c}$ satisfying $0 \preceq E \preceq s I_{r_c}$ ($s > 0$),
$$\|M^{-1} E M\|_2 \le s\,\frac{\kappa(M)^2 + 1}{2\kappa(M)},$$
with equality attained when $E = s\,u u^\top$ for $u = \frac{1}{\sqrt{2}}(e_{\max} + e_{\min})$, where $e_{\max}, e_{\min}$ are orthonormal eigenvectors of $M$ corresponding to $\lambda_{\max}(M)$ and $\lambda_{\min}(M)$.

*Proof*:
1. (**Reduction from $0 \preceq E \preceq s I_{r_c}$ to orthogonal projections via Abel summation** — Identity): Let $E = \sum_{k=1}^{r_c} \lambda_k u_k u_k^\top$ be an eigendecomposition of $E$ with $0 =: \lambda_0 \le \lambda_1 \le \dots \le \lambda_{r_c} \le s$ and orthonormal eigenvectors $u_1,\dots,u_{r_c}$. For each $m \in \{1,\dots,r_c\}$, define the orthogonal projection $\Pi_m := \sum_{k=m}^{r_c} u_k u_k^\top$ ($\Pi_m^2 = \Pi_m = \Pi_m^\top$). Summation by parts gives
   $$E = \sum_{m=1}^{r_c} (\lambda_m - \lambda_{m-1}) \Pi_m, \qquad \lambda_m - \lambda_{m-1} \ge 0, \qquad \sum_{m=1}^{r_c} (\lambda_m - \lambda_{m-1}) = \lambda_{r_c} \le s.$$
   By the triangle inequality for $\|\cdot\|_2$,
   $$\|M^{-1} E M\|_2 \le \sum_{m=1}^{r_c} (\lambda_m - \lambda_{m-1}) \|M^{-1} \Pi_m M\|_2 \le s \max_{\Pi^2 = \Pi = \Pi^\top} \|M^{-1} \Pi M\|_2.$$

2. (**Reduction from arbitrary-rank orthogonal projections to unit vectors** — Proposition): Let $\Pi \in \mathbb S^{r_c}$ be any orthogonal projection ($\Pi^2 = \Pi = \Pi^\top$) and let $v \in \mathbb R^{r_c}$ with $\|v\|_2 = 1$. If $\Pi M v = 0$, then $\|M^{-1} \Pi M v\|_2 = 0$. Otherwise, define the unit vector $u := \frac{\Pi M v}{\|\Pi M v\|_2} \in \operatorname{ran}(\Pi)$ ($\|u\|_2 = 1$). Since $\Pi u = u$, we have $\|\Pi M v\|_2 = u^\top (\Pi M v) = (\Pi u)^\top M v = u^\top M v \le \|M u\|_2 \|v\|_2 = \|M u\|_2$. Therefore,
   $$\|M^{-1} \Pi M v\|_2 = \bigl\|M^{-1} \bigl(\|\Pi M v\|_2 u\bigr)\bigr\|_2 = \|\Pi M v\|_2 \, \|M^{-1} u\|_2 \le \|M u\|_2 \, \|M^{-1} u\|_2 = \sqrt{(u^\top M^2 u)(u^\top M^{-2} u)}.$$

3. (**Two-line proof of the Kantorovich inequality** — Proposition): Put $A := M^2 \in \mathbb S_{++}^{r_c}$, whose eigenvalues lie in $[a, b]$ with $a = \lambda_{\min}(M)^2 > 0$, $b = \lambda_{\max}(M)^2$, and $b/a = \kappa(M)^2$. Since every eigenvalue $\nu \in [a, b]$ of $A$ satisfies $(b - \nu)(\nu - a) \ge 0$, i.e., $\nu + ab\nu^{-1} \le a + b$, functional calculus on the diagonalized matrix $A$ gives $A + ab A^{-1} \preceq (a + b) I_{r_c}$. For any unit vector $u \in \mathbb R^{r_c}$, taking the quadratic form and applying the arithmetic-geometric mean inequality gives
   $$\sqrt{(u^\top A u)(u^\top A^{-1} u)} = \frac{1}{\sqrt{ab}}\sqrt{(u^\top A u)(ab\,u^\top A^{-1} u)} \le \frac{u^\top A u + ab\,u^\top A^{-1} u}{2\sqrt{ab}} \le \frac{a + b}{2\sqrt{ab}} = \frac{\kappa(M)^2 + 1}{2\kappa(M)}.$$
   At $u = \frac{1}{\sqrt{2}}(e_{\max} + e_{\min})$ and $E = s\,u u^\top$, $u^\top A u = \frac{a+b}{2}$ and $u^\top A^{-1} u = \frac{a^{-1}+b^{-1}}{2} = \frac{a+b}{2ab}$, attaining equality. $\square$

---

#### Theorem 4 (Cyclic noise-spread bound and Kantorovich projective-distance bound — Claim C6)

Let all senders on the cycle $\mathfrak c$ share a common code $H_i = H \in \mathbb R^{r_c \times K}$ of full row rank $r_c \ge 2$, read with sender-specific assigned noise covariances $\hat R_1,\dots,\hat R_N \in \mathbb S_{++}^{r_c}$ (indices modulo $N$, with $\hat R_0 \equiv \hat R_N$). Set $X_j = H P_j H^\top \in \mathbb S_{++}^{r_c}$ and $B_j = X_j(X_j + \hat R_{j-1})^{-1} \in \mathbb R^{r_c \times r_c}$. As in the proof of `prop:coh-no-amplification`(d), $H A_{j,j-1} = B_j H$, so $\operatorname{spec}(A_{\mathfrak c})\setminus\{0\} = \operatorname{spec}(B_{\mathfrak c})\setminus\{0\}$ where $B_{\mathfrak c} = B_N B_{N-1} \cdots B_1$. Moreover,
$$B_j = \hat R_{j-1}^{1/2} E_j \hat R_{j-1}^{-1/2}, \qquad E_j := Y_j(I_{r_c} + Y_j)^{-1}, \qquad Y_j := \hat R_{j-1}^{-1/2} X_j \hat R_{j-1}^{-1/2} \in \mathbb S_{++}^{r_c},$$
so $E_j \in \mathbb S_{++}^{r_c}$ satisfies $0 \prec E_j \preceq s_j I_{r_c}$ with $s_j := \|E_j\|_2 = \frac{\mathrm{snr}_{j-1\to j}}{1 + \mathrm{snr}_{j-1\to j}} < 1$.

1. (**Cyclic noise-spread bound** — Proposition): Write $\hat R_N^{-1/2} B_{\mathfrak c} \hat R_N^{1/2}$ by inserting $\hat R_{j-1}^{-1/2} \hat R_{j-1}^{1/2} = I_{r_c}$:
   $$\hat R_N^{-1/2} B_{\mathfrak c} \hat R_N^{1/2} = \bigl(\hat R_N^{-1/2} \hat R_{N-1}^{1/2}\bigr) E_N \bigl(\hat R_{N-1}^{-1/2} \hat R_{N-2}^{1/2}\bigr) E_{N-1} \cdots \bigl(\hat R_1^{-1/2} \hat R_N^{1/2}\bigr) E_1.$$
   Since $\|\hat R_j^{-1/2} \hat R_{j-1}^{1/2}\|_2 = \lambda_{\max}(\hat R_j^{-1}\hat R_{j-1})^{1/2} = \exp\bigl(\frac{1}{2}\operatorname{sp}(\hat R_{j-1}\Vert\hat R_j)\bigr)$, submultiplicativity gives
   $$\rho(A_{\mathfrak c}) = \rho(B_{\mathfrak c}) \le \exp\Bigl(\frac{1}{2}\mathcal S_{\mathfrak c}(\hat R)\Bigr) \prod_{e\in\mathfrak c}\frac{\mathrm{snr}_e}{1+\mathrm{snr}_e}, \qquad \mathcal S_{\mathfrak c}(\hat R) := \sum_{j=1}^N \operatorname{sp}(\hat R_{j-1}\Vert\hat R_j).$$
   For each $j$, $\lambda_{\max}(\hat R_j^{-1}\hat R_{j-1}) \ge (\det(\hat R_j^{-1}\hat R_{j-1}))^{1/r_c}$, with equality if and only if all eigenvalues of $\hat R_j^{-1}\hat R_{j-1}$ are equal ($\hat R_{j-1} = \alpha_{j-1,j}\hat R_j$). Taking the logarithm and summing over $j = 1,\dots,N$ gives $\mathcal S_{\mathfrak c}(\hat R) \ge \frac{1}{r_c}\ln\prod_{j=1}^N \det(\hat R_j^{-1}\hat R_{j-1}) = 0$, with $\mathcal S_{\mathfrak c}(\hat R) = 0$ if and only if $\hat R_i = \alpha_i \hat R_0$ for all $i$.

2. (**Kantorovich projective-distance bound** — Proposition): Fix any reference matrix $\hat R_\ast \in \mathbb S_{++}^{r_c}$ and conjugate $B_{\mathfrak c}$ by $\hat R_\ast^{-1/2}$:
   $$\hat R_\ast^{-1/2} B_{\mathfrak c} \hat R_\ast^{1/2} = \prod_{j=1}^N \bigl(\hat R_\ast^{-1/2} B_j \hat R_\ast^{1/2}\bigr) = \prod_{j=1}^N \bigl(L_{j-1} E_j L_{j-1}^{-1}\bigr), \qquad L_{j-1} := \hat R_\ast^{-1/2} \hat R_{j-1}^{1/2}.$$
   Take the polar decomposition $L_{j-1} = U_{j-1} M_{j-1}^{-1}$, where $U_{j-1} \in \mathrm O(r_c)$ is orthogonal and $M_{j-1} := (L_{j-1}^\top L_{j-1})^{-1/2} = (\hat R_{j-1}^{1/2} \hat R_\ast^{-1} \hat R_{j-1}^{1/2})^{-1/2} \in \mathbb S_{++}^{r_c}$. The eigenvalues of $M_{j-1}^2 = (\hat R_{j-1}^{1/2} \hat R_\ast^{-1} \hat R_{j-1}^{1/2})^{-1}$ are the eigenvalues of $\hat R_\ast \hat R_{j-1}^{-1}$, so $\kappa(M_{j-1})^2 = \kappa(\hat R_\ast^{-1}\hat R_{j-1}) = \exp d_{\mathrm H}(\hat R_{j-1}, \hat R_\ast)$. By orthogonal invariance of $\|\cdot\|_2$ and Lemma 1,
   $$\bigl\|L_{j-1} E_j L_{j-1}^{-1}\bigr\|_2 = \bigl\|U_{j-1} M_{j-1}^{-1} E_j M_{j-1} U_{j-1}^\top\bigr\|_2 = \bigl\|M_{j-1}^{-1} E_j M_{j-1}\bigr\|_2 \le s_j\,\frac{\kappa(\hat R_\ast^{-1}\hat R_{j-1}) + 1}{2\sqrt{\kappa(\hat R_\ast^{-1}\hat R_{j-1})}} = s_j \cosh\Bigl(\frac{1}{2} d_{\mathrm H}(\hat R_{j-1}, \hat R_\ast)\Bigr).$$
   Multiplying over $j = 1,\dots,N$ yields C6(2). $\square$

---

#### Theorem 5 (Proportional-noise characterization and exact worst-case spectral radius — Claim C7)

Under the hypotheses of Theorem 4:

1. (**Sufficiency of proportional noises for $A_{\mathfrak c}$ and $\bar A_{\mathfrak c}$** — Proposition): If $\hat R_i = \alpha_i \hat R_0$ ($\alpha_i > 0, \hat R_0 \in \mathbb S_{++}^{r_c}$), then choosing $\hat R_\ast = \hat R_0$ gives $d_{\mathrm H}(\hat R_{j-1}, \hat R_0) = 0$ for every $j$, so Theorem 4(2) gives $\rho(A_{\mathfrak c}) \le \prod_{e\in\mathfrak c}\frac{\mathrm{snr}_e}{1+\mathrm{snr}_e} < 1$ for all priors $P_1,\dots,P_N \succ 0$. Moreover, for the noisy round-trip map $\bar A_{\mathfrak c} = (I_K - A_{1N}) + A_{\mathfrak c}$, on $V_1 = \operatorname{col}(P_1 H^\top)$ the map $\hat R_0^{-1/2} H \bar A_{\mathfrak c}\big|_{V_1} P_1 H^\top X_1^{-1} \hat R_0^{1/2}$ equals $(I_{r_c} - E_1) + E_1 E_N E_{N-1}\cdots E_2$ where $E_j = \hat R_0^{-1/2} B_j \hat R_0^{1/2} \in \mathbb S_{++}^{r_c}$ satisfies $0 \prec E_j \preceq s_j I_{r_c} \prec I_{r_c}$. Conjugating by $E_1^{-1/2}$ gives $(I_{r_c} - E_1) + E_1^{1/2}(E_N\cdots E_2)E_1^{1/2}$, whose spectral norm is at most $\max\{1, \prod_{j=2}^N s_j\} = 1$ by the Cauchy--Schwarz bound of Theorem 1(2). Hence $\rho(\bar A_{\mathfrak c}\big|_{V_1}) \le 1$, so $\rho(\bar A_{\mathfrak c}) \le 1$ (and $\rho(\bar A_{\mathfrak c}) = 1$ whenever $r_c < K$, by Proposition 1(1)).

2. (**Necessity of proportional noises and explicit amplifying family when proportionality fails** — Proposition): Suppose $(\hat R_1,\dots,\hat R_N)$ are not all proportional to a single matrix. Fix any pair of distinct senders $1 \le a < b \le N$ with $\kappa_{ab} := \kappa(\hat R_a^{-1}\hat R_b) > 1$. Because $H$ has full row rank $r_c$, it has a right inverse $H^+ = H^\top(H H^\top)^{-1}$, and for any $X_j \in \mathbb S_{++}^{r_c}$ the prior $P_j := H^+ X_j (H^+)^\top + (I_K - H^+ H) \in \mathbb S_{++}^K$ satisfies $H P_j H^\top = X_j$.
   For any vectors $u_1,\dots,u_N \in \mathbb R^{r_c}\setminus\{0\}$ and parameters $s > 0, \varepsilon > 0$, choose $X_j(s,\varepsilon) := s\,u_j u_j^\top + \varepsilon I_{r_c} \in \mathbb S_{++}^{r_c}$. As $\varepsilon \to 0^+$, by the Sherman--Morrison formula,
   $$\lim_{\varepsilon\to 0^+} B_j(s,\varepsilon) = s\,u_j u_j^\top \bigl(s\,u_j u_j^\top + \hat R_{j-1}\bigr)^{-1} = \frac{s\,u_j u_j^\top \hat R_{j-1}^{-1}}{1 + s\,u_j^\top \hat R_{j-1}^{-1} u_j},$$
   and then taking $s \to \infty$ gives the rank-1 operator $B_j^\infty := \lim_{s\to\infty}\lim_{\varepsilon\to 0^+} B_j(s,\varepsilon) = \frac{u_j u_j^\top \hat R_{j-1}^{-1}}{u_j^\top \hat R_{j-1}^{-1} u_j}$. Writing $B_{i+1}^\infty = \frac{u_{i+1} u_{i+1}^\top \hat R_i^{-1}}{u_{i+1}^\top \hat R_i^{-1} u_{i+1}}$ for $i = j - 1 \in \{1,\dots,N\}$ (indices modulo $N$), the product $B_{\mathfrak c}^\infty = B_N^\infty B_{N-1}^\infty \cdots B_1^\infty$ has rank at most $1$, and since the right factor $u_{i+1}^\top \hat R_i^{-1}$ of $B_{i+1}^\infty$ contracts against the left vector $u_i$ of $B_i^\infty$, its trace is
   $$\operatorname{tr}(B_{\mathfrak c}^\infty) = \prod_{i=1}^N \frac{u_{i+1}^\top \hat R_i^{-1} u_i}{u_{i+1}^\top \hat R_i^{-1} u_{i+1}}.$$
   Assign $u_k := v_2$ for all $k \in \{a+1,\dots,b\}$ and $u_k := v_1$ for all $k \in \{1,\dots,a\}\cup\{b+1,\dots,N\}$. Then:
   - At $i = a$, $u_a = v_1$ and $u_{a+1} = v_2$, contributing the factor $\frac{v_2^\top \hat R_a^{-1} v_1}{v_2^\top \hat R_a^{-1} v_2}$.
   - At $i = b$, $u_b = v_2$ and $u_{b+1} = v_1$, contributing the factor $\frac{v_1^\top \hat R_b^{-1} v_2}{v_1^\top \hat R_b^{-1} v_1}$.
   - At every $i \notin \{a, b\}$, $u_{i+1} = u_i$, so the factor $\frac{u_{i+1}^\top \hat R_i^{-1} u_i}{u_{i+1}^\top \hat R_i^{-1} u_{i+1}} = 1$.
   Multiplying over $i = 1,\dots,N$ gives
   $$\operatorname{tr}(B_{\mathfrak c}^\infty) = \frac{(v_1^\top \hat R_b^{-1} v_2)(v_2^\top \hat R_a^{-1} v_1)}{(v_1^\top \hat R_b^{-1} v_1)(v_2^\top \hat R_a^{-1} v_2)}.$$
   Let $w_1, w_2 \in \mathbb R^{r_c}$ be generalized eigenvectors of $(\hat R_a, \hat R_b)$ corresponding to $\mu_{\max} = \lambda_{\max}(\hat R_b^{-1}\hat R_a)$ and $\mu_{\min} = \lambda_{\min}(\hat R_b^{-1}\hat R_a)$, normalized so that $w_p^\top \hat R_b^{-1} w_q = \delta_{pq}$; then $w_1^\top \hat R_a^{-1} w_1 = \mu_{\max}^{-1}$, $w_2^\top \hat R_a^{-1} w_2 = \mu_{\min}^{-1}$, $w_1^\top \hat R_a^{-1} w_2 = 0$, and $\mu_{\max}/\mu_{\min} = \kappa_{ab}$. Setting $m := \sqrt{\kappa_{ab}} > 1$ (so $\mu_{\min}^{-1} = \kappa_{ab}\mu_{\max}^{-1} = m^2\mu_{\max}^{-1}$), choose
   $$v_1 := w_1 + w_2, \qquad v_2 := m\,w_1 + w_2.$$
   Then:
   - $v_1^\top \hat R_b^{-1} v_1 = 1 + 1 = 2$,
   - $v_1^\top \hat R_b^{-1} v_2 = m + 1$,
   - $v_2^\top \hat R_a^{-1} v_2 = m^2\mu_{\max}^{-1} + \mu_{\min}^{-1} = m^2\mu_{\max}^{-1} + m^2\mu_{\max}^{-1} = 2 m^2\mu_{\max}^{-1}$,
   - $v_2^\top \hat R_a^{-1} v_1 = m\mu_{\max}^{-1} + \mu_{\min}^{-1} = m\mu_{\max}^{-1} + m^2\mu_{\max}^{-1} = m(m + 1)\mu_{\max}^{-1}$.
   Substituting these four exact values into $\operatorname{tr}(B_{\mathfrak c}^\infty)$ gives
   $$\operatorname{tr}(B_{\mathfrak c}^\infty) = \frac{(m + 1) \cdot m(m + 1)\mu_{\max}^{-1}}{2 \cdot 2 m^2\mu_{\max}^{-1}} = \frac{(m + 1)^2}{4m} = \frac{(\sqrt{\kappa_{ab}} + 1)^2}{4\sqrt{\kappa_{ab}}} = \cosh^2\Bigl(\frac{1}{4} d_{\mathrm H}(\hat R_a, \hat R_b)\Bigr) > 1.$$
   By continuity of eigenvalues, for sufficiently small $\varepsilon > 0$ and sufficiently large $s > 0$, $\rho(A_{\mathfrak c}) > 1$.

3. (**Exact closed-form supremum for $N = 2$** — Corollary): When $N = 2$, let $\hat R_\ast = \hat R_1 \# \hat R_2 := \hat R_1^{1/2}(\hat R_1^{-1/2}\hat R_2\hat R_1^{-1/2})^{1/2}\hat R_1^{1/2}$ be the metric geometric mean of $\hat R_1$ and $\hat R_2$. Then $\hat R_\ast^{-1}\hat R_2 = \hat R_1^{-1/2}(\hat R_1^{-1/2}\hat R_2\hat R_1^{-1/2})^{1/2}\hat R_1^{1/2}$ and $\hat R_\ast^{-1}\hat R_1 = \hat R_1^{-1/2}(\hat R_1^{-1/2}\hat R_2\hat R_1^{-1/2})^{-1/2}\hat R_1^{1/2}$ both have condition number $\sqrt{\kappa(\hat R_1^{-1}\hat R_2)}$. Substituting $\hat R_\ast$ into Theorem 4(2) gives $\rho(A_{\mathfrak c}) \le s_1 s_2 \frac{(\sqrt{\kappa(\hat R_1^{-1}\hat R_2)} + 1)^2}{4\sqrt{\kappa(\hat R_1^{-1}\hat R_2)}} < \frac{(\sqrt{\kappa(\hat R_1^{-1}\hat R_2)} + 1)^2}{4\sqrt{\kappa(\hat R_1^{-1}\hat R_2)}}$, and Part 2 attains this upper bound in the limit $\varepsilon \to 0^+, s \to \infty$. $\square$

*Checkpoint 4 (after Lemma 1 and Theorems 4 and 5)*:
1. Signs: $d_{\mathrm H}(\hat R_a, \hat R_b) = \operatorname{sp}(\hat R_a\Vert\hat R_b) + \operatorname{sp}(\hat R_b\Vert\hat R_a) \ge 0$ is symmetric and vanishes iff $\hat R_a = \alpha \hat R_b$.
2. Factors: The factor $1/4$ in $\cosh^2(\frac{1}{4}d_{\mathrm H}(\hat R_1,\hat R_2))$ arises because the geometric mean $\hat R_1\#\hat R_2$ splits $d_{\mathrm H}(\hat R_1,\hat R_2)$ in half ($1/2$) and Lemma 1 takes $\cosh(\frac{1}{2} d_{\mathrm H}(\hat R_i, \hat R_\ast))$.
3. Conventions: At $\sqrt{\kappa} = 3$ ($\kappa = 9$), $\frac{(\sqrt{\kappa}+1)^2}{4\sqrt{\kappa}} = \frac{16}{12} = \frac{4}{3} = 1.33333333$, matching `verify_coh_amplification_noisy_output.txt`.
4. Type: $\mathcal S_{\mathfrak c}(\hat R)$ and $d_{\mathrm H}(\hat R_a, \hat R_b)$ are dimensionless projective invariants on the cone $\mathbb S_{++}^{r_c}$.
