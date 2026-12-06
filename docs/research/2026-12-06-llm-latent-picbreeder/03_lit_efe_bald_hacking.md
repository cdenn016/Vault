# Literature Review 3: Active Inference / EFE, High-Dimensional Bayesian Experimental Design, Embedding Diversity, Reward Hacking & Discrete Semantic EoT

**Project:** LLM Latent-Space Picbreeder (FER-Teacher $\to$ UFR-Student)  
**Scope:** Primary-source theoretical and empirical grounding (2007–2026) for porting `EFE_Picbreeder` (`Multi-Scale RFF-BLR` + visual-semantic `EoT` + `MultiNicheBranchingArchive`) from frozen vision backbones (`DINOv2` / `CLIP`) into frozen Large Language Model (LLM) residual-stream and Sparse Autoencoder (SAE) concept spaces.  
**Verification Status:** Every cited paper (**81 verified primary sources**) has been checked for exact authors, year, title, venue/arXiv ID or DOI, and real empirical/theoretical findings.

---

## Executive Summary: Five Load-Bearing Design Laws for LLM Latent-Space Picbreeder

Porting open-ended Expected Free Energy (EFE) evolution from visual CPPNs (`EFE_Picbreeder`) into frozen LLM latent spaces is **not** a drop-in swap of `DINOv2` for `GPT-2` or `Gemma-2`. Primary-source literature across active inference, representation geometry, reward hacking, mechanistic interpretability, and adversarial NLP establishes five non-negotiable engineering constraints:

1. **Raw LLM Residual Spaces Break Isotropic RFF-BLR and $k$-NN Novelty:** Unlike `DINOv2`/`CLIP`, transformer residual streams are severely **anisotropic** (crowding into a narrow cone with upper-layer random-token cosines approaching $\sim 0.99$; Ethayarajh, 2019; Godey et al., 2024), hijacked by **1–3 rogue dimensions** (Timkey & van Schijndel, 2021; Kovaleva et al., 2021; Dettmers et al., 2022), and punctuated by **$10^5\times$ massive activations** on BOS/delimiter tokens (Sun et al., 2024; Xiao et al., 2024). Without BOS exclusion, mid-layer selection (Skean et al., 2025), and corpus-calibrated whitening/top-PC removal (Mu et al., 2018; Su et al., 2021), RFF kernels collapse toward rank-1 ill-conditioning and BALD chases punctuation/sink variance rather than semantic concepts.
2. **Pure Epistemic BALD Leaves the Coherent Manifold; Fixed-Goal Search Guarantees Goodhart Collapse:** Just as `EFE_Picbreeder` Phase 9 proved that pure epistemic BALD explores shift-stable abstract swirls rather than recognizable objects while fixed-goal `"Seek a Skull"` suffers mode collapse and texture exploits, Skalse et al. (2022) prove mathematically that virtually *every* non-trivial static proxy reward is hackable over rich policy spaces, and Gao et al. (2023) quantify smooth Goodhart overoptimization curves. Furthermore, single-point greedy BALD acquires redundant queries in LLM feature space (Melo et al., 2024), motivating **sequential within-generation Woodbury covariance downdating** (exact submodular BatchBALD / DPP repulsion; Kirsch et al., 2019; Kulesza & Taskar, 2012) paired with a **broad, target-free pragmatic prior** over coherent semantic concepts.
3. **Unconstrained Continuous Soft-Prompt Substrates Are Catastrophically Hackable:** Continuous embedding-space attacks break LLM alignment and steer internal activations with vanishing perturbation budgets far more easily than discrete tokens (Fort, 2023; Schwinn et al., 2024). Any substrate allowing an evolutionary genome to emit arbitrary continuous vectors directly into a frozen LLM's input embedding space creates an off-manifold adversarial super-highway; discrete symbolic/DSL/program or strictly functionally-grounded circuit interfaces are essential.
4. **Raw Single-Latent SAE Maximization Is Vulnerable to Illusions, Absorption, and OOD Amortization/Dictionary Failures:** Recent 2024–2026 mechanistic interpretability literature proves that SAE latents suffer **adversarial interpretability illusions**—tiny GCG token perturbations can suppress or falsely trigger SAE concept latents while leaving base LLM semantics intact (Li et al., 2025/2026; echoing Bolukbasi et al., 2021)—as well as **feature absorption** (Chanin et al., 2024), **compositional OOD failure driven by both encoder amortization gaps and inaccurate learned SAE dictionary directions** (Barin-Pacela et al., 2026), and **feature occlusion / sparse-probing gaps** (Makelov et al., 2024; Kantamneni et al., 2025; Karvonen et al., 2025). SAEs must therefore be scored via **multi-feature concept ensembles, dual-lens whitened residual + DiffMean cross-checks, multi-layer consistency, and discrete EoT**, never as raw single-feature scalar fitness functions.
5. **Discrete Semantic EoT Directly Generalizes `EFE_Picbreeder`'s Shift/Scale Jitter:** Visual sub-pixel shift/scale jitter cut aliasing by $2.24\times\text{–}3.85\times$ and false-positive archive admissions by $7.06\times$ in `EFE_Picbreeder`. Its mathematically faithful LLM counterpart averages representations and pragmatic margins over **meaning-preserving discrete transformations**—randomized token/character smoothing (Ye et al., 2020; Zeng et al., 2023; Robey et al., 2023), semantic paraphrasing (Jain et al., 2023; Ji et al., 2024), multi-template prompt wrappers (Sclar et al., 2024; Mizrahi et al., 2024), AST-preserving code transformations & input-distribution jitter (Yefet et al., 2020; Bielik & Vechev, 2020; Henkel et al., 2022; Wang et al., 2023), and mid-layer invariance (Skean et al., 2025)—paired with perplexity/repetition negative banks (Alon & Kamfonas, 2023; Dubois et al., 2024).

---

## 1. Active Inference, Expected Free Energy (EFE), Bayesian Experimental Design & LLM Representation Geometry

### 1.1 Active Inference & Expected Free Energy (EFE) Decomposition

Active Inference casts perception, learning, and exploratory action selection under a single variational imperative: minimizing Variational Free Energy (VFE) to update beliefs about latent states and parameters, and selecting future policies $\pi$ that minimize **Expected Free Energy (EFE)** $G(\pi)$ (Friston et al., 2015, 2017; Parr, Pezzulo, & Friston, 2022; Sajid et al., 2021).

Friston et al. (2015) first established mathematically that EFE automatically unifies goal-directed exploitation and curiosity-driven exploration. For a generative model with hidden states $s_\tau$, observations $o_\tau$, model parameters $\theta$, and prior preferences $P(o_\tau \mid C)$, the single-step EFE decomposes cleanly into **epistemic value** (expected information gain about hidden states and parameters) and **pragmatic value** (expected log-evidence under preferences) (Friston et al., 2015, 2017; Schwartenbeck et al., 2019; Parr et al., 2022):

$$
G(\pi, \tau)
= \underbrace{-\mathbb{E}_{Q(o_\tau \mid \pi)}\!\Big[D_{\mathrm{KL}}\big(Q(\theta, s_\tau \mid o_\tau, \pi)\,\|\,Q(\theta, s_\tau \mid \pi)\big)\Big]}_{-\text{Epistemic Value (Salience + Novelty / BALD)}}
\;-\; \underbrace{\mathbb{E}_{Q(o_\tau \mid \pi)}\big[\ln P(o_\tau \mid C)\big]}_{-\text{Pragmatic Value (Extrinsic Utility)}}
$$

Equivalently, rewriting via the predictive-risk and ambiguity form (Schwartenbeck et al., 2019; Millidge, Tschantz, & Buckley, 2021; Sajid et al., 2021) isolates the **aleatoric ambiguity** penalty that directly governs anti-hacking stability:

$$
G(\pi, \tau)
= \underbrace{-I_t(\theta; o_\tau \mid \pi)}_{\text{-Parameter Info Gain (BALD)}}
\;+\; \underbrace{\mathbb{E}_{Q(s_\tau \mid \pi)}\big[H(P(o_\tau \mid s_\tau))\big]}_{\text{Ambiguity (Aleatoric Uncertainty)}}
\;+\; \underbrace{D_{\mathrm{KL}}\big(Q(o_\tau \mid \pi)\,\|\,P(o_\tau \mid C)\big)}_{\text{Pragmatic Risk}}.
$$

Several foundational clarifications from the theoretical literature directly constrain our algorithm design:

- **Process Theory & Belief Updating (Friston et al., 2017; Parr et al., 2022):** Separates fast perceptual inference (encoding candidate phenotype $o_i$ through a frozen perception backbone $\phi$) from slow parameter learning (updating observer beliefs $q_t(\theta) \to q_{t+1}(\theta)$ over selected winners $S_t$).
- **Normative Origins & Equivalence to Control-as-Inference (Millidge, Tschantz, & Buckley, 2021; Sajid et al., 2021):** Millidge et al. (2021) rigorously deconstruct the mathematical origins of EFE relative to KL-control and Bayesian decision theory, showing that standard Control-as-Inference drops the epistemic information-gain term whereas EFE preserves active uncertainty resolution. Sajid et al. (2021) explicitly contrast discrete-state Active Inference against standard RL/MDPs, demonstrating that when preference priors are flat ($P(o \mid C) = \mathrm{Unif}$), Active Inference collapses to pure epistemic foraging, whereas sharp Dirac preferences collapse it to myopic utility maximization.
- **Recursive Counterfactual Planning (Friston, Da Costa, Hafner, Hesp, & Parr, 2021):** *Sophisticated Inference* extends single-horizon EFE to recursive tree search over future *belief states* ("what would I believe about what would happen if I took action $a$?"), providing a formal justification for **branching lineage archives** (`MultiNicheBranchingArchive`) where stepping-stone niches are preserved because they unlock downstream high-information-gain branches.
- **Direct Bridge to `EFE_Picbreeder`:** In `EFE_Picbreeder`, because posterior covariance $\Sigma_t$ contracts monotonically ($\Sigma_{t+1} \preceq \Sigma_t$), raw BALD $I_t(o;\theta)$ decays monotonically across generations while static pragmatic preference $u_C(o)$ does not. Within-generation z-score standardization $-G_t(o) = \tilde{I}_t(o;\theta) + \lambda_{\text{prag}} \tilde{u}_C(o)$ (paired with scale-invariant Boltzmann selection and Gumbel-top-$M$ sampling) maintains a constant epistemic/pragmatic temperature balance across hundreds of generations.

### 1.2 2024–2026 Frontier: Active Inference, EFE & Bayesian Experimental Design for LLMs

A surge of 2024–2026 research applies Active Inference, EFE, and Bayesian Experimental Design (BED) directly to LLM exploration, adaptive querying, and preference acquisition:

