# Heat-Bath Stationary Law and Existence Threshold for Nonsymmetric $K$ (`open:obj-strategic`(a))

- Status: active
- Opened: 2026-11-21
- Updated: 2026-11-21
- Sessions: 1

## Target

- Source: `Collective_Agents/sections/ext3_obj.tex` (`def:obj-quadratic`, lines 7–13; `thm:obj-rotation`, lines 15–30; `prop:obj-protocol`, lines 34–40; `prop:obj-identification`, lines 93–95; `open:obj-strategic`(a), lines 164–166), `Collective_Agents/sections/appext3_obj.tex` (`eq:obj-update`, lines 3–10; `lem:obj-moments`, lines 32–42; proof of `prop:obj-protocol`, lines 44–60; realizability of $K$, line 121), and `Collective_Agents/sections/chkext3_obj.tex` (`chk:obj-protocol`, lines 11–13).
- Locked statement: Solve `open:obj-strategic`(a) (`ext3_obj.tex`, line 165): *"Determine the heat-bath stationary law and its existence threshold for nonsymmetric $K$ beyond two scalar members; \cref{lem:obj-moments} gives only the second-moment criterion."* Specifically, for quadratic deliberation (`def:obj-quadratic`) with $n \ge 2$ members, act dimensions $d_1, \dots, d_n \ge 1$ ($d_u = \sum_{i=1}^n d_i$), block-diagonal SPD $K_{\mathrm{d}} = \operatorname{blockdiag}(K_{ii}) \succ 0$, arbitrary (possibly nonsymmetric, possibly singular) interaction matrix $K = (K_{ij}) \in \mathbb{R}^{d_u \times d_u}$, arbitrary loads $\mathsf{h} \in \mathbb{R}^{d_u}$, and precision $\gamma > 0$: (i) determine the exact necessary and sufficient threshold for the existence of a stationary probability law of heat-bath deliberation (with no moment assumption), (ii) characterize the stationary law (uniqueness, convergence, representation, Gaussianity vs. non-Gaussianity, and finite vs. infinite Gaussian-mixture structure), (iii) compare the exact threshold against the second-moment criterion $\rho(\mathcal{T}) < 1$ of `lem:obj-moments`, the mean criterion $\rho(\bar{\mathsf{A}}) < 1$, and Langevin stability $\min \operatorname{Re}\lambda(K) > 0$, and (iv) construct sharp explicit counterexamples wherever naive extensions of the two-scalar-member result (`prop:obj-protocol`) fail.
- Falsifier: Any realizable interaction matrix $K$ with $K_{\mathrm{d}} \succ 0$ violating the claimed equivalence ($\exists$ stationary law $\iff \lambda_1 < 0$), any nonsymmetric $K$ admitting a Gaussian stationary law, any $n = 2$ vector-act $K$ violating $\lambda_1 = \frac{1}{4}\ln \rho(M)$ or $\rho(\mathcal{T}) = \frac{1+\rho(M)}{2}$ or the two-component Gaussian mixture formula, or failure of any explicit counterexample (`K_{(2,2)}`, `K(c)`, directed $n$-cycle, `K_{(3)}`) to satisfy every stated hypothesis and conclusion.
- May assume: `def:obj-quadratic`, `eq:obj-update`, `thm:obj-rotation`(b)–(c), `lem:obj-moments`, realizability of every block matrix $K$ with $K_{ii} = K_{ii}^\top \succ 0$ (`appext3_obj.tex`, line 121), and standard real/linear algebra and measure-theoretic probability (Fekete's subadditive lemma, Tonelli/Dominated Convergence/Fatou, SLLN, Birkhoff's ergodic theorem on the i.i.d. Bernoulli shift, Gelfand's spectral radius formula, finite-dimensional Krein–Rutman theorem).
- Must not assume: Invertibility or symmetry of $K$ (unless deduced), finiteness of first or second moments of a candidate stationary law, Bougerol–Picard (1992) as an unchecked black box (both sufficiency and necessity of $\lambda_1 < 0$ are proved self-contained here), or Gaussianity/finite-mixture form of $\mu$.
- Alternative forms: Complete exact resolution for all $n \ge 2$ and arbitrary $d_1, \dots, d_n \ge 1$, together with closed-form characterizations for $n = 2$ vector acts and directed $n$-cycles, plus explicit counterexample families for every qualitative divergence beyond two scalar members.
- Test instance: Two-scalar-member rotation of `prop:obj-protocol`(a) and `chk:obj-protocol`: $K = \bigl(\begin{smallmatrix} 1 & c \\ -c & 1 \end{smallmatrix}\bigr)$, $\mathsf{h} = 0$, $c = 0.5$, $\gamma = 2$, where $\chi = -c^2 = -0.25$, $\rho(\bar{\mathsf{A}}) = \sqrt{1+c^2}/2 = \sqrt{5}/4 \approx 0.559017$, $\rho(\mathcal{T}) = (1+c^2)/2 = 0.625$, $\lambda_1 = \frac{1}{4}\ln(c^2) = -\frac{1}{2}\ln 2 \approx -0.346574$, and $\mu = \frac{1}{2}\mathcal{N}(0, \frac{2}{3}\bigl(\begin{smallmatrix} 1 & -0.5 \\ -0.5 & 1 \end{smallmatrix}\bigr)) + \frac{1}{2}\mathcal{N}(0, \frac{2}{3}\bigl(\begin{smallmatrix} 1 & 0.5 \\ 0.5 & 1 \end{smallmatrix}\bigr))$.
- Out of scope: Non-quadratic preferences, interacting effects ($\mathcal{B}_{\mathrm{int}} \ne 0$), simultaneous moves, beliefs over co-members' internal states, and finite-policy tracking bounds (`open:obj-strategic`(b)–(e)).
- Reading chosen: The full, unweakened reading of `open:obj-strategic`(a): existence of a stationary probability law with **no** moment restriction, for **all** $n \ge 2$ and **all** vector act dimensions $d_1, \dots, d_n \ge 1$, without assuming $K$ invertible or symmetric, directly comparing against `lem:obj-moments` and `prop:obj-protocol`. (A weaker reading restricting to finite second moments would be trivial because `lem:obj-moments` already solves that case.)

## Conventions

| Key | Choice | Test value |
| --- | --- | --- |
| Heat-bath update (`eq:obj-update`) | $u^+ = \mathsf{A}_i u + \mathsf{b}_i + E_i \xi_i$, $\mathsf{A}_i = I - E_i K_{ii}^{-1} E_i^\top K$, $\mathsf{b}_i = -E_i K_{ii}^{-1} \mathsf{h}_i$, $\xi_i \sim \mathcal{N}(0, (\gamma K_{ii})^{-1})$, $i \sim \operatorname{Unif}\{1, \dots, n\}$ | For $K = \bigl(\begin{smallmatrix} 1 & 0.5 \\ -0.5 & 1 \end{smallmatrix}\bigr)$, $\mathsf{A}_1^2 = \mathsf{A}_1$, $\mathsf{A}_1 E_1 = 0$, $\rho(\bar{\mathsf{A}}) = \sqrt{5}/4 \approx 0.559017$ |
| Second-moment operator (`lem:obj-moments`) | $\mathcal{T}(S) = \frac{1}{n}\sum_{i=1}^n \mathsf{A}_i S \mathsf{A}_i^\top$ on $\mathrm{Sym}_{d_u}(\mathbb{R})$, $S_{t+1} = \mathcal{T}(S_t) + (n\gamma)^{-1} K_{\mathrm{d}}^{-1}$ | For $K = \bigl(\begin{smallmatrix} 1 & 0.5 \\ -0.5 & 1 \end{smallmatrix}\bigr)$, $\rho(\mathcal{T}) = 5/8 = 0.625$ |
| Backward schedule and products | $\omega = (I_0, I_1, \dots) \sim \operatorname{Unif}\{1, \dots, n\}^{\otimes \mathbb{N}_0}$, shift $(\theta\omega)_k = I_{k+1}$, $P_0(\omega) = I$, $P_k(\omega) = \mathsf{A}_{I_0} \cdots \mathsf{A}_{I_{k-1}}$ ($k \ge 1$) | For $n = 2$, $\mathbb{E}[\ln \|P_t\|_{\mathrm{op}}]/t \to \frac{1}{4}\ln |\chi| = -\frac{1}{2}\ln 2 \approx -0.346574$ at $c = 0.5$ |
| Top Lyapunov exponent $\lambda_1$ | $\lambda_1 := \inf_{t \ge 1} \frac{1}{t} \mathbb{E}[\ln \|P_t(\omega)\|] = \lim_{t \to \infty} \frac{1}{t}\mathbb{E}[\ln \|P_t(\omega)\|] \in [-\infty, \infty)$ (natural logarithm $\ln$, convention $\ln 0 = -\infty$) | Directed $n$-cycle: $\lambda_1 = \frac{1}{n^2}\ln|\chi_{\mathrm{cyc}}|$; at $n = 3, \chi_{\mathrm{cyc}} = -0.24$, $\lambda_1 = \frac{1}{9}\ln(0.24) \approx -0.158568$ |
| $n = 2$ coupling blocks | $A_{12} = -K_{11}^{-1} K_{12}$, $A_{21} = -K_{22}^{-1} K_{21}$, $M = A_{12} A_{21} = K_{11}^{-1} K_{12} K_{22}^{-1} K_{21}$, $M' = A_{21} A_{12}$ | For $K_{(2,2)}$, $M = \bigl(\begin{smallmatrix} 1/2 & 0 \\ 3/4 & 1/2 \end{smallmatrix}\bigr)$, $\rho(M) = 1/2$, $\rho(\mathcal{T}) = 3/4$, $\lambda_1 = -\frac{1}{4}\ln 2$ |
| Matrix norms | $\|\cdot\|_{\mathrm{op}}$ = spectral (2-to-2) norm; $\|\cdot\|_F$ = Frobenius norm; $\operatorname{tr}$ = trace; $S \succ 0$ ($S \succeq 0$) = symmetric positive (semi)definite | For $d_u \times d_u$ matrix $B$, $\|B\|_{\mathrm{op}} \le \|B\|_F \le \sqrt{d_u}\|B\|_{\mathrm{op}}$ |

## Claims

### C1: Exact Existence Threshold, Uniqueness, Global Weak Convergence, and Gaussian-Mixture Stationary Law for General $n \ge 2$ and Arbitrary $d_i \ge 1$

- Statement: In the setting of `def:obj-quadratic` ($n \ge 2$ members, arbitrary act dimensions $d_1, \dots, d_n \ge 1$, $d_u = \sum_{i=1}^n d_i$, $K_{ii} = K_{ii}^\top \succ 0$ for all $i$, arbitrary $K \in \mathbb{R}^{d_u \times d_u}$ without assuming symmetry or invertibility, arbitrary $\mathsf{h} \in \mathbb{R}^{d_u}$, and $\gamma > 0$), let $\mathsf{A}_i = I - E_i K_{ii}^{-1} E_i^\top K$, $\omega = (I_0, I_1, \dots) \sim \operatorname{Unif}\{1, \dots, n\}^{\otimes \mathbb{N}_0}$, $P_0(\omega) = I$, $P_k(\omega) = \mathsf{A}_{I_0} \cdots \mathsf{A}_{I_{k-1}}$ ($k \ge 1$), and define the top Lyapunov exponent
  $$\lambda_1 := \inf_{t \ge 1} \frac{1}{t}\mathbb{E}\bigl[\ln \|P_t(\omega)\|\bigr] = \lim_{t \to \infty} \frac{1}{t}\mathbb{E}\bigl[\ln \|P_t(\omega)\|\bigr] \in [-\infty, \infty).$$
  Then $\lambda_1$ is well-defined, independent of the choice of norm on $\mathbb{R}^{d_u \times d_u}$, depends on $K$ only through $K_{\mathrm{d}}^{-1} K$, and is independent of $\mathsf{h}$ and $\gamma$. Moreover:
  1. Heat-bath deliberation admits a stationary probability law (with no moment assumption) **if and only if** $\lambda_1 < 0$. In particular, $\lambda_1 < 0$ implies $K$ is invertible (so $u^{\mathrm{N}} = -K^{-1}\mathsf{h}$ exists), and existence depends on $K$ only through $K_{\mathrm{d}}^{-1} K$ — equivalently, it is invariant under replacing $K$ by any admissible $K' = K'_{\mathrm{d}} K_{\mathrm{d}}^{-1} K$ with $K'_{\mathrm{d}} = \operatorname{blockdiag}(K'_{ii})$, $K'_{ii} = (K'_{ii})^\top \succ 0$ (i.e., $K' = D K$ with $D = \operatorname{blockdiag}(D_{ii})$ satisfying $D_{ii} K_{ii} = (D_{ii} K_{ii})^\top \succ 0$, including $D = \operatorname{blockdiag}(c_i I_{d_i})$ for $c_i > 0$) — and under arbitrary changes of $\mathsf{h}$ and $\gamma > 0$.
  2. Whenever $\lambda_1 < 0$, the stationary probability law $\mu$ is **unique**, every initial law $\nu_0$ on $\mathbb{R}^{d_u}$ satisfies $\nu_t \Rightarrow \mu$ weakly as $t \to \infty$, and $\mu$ is the exact centered-at-$u^{\mathrm{N}}$ Gaussian scale mixture
     $$\mu = \mathbb{E}_\omega\bigl[\mathcal{N}\bigl(u^{\mathrm{N}}, \, \Sigma(\omega)\bigr)\bigr], \qquad \Sigma(\omega) := \frac{1}{\gamma}\sum_{k=0}^\infty P_k(\omega) E_{I_k} K_{I_k I_k}^{-1} E_{I_k}^\top P_k(\omega)^\top,$$
     where the series converges absolutely in operator norm almost surely, $\Sigma(\omega) \succ 0$ almost surely, $\mu$ is centrally symmetric about $u^{\mathrm{N}}$, and $\mu$ is equivalent to Lebesgue measure on $\mathbb{R}^{d_u}$ (admitting an everywhere strictly positive Radon–Nikodym density).
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22: C1-1 admissibility gap located) & Round 2 (#24: repaired C1 rechecked), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C1`); fresh-context reconstruction passed (`no defect located`, see Review Log); two-channel verification across generic $n = 2$ vector, $n = 3$ heavy-tailed `K(2)` (forward vs. exact backward-mixture quantiles: `q50|u1| = 4.2641` vs `4.3376`, `q75|u1| = 22.5993` vs `22.7324`), directed cycles, and `K_{(3)}` in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt`. Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C1`.
- Depends on: none

### C2: Universal Breaking of Gaussianity for Nonsymmetric $K$ and Identifiability Against Finite Gaussian Mixtures

- Statement:
  1. In the setting of `def:obj-quadratic` for any $n \ge 2$ and any $d_1, \dots, d_n \ge 1$ (without assuming $K$ invertible), heat-bath deliberation admits a Gaussian stationary probability law **if and only if** $K = K^\top \succ 0$, in which case $\mu = \mathcal{N}(u^{\mathrm{N}}, (\gamma K)^{-1})$ is the unique stationary law and is reversible. Consequently, for every nonsymmetric interaction matrix ($K_{\mathrm{a}} \ne 0$), whenever a stationary law exists, Gaussianity strictly fails.
  2. **(Identifiability Lemma.)** Let $V$ be a $(0, \infty)$-valued random variable (with no moment or boundedness assumption). If the centered Gaussian scale mixture $\mathbb{E}[\mathcal{N}(0, V)]$ equals a finite Gaussian mixture $\sum_{j=1}^M w_j \mathcal{N}(m_j, \sigma_j^2)$ ($M \ge 1$, $w_j > 0$, $\sum_{j=1}^M w_j = 1$, $m_j \in \mathbb{R}$, $\sigma_j^2 \ge 0$), then $m_j = 0$ for every $j$ and $\operatorname{law}(V) = \sum_{j=1}^M w_j \delta_{\sigma_j^2}$; in particular, $\operatorname{supp}(\operatorname{law}(V))$ has cardinality at most $M$. Consequently, when $\lambda_1 < 0$, if there exists $v \in \mathbb{R}^{d_u}$ such that $v^\top \Sigma(\omega) v$ has infinite support (e.g. takes infinitely many distinct values with positive probability), then $\mu = \mathbb{E}_\omega[\mathcal{N}(u^{\mathrm{N}}, \Sigma(\omega))]$ is **not** a finite Gaussian mixture of any order.
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C2`, using `thm:obj-rotation`(b) for part 1 and bottom-variance peeling + Bohr mean for part 2); fresh-context reconstruction passed (`no defect located`); verified on nonsymmetric instances in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt` (e.g. `K(0.5)` kurtosis `3.3724 > 3`, directed 3-cycle `kurt(u1+u2) = 3.4616 > 3`, negative control 3 rejecting Gaussian 4th moment on `K_{(2,2)}` by relative error `0.0618`). Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C2`.
- Depends on: C1

### C3: Complete Extension of `prop:obj-protocol` to $n = 2$ with Arbitrary Vector Acts and Protocol Incomparability at $d_1 = d_2 = 2$

- Statement: In the setting of `def:obj-quadratic` with $n = 2$ and arbitrary act dimensions $d_1, d_2 \ge 1$, write $A_{12} = -K_{11}^{-1} K_{12} \in \mathbb{R}^{d_1 \times d_2}$, $A_{21} = -K_{22}^{-1} K_{21} \in \mathbb{R}^{d_2 \times d_1}$, $M = A_{12} A_{21} = K_{11}^{-1} K_{12} K_{22}^{-1} K_{21}$, and $M' = A_{21} A_{12}$.
  1. Exactly:
     $$\lambda_1 = \frac{1}{4}\ln \rho(M) \quad (\text{with } \ln 0 = -\infty), \qquad \rho(\mathcal{T}) = \frac{1 + \rho(M)}{2}.$$
     Hence heat-bath deliberation has a stationary law **if and only if** $\rho(M) < 1$ **if and only if** $\rho(\mathcal{T}) < 1$, so the second-moment criterion of `lem:obj-moments` is exact for all $n = 2$ collectives regardless of act dimension.
  2. When $\rho(M) < 1$, the unique stationary law has finite moments of all orders and is the equal mixture of two nondegenerate Gaussian laws with mean $u^{\mathrm{N}}$,
     $$\mu = \frac{1}{2}\mathcal{N}\bigl(u^{\mathrm{N}}, \Sigma^{(1)}\bigr) + \frac{1}{2}\mathcal{N}\bigl(u^{\mathrm{N}}, \Sigma^{(2)}\bigr), \qquad \Sigma^{(1)} = \begin{pmatrix} S_1 & A_{12} S_2 \\ S_2 A_{12}^\top & S_2 \end{pmatrix}, \quad \Sigma^{(2)} = \begin{pmatrix} S_1 & S_1 A_{21}^\top \\ A_{21} S_1 & S_2 \end{pmatrix},$$
     where $S_1 \succ 0$ is the unique solution of the discrete-time Lyapunov equation $S_1 - M S_1 M^\top = \gamma^{-1}(K_{11}^{-1} + A_{12} K_{22}^{-1} A_{12}^\top)$ and $S_2 = A_{21} S_1 A_{21}^\top + (\gamma K_{22})^{-1} \succ 0$. This law is Gaussian if and only if $K_{12} = K_{21}^\top$.
  3. Unlike two scalar members (`prop:obj-protocol`), heat-bath stability no longer implies Langevin stability for $n = 2$ vector acts: the realizable $4 \times 4$ matrix ($d_1 = d_2 = 2$)
     $$K_{(2,2)} = \begin{pmatrix} 10 & 0 & 10 & 10 \\ 0 & 1 & 1/2 & 1 \\ -1/2 & -1 & 1 & 0 \\ 10 & 10 & 0 & 10 \end{pmatrix}$$
     has $K_{11} = \operatorname{diag}(10, 1) \succ 0$, $K_{22} = \operatorname{diag}(1, 10) \succ 0$, $M = \bigl(\begin{smallmatrix} 1/2 & 0 \\ 3/4 & 1/2 \end{smallmatrix}\bigr)$ with $\rho(M) = 1/2 < 1$, $\rho(\mathcal{T}) = 3/4 < 1$, and $\lambda_1 = -\frac{1}{4}\ln 2 < 0$ (so heat-bath deliberation has a unique two-Gaussian-mixture stationary law with all moments finite), whereas $\det((-z)I - K_{(2,2)}) = z^4 + 22 z^3 + \frac{73}{2} z^2 - 25 z + 25$ has negative $z$-coefficient $-25 < 0$, forcing $K_{(2,2)}$ to have eigenvalues with strictly negative real part ($\approx -0.347232 \pm 0.601884\mathrm{i}$) so Langevin deliberation has no stationary law.
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C3`); fresh-context reconstruction passed (`no defect located`); verified via SymPy exact rational algebra and Channel B forward simulation in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt` (generic $d=(2,3)$: $|\rho(\mathcal{T}) - (1+\rho(M))/2| = 6.66 \times 10^{-16}$, `lam1_mc = -0.617678` vs `-0.615646`, Channel B rel cov err `0.0031`; $K_{(2,2)}$: exact SymPy $\rho(M) = 1/2$, $\rho(\mathcal{T}) = 3/4$, `det((-z)I - K4) = z^4 + 22 z^3 + 73/2 z^2 - 25 z + 25`, Channel B rel cov err `0.0049`, $\mathbb{E}[(\mathbf{1}^\top u)^4] = 122.45$ vs mixture `122.07` and Gaussian `115.32`; negative control 1 rejects wrong factor $1/2$ by `0.6136`). Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C3`.
- Depends on: C1, C2

### C4: General Threshold Hierarchy Comparing $\lambda_1$, $\rho(\mathcal{T})$, and $\rho(\bar{\mathsf{A}})$

- Statement: For every $n \ge 2$, every $d_1, \dots, d_n \ge 1$, and every $K \in \mathbb{R}^{d_u \times d_u}$ with $K_{\mathrm{d}} \succ 0$:
  $$\rho(\mathcal{T}) \ge \frac{n - 1}{n} > 0, \qquad 2\lambda_1 \le \ln \rho(\mathcal{T}), \qquad \rho(\bar{\mathsf{A}})^2 \le \rho(\mathcal{T}).$$
  In particular, $\rho(\mathcal{T}) < 1$ implies both $\lambda_1 < 0$ (existence and uniqueness of $\mu$ with finite second moments) and $\rho(\bar{\mathsf{A}}) < 1$ (so every eigenvalue $\lambda$ of $K_{\mathrm{d}}^{-1} K$ satisfies $|1 - \lambda/n| < 1$, hence $\operatorname{Re}\lambda > 0$).
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C4`); fresh-context reconstruction passed (`no defect located`); verified numerically across all test families in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt`. Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C4`.
- Depends on: C1

### C5: Exact Breakdown of `lem:obj-moments`, Heavy Tails (Infinite Variance and Infinite First Moment), and Open-Set Persistence for $n = 3$ Scalar Members

- Statement: Consider the realizable one-parameter family of $n = 3$ scalar-act interaction matrices ($d_1 = d_2 = d_3 = 1$, $K_{\mathrm{d}} = I$, $\mathsf{h} = 0$, $\gamma > 0$)
  $$K(c) = \begin{pmatrix} 1 & -c & c \\ -1 & 1 & 0 \\ -1 & 0 & 1 \end{pmatrix}, \qquad c \in \mathbb{R}.$$
  1. Every eigenvalue of $K(c)$ equals $1$ (so $K(c)$ is invertible and Langevin deliberation is stable for all $c$), $\rho(\bar{\mathsf{A}}) = 2/3 < 1$, and $\mathsf{A}_2 \mathsf{A}_3 \mathsf{A}_1 \mathsf{A}_2 \mathsf{A}_3 = 0$ for every $c \in \mathbb{R}$. Hence $\lambda_1(K(c)) = -\infty < 0$, and heat-bath deliberation has a unique stationary probability law $\mu_c$ for **every** $c \in \mathbb{R}$ (with exact finite-time backward termination).
  2. For the second-moment operator $\mathcal{T}$ of `lem:obj-moments`, $\rho(\mathcal{T}) < 1$ **if and only if** $|c| < 1$. Specifically, for $|c| < 1$ the unique fixed point $S_\infty(c)$ of $(I - \mathcal{T}) S = (3\gamma)^{-1} I$ is strictly positive definite, with leading principal minors of $\gamma S_\infty(c)$ equal to
     $$M_1 = \frac{2c^2 + 1}{1 - c^2}, \qquad M_2 = \frac{16c^4 - 24c^3 + 55c^2 - 12c + 28}{16(1 - c^2)^2}, \qquad M_3 = \frac{3(4c^4 + 25c^2 + 16)}{16(1 - c^2)^3},$$
     whereas $\det(\lambda I - \mathcal{T})\big|_{\lambda=1} = \frac{8}{729}(1 - c^2) \le 0$ for $|c| \ge 1$ gives $\rho(\mathcal{T}) = 1$ at $|c| = 1$ and $\rho(\mathcal{T}) > 1$ for $|c| > 1$. Consequently, for every $|c| \ge 1$, the unique stationary law $\mu_c$ exists yet has **infinite second moment** ($\mathbb{E}_{\mu_c}[\|u\|_2^2] = \infty$), showing that `lem:obj-moments` is strictly stronger than existence of a stationary law for $n \ge 3$.
  3. For every $p > 0$ and every $c \in \mathbb{R}$ with $|c|^p \ge 4$, $\mathbb{E}_{\mu_c}[|u_1|^p] = \infty$. In particular, for all $|c| \ge 4$, $\mu_c$ has **infinite first moment** ($\mathbb{E}_{\mu_c}[|u_1|] = \infty$) despite $\rho(\bar{\mathsf{A}}) = 2/3 < 1$ and central symmetry about $u^{\mathrm{N}} = 0$, proving that the finite-first-moment hypothesis in `prop:obj-identification`(b) is necessary for $n \ge 3$.
  4. For every $|c| \ge 1$, $\operatorname{ess\,sup}_\omega \Sigma_{11}(\omega) = +\infty$; hence $\mu_c$ is not sub-Gaussian and (by `C2`(2)) is not a finite Gaussian mixture of any order.
  5. **(Open-set persistence.)** For every $|c| > 1$, there exists $\eta_c > 0$ such that every $K \in \mathbb{R}^{3 \times 3}$ with $\|K - K(c)\|_{\mathrm{op}} < \eta_c$ satisfies $K_{\mathrm{d}} \succ 0$, $\lambda_1(K) < 0$, and $\rho(\mathcal{T}(K)) > 1$. Thus the heavy-tailed stationary regime $\{K \in \mathbb{R}^{3\times 3} : K_{\mathrm{d}} \succ 0,\; \lambda_1(K) < 0,\; \rho(\mathcal{T}(K)) > 1\}$ has nonempty interior.
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C5`); fresh-context reconstruction passed (`no defect located`); verified via exact SymPy algebra and Channel B forward + exact backward-mixture simulation in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt` (`c = 0.5`: Channel B rel cov err `0.0197`, `u1` kurtosis `3.3724`; `c = 2.0`: `rho(T) = 1.375253 > 1`, `5000/5000` backward schedules coalesced with mean $\tau = 24.18$, forward vs. exact backward quantiles `q50|u1| = 4.2641` vs `4.3376`, `q75|u1| = 22.5993` vs `22.7324`, empirical $\mathbb{E}[u_1^2] = 2.97 \times 10^{12}$; generic `1e-2` open-set perturbation of `K(2)`: `rho(T) = 1.378763 > 1`, `lam1_mc = -0.101027 < 0`; negative control 4 flipping $K_{13}$ to $-2$ breaks nilpotency and gives `lam1 = +0.2556 > 0`). Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C5`.
- Depends on: C1, C2