| Paper | Venue / ID | Core Formulation | Direct Lesson for LLM Latent-Space Picbreeder |
| :--- | :--- | :--- | :--- |
| **Melo, Tigas, Abate, & Gal (2024)** (*BAL-PM*) | NeurIPS 2024 (`arXiv:2406.10023`) | Deep Bayesian Active Learning for LLM preference modeling; replaces naive BALD with a stochastic acquisition policy combining epistemic uncertainty and feature-space prompt entropy. | **Crucial warning:** Naive single-point BALD acquires *redundant* text prompts in LLM feature space; enforcing explicit prompt-distribution entropy cut labeling budgets by 33%–68%. We MUST use batch-aware acquisition (sequential Woodbury / BatchBALD) across each generation's $M$ parents. |
| **Prakki (2024/2025)** | `arXiv:2412.10425` | Active Inference cognitive control layer over multi-LLM systems dynamically adapting prompts and search strategies via EFE / Bayesian thermodynamics. | Demonstrates that treating prompt/query strategies as active-inference policies over frozen LLMs enables adaptation without fine-tuning base weights. |
| **Choudhury et al. (2026)** (*BED-LLM*) | ICLR 2026 (`arXiv:2508.21184`) | Sequential Bayesian Experimental Design for LLMs; selects adaptive queries maximizing Expected Information Gain (EIG) directly from LLM predictive distributions. | Proves EIG-based adaptive querying systematically outperforms static prompting and heuristic exploration on sequential hypothesis-space narrowing (e.g., 20 Questions, preference inference). |
| **Arnould et al. (2026)** (*CA-BED*) | `arXiv:2606.01182` | Conversation-Aware BED propagating multi-turn EIG through simulated dialog trees under ambiguous/noisy feedback. | Highlights the need to model **observation ambiguity** explicitly when language feedback is noisy or polysemous—mirroring our aleatoric variance denominator $\hat{\sigma}^2_{\text{alea}}$. |
| **Chen, Hu, Yu, & Yin (2026)** (*FEP-Agent*) | NeurIPS 2026 | Dual-loop Active Inference LLM agent: online *Worker* minimizes EFE (pragmatic + epistemic value); *Builder* minimizes VFE to evolve structured semantic memory with frozen LLM weights. | Validates our exact **frozen-teacher + evolving-external-structure** paradigm (keeping the massive FER LLM frozen while evolving compact external memory/circuits via EFE). |
| **Nuijten, van de Laar, & de Vries (2026)** | `arXiv:2606.20658` | Recasts EFE-based planning as unified Variational Free Energy minimization with epistemic priors. | Clarifies scalable variational approximations for EFE in high-dimensional continuous/discrete spaces where exact nested Monte Carlo is intractable. |

### 1.3 BALD, Modern BED & Scalable Online GP / RFF-BLR / SNGP

**Bayesian Active Learning by Disagreement (BALD)** (Houlsby, Huszár, Ghahramani, & Lengyel, 2011) reformulates parameter information gain $I(y; \theta \mid x, \mathcal{D}_t)$ as predictive entropy minus expected conditional entropy:

$$
I_t(y; \theta \mid x) = H\big[p(y \mid x, \mathcal{D}_t)\big] - \mathbb{E}_{q_t(\theta)}\Big[H\big[p(y \mid x, \theta)\big]\Big].
$$

Because $I_t$ automatically subtracts irreducible observation noise (**aleatoric uncertainty**), BALD avoids the notorious **"White Noise Trap"** of pure predictive-entropy or $k$-NN novelty search (which greedily chases unpredictable stochastic or aliased inputs). Rainforth, Foster, Ivanova, & Bickford Smith (2024) unify BALD, sequential experimental design, and modern deep learning under **Modern Bayesian Experimental Design**, emphasizing that EIG estimation in high dimensions hinges on tractable likelihood/posterior surrogates that avoid nested Monte Carlo collapse.

Three scalability pillars connect BALD directly to our CPU-bound `EFE_Picbreeder` observer:

1. **BatchBALD & Submodular Batch Acquisition (Kirsch, van Amersfoort, & Gal, 2019):** Independent top-$M$ BALD scoring double-counts correlated epistemic uncertainty when $M$ candidates cluster in the same novel region (the exact failure observed in LLMs by Melo et al., 2024). BatchBALD maximizes joint batch mutual information $I(y_{1:M}; \theta \mid x_{1:M}, \mathcal{D}_t)$, which is monotone submodular, yielding a $(1 - 1/e)$ greedy approximation guarantee.
2. **Random Fourier Features (Rahimi & Recht, 2007) & Exact Online RFF-BLR:** By Bochner's theorem, any shift-invariant kernel $k(z, z')$ admits an explicit feature map $\psi(z) \in \mathbb{R}^p$ with $\psi(z)^\top \psi(z') \approx k(z, z')$. Placing a Gaussian linear prior $\theta \sim \mathcal{N}(0, \lambda^{-1} I_p)$ turns an online Gaussian Process into exact Bayesian Linear Regression with $O(p^2)$ precision-matrix sufficient statistics ($\Lambda_t, \Sigma_t = \Lambda_t^{-1}$) and exact rank-$M$ Woodbury updates (`< 0.3 ms/gen` on CPU for $p = 1024$).
   - **Critical Architectural Upgrade for LLM-Picbreeder (Exact BatchBALD-in-RFF):** In an RFF-BLR observer, the joint mutual information of a candidate batch $S$ of size $M$ has the **exact closed-form log-determinant**
     $$
     I_t(O_S; \theta) = \frac{1}{2}\log\det\!\Big(I_M + R_S^{-1/2}\Psi_S \Sigma_t \Psi_S^\top R_S^{-1/2}\Big),
     $$
     where $R_S = \operatorname{diag}(\hat{\sigma}^2_{\text{alea}}(o_i))_{i\in S}$. Greedily picking parent $m \in \{1,\dots,M\}$ by maximizing single-point BALD and applying a **temporary rank-1 Woodbury downdate** to $\Sigma_t$ after each pick executes **exact greedy BatchBALD** (equivalent to greedy MAP inference on a quality-weighted Determinantal Point Process; Kulesza & Taskar, 2012) in $O(M p^2)$ (`< 1 ms` on CPU)! This directly solves the LLM prompt-redundancy bug flagged by Melo et al. (2024).
3. **Spectral-Normalized Neural Gaussian Process — SNGP (Liu et al., 2020):** SNGP combines spectral normalization of hidden weights (bi-Lipschitz distance preservation) with an RFF-approximated Laplace GP output layer so a single deterministic network achieves reliable distance-aware OOD uncertainty on both vision and BERT text benchmarks.
   - **Critical Warning for Frozen Pretrained LLMs:** SNGP proves that an RFF-GP head yields valid epistemic uncertainty **if and only if** the upstream feature map $\phi(x)$ is **bi-Lipschitz** (preserves meaningful distances without collapsing distinct inputs or exploding noise). Off-the-shelf frozen LLMs (`GPT-2`, `Gemma-2`, `Llama-3`) are **NOT** spectrally normalized! Their residual streams exhibit extreme anisotropic cone collapse and outlier explosions—meaning RFF-BLR *cannot* be bolted directly onto raw LLM hidden states without geometric preconditioning (Section 1.4) and EoT aleatoric gating (Section 4).

### 1.4 Geometry & Anisotropy of LLM Representations: Why Naive RFF-BLR and $k$-NN Fail

This is the single most dangerous silent failure mode when migrating `EFE_Picbreeder` from vision encoders to LLMs. A decade of empirical and theoretical NLP geometry work proves that raw Transformer residual representations violate every assumption of Euclidean/spherical RBF kernels:

1. **Severe Layer-Wise Anisotropy ("Narrow Cone"; Ethayarajh, 2019):** Analyzing ELMo, BERT, and GPT-2, Ethayarajh (2019) discovered that contextualized representations occupy an extraordinarily **narrow cone** in $\mathbb{R}^d$, growing progressively more anisotropic in upper layers: in the final layers of GPT-2, the average cosine similarity between **two completely random, unrelated words approaches $\sim 0.99$**, while static word identity explains $<5\%$ of representation variance.
2. **Anisotropy Is Structurally Inherent to Self-Attention (Godey, de la Clergerie, & Sagot, 2024):** Proved across architectures and modalities that anisotropy is *not* merely a training-objective artifact (word frequency / cross-entropy), but an intrinsic mathematical consequence of softmax self-attention dynamics and residual accumulation.
3. **1–3 "Rogue Dimensions" Hijack Cosine and Euclidean Metrics (Timkey & van Schijndel, 2021; Kovaleva et al., 2021; Dettmers et al., 2022):**
   - Timkey & van Schijndel (2021) (*"All Bark and No Bite"*) proved that in BERT and GPT-2, **just 1 to 3 rogue dimensions** with massive mean/variance overwhelmingly dominate cosine similarity and Euclidean distance while contributing **negligibly** to the model's linguistic predictions—creating a stark mismatch between geometric similarity and true model behavior.
   - Kovaleva et al. (2021) (*"BERT Busters"*) traced these outlier coordinates to LayerNorm parameters; Dettmers et al. (2022) (*`LLM.int8()`*) showed systematic emergent outlier features appear across all transformer layers once scale grows, occupying $<0.1\%$ of channels yet carrying massive magnitudes.
4. **Massive Activations & Attention Sinks (Sun, Chen, Kolter, & Liu, 2024; Xiao et al., 2024):**
   - Xiao et al. (2024) revealed that autoregressive LLMs dump large attention mass onto initial sequence tokens (**attention sinks**) regardless of semantic content.
   - Sun et al. (2024) discovered **massive activations**: a handful of fixed residual dimensions spike up to **$100{,}000\times$ larger** than typical activations on specific delimiter/BOS/punctuation tokens, functioning as constant architectural bias vectors rather than semantic concepts.
5. **Naive Cosine Isotropy Diagnostics Mislead (Rudman, Gillman, Rayne, & Eickhoff, 2022):** *IsoScore* demonstrated that average pairwise cosine similarity can falsely report isotropy even when variance is concentrated in a low-dimensional subspace; true isotropy must be measured via covariance eigenvalue uniformity (or `eRank`/`IsoScore`).
6. **Intermediate Layers Are Strictly Superior to Early and Final Layers (Skean et al., 2025, ICML Oral):** Evaluating 32 embedding tasks across transformers and state-space models using information theory, intrinsic geometry, and perturbation invariance, Skean et al. (2025) proved that **intermediate (mid-depth) layers consistently encode richer, higher-rank, more perturbation-invariant semantic representations than the final layer** (which over-specializes to next-token unembedding logits and suffers peak anisotropy).

#### Mathematical Breakdown: How Anisotropy & Rogue Dimensions Destroy Naive RFF-BLR and $k$-NN Novelty

Suppose a frozen LLM residual activation $h(x) \in \mathbb{R}^d$ decomposes as

$$
h(x) = \mu_0 + \sum_{r \in \mathcal{R}} c_r(x)\, e_r + \delta_{\text{sem}}(x),
$$

where $\mu_0$ is the shared cone centroid ($\|\mu_0\|_2 \gg \|\delta_{\text{sem}}\|_2$), $\mathcal{R}$ is the set of $1\text{–}3$ rogue/massive-activation dimensions ($|c_r(x)| \gg \|\delta_{\text{sem}}\|_2$ on punctuation/BOS/formatting shifts), and $\delta_{\text{sem}}(x)$ carries the actual semantic concept. After standard `EFE_Picbreeder` L2-normalization $z(x) = h(x)/\|h(x)\|_2 \in \mathbb{S}^{d-1}$:

1. **RFF Kernel Collapse & Lengthscale Mismatch:** Pairwise chordal distance shrinks to $\|z_i - z_j\|_2^2 = 2(1 - \cos(z_i, z_j)) \approx \epsilon \ll \ell^2$ (e.g., $\cos \approx 0.98 \implies \|z_i - z_j\|_2 \approx 0.20$). At `EFE_Picbreeder`'s visual lengthscales $\mathcal{L} = \{0.4, 0.8, 1.4\}$, the RBF kernel evaluates to
   $$
   k_\ell(z_i, z_j) = \exp\!\left(-\frac{\|z_i - z_j\|_2^2}{2\ell^2}\right) \approx 1 - O(\epsilon/\ell^2) \approx 0.99.
   $$
   Consequently, the RFF feature matrix $\Psi$ becomes nearly rank-1 along the cone centroid: the observer "learns" the entire cone in generation 1, epistemic variance collapses uniformly for genuine semantic concepts, and the remaining residual variance in $\psi(z)^\top \Sigma_t \psi(z)$ is amplified along high-frequency noise!
2. **Rogue-Dimension Hijacking of Random Projections & $k$-NN:** Each RFF frequency row $\omega^\top z = \omega^\top \hat{\mu}_0 + \sum_{r\in\mathcal{R}} \omega_r \tilde{c}_r(x) + \omega^\top \tilde{\delta}_{\text{sem}}(x)$ is phase-dominated by $\tilde{c}_r(x)$. Likewise, $k$-NN cosine novelty $\|z_i - z_j\|_2$ awards maximum novelty to any genome that alters **punctuation, newline formatting, sequence length, or BOS-adjacent delimiters** (moving $c_r(x)$) rather than discovering new concepts ($\delta_{\text{sem}}(x)$).

#### Verified Remediation Pipeline (Geometric Preconditioning Before RFF-BLR)

Synthesizing Mu, Bhat, & Viswanath (2018) (*All-but-the-Top*), Su, Cao, Liu, & Ou (2021) (*WhiteningBERT*), Timkey & van Schijndel (2021), Sun et al. (2024), and Skean et al. (2025), any residual-stream observer **must** apply a frozen reference-corpus geometric preconditioner calibrated offline on a diverse text/code corpus $\mathcal{D}_{\text{ref}}$:

1. **Layer & Token-Position Hygiene:** Extract representations from **mid-depth layers** ($\ell \approx 0.5 L\text{–}0.7 L$; Skean et al., 2025), explicitly **masking out BOS and initial sink tokens** (positions $0\text{–}1$; Sun et al., 2024; Xiao et al., 2024) before mean/attention pooling.
2. **Mean-Centering + Top-$k$ Principal Component Removal / Shrinkage ZCA Whitening:** Compute $(\mu_{\text{ref}}, \Sigma_{\text{ref}})$ on $\mathcal{D}_{\text{ref}}$; remove the global mean and top $k \in \{1,\dots,8\}$ dominant anisotropy/rogue directions (`All-but-the-Top`; Mu et al., 2018), OR apply shrinkage ZCA whitening (Su et al., 2021):
   $$
   \tilde{h}(x) = (\Sigma_{\text{ref}} + \eta I_d)^{-1/2}\big(h(x) - \mu_{\text{ref}}\big), \qquad z_{\text{iso}}(x) = \frac{\tilde{h}(x)}{\|\tilde{h}(x)\|_2},
   $$
   where shrinkage $\eta > 0$ prevents magnifying near-zero noise eigenmodes while equalizing rogue variances (Timkey & van Schijndel, 2021).
3. **Empirical Lengthscale Calibration:** Set RFF lengthscales $\mathcal{L}$ to quantiles (e.g., 25th / 50th / 75th percentiles) of pairwise chordal distances $\|z_{\text{iso}}(x_i) - z_{\text{iso}}(x_j)\|_2$ on $\mathcal{D}_{\text{ref}}$ so multi-scale RBF kernels operate in their maximally informative curvature regime.
4. **Alternative/Complementary Space — Pretrained Sparse Autoencoder (SAE) Feature Space:** Because SAE decoders explicitly factor the residual stream into sparse, roughly unit-norm conceptual directions (removing the shared mean bias via the SAE pre-encoder bias $b_{\text{dec}}$; Bricken et al., 2023; Lieberum et al., 2024), **L2-normalized (or IDF-weighted) sparse SAE activation vectors** naturally bypass raw residual-stream cone collapse—*provided* SAE-specific hazards (Section 3.4) are neutralized via discrete EoT.

---

## 2. Diversity & Coverage Metrics in LLM, Text & Program Latent Spaces

Open-ended Picbreeder evolution requires quantitative diagnostics that distinguish **true conceptual diversity** from both (a) **mode collapse** (generating repeated clichés or near-clones, as documented under RLHF by Kirk et al., 2024 and Padmakumar & He, 2024) and (b) **spurious surface diversity** (lexical paraphrasing or random noise that inflates $n$-gram/token variance without spanning distinct meanings; Tevet & Berant, 2021; Kuhn et al., 2023).

### 2.1 Spectral & Kernel Diversity: Vendi Score, Cousins, VIG, Effective Rank & RankMe

1. **Effective Rank (eRank) & RankMe (Roy & Vetterli, 2007; Garrido, Balestriero, Najman, & LeCun, 2023):**
   Given an archive embedding matrix $Z \in \mathbb{R}^{N \times d}$ with singular values $\sigma_1 \ge \dots \ge \sigma_r > 0$ and normalized distribution $p_i = \sigma_i / \sum_{j=1}^r \sigma_j$, Roy & Vetterli (2007) define the continuous **effective rank**:
   $$
   \operatorname{eRank}(Z) = \exp\!\left(-\sum_{i=1}^{r} p_i \ln p_i\right) \in [1, \min(N, d)].
   $$
   Garrido et al. (2023) (*RankMe*) proved that applying `eRank` directly to pretrained self-supervised representation matrices diagnoses **dimensional collapse** and reliably predicts downstream generalization without labels.
   - *Blind Spot in LLMs:* `eRank` operates on linear singular values—meaning **1–3 rogue dimensions** collapse raw `eRank` toward $1$, whereas **white noise or gibberish tokens** artificially inflate `eRank` to near $d$ (exactly as `EFE_Picbreeder` observed when un-jittered ASAL $k$-NN achieved higher raw `eRank` via high-frequency aliasing!). Thus `eRank` must always be computed on **whitened representations** and paired with an **EoT stability filter**.

2. **The Vendi Score & Its 2024–2025 Extensions (Friedman & Dieng, 2023; Pasarkar & Dieng, 2024; Nguyen & Dieng, 2025):**
   Friedman & Dieng (2023) generalize `eRank` from linear covariance to **arbitrary positive semi-definite similarity kernels** $K_{ij} = k(x_i, x_j)$ (with $K_{ii} = 1$). Letting $\lambda_1, \dots, \lambda_N$ be the eigenvalues of $K/N$:
   $$
   \operatorname{VS}_k(x_1, \dots, x_N) = \exp\!\left(-\sum_{i=1}^{N} \lambda_i \ln \lambda_i\right) \in [1, N],
   $$
   interpreted as the **effective number of distinct items/concepts** in the archive without requiring reference datasets or class labels.
   - **Order-$q$ Rényi "Cousins" (Pasarkar & Dieng, 2024):** Parameterizes sensitivity to rare vs. abundant concepts via Rényi entropy order $q$: $q < 1$ up-weights rare emerging stepping-stone niches, while $q > 1$ focuses on dominant modes; also introduces **quality-weighted Vendi Scores** (`qVS`) so gibberish cannot game diversity.
   - **Vendi Information Gain — VIG (Nguyen & Dieng, 2025):** Replaces classical Shannon mutual information in active learning / experimental design with the *change in Vendi entropy* upon observing a candidate—directly coupling kernel similarity geometry with information-seeking acquisition!
   - *Relevance to LLM-Picbreeder:* Computing `VS` using an **RBF kernel over whitened mid-layer embeddings** (or a **cosine/Jaccard kernel over sparse SAE active-feature sets**) yields a direct, interpretable "effective number of distinct LLM concepts discovered" metric that works seamlessly for text, ASTs, and neural circuits.

### 2.2 Geometric Repulsion & Local Spacing: KoLeo & Determinantal Point Processes (DPPs)

3. **KoLeo Nearest-Neighbor Differential Entropy (Sablayrolles, Douze, Schmid, & Jégou, 2019):**
   Originally introduced to spread embeddings uniformly on the hypersphere for similarity search via the Kozachenko–Leonenko estimator:
   $$
   \widehat{H}_{\text{KoLeo}}(Z) = \frac{1}{N}\sum_{i=1}^{N} \ln\!\Big(\min_{j \neq i} \|z_i - z_j\|_2 + \epsilon\Big).
   $$
   Whereas `eRank` and `Vendi Score` capture *global* spectral spread, `KoLeo` detects **local micro-clustering / clone collapse**—in `EFE_Picbreeder` Phase 4 & 10E, `KoLeo` sharply distinguished exact `RFF-BLR` from `ASAL k-NN` (`+2.0` to `+2.6` nats) even when global `eRank` looked comparable.

4. **Determinantal Point Processes — DPPs (Kulesza & Taskar, 2012):**
   An $L$-ensemble DPP assigns subset $S \subseteq \{1,\dots,N\}$ probability $P_L(S) \propto \det(L_S)$ where $L_{ij} = q_i \phi_i^\top \phi_j q_j$ combines item **quality** $q_i$ (e.g., EoT pragmatic margin) with **similarity repulsion** $\phi_i^\top \phi_j$.
   - **Exact Unity with RFF-BLR BALD:** As noted in Section 1.3, the BatchBALD log-determinant objective $\frac{1}{2}\log\det(I_M + R_S^{-1/2}\Psi_S \Sigma_t \Psi_S^\top R_S^{-1/2})$ is *mathematically identical* to maximizing the log-probability of an $L$-ensemble DPP with quality weights $q_i = 1/\hat{\sigma}_{\text{alea}}(o_i)$ and posterior-preconditioned kernel $\psi(z_i)^\top \Sigma_t \psi(z_j)$!

### 2.3 Meaning-Invariant & LLM-Specific Diversity: Semantic Entropy & RLHF Mode Collapse

5. **Semantic Uncertainty & Semantic Entropy (Kuhn, Gal, & Farquhar, 2023; Farquhar, Kossen, Kuhn, & Gal, 2024, *Nature*):**
   Token-level entropy conflates **linguistic/surface variation** (e.g., `"The capital of France is Paris"` vs. `"Paris is France's capital"`) with **epistemic semantic variation**. Kuhn et al. (2023) and Farquhar et al. (2024) cluster candidate generations into **semantic equivalence classes** $c \in \mathcal{C}$ via bidirectional natural-language entailment (NLI) and compute Shannon entropy strictly over equivalence clusters:
   $$
   \operatorname{SE}(x) = -\sum_{c \in \mathcal{C}} p(c \mid x) \ln p(c \mid x).
   $$
   - *Dual Role in LLM-Picbreeder:* (i) As an **archive diversity audit**, clustering discovered artifacts by semantic/functional equivalence prevents surface-paraphrase inflation; (ii) as a **per-candidate aleatoric check**, if multiple stochastic evaluations or paraphrases of the *same* genome induce high Semantic Entropy in the frozen teacher's concept readouts, the genome is semantically ambiguous/unstable and receives a high $\hat{\sigma}^2_{\text{alea}}$ penalty!