### C6: Exact Directed $n$-Cycle Characterization and Infinite-Gaussian-Mixture Structure Even Under $\rho(\mathcal{T}) < 1$ with Exact Gaussian 1D Marginals

- Statement: Consider a directed $n$-cycle ($n \ge 2$) of scalar members ($d_i = 1$) with $K_{ii} > 0$, $K_{i, i+1} \in \mathbb{R}$ (indices mod $n$), all other off-diagonal $K_{ij} = 0$, $a_i := -K_{i, i+1}/K_{ii}$, and cycle gain $\chi_{\mathrm{cyc}} := \prod_{i=1}^n a_i$.
  1. Exactly:
     $$\lambda_1 = \frac{1}{n^2}\ln |\chi_{\mathrm{cyc}}| \quad (\text{with } \ln 0 = -\infty), \qquad \rho(\mathcal{T}) = \frac{n - 1 + |\chi_{\mathrm{cyc}}|^{2/n}}{n}.$$
     Hence a stationary law exists **if and only if** $|\chi_{\mathrm{cyc}}| < 1$ **if and only if** $\rho(\mathcal{T}) < 1$.
  2. When $|\chi_{\mathrm{cyc}}| < 1$, for almost every schedule $\omega$, every diagonal entry $\Sigma_{ii}(\omega) = s_i$ ($i = 1, \dots, n$) is deterministically constant, with
     $$s_i = \frac{1}{\gamma(1 - \chi_{\mathrm{cyc}}^2)} \sum_{r=0}^{n-1} \Biggl(\prod_{q=0}^{r-1} a_{i+q}^2\Biggr) K_{i+r, i+r}^{-1},$$
     so every one-dimensional marginal $\nu_i = \mathcal{N}(u_i^{\mathrm{N}}, s_i)$ is **exact Gaussian**.
  3. For $n = 3$ and $0 < |\chi_{\mathrm{cyc}}| < 1$, despite $\rho(\mathcal{T}) < 1$, finite moments of all orders, and exact Gaussian one-dimensional marginals, the joint stationary law $\mu$ is **not** a finite Gaussian mixture of any order: on each cylinder event $C_m$ ($m \ge 0$) where $\omega$ begins with $((2, 1, 3, 2, 1, 3)^m, 1)$ (of probability $3^{-(6m+1)} > 0$), almost surely $\Sigma_{12}(\omega) = \chi_{\mathrm{cyc}}^{2m} a_1 s_2$, so $(e_1 + e_2)^\top \Sigma(\omega)(e_1 + e_2) = s_1 + s_2 + 2 a_1 s_2 \chi_{\mathrm{cyc}}^{2m}$ takes infinitely many distinct values with positive probability, excluding any finite Gaussian mixture by `C2`(2).
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C6`); fresh-context reconstruction passed (`no defect located`); verified in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt` (`n=3` cycle $\chi=-0.24$: `rho(T) = 0.795399` exact, `lam1_mc = -0.158361` vs `-0.158568`; `n=4` cycle $\chi=-0.189$: `rho(T) = 0.858685` exact, `lam1_mc = -0.103768` vs `-0.104126`; `n=3` cylinder formula $\Sigma_{12} = \chi^{2m} a_1 s_2$ verified to $< 10^{-12}$ for $m = 0 \dots 5$; Channel B `Var(u1) = 1.3343` vs `4/3`, `kurt(u1) = 2.9994` vs `3.0`, `kurt(u1+u2) = 3.4616 > 3`; negative control 2 rejects wrong $1/n$ factor by `0.4636`). Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C6`.
- Depends on: C1, C2

### C7: Protocol Incomparability for $n = 3$ Scalar Members and Stabilization of an Escalating Pair by a Third Member

- Statement: Unlike two scalar members (`prop:obj-protocol`), for $n = 3$ scalar members heat-bath stability (even with finite second moments, $\rho(\mathcal{T}) < 1$) does **not** imply Langevin stability ($\min \operatorname{Re}\lambda(K) > 0$). Explicitly, for
  $$M_{(3)} = \begin{pmatrix} 1 & 11/10 & -1/4 \\ 11/10 & 1 & 1/4 \\ 1/2 & -1/2 & 1 \end{pmatrix}, \qquad D_{(3)} = \operatorname{diag}\Bigl(1, \, 1, \, \frac{1}{100}\Bigr), \qquad K_{(3)} = D_{(3)} M_{(3)},$$
  1. $K_{(3)}$ is realizable with $K_{\mathrm{d}} = D_{(3)} \succ 0$ and $K_{\mathrm{d}}^{-1} K_{(3)} = M_{(3)}$.
  2. The unique solution $S_\infty$ of $(I - \mathcal{T}) S = (3\gamma)^{-1} I$ for $M_{(3)}$ has exact leading principal minors of $\gamma S_\infty$ equal to $2125/294$, $27550/3087$, and $228950/7203$ (all strictly positive), so $S_\infty \succ 0$ and $\rho(\mathcal{T}) < 1$ (numerically $\rho(\mathcal{T}) \approx 0.908764$); hence heat-bath deliberation for $K_{(3)}$ admits a unique stationary law with finite second moments, even though the isolated $(1,2)$ pair has $\chi_{12} = 121/100 > 1$ (an escalating pair stabilized by member 3).
  3. Meanwhile, $\det(\lambda I - K_{(3)}) = \bigl(\lambda - \frac{21}{10}\bigr)\bigl(\lambda^2 + \frac{9}{100}\lambda + \frac{3}{2000}\bigr)$, whose exact eigenvalues are $\frac{21}{10}$ and $\frac{-9 \pm \sqrt{21}}{200} < 0$ ($\approx -0.067913$ and $-0.022087$). Because $K_{(3)}$ has two strictly negative real eigenvalues, Langevin deliberation has **no** stationary law (`thm:obj-rotation`(c)).
- Status: proved
- Review: fresh-context
- Check: `@verifier`, 2026-11-21, fresh-context reconstruction Round 1 (#22), verdict: no defect located.
- Evidence: Complete self-contained derivation in `## Derivations` (Proof of `C7`); fresh-context reconstruction passed (`no defect located`); verified via exact SymPy rational algebra and Channel B forward simulation in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.py` and `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt` (`rho(T) = 0.908764 < 1`, exact leading minors `(2125/294, 27550/3087, 228950/7203)`, exact characteristic polynomial factorization, Channel B forward chain rel cov err `0.0207`; negative control 5 setting $D_{(3)} = I$ restores Langevin stability with `minRe(M3) = +0.220871 > 0`). Derivation moved to `open_obj_strategic_a-history.md`, section `Proof of C7`.
- Depends on: C1, C4