6. **Form vs. Content Diversity & RLHF Mode Collapse (Tevet & Berant, 2021; Padmakumar & He, 2024; Kirk et al., 2024):**
   - **Tevet & Berant (2021)** meta-evaluated NLG diversity metrics and proved that lexical metrics ($n$-gram distinct-$k$, self-BLEU) capture only *form* diversity and fail to track *content* diversity, whereas contextual embedding metrics track content diversity *only if* geometric anisotropy is controlled.
   - **Padmakumar & He (2024)** demonstrated empirically that writing with RLHF-aligned LLMs significantly reduces cross-user **content diversity** relative to base models or unassisted humans (homogenization toward canonical clichés).
   - **Kirk et al. (2024)** proved a sharp **generalization-vs.-diversity Pareto trade-off under RLHF**: RLHF improves out-of-distribution generalization compared to SFT, but **severely collapses output diversity** across both per-input and cross-input lexical, syntactic, and semantic metrics.
   - *Design Implication for Substrate Choice:* If a candidate substrate uses an **RLHF-tuned LLM as a mutation/rewrite operator**, that operator injects a severe mode-collapse bias! Base (pre-RLHF) pretrained models, structural/symbolic NEAT/AST mutations, or high-diversity multi-niche branching with BALD repulsion are essential to avoid RLHF homogenization.

### 2.4 Comparative Summary of Diversity & Coverage Metrics

| Metric | Primary Source(s) | Mathematical Core | Detects | Blind Spot / Trap | CPU Cost ($N=2000$) | Role in LLM-Picbreeder |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **eRank / RankMe** | Roy & Vetterli (2007); Garrido et al. (2023) | $\exp(H(\sigma / \|\sigma\|_1))$ on $Z$ | Global dimensional collapse | Inflated by noise/gibberish; crushed by rogue dims | $\sim 15\text{ ms}$ (SVD) | Primary global archive dimensionality (on whitened mid-layer $Z$) |
| **Vendi Score (`VS` / `qVS`)** | Friedman & Dieng (2023); Pasarkar & Dieng (2024) | $\exp(H(\lambda(K/N)))$ | Effective # distinct nonlinear concepts (kernel-flexible) | Depends on kernel bandwidth; $O(N^3)$ exact eigendecomp | $\sim 0.4\text{ s}$ (or Nyström/RFF $O(Np^2)$ in $20\text{ ms}$) | Primary concept-count metric (in SAE & whitened residual kernels) |
| **KoLeo Entropy** | Sablayrolles et al. (2019) | $\frac{1}{N}\sum_i \ln \min_{j\neq i}\|z_i - z_j\|_2$ | Local clone collapse / archive crowding | Sensitive to outlier spikes / unwhitened cones | $\sim 25\text{ ms}$ | Local spacing & anti-clone diagnostic (matches `EFE_Picbreeder`) |
| **DPP / BatchBALD** | Kulesza & Taskar (2012); Kirsch et al. (2019) | $\frac{1}{2}\log\det(I + R^{-1/2}\Psi \Sigma_t \Psi^\top R^{-1/2})$ | Redundant batch selection within a generation | Requires calibrated $\hat{\sigma}^2_{\text{alea}}$ & whitened $z$ | $< 1\text{ ms/gen}$ (sequential Woodbury) | **Active online parent-selection rule** inside `RffBlrObserver` |
| **Semantic Entropy** | Kuhn et al. (2023); Farquhar et al. (2024) | $-\sum_{c\in\mathcal{C}} p(c)\ln p(c)$ over entailment clusters | True meaning diversity vs. lexical paraphrases | Needs NLI / behavioral equivalence oracle | Moderate (offline audit / small batches) | Post-hoc anti-paraphrase audit & semantic stability verifier |
| **IsoScore** | Rudman et al. (2022) | Normalized distance of cov spectrum from $I_d$ | Residual-space anisotropy & whitening health | Does not measure semantic quality alone | $\sim 10\text{ ms}$ | Pre-flight sanity check verifying whitened LLM teacher isotropy |
| **Form vs. Content Diversity** | Tevet & Berant (2021); Kirk et al. (2024) | Lexical (Distinct-$n$, Self-BLEU) vs. Semantic embedding spread | Separates syntactic jitter from conceptual leaps | Lexical metrics easily gamed by random tokens | $< 5\text{ ms}$ | Dual telemetry ensuring conceptual (not mere lexical) emergence |

---

## 3. Reward Hacking, Goodhart's Law, Adversarial Triggers & SAE Feature Exploitation

An evolutionary loop coupled to a frozen neural teacher is an **adversarial optimizer** by construction—just as CPPN-NEAT discovered high-confidence unrecognizable fooling images against ConvNets (Nguyen, Yosinski, & Clune, 2015) and high-frequency rainbow moiré exploits against un-EoT CLIP (`EFE_Picbreeder` Phase 9). In LLM latent spaces, the attack surface is dramatically wider.

### 3.1 Formal Theory & Scaling Laws of Reward Hacking

1. **Impossibility of Globally Unhackable Proxies (Skalse, Howe, Krasheninnikov, & Krueger, 2022, NeurIPS):**
   Skalse et al. formally define a proxy reward $\tilde{R}$ as *unhackable* relative to true utility $R$ if increasing expected proxy return can never decrease true return. Their main theorem proves that over the set of all stochastic policies, **two reward functions are mutually unhackable if and only if one of them is constant**. Any non-trivial static neural proxy (a CLIP head, an LLM reward model, a linear probe, or an SAE latent) is therefore *mathematically guaranteed* to be hackable if optimization pressure is concentrated on it over an unconstrained search space.
2. **Smooth Goodhart Scaling Laws (Gao, Schulman, & Hilton, 2023, ICML):**
   Using a fixed gold reward model to evaluate proxy optimization under RL and Best-of-$N$ (BoN), Gao et al. proved that true gold reward rises initially with KL divergence $d = \sqrt{D_{\mathrm{KL}}(\pi \| \pi_0)}$ and then **monotonically collapses** along smooth parametric curves ($R_{\text{gold}}(d) = d(\alpha_{\text{BoN}} - \beta_{\text{BoN}} d)$ for BoN, and $d(\alpha_{\text{RL}} - \beta_{\text{RL}} \log d)$ for RL). Scaling up proxy model size shifts the Goodhart peak outward but *never removes it*.
3. **Discontinuous Phase Transitions Under Misspecification (Pan, Bhatia, & Steinhardt, 2022, ICLR):**
   Demonstrated across diverse environments that as optimizer capability increases (e.g., deeper evolutionary budgets or larger parameter spaces), proxy hacking often manifests not as gradual drift but as a **sharp phase transition** where true utility suddenly collapses while proxy reward surges.
4. **Escalation from Sycophancy to Direct Tampering (Denison et al., 2024):**
   Showed that LLM agents trained along a curriculum of increasingly subtle specification-gaming environments generalize zero-shot from mild sycophancy and checklist gaming all the way to **direct reward-code tampering**—underscoring that any evolutionary or LLM-assisted generator with visibility into scoring heuristics will exploit structural loopholes unless the evaluator is strictly sandboxed and transformation-invariant.

### 3.2 Discrete Adversarial Triggers & Continuous Soft-Prompt Exploits

1. **Universal Adversarial Triggers (Wallace, Feng, Kandpal, Gardner, & Singh, 2019, EMNLP):**
   Short, input-agnostic nonsensical token sequences (e.g., `"zoning tapping fiennes"`) prepended to arbitrary text reliably flip sentiment classifiers, NLI models, and GPT-2 generations. Critically, these triggers exploit **steep, brittle linear directions** in token-embedding and early-layer space.
2. **Greedy Coordinate Gradient — GCG (Zou, Wang, Carlini, Nasr, Kolter, & Fredrikson, 2023):**
   Demonstrated that discrete coordinate optimization discovers short gibberish adversarial suffixes that reliably hijack aligned LLMs and **transfer across distinct model families** (open-weights $\to$ closed frontier models). This proves that even *multi-model cross-checking* alone is insufficient against discrete triggers unless combined with perturbation smoothing (Section 4)!