## Failed routes

### R1: Testing $n = 3$ cyclic skew-symmetric matrices for a gap between $\lambda_1 < 0$ and $\rho(\mathcal{T}) < 1$

- Tried: Scanning the one-parameter cyclic family $K = I + c \bigl(\begin{smallmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -1 & 0 & 0 \end{smallmatrix}\bigr)$ for a regime with $\lambda_1 < 0$ and $\rho(\mathcal{T}) \ge 1$.
- Failed because: This family is a pure directed 3-cycle with $|\chi_{\mathrm{cyc}}| = |c|^3$, so by `C6`(1) both $\lambda_1 = \frac{1}{9}\ln|c|^3 < 0$ and $\rho(\mathcal{T}) = \frac{2 + c^2}{3} < 1$ share the exact same threshold $|c| < 1$ (and at $c = 1$, $K$ is singular with $(1, -1, 1)^\top \in \ker K$). Separating $\lambda_1 < 0$ from $\rho(\mathcal{T}) < 1$ requires heterogeneous/competing paths so that path gains fluctuate across schedules (as achieved cleanly by the canceling star $K(c)$ in `C5`).
- Reopen if: Studying exact spectral behavior on pure directed cycles (which became `C6`).

### R2: Searching for heat-bath-stable, Langevin-unstable instances with $K_{\mathrm{d}} = I$ and $\rho(\mathcal{T}) < 1$

- Tried: Sampling random $n = 2$ vector ($d_1 = d_2 = 2$) and $n = 3$ scalar matrices with $K_{\mathrm{d}} = I$ for $\rho(\mathcal{T}) < 1$ and $\min \operatorname{Re}\lambda(K) \le 0$.
- Failed because: By `C4`, $\rho(\mathcal{T}) < 1 \implies \rho(\bar{\mathsf{A}}) < 1 \implies \operatorname{Re}\lambda(K_{\mathrm{d}}^{-1} K) > 0$. When $K_{\mathrm{d}} = I$, $K_{\mathrm{d}}^{-1} K = K$, so $\rho(\mathcal{T}) < 1$ forces $\operatorname{Re}\lambda(K) > 0$ (Langevin stability!). Protocol incomparability with $\rho(\mathcal{T}) < 1$ therefore requires non-scalar $K_{\mathrm{d}} \ne c I$ exploiting the failure of D-stability (or block-D-stability) beyond $n = 2$ scalar acts, which immediately produced `K_{(2,2)}` (`C3`(3)) and `K_{(3)}` (`C7`).
- Reopen if: Investigating whether $\lambda_1 < 0$ (with $\rho(\mathcal{T}) \ge 1$) can coexist with $\rho(\bar{\mathsf{A}}) \ge 1$ or $\min \operatorname{Re}\lambda(K_{\mathrm{d}}^{-1} K) \le 0$ for $K_{\mathrm{d}} = I$.

### R3: Using $a = 6/5$ for Channel B sample-covariance validation of `C7`

- Tried: Validating the second-moment matrix $S_\infty$ of $M_{(3)}$ with $a = 6/5$ via empirical sample covariance over $300{,}000$ forward heat-bath steps.
- Failed because: Although $a = 6/5$ has $\rho(\mathcal{T}) \approx 0.96016 < 1$ (finite second moment), its fourth-moment operator has spectral radius $\rho(\mathcal{T}_4) \approx 1.03081 > 1$ (infinite fourth moment), causing the sample covariance estimator to have infinite variance. Switching to $a = 11/10$ keeps all algebraic properties (escalating $(1,2)$ pair $\chi_{12} = 1.21 > 1$, exact rational minors, exact factored characteristic polynomial of $K_{(3)}$ with two negative real roots) while achieving $\rho(\mathcal{T}) \approx 0.90876 < 1$ and $\rho(\mathcal{T}_4) \approx 0.93628 < 1$.
- Reopen if: Investigating the intermediate regime $\rho(\mathcal{T}_2) < 1 \le \rho(\mathcal{T}_4)$ (finite variance, infinite kurtosis).

## Open obligations

- [x] O1 (sessions: 1): Complete fresh-context proof check by `@verifier` on `C1`–`C7` from the cleaned write-up, resolve any reported defects, and update `Review:` / `Check:` / `Review Log`. (Completed 2026-11-21; all 7 claims `no defect located` after 1 repair on C1-1.)
- [ ] O2 (sessions: 1): Optional follow-up outside the core resolution of `open:obj-strategic`(a): decide whether there exists an interaction matrix $K$ with $K_{\mathrm{d}} = I$ satisfying $\lambda_1 < 0$ while $\rho(\bar{\mathsf{A}}) \ge 1$ (or $\min \operatorname{Re}\lambda(K) \le 0$). (Not required by `open:obj-strategic`(a); 2000 random $n = 3$ trials found none, and `C3`(3)/`C7` already settle heat-bath vs. Langevin incomparability.)

## Literature

| Claim | Source | Locator | Read depth | Date read | Verdict |
| --- | --- | --- | --- | --- | --- |
| Background context on SRE stationarity (`\lambda_1 < 0`) | Bougerol & Picard (1992), *Strict Stationarity of Generalized Autoregressive Processes*, Ann. Probab. 20(4), 1714–1730 | Lemma 3.4 & Theorem 2.5 (via web summary only; NOT relied upon as proof premise) | abstract/summary | 2026-11-21 | Context only; `C1` is proved completely self-contained without citing Bougerol–Picard as a premise. |

## Searches

| Query | Tool | Date | Not searched |
| --- | --- | --- | --- |
| `"Bougerol" "Picard" 1992 "Strict stationarity of generalized autoregressive processes" Lemma 3.4 "converges to 0" Lyapunov exponent` | `search_web` | 2026-11-21 | Full PDF text (not fetched; self-contained proof constructed instead). |
| `"P_n converges to 0" "Lyapunov exponent" strictly negative i.i.d. random matrices Bougerol Picard` | `search_web` | 2026-11-21 | Forward citations on Gibbs/heat-bath non-symmetric Gaussian conditionals. |

## Derivations

The full derivations formerly in this section were moved verbatim on 2026-12-11 to `open_obj_strategic_a-history.md`, section `Derivations (moved verbatim from the ## Derivations section of open_obj_strategic_a.md)`, under their original subsection headings.

## Review Log

- **Round 1 (`@verifier`, 2026-11-21, board #22):** Fresh-context reconstruction of `C1`–`C7` from `cleaned_writeup_obj_heatbath.md` and live `.tex` definitions (`verify_obj_heatbath.py`):
  - `C2`, `C3`, `C4`, `C5`, `C6`, `C7`: `no defect located`.
  - `C1`: `defect located` — **C1-1 (gap / admissibility, C1(1))**: asserting invariance under $K \mapsto DK$ for arbitrary $D = \operatorname{blockdiag}(D_{ii}) \succ 0$ ignores that $(DK)_{ii} = D_{ii} K_{ii}$ fails symmetry when $d_i \ge 2$ and $D_{ii}$ does not commute with $K_{ii}$ (witness: $K_{11} = \operatorname{diag}(1,2)$, $D_{11} = \bigl(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\bigr)$). *Disposition:* Accepted and repaired in both `cleaned_writeup_obj_heatbath.md` and `open_obj_strategic_a.md` by restricting explicitly to admissible rescalings $K' = K'_{\mathrm{d}} K_{\mathrm{d}}^{-1} K$ with $K'_{ii} = (K'_{ii})^\top \succ 0$ (equivalently $K' = DK$ with $D_{ii} K_{ii} = (D_{ii} K_{ii})^\top \succ 0$) and adding the admissibility verification to Proof Step 1.
- **Round 2 (`@verifier`, 2026-11-21, board #24):** Recheck of repaired `C1` in `cleaned_writeup_obj_heatbath.md`: `no defect located`. All claims `C1`–`C7` now stand at `no defect located`.

## Log

- 2026-11-21: Opened investigation of `open:obj-strategic`(a). Falsified candidate hypotheses on $n=2$ vector and $n=3$ scalar instances, discovering (i) exact Lyapunov characterization $\lambda_1 < 0$ with self-contained proof (`C1`), (ii) universal Gaussianity breaking and finite-mixture identifiability (`C2`), (iii) exact $n=2$ vector-act extension with protocol incomparability at $d_1=d_2=2$ (`C3`), (iv) general moment/Lyapunov threshold hierarchy (`C4`), (v) exact $n=3$ canceling-star family $K(c)$ separating $\lambda_1 = -\infty < 0$ from `lem:obj-moments` ($|c| < 1$), infinite first moment ($|c| \ge 4$), and open-set persistence (`C5`), (vi) exact directed $n$-cycle formulas showing infinite Gaussian mixtures even with $\rho(\mathcal{T}) < 1$ and exact Gaussian 1D marginals (`C6`), and (vii) $n=3$ scalar protocol incomparability $K_{(3)}$ (`C7`). Ran two-channel verification suite (`open_obj_strategic_a-checks/verify_open_obj_strategic_a.py`, captured in `open_obj_strategic_a-checks/verify_open_obj_strategic_a.txt`), all checks and 5 negative controls passed.
- 2026-11-21 (superseded wording of `C1`(1), status `proved`, review `self`): Prior to `@verifier` Round 1 (#22), `C1`(1) stated invariance "under left block-diagonal rescaling $K \mapsto D K$ ($D = \operatorname{blockdiag}(D_{ii}) \succ 0$)". Repaired to admissible rescalings $K' = K'_{\mathrm{d}} K_{\mathrm{d}}^{-1} K$ with $K'_{ii} = (K'_{ii})^\top \succ 0$ (equivalently $K' = DK$ with $D_{ii} K_{ii} = (D_{ii} K_{ii})^\top \succ 0$). Rechecked by `@verifier` Round 2 (#24), `no defect located` across all `C1`–`C7`.
- 2026-11-21 (Reporting gate answers):
  1. *Asked vs. intended vs. delivered:* Literally and intentionally asked to determine the heat-bath stationary law and exact existence threshold for nonsymmetric $K$ beyond two scalar members ($n \ge 3$ scalar and/or vector acts), compare with `lem:obj-moments`, check Gaussianity, and construct sharp counterexamples where $n=2$ scalar intuitions fail. Delivered in full (`C1`–`C7`), all `proved` and `fresh-context` verified.
  2. *Two ways a draft could satisfy the letter while missing the point:* (a) Restricting to finite second moments (merely repeating `lem:obj-moments`) or assuming $K$ invertible — avoided by proving `C1` with no moment/invertibility assumptions and proving the strict separation `C5`; (b) Only testing nilpotent $K(c)$ with $\lambda_1 = -\infty$ — avoided by proving open-set persistence `C5`(5) and constructing the non-nilpotent directed cycle `C6` and finite-moment protocol-incomparability witnesses `C3`(3), `C7`.
  3. *Strongest referee objection:* Whether the heavy-tailed regime $\lambda_1 < 0 < \ln\rho(\mathcal{T})$ is a codimension-1 nilpotency artifact of $K(c)$, or whether $\lambda_1 < 0$ is computable in closed form beyond special families. Answered and disclosed: `C5`(5) proves the heavy-tailed regime has nonempty interior in $\mathbb{R}^{3 \times 3}$, and `C3`/`C6` give closed forms where the semigroup reduces ($n = 2$ vector acts and directed $n$-cycles), while for general $n \ge 3$ nonsymmetric $K$ the exact threshold is genuinely the top Lyapunov exponent $\lambda_1 < 0$ (no finite-moment spectral formula replaces it by `C5`).
  4. *Speculative claims / uncertain citations / unchecked steps:* None; Bougerol–Picard (1992) is logged solely as background literature context and is not relied upon as a proof premise. Three residual failure modes excluded: (i) admissibility of left rescalings for $d_i \ge 2$ — caught by `@verifier` C1-1 and repaired; (ii) finite-precision eigenvalue perturbation on the Jordan block $M_4$ of $K_{(2,2)}$ — excluded by exact SymPy rational verification of $\rho(\mathcal{T}) = 3/4$; (iii) infinite 4th moment spoiling sample-covariance validation of `C7` — caught in R3 and resolved cleanly with $a = 11/10$ ($\rho(\mathcal{T}_4) \approx 0.936 < 1$).
  5. *Obligation list:* Core obligation `O1` completed; only optional out-of-scope follow-up `O2` remains open. Work is reported as complete for `open:obj-strategic`(a).