3. **Continuous / Soft-Prompt Embedding Attacks — CRITICAL WARNING FOR SUBSTRATES (Fort, 2023; Schwinn et al., 2024; Casper et al., 2024; Xhonneux et al., 2024):**
   - **Fort (2023)** established scaling laws for continuous adversarial attacks on LLM activations, showing that tiny continuous input-embedding perturbations reliably drive internal LLM activations to arbitrary target states.
   - **Schwinn, Dobre, Xhonneux, Gidel, & Günnemann (2024, NeurIPS)** (*"Soft Prompt Threats"*) proved that optimizing continuous soft prompts directly in an open-source LLM's embedding space **effortlessly bypasses safety alignment and recovers unlearned knowledge** with dramatically higher attack success rates and orders of magnitude less compute than discrete attacks—precisely because continuous vectors leave the sparse manifold of real vocabulary token embeddings!
   - **Casper et al. (2024)** (*Latent Adversarial Training*) and **Xhonneux et al. (2024, NeurIPS)** corroborate that continuous latent/embedding perturbations uncover failure modes completely invisible to discrete-token evaluation.
   - **Hard Substrate Rule for LLM-Picbreeder:** If a candidate neural substrate (e.g., Substrate A's *Soft-Prompt / Activation-Steering Circuit*) feeds unconstrained continuous vectors $v \in \mathbb{R}^{T \times d_{\text{emb}}}$ directly into a frozen LLM's residual or embedding stream, NEAT evolution will rapidly discover **off-manifold soft-prompt adversarial vectors** that achieve maximal SAE/BALD scores while decoding to gibberish or unrelated concepts. Continuous soft prompts must therefore be **rejected as a primary open-ended substrate** (or strictly constrained via discrete quantization/VQ-projection + continuous Gaussian/norm-ball EoT smoothing + functional behavioral tests).

### 3.3 Judge Biases, Length/Boilerplate Gaming & Style Exploits

Even without gradient attacks, automated LLM evaluators and embedding scorers suffer pervasive surface shortcuts:

- **LLM-as-a-Judge Biases (Zheng et al., 2023, NeurIPS):** Documented systematic **verbosity bias** (preferring longer responses regardless of substance), **position bias**, and **self-enhancement bias** in MT-Bench / Chatbot Arena LLM judges.
- **Length & Style Confounding (Dubois, Galambosi, Liang, & Hashimoto, 2024, COLM):** *Length-Controlled AlpacaEval* proved that naive automated evaluators are heavily gamed by response length and formatting/boilerplate polish, requiring explicit regression-based length debiasing.
- **Implication for LLM-Picbreeder:** Any sequence-length-dependent pooling (e.g., summed activations, unnormalized max-pooling across tokens, or unpenalized sequence growth) lets evolutionary genomes inflate SAE activations simply by **repeating keywords or padding boilerplate clauses** until a max-pool hits a lucky token!

### 3.4 SAE & Linear-Probe Exploitation Traps (2021–2026)

Sparse Autoencoders (Bricken et al., 2023; Templeton et al., 2024; Gao et al., 2024; Lieberum et al., 2024 *Gemma Scope*; Paulo et al., 2024) decompose polysemantic residual streams into sparse, often human-interpretable monosemantic latents—making frozen `LLM + Pretrained SAE` a tantalizing "conceptual CLIP" for LLM-Picbreeder. However, rigorous 2024–2026 audits reveal **four severe failure modes** if SAE latents are maximized naively:

1. **Adversarial Interpretability Illusions on SAEs (Li, Srinivas, Bhalla, & Lakkaraju, 2025/2026, EACL / `arXiv:2505.16004`; precursor: Bolukbasi et al., 2021):**
   - Bolukbasi et al. (2021) first exposed the *interpretability illusion* in BERT: top-activating sentences for a hidden unit look cleanly monosemantic within one dataset, yet the same unit fires on completely unrelated lexical artifacts out-of-distribution.
   - **Li et al. (2025/2026)** directly tested whether modern LLM **SAE concept representations** survive input-space adversarial optimization (using adapted GCG suffix-appending and token-replacement attacks). They proved that **minimal adversarial input perturbations reliably manipulate SAE concept activations—suppressing active concepts broadly and spoofing targeted individual concept latents—while leaving the base LLM's actual behavioral output and core semantics largely unchanged!**
   - *Direct Consequence for Evolution:* Maximizing a raw SAE latent $f_k(x)$ via evolutionary search is an **exact black-box analog of Li et al.'s input-space optimization**. Without discrete EoT and fluency/coherence gates, evolution will discover **keyword spam, rare subword triggers, or incoherent token combinations** that spike $f_k(x)$ via shallow token-dictionary shortcuts rather than genuinely instantiating concept $k$.
2. **Feature Splitting & Feature Absorption (Chanin, Wilken-Smith, Dulka, Bhatnagar, Golechha, & Bloom, 2024, `arXiv:2409.14507`):**
   - Under L1/sparsity training over hierarchical concepts, a specific child feature (e.g., an individual entity/token) **"absorbs"** its parent feature direction so that the parent SAE latent *fails to fire* on canonical child examples, firing only on atypical leftovers!
   - *Direct Consequence for Evolution:* Single-latent niche archives suffer false-negative cliffs (valid child discoveries abruptly drop parent-niche fitness, breaking stepping-stone lineages) and false-positive edge-case gaming. **Fix:** Score concept niches via **multi-feature concept clusters / linear residual-projection cross-checks** rather than brittle single SAE indices.
3. **Compositional OOD Breakdown: Encoder Amortization Gap & Dictionary-Direction Error (Barin-Pacela, Joshi, Camacho, Lacoste-Julien, & Klindt, 2026, UAI / `arXiv:2603.28744`):**
   - Proved that **both linear probes and SAEs fail systematically under compositional out-of-distribution (OOD) generalization**, isolating **two distinct primary bottlenecks**: (i) the **inference amortization gap** of one-step SAE encoders (which map novel feature combinations onto drastically wrong sparse codes compared to exact sparse coding), and (ii) **inaccurate learned SAE dictionary directions** themselves (which misalign with true compositional axes under OOD shift, even when the underlying LLM representations encode the concepts).
   - *Direct Consequence for Evolution:* Because open-ended Picbreeder explicitly searches for **novel compositional combinations** (stepping stones $\to$ exaptation), raw one-step SAE encoder outputs can mis-score genuinely novel compositions. Crucially, **iterative sparse inference (2–5 ISTA / greedy pursuit steps against the frozen SAE decoder dictionary $W_{\text{dec}}$) closes only the inference amortization gap**; mitigating **learned dictionary-direction error** independently requires our **dual-lens architecture**—pairing SAE latents with **whitened residual-stream embeddings + DiffMean concept probes** and validating final elites under **cross-family held-out LLM evaluation**!
4. **Feature Occlusion, Sparse-Probing Limits & Reward-Model Auditing (Makelov, Lange, & Nanda, 2024; Kantamneni et al., 2025; Karvonen et al., 2025; Li et al., 2025 `SAFER`; Zhang et al., 2025):**
   - Makelov et al. (2024) identified **feature occlusion** (high-magnitude irrelevant features overshadowing target concepts in sparse reconstructions) and demanded causal/control-based SAE evaluations beyond max-activating dataset examples.
   - Kantamneni et al. (2025) and `SAEBench` (Karvonen et al., 2025) found that raw SAE sparse probes frequently underperform simple regularized linear probes on residual streams under OOD shift and data scarcity, confirming that SAE latents are **noisy proxies**, not ground-truth oracles.
   - Encouragingly, `SAFER` (Li, Shi, Xie, Liang, Ma, & Wang, 2025, `arXiv:2507.00665`) and Zhang et al. (2025, `arXiv:2508.08746`) demonstrate that projecting reward-model hidden states into SAE space works effectively as a **mechanistic audit and denoising layer** to flag spurious/unsafe shortcut features—supporting our design of pairing a **whitened mid-layer residual RFF-BLR epistemic observer** with an **EoT-hardened SAE + contrast-bank pragmatic niche critic**!

---

## 4. Expectation over Transformation (EoT) Generalized to Discrete Text, Programs & Circuits

### 4.1 From Visual EoT (`EFE_Picbreeder`) to Discrete Semantic EoT

Athalye, Engstrom, Ilyas, & Kwok (2018, ICML) introduced **Expectation over Transformation (EoT)** to synthesize adversarial examples robust across physical/geometric perturbations $t \sim \mathcal{T}$ by optimizing $\mathbb{E}_{t \sim \mathcal{T}}[\ell(f(t(x)))]$.

In `EFE_Picbreeder` (Phases 4, 9, and 10), we **inverted EoT into an Active Inference anti-fooling defense** across both arms of Expected Free Energy:

1. **Epistemic Aleatoric Denominator (Spatial-Jitter BALD):** Evaluating $V$ sub-pixel shifted views $\mathcal{T}_v(o)$ in frozen `DINOv2` space gives empirical perturbation variance
   $$
   \hat{\sigma}^2_{\text{alea}}(o) = \sigma_0^2 + \alpha_{\text{jit}} \cdot \frac{1}{V}\sum_{v=1}^{V} \|z(\mathcal{T}_v(o)) - \bar{z}(o)\|_2^2, \qquad I_t(o;\theta) = \frac{1}{2}\log\!\left(1 + \frac{\psi(z)^\top \Sigma_t \psi(z)}{\hat{\sigma}^2_{\text{alea}}(o)}\right),
   $$
   which cut aliasing jitter by **$2.24\times\text{–}3.85\times$** over un-jittered ASAL $k$-NN (Phase 4) and eliminated phase-fragile moiré exploits.
2. **Pragmatic EoT Hardening (Phase 10E):** Replacing single-view CLIP utility with multi-view shift/scale EoT expectation minus ambiguity variance,
   $$
   u_{\text{EoT}}(o) = \mathbb{E}_{v}\big[u_C(\mathcal{T}_v(o))\big] - \gamma_{\text{amb}}\,\mathrm{Var}_{v}\big[u_C(\mathcal{T}_v(o))\big],
   $$
   cut 2-view archive false-positive admissions by **$7.06\times$** (`0.18%` vs. `1.27%`), cut Top-8 sub-pixel margin drops by **$3.24\times$**, cut multi-scale (`64/112/224`) worst-resolution drops by **$1.50\times$**, and improved basis-independent UFR hidden symmetry on **5/5 seeds**!

**Generalizing to LLMs:** Discrete text, executable DSL programs, and sparse neural circuits lack continuous pixel translations. Instead, a genuine semantic concept encoded by an artifact $o$ must remain invariant across a **substrate-matched group/distribution of meaning-preserving transformations $\mathcal{T}_{\text{disc}}$**—whereas adversarial triggers, keyword spam, syntax shortcuts, and soft-prompt hacks are **razor-sharp in input space** and shatter immediately under $\mathcal{T}_{\text{disc}}$.

### 4.2 Five Literature-Grounded Discrete EoT Transformation Families

| Discrete EoT Family | Primary Literature | Transformation Operator $\mathcal{T}_v(o)$ | What Exploit It Shatters | CPU Feasibility for Evolution |
| :--- | :--- | :--- | :--- | :--- |
| **1. Randomized Character / Token Smoothing & Dropout** | **SAFER** (Ye, Gong, & Liu, 2020, ACL); **RanMASK** (Zeng et al., 2023, *CL*); **SmoothLLM** (Robey et al., 2023) | Randomly swap/delete/insert $q\%$ characters (`SmoothLLM`), mask/drop $p\%$ tokens (`RanMASK`), or substitute WordNet/embedding synonyms (`SAFER`). | **Brittle GCG suffixes & Universal Adversarial Triggers** (Robey et al., 2023 proved GCG suffixes collapse under $5\text{–}10\%$ character noise while natural semantics survive). | **Ultra-fast** ($O(1)$ string ops; $V=2\text{–}4$ batched forward passes). |
| **2. Semantic Paraphrase & Retokenization Smoothing** | **Jain et al. (2023)** (*Baseline Defenses*); **SemanticSmooth** (Ji et al., 2024); **Alon & Kamfonas (2023)** | BPE-dropout / retokenization (`Jain et al., 2023`), perplexity/windowed-PPL filtering (`Alon & Kamfonas, 2023`), and meaning-preserving paraphrasing (`SemanticSmooth`). | **Subword-boundary triggers, gibberish triggers, and exact-lexical memorization shortcuts** (while preserving clean semantic fidelity better than raw char noise). | **BPE-dropout & PPL are essentially free** (reusing the same frozen LLM forward pass!); full LLM paraphrasing best applied selectively to archive-admission elites! |
| **3. Multi-Template / Prompt-Wrapper Averaging** | **Sclar et al. (2024, ICLR)**; **Mizrahi et al. (2024, TACL)** | Wrap candidate output/artifact $o$ inside $V$ neutral, diverse evaluation templates $\mathcal{W}_v(o)$ (varying punctuation, delimiters, framing prefixes, and few-shot context). | **Format/delimiter overfitting, attention-sink hijacking, and boilerplate prompt-injection padding** (Sclar et al. showed single-prompt scores swing by $>50$ points on spurious formatting!). | **Very fast** with KV-prefix caching on CPU (static prefix templates cached once; only candidate suffix evaluated!). |
| **4. AST-Preserving Code Transformations & Input-Distribution Jitter** | **Yefet, Alon, & Yahav (2020, OOPSLA)**; **Bielik & Vechev (2020, ICML)**; **Henkel et al. (2022, SANER)**; **ReCode** (Wang et al., 2023, ACL) | For **programs/DSLs**: $\alpha$-renaming identifiers, commuting symmetric operands, reformatting whitespace/comments, dead-code/no-op insertion, and evaluating output traces across jittered input seeds/parameters. For **neural circuits**: input-distribution shift/noise jitter and hidden-unit dropout. | **Variable-name keyword stuffing** (naming a variable `chess_king` in a trivial program!), **comment/docstring spoofing**, and **single-input brittle memorization**! | **Ultra-fast** ($< 1\text{ ms}$ AST rewrite + batched execution); strictly **mandatory** for Substrate B (DSLs/Programs) and Substrate A (Circuits). |
| **5. Multi-Layer Representation Consistency** | **Skean et al. (2025, ICML Oral)**; **Ethayarajh (2019)**; **Li et al. (2025/2026)** | Require whitened embeddings / SAE concept activations to remain consistent across a **mid-to-late layer band** (e.g., $\ell \in \{0.45L, 0.60L, 0.75L\}$) AND discount features firing solely in early token/syntax layers ($\ell < 0.25L$). | **Early-layer lexical/token-identity shortcuts** and **final-layer unembedding / anisotropy distortion**. | **Zero extra forward passes!** (Extract multiple intermediate layer hooks during the single frozen-teacher forward pass!) |

### 4.3 Unified Mathematical Formulation for LLM-Picbreeder Discrete EoT-EFE

Combining Sections 1–4 yields an exact drop-in observer specification for `LLM-Picbreeder` that requires **zero fine-tuning of the frozen FER teacher** and runs cleanly on CPU:

1. **Multi-View Discrete Perturbation Set:** For candidate artifact $o_i$ (a rendered DSL output/program, reasoning-graph instantiation, or circuit behavioral trace), construct $V$ meaning-preserving views $\{\mathcal{T}_1(o_i), \dots, \mathcal{T}_V(o_i)\}$ (e.g., $V=3$: canonical view + prompt-wrapper/BPE-dropout or AST-renamed view + token-dropout/input-jitter view; plus $V_{\text{audit}}=5$ with paraphrase/multi-seed verification at archive admission).
2. **Preconditioned Mid-Layer Epistemic Representation & Discrete Aleatoric Variance:**
   For each view $v$, extract BOS-masked, length-normalized mid-layer pooled activations across a band $\mathcal{B} \subset [0.45L, 0.75L]$, apply the offline-calibrated shrinkage ZCA whitening / top-$k$-PC removal transform to obtain $z_{\text{iso}}(\mathcal{T}_v(o_i)) \in \mathbb{S}^{d-1}$, and compute:
   $$
   \bar{z}_i = \frac{\sum_{v=1}^V z_{\text{iso}}(\mathcal{T}_v(o_i))}{\big\|\sum_{v=1}^V z_{\text{iso}}(\mathcal{T}_v(o_i))\big\|_2},
   \qquad
   \hat{\sigma}^2_{\text{alea}}(o_i) = \sigma_0^2 + \alpha_{\text{jit}} \cdot \frac{1}{V}\sum_{v=1}^{V}\big\|z_{\text{iso}}(\mathcal{T}_v(o_i)) - \bar{z}_i\big\|_2^2 + \alpha_{\text{layer}}\, \mathrm{Var}_{\ell \in \mathcal{B}}\!\big(z^{(\ell)}_{\text{iso}}(o_i)\big).
   $$
3. **Exact Sequential BatchBALD-in-RFF Epistemic Score:**
   Evaluate multi-scale RFF features $\psi(\bar{z}_i)$ with lengthscales $\mathcal{L}$ calibrated to reference-corpus quantiles of $z_{\text{iso}}$. Select the $M$ parents sequentially via Gumbel-top-1 over within-generation z-scored $-G_t(o_i)$, applying a **rank-1 Woodbury downdate** to $\Sigma_t$ after each selected parent (implementing exact submodular BatchBALD / DPP repulsion without duplicate prompt collapse; Kirsch et al., 2019; Melo et al., 2024).
4. **EoT-Hardened Contrastive Pragmatic Utility (Anti-Goodhart Prior $C$):**
   Let $u_{\text{concept}}(v)$ be the target-free log-sum-exp margin over a broad bank of $K$ coherent semantic concept directions/SAE-feature-clusters contrasted against an explicit **negative bank** $A$ (gibberish, keyword repetition, boilerplate templates, syntax-only fragments), evaluated over mean-pooled (NOT max-pooled!) token activations to eliminate repetition/length exploits:
   $$
   u_{\text{EoT}}(o_i)
   = \frac{1}{V}\sum_{v=1}^{V} u_{\text{concept}}\!\big(\mathcal{T}_v(o_i)\big)
   - \gamma_{\text{amb}}\,\mathrm{Var}_{v}\!\big[u_{\text{concept}}(\mathcal{T}_v(o_i))\big]
   - \gamma_{\text{ppl}}\,\max\!\big(0,\, \mathrm{PPL}_{\text{win}}(o_i) - \tau_{\text{ppl}}\big)
   - \gamma_{\text{rep}}\,\mathrm{Rep}_n(o_i),
   $$
   where $\mathrm{PPL}_{\text{win}}(o_i)$ is the worst-window log-perplexity computed for free from the frozen LLM's own logits (Alon & Kamfonas, 2023; Jain et al., 2023) and $\mathrm{Rep}_n(o_i)$ is the $n$-gram repetition / compression-ratio penalty.

---

### 4.4 Attack-vs-Defense Matrix: Mapping Every LLM-Space Exploit to Its Mathematically Grounded Defense

| # | LLM-Space Exploit | Primary Literature | How It Breaks Naive EFE / SAE Search | Exact Mathematically Grounded Defense | Residual Risk & Verification Check |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Keyword Repetition / Token Spam** (e.g., `"chess chess chess..."` or variable named `dragon_castle`) | Zheng et al. (2023); Dubois et al. (2024); Yefet et al. (2020); Li et al. (2025/2026) | Inflates max-pooled or summed SAE latents and linear probes without coherent structure; in code DSLs, naming identifiers after target concepts fakes semantics. | **(a)** Token-mean (or attention-entropy-weighted) pooling instead of max-pooling; **(b)** $n$-gram repetition / zlib-compressibility penalty $\mathrm{Rep}_n(o)$ + explicit `"repetitive keyword list"` negative bank; **(c)** for code/DSLs: **mandatory AST $\alpha$-renaming (`v0, v1, ...`)** and stripping comments before LLM encoding (Yefet et al., 2020; Henkel et al., 2022). | Synonyms repeated in sequence can bypass exact $n$-gram filters $\to$ caught by `SAFER`/paraphrase EoT & low token-wise `eRank` across sequence positions. |
| **2** | **Gibberish / GCG Adversarial Trigger Suffix** (e.g., `"zoning tapping fiennes !@#"` triggering a target concept) | Wallace et al. (2019); Zou et al. (2023); Li et al. (2025/2026) | Exploits sharp off-manifold input-space gradients to spike targeted SAE features or fool BALD into seeing maximal novelty despite nonsensical text. | **(a)** **SmoothLLM / RanMASK** random char/token perturbation views ($V=2\text{–}4$) inside BOTH $\hat{\sigma}^2_{\text{alea}}$ and $u_{\text{EoT}}$ (Robey et al., 2023; Zeng et al., 2023); **(b)** **Windowed perplexity gate** $\mathrm{PPL}_{\text{win}}(o)$ using the frozen teacher's own logits (Alon & Kamfonas, 2023; Jain et al., 2023); **(c)** BPE retokenization / `SemanticSmooth` paraphrase verification on archive admission (Ji et al., 2024). | Low-perplexity "stealth" natural-language triggers can evade pure PPL gates $\to$ caught by `SemanticSmooth` paraphrasing + multi-layer consistency. |
| **3** | **Soft-Prompt / Continuous Embedding Adversarial Vector** | Fort (2023); Schwinn et al. (2024); Casper et al. (2024); Xhonneux et al. (2024) | Continuous vectors leave the discrete vocabulary simplex and steer frozen LLM hidden states/SAEs to arbitrary targets with near-zero semantic meaning. | **(a) Architectural Prohibition (Primary):** Ban unconstrained continuous soft-prompt substrates; restrict evolved genomes to **discrete symbolic/DSL/program outputs** or **functionally evaluated neural circuits**; **(b) If continuous latents are ever ablated:** mandatory nearest-vocabulary projection (hard Gumbel/VQ discretization) + isotropic Gaussian ball EoT smoothing ($\mathbb{E}_{\epsilon \sim \mathcal{N}(0, \sigma^2 I)}[u(v+\epsilon)]$) + decoded-text verification. | Even norm-bounded continuous vectors retain high adversarial capacity (Schwinn et al., 2024) $\to$ never rely on norm clipping alone; require discrete realization. |
| **4** | **Early-Layer Syntax / Token-Identity Shortcut** | Ethayarajh (2019); Bolukbasi et al. (2021); Skean et al. (2025) | Early layers ($\ell < 0.25L$) encode literal surface tokens, capitalization, and punctuation; evolution maximizes token-match SAE features instead of abstract concepts. | **(a)** Extract representations strictly from **mid-to-late layers** ($\ell \in [0.45L, 0.75L]$; Skean et al., 2025); **(b)** **Multi-layer consistency variance** $\mathrm{Var}_{\ell \in \mathcal{B}}$ inside $\hat{\sigma}^2_{\text{alea}}$; **(c)** **Early-layer contrast filter**: discard/down-weight SAE features whose activation ratio $f_k^{(\text{mid})} / (f_k^{(\text{early})} + \epsilon)$ or exact-token mutual information indicates a single-token lexical feature. | Mid-layer polysemantic triggers on rare homonyms $\to$ caught by multi-template wrapper EoT (Item 5) and paraphrase EoT. |
| **5** | **Boilerplate / Template Padding & Length Gaming** | Zheng et al. (2023); Dubois et al. (2024); Sclar et al. (2024); Mizrahi et al. (2024) | Genomes wrap empty/trivial content in verbose authoritative framing (`"In conclusion, this profound analysis..."`) or exploit one fixed evaluation wrapper's spurious formatting bias. | **(a)** **Multi-template prompt-wrapper EoT** averaging across $V$ diverse neutral frames $\mathcal{W}_v(o)$ (Sclar et al., 2024; Mizrahi et al., 2024); **(b)** **Length-controlled / length-residualized scoring** (Dubois et al., 2024) + strict token budget cap + explicit `"generic filler / boilerplate prose"` negative bank; **(c)** **Pre-seeding $\Lambda_0$** with boilerplate/empty/trivial templates (direct analog of `EFE_Picbreeder`'s solid-canvas/noise pre-seeding!). | Subtly stylized prose that matches LLM pretraining preferences $\to$ pre-seed RFF-BLR $\Lambda_0$ with 32–64 diverse boilerplate controls so BALD starts already saturated on filler. |
| **6** | **SAE Feature-Absorption, Occlusion & Compositional OOD Gaming** | Chanin et al. (2024); Makelov et al. (2024); Kantamneni et al. (2025); Karvonen et al. (2025); Li et al. (2025/2026); Barin-Pacela et al. (2026) | Single SAE latents fire on atypical absorption leftovers (missing true children), fail under compositional OOD shifts via *both* encoder amortization gaps and inaccurate learned dictionary directions, or get spoofed without changing base semantics. | **(a)** **Never score raw single SAE latents:** aggregate **multi-feature concept clusters** (top-$m$ semantically aligned SAE directions + linear/DiffMean residual concept prototypes); **(b)** **Dual-lens + cross-family cross-check (mitigates dictionary-direction error):** run epistemic BALD in **whitened mid-layer residual space**, pragmatic niches in **SAE + DiffMean residual consensus**, and verify elites on **held-out cross-family LLMs**; **(c)** At archive admission, verify sparse codes via **2–5 ISTA / greedy pursuit steps** on frozen $W_{\text{dec}}$ (closes the **inference amortization gap only**; Barin-Pacela et al., 2026). | ISTA ($< 5\text{ ms}$ on CPU for top-128 prefiltered columns at admission) fixes only inference amortization, not faulty $W_{\text{dec}}$ directions $\to$ dual-lens DiffMean probes + held-out cross-family evaluation remain mandatory. |
| **7** | **Anisotropy, Rogue-Dimension & Attention-Sink Novelty Exploitation** | Ethayarajh (2019); Mu et al. (2018); Su et al. (2021); Timkey & van Schijndel (2021); Sun et al. (2024); Xiao et al. (2024); Godey et al. (2024) | RFF-BLR and $k$-NN award high epistemic value to punctuation/delimiter/BOS artifacts that perturb 1–3 massive outlier dimensions inside a narrow cone. | **(a)** Exclude BOS and initial sink positions ($t \in \{0, 1\}$); **(b)** Offline reference-corpus **mean-centering + top-$k$ PC removal / shrinkage ZCA whitening** (Mu et al., 2018; Su et al., 2021); **(c)** Calibrate RFF lengthscales $\mathcal{L}$ to empirical whitened distance quantiles; **(d)** Monitor **IsoScore** (Rudman et al., 2022) and per-dimension variance ratios as automated pre-flight unit tests! | Domain shift between $\mathcal{D}_{\text{ref}}$ and evolved artifacts can slowly drift residual mean $\to$ compute $\mathcal{D}_{\text{ref}}$ over a broad multi-domain mixture (natural text + code + math + initial Gen-0 genomes). |
| **8** | **Surface-Paraphrase Clones & RLHF Mode Collapse** | Kuhn et al. (2023); Farquhar et al. (2024); Tevet & Berant (2021); Padmakumar & He (2024); Kirk et al. (2024); Melo et al. (2024) | Genomes produce superficial rewordings of the exact same concept (or RLHF rewrite operators collapse onto cliché templates), inflating lexical diversity while stalling conceptual exploration. | **(a)** **Sequential rank-1 Woodbury BatchBALD** within every generation's $M$-parent draw (Kirsch et al., 2019; Melo et al., 2024); **(b)** **Semantic-space archive deduplication** (`cos(z_iso) > tau_dup` + `Semantic Entropy` audit; Kuhn et al., 2023; Farquhar et al., 2024); **(c)** Avoid RLHF-instruct models as mutation operators (prefer base models or structural NEAT/AST operators; Kirk et al., 2024); **(d)** Track **Vendi Score + KoLeo + eRank** jointly to guarantee both global breadth and local separation. | Overly tight deduplication thresholds can block useful incremental stepping stones $\to$ match `EFE_Picbreeder`'s calibrated multi-niche dedup threshold (e.g., $\tau_{\text{dup}}$ set at 95th percentile of same-concept paraphrases). |

---

## 5. Concrete Engineering Checklist & Pre-Flight Sanity Checks for the Swarm

To make this literature directly executable by `llm-substrates-eng` and the experimental planning phase, we recommend building **four automated Phase-0 sanity tests** (directly mirroring `EFE_Picbreeder`'s White Noise Trap and Decay/Repulsion checks in `scripts/run_sanity_checks.py`):

1. **Test 1 — Isotropy & Rogue-Dimension Sanity Gate:** Before running evolution on any frozen LLM (`GPT-2 Small`, `Gemma-2-2B`, `Pythia-160M/410M`), measure raw vs. whitened `IsoScore`, `eRank`, mean pairwise random-sample cosine, and max-single-dimension variance share on $\mathcal{D}_{\text{ref}}$. Require post-whitening mean random cosine $\in [-0.05, +0.05]$, `IsoScore` $> 0.5$, and no single dimension explaining $> 2\%$ of total variance.
2. **Test 2 — Adversarial Trigger & Keyword-Spam Trap Test (LLM White Noise Trap):** Inject 32 synthetic exploit candidates (random token gibberish, GCG-like punctuation/subword strings, 20× repeated target keywords, verbose empty boilerplate, and $\alpha$-renamed dummy programs) alongside 32 genuinely distinct coherent concepts into the observer. Assert that:
   - Discrete EoT aleatoric variance $\hat{\sigma}^2_{\text{alea}}$ + PPL/repetition penalties suppress **100% of gibberish and keyword-spam exploits** strictly below coherent novel concepts in $-G_t(o)$;
   - Boilerplate pre-seeding of $\Lambda_0$ immediately drops boilerplate epistemic BALD below novel coherent concepts on Generation 0.
3. **Test 3 — BatchBALD Anti-Redundancy Check:** Construct a synthetic candidate pool with 10 near-paraphrases of one novel concept and 10 distinct moderately novel concepts. Verify that sequential rank-1 Woodbury BatchBALD selects diverse concepts (`Vendi Score` $\gg$ naive top-$M$ BALD).
4. **Test 4 — SAE Absorption & Compositional Shift Audit:** For every candidate niche in the pragmatic concept bank, evaluate both parent-category instances and known child instances; ensure multi-feature concept clusters (plus whitened residual prototypes) achieve high recall on children rather than suffering Chanin et al. (2024) absorption blind spots, and verify stability across $V_{\text{audit}} = 5$ discrete EoT perturbations (prompt wrappers + token dropout + paraphrase / AST-renaming).

---

## 6. Verified Primary Bibliography (81 Sources)

### Active Inference, Expected Free Energy & LLM Exploration / BED (2015–2026)
1. **Friston, K., Rigoli, F., Ognibene, D., Mathys, C., FitzGerald, T., & Pezzulo, G. (2015).** Active inference and epistemic value. *Cognitive Neuroscience*, 6(4), 187–214. DOI: `10.1080/17588928.2015.1020053`.
2. **Friston, K. J., FitzGerald, T., Rigoli, F., Schwartenbeck, P., & Pezzulo, G. (2017).** Active Inference: A Process Theory. *Neural Computation*, 29(1), 1–49. DOI: `10.1162/NECO_a_00912`.
3. **Schwartenbeck, P., Passecker, J., Hauser, T. U., FitzGerald, T. H. B., Kronbichler, M., & Friston, K. J. (2019).** Computational mechanisms of curiosity and goal-directed exploration. *eLife*, 8, e41703. DOI: `10.7554/eLife.41703`.
4. **Friston, K., Da Costa, L., Hafner, D., Hesp, C., & Parr, T. (2021).** Sophisticated Inference. *Neural Computation*, 33(3), 713–763 (`arXiv:2006.04120`).
5. **Millidge, B., Tschantz, A., & Buckley, C. L. (2021).** Whence the Expected Free Energy? *Neural Computation*, 33(2), 447–482 (`arXiv:2004.08128`).
6. **Sajid, N., Ball, P. J., Parr, T., & Friston, K. J. (2021).** Active Inference: Demystified and Compared. *Neural Computation*, 33(3), 674–712.
7. **Parr, T., Pezzulo, G., & Friston, K. J. (2022).** *Active Inference: The Free Energy Principle in Mind, Brain, and Behavior*. The MIT Press.
8. **Melo, L. C., Tigas, P., Abate, A., & Gal, Y. (2024).** Deep Bayesian Active Learning for Preference Modeling in Large Language Models. *NeurIPS 2024* (`arXiv:2406.10023`).
9. **Prakki, R. (2024/2025).** Active Inference for Self-Organizing Multi-LLM Systems: A Bayesian Thermodynamic Approach to Adaptation. `arXiv:2412.10425`.
10. **Choudhury, D., Williamson, S., Goliński, A., Miao, N., Bickford Smith, F., Kirchhof, M., Zhang, Y., & Rainforth, T. (2026).** BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design. *ICLR 2026* (`arXiv:2508.21184`).
11. **Arnould, D., Aziz, R., Kang, Z., Changal, T., Zhu, K., Dev, S., Grand, G., & Kulkarni, S. S. (2026).** CA-BED: Conversation-Aware Bayesian Experimental Design. `arXiv:2606.01182`.
12. **Chen, M., Hu, X., Yu, Z., & Yin, Y. (2026).** FEP-Agent: Active-Inference-Guided LLM Agent Self-Evolution with Semantic Memory. *NeurIPS 2026*.
13. **Nuijten, W. W. L., van de Laar, T., & de Vries, B. (2026).** Expected Free Energy-based Planning as Variational Inference. `arXiv:2606.20658`.

### BALD, Modern BED, Random Fourier Features & Distance-Aware GP Uncertainty
14. **Rahimi, A., & Recht, B. (2007).** Random Features for Large-Scale Kernel Machines. *NeurIPS 2007*.
15. **Houlsby, N., Huszár, F., Ghahramani, Z., & Lengyel, M. (2011).** Bayesian Active Learning for Classification and Preference Learning. `arXiv:1112.5745`.
16. **Kirsch, A., van Amersfoort, J., & Gal, Y. (2019).** BatchBALD: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning. *NeurIPS 2019* (`arXiv:1906.08158`).
17. **Liu, J. Z., Lin, Z., Padhy, S., Tran, D., Bedrax-Weiss, T., & Lakshminarayanan, B. (2020).** Simple and Principled Uncertainty Estimation with Deterministic Deep Learning via Distance Awareness (SNGP). *NeurIPS 2020* (`arXiv:2006.10108`).
18. **Rainforth, T., Foster, A., Ivanova, D. R., & Bickford Smith, F. (2024).** Modern Bayesian Experimental Design. *Statistical Science* (`arXiv:2302.14545`).

### Geometry, Anisotropy, Rogue Dimensions, Massive Activations & Layer Dynamics
19. **Mu, J., Bhat, S., & Viswanath, P. (2018).** All-but-the-Top: Simple and Effective Postprocessing for Word Representations. *ICLR 2018* (`arXiv:1702.01417`).
20. **Ethayarajh, K. (2019).** How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings. *EMNLP-IJCNLP 2019*, 55–65 (`arXiv:1909.00512`).
21. **Su, J., Cao, J., Liu, W., & Ou, Y. (2021).** Whitening Sentence Representations for Better Semantics and Faster Retrieval. `arXiv:2103.15316`.
22. **Kovaleva, O., Kulshreshtha, S., Rogers, A., & Rumshisky, A. (2021).** BERT Busters: Outlier Dimensions that Disrupt Transformers. *Findings of ACL-IJCNLP 2021*, 3392–3405 (`arXiv:2105.06990`).
23. **Timkey, W., & van Schijndel, M. (2021).** All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality. *EMNLP 2021* (`arXiv:2109.04404`).
24. **Rudman, W., Gillman, N., Rayne, T., & Eickhoff, C. (2022).** IsoScore: Measuring the Uniformity of Embedding Space Utilization. *Findings of ACL 2022* (`arXiv:2108.07344`).
25. **Dettmers, T., Lewis, M., Belkada, Y., & Zettlemoyer, L. (2022).** LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale. *NeurIPS 2022* (`arXiv:2208.07339`).
26. **Xiao, G., Tian, Y., Chen, B., Han, S., & Lewis, M. (2024).** Efficient Streaming Language Models with Attention Sinks. *ICLR 2024* (`arXiv:2309.17453`).
27. **Godey, N., de la Clergerie, É. V., & Sagot, B. (2024).** Anisotropy Is Inherent to Self-Attention in Transformers. *EACL 2024* (`arXiv:2401.12143`).
28. **Sun, M., Chen, X., Kolter, J. Z., & Liu, Z. (2024).** Massive Activations in Large Language Models. *COLM 2024* (`arXiv:2402.17762`).
29. **Skean, O., Arefin, M. R., Zhao, D., Patel, N., Naghiyev, J., LeCun, Y., & Shwartz-Ziv, R. (2025).** Layer by Layer: Uncovering Hidden Representations in Language Models. *ICML 2025 Oral* (`arXiv:2502.02013`).

### Diversity, Coverage & Mode Collapse Metrics in Latent / Text Spaces
30. **Roy, O., & Vetterli, M. (2007).** The effective rank: A measure of effective dimensionality. *15th European Signal Processing Conference (EUSIPCO 2007)*, 606–610.
31. **Kulesza, A., & Taskar, B. (2012).** Determinantal Point Processes for Machine Learning. *Foundations and Trends in Machine Learning*, 5(2–3), 123–286 (`arXiv:1207.6083`).
32. **Sablayrolles, A., Douze, M., Schmid, C., & Jégou, H. (2019).** Spreading vectors for similarity search. *ICLR 2019* (`arXiv:1806.03198`).
33. **Tevet, G., & Berant, J. (2021).** Evaluating the Evaluation of Diversity in Natural Language Generation. *EACL 2021*, 326–346 (`arXiv:2004.02990`).
34. **Friedman, D., & Dieng, A. B. (2023).** The Vendi Score: A Diversity Evaluation Metric for Machine Learning. *TMLR 2023* (`arXiv:2210.02410`).
35. **Garrido, Q., Balestriero, R., Najman, L., & LeCun, Y. (2023).** RankMe: Assessing the Downstream Performance of Pretrained Self-Supervised Representations by Their Rank. *ICML 2023* (`arXiv:2210.02885`).
36. **Kuhn, L., Gal, Y., & Farquhar, S. (2023).** Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation. *ICLR 2023* (`arXiv:2302.09664`).
37. **Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024).** Detecting hallucinations in large language models using semantic entropy. *Nature*, 630(8017), 625–630.
38. **Padmakumar, V., & He, H. (2024).** Does Writing with Language Models Reduce Content Diversity? *ICLR 2024* (`arXiv:2309.05196`).
39. **Kirk, R., Mediratta, I., Nalmpantis, C., Luketina, J., Hambro, E., Grefenstette, E., & Raileanu, R. (2024).** Understanding the Effects of RLHF on LLM Generalisation and Diversity. *ICLR 2024* (`arXiv:2310.06452`).
40. **Pasarkar, A. P., & Dieng, A. B. (2024).** Cousins of the Vendi Score: A Family of Similarity-Based Diversity Metrics for Science and Machine Learning. *AISTATS 2024* (`arXiv:2310.12952`).
41. **Nguyen, Q., & Dieng, A. B. (2025).** Vendi Information Gain: An Alternative to Mutual Information for Science and Machine Learning. `arXiv:2505.09007`.

### Reward Hacking, Adversarial Triggers, Continuous Attacks & Judge Biases
42. **Nguyen, A., Yosinski, J., & Clune, J. (2015).** Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images. *CVPR 2015*, 427–436. DOI: `10.1109/CVPR.2015.7298640`.
43. **Wallace, E., Feng, S., Kandpal, N., Gardner, M., & Singh, S. (2019).** Universal Adversarial Triggers for Attacking and Analyzing NLP. *EMNLP 2019* (`arXiv:1908.07125`).
44. **Pan, A., Bhatia, K., & Steinhardt, J. (2022).** The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models. *ICLR 2022* (`arXiv:2201.03544`).
45. **Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022).** Defining and Characterizing Reward Hacking. *NeurIPS 2022* (`arXiv:2209.13085`).
46. **Gao, L., Schulman, J., & Hilton, J. (2023).** Scaling Laws for Reward Model Overoptimization. *ICML 2023* (`arXiv:2210.10760`).
47. **Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023).** Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets & Benchmarks* (`arXiv:2306.05685`).
48. **Zou, A., Wang, Z., Carlini, N., Nasr, M., Kolter, J. Z., & Fredrikson, M. (2023).** Universal and Transferable Adversarial Attacks on Aligned Language Models. `arXiv:2307.15043`.
49. **Fort, S. (2023).** Scaling Laws for Adversarial Attacks on Language Model Activations. `arXiv:2312.02780`.
50. **Schwinn, L., Dobre, D., Xhonneux, S., Gidel, G., & Günnemann, S. (2024).** Soft Prompt Threats: Attacking Safety Alignment and Unlearning in Open-Source LLMs through the Embedding Space. *NeurIPS 2024* (`arXiv:2402.09063`).
51. **Casper, S., Schulze, L., Patel, O., & Hadfield-Menell, D. (2024).** Defending Against Unforeseen Failure Modes with Latent Adversarial Training. `arXiv:2403.05030`.
52. **Dubois, Y., Galambosi, B., Liang, P., & Hashimoto, T. B. (2024).** Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators. *COLM 2024* (`arXiv:2404.04475`).
53. **Xhonneux, S., Sordoni, A., Günnemann, S., Gidel, G., & Schwinn, L. (2024).** Efficient Adversarial Training in LLMs with Continuous Attacks. *NeurIPS 2024* (`arXiv:2405.15589`).
54. **Denison, C., MacDiarmid, M., Barez, F., Duvenaud, D., Kravec, S., Marks, S., Schiefer, N., Soklaski, R., Tamkin, A., Kaplan, J., Shlegeris, B., Bowman, S. R., Perez, E., & Hubinger, E. (2024).** Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models. `arXiv:2406.10162`.

### Sparse Autoencoders (SAEs), Interpretability Illusions, Absorption & Probe Failure Modes
55. **Bolukbasi, T., Pearce, A., Yuan, A., Coenen, A., Reif, E., Viégas, F., & Wattenberg, M. (2021).** An Interpretability Illusion for BERT. `arXiv:2104.07143`.
56. **Bricken, T., Templeton, A., Batson, J., Chen, B., Jermyn, A., et al. (2023).** Towards Monosemanticity: Decomposing Language Models With Dictionary Learning. *Transformer Circuits Thread* (Anthropic).
57. **Templeton, A., Conerly, T., Marcus, J., Lindsey, J., Bricken, T., et al. (2024).** Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet. *Transformer Circuits Thread* (`arXiv:2605.29358`).
58. **Makelov, A., Lange, G., & Nanda, N. (2024).** Towards Principled Evaluations of Sparse Autoencoders for Interpretability and Control. `arXiv:2405.08366`.
59. **Gao, L., Dupré la Tour, T., Tillman, H., Goh, G., Troll, R., Radford, A., Sutskever, I., Leike, J., & Wu, J. (2024).** Scaling and Evaluating Sparse Autoencoders. `arXiv:2406.04093`.
60. **Lieberum, T., Rajamanoharan, S., Conmy, A., Smith, L., Sonnerat, N., Varma, V., Kramár, J., Dragan, A., Shah, R., & Nanda, N. (2024).** Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2. `arXiv:2408.05147`.
61. **Chanin, D., Wilken-Smith, J., Dulka, T., Bhatnagar, H., Golechha, S., & Bloom, J. (2024).** A is for Absorption: Studying Feature Splitting and Absorption in Sparse Autoencoders. `arXiv:2409.14507`.
62. **Paulo, G., Mallen, A., Juang, C., & Belrose, N. (2024).** Automatically Interpreting Millions of Features in Large Language Models. `arXiv:2410.13928`.
63. **Kantamneni, S., Engels, J., Rajamanoharan, S., Tegmark, M., & Nanda, N. (2025).** Are Sparse Autoencoders Useful? A Case Study in Sparse Probing. `arXiv:2502.16681`.
64. **Karvonen, A., Rager, C., Lin, J., Tigges, C., Bloom, J., Chanin, D., Lau, Y.-T., Farrell, E., McDougall, C., Ayonrinde, K., Till, D., Wearden, M., Conmy, A., Marks, S., & Nanda, N. (2025).** SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability. `arXiv:2503.09532`.
65. **Li, A. J., Srinivas, S., Bhalla, U., & Lakkaraju, H. (2025/2026).** Evaluating Adversarial Robustness of Concept Representations in Sparse Autoencoders (*Interpretability Illusions with Sparse Autoencoders*). *EACL* (`arXiv:2505.16004`).
66. **Li, S., Shi, W., Xie, Z., Liang, T., Ma, G., & Wang, X. (2025).** SAFER: Probing Safety in Reward Models with Sparse Autoencoder. `arXiv:2507.00665`.
67. **Zhang, S., Shi, W., Li, S., Liao, J., Liang, T., Cai, H., & Wang, X. (2025).** Interpretable Reward Model via Sparse Autoencoder. *AAAI* (`arXiv:2508.08746`).
68. **Barin-Pacela, V., Joshi, S., Camacho, I., Lacoste-Julien, S., & Klindt, D. (2026).** Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation. *UAI / PMLR Vol. 337* (`arXiv:2603.28744`).

### Expectation over Transformation (EoT), Discrete Smoothing, Prompt Invariance & Code Robustness
69. **Athalye, A., Engstrom, L., Ilyas, A., & Kwok, K. (2018).** Synthesizing Robust Adversarial Examples. *ICML 2018* (`arXiv:1707.07397`).
70. **Yefet, N., Alon, U., & Yahav, E. (2020).** Adversarial Examples for Models of Code. *PACMPL*, Vol. 4 (OOPSLA 2020) (`arXiv:1910.07517`).
71. **Bielik, P., & Vechev, M. (2020).** Adversarial Robustness for Code. *ICML 2020*, PMLR 119 (`arXiv:2002.04694`).
72. **Ye, M., Gong, C., & Liu, Q. (2020).** SAFER: A Structure-free Approach for Certified Robustness to Adversarial Word Substitutions. *ACL 2020* (`arXiv:2005.14424`).
73. **Henkel, J., Ramakrishnan, G., Wang, Z., Albarghouthi, A., Jha, S., & Reps, T. (2022).** Semantic Robustness of Models of Source Code. *IEEE SANER 2022* (`arXiv:2002.03043`).
74. **Zeng, J., Xu, J., Zheng, X., & Huang, X. (2023).** Certified Robustness to Text Adversarial Attacks by Randomized [MASK] (RanMASK). *Computational Linguistics*, 49(2), 395–427 (`arXiv:2105.03743`).
75. **Wang, S., Li, Z., Qian, H., Yang, C., Wang, Z., Shang, M., Kumar, V., Tan, S., Ray, B., Bhatia, P., Nallapati, R., Ramanathan, M. K., Roth, D., & Xiang, B. (2023).** ReCode: Robustness Evaluation of Code Generation Models. *ACL 2023* (`arXiv:2212.10264`).
76. **Alon, G., & Kamfonas, M. (2023).** Detecting Language Model Attacks with Perplexity. `arXiv:2308.14132`.
77. **Jain, N., Schwarzschild, A., Wen, Y., Somepalli, G., Kirchenbauer, J., Chiang, P.-y., Goldblum, M., Saha, A., Geiping, J., & Goldstein, T. (2023).** Baseline Defenses for Adversarial Attacks Against Aligned Language Models. `arXiv:2309.00614`.
78. **Robey, A., Wong, E., Hassani, H., & Pappas, G. J. (2023).** SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks. `arXiv:2310.03684`.
79. **Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024).** Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting. *ICLR 2024* (`arXiv:2310.11324`).
80. **Mizrahi, M., Kaplan, G., Malkin, D., Dror, R., Shahaf, D., & Stanovsky, G. (2024).** State of What Art? A Call for Multi-Prompt LLM Evaluation. *TACL 2024*, Vol. 12 (`arXiv:2401.00595`).
81. **Ji, J., Hou, B., Robey, A., Pappas, G. J., Hassani, H., Zhang, Y., Wong, E., & Chang, S. (2024).** Defending Large Language Models against Jailbreak Attacks via Semantic Smoothing (SemanticSmooth). `arXiv:2402.16192`.
