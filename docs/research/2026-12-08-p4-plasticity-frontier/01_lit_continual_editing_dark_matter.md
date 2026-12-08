---
title: "Paper 4 Literature Review and Competitive Positioning: Continual Model Editing, SAE Dark Matter, and High-Plasticity Modularity"
date: 2026-12-08
tags:
  - paper4
  - continual-editing
  - sparse-autoencoders
  - sae-dark-matter
  - ufr-modularity
  - literature-review
status: active
---

# Literature Review and Competitive Positioning: Continual Model Editing, SAE Dark Matter, and High-Plasticity Modularity

**Project:** Paper 4, *Breaking the Plasticity-Collateral Frontier in Frozen LLMs: Dynamic SAE-Atom Modular Grafting, SAE Dark Matter, and High-Plasticity UFR Modularity*  
**Date:** 2026-12-08  
**Evidence Base:** 76 verified primary sources (2002 to 2026; every title, author list, venue, year, and arXiv or Anthology identifier verified either via live web search or against existing verified Paper 3 dossiers and bibliographies).  
**Diagnostic Anchor:** Paper 4 Seed-42 3-lever diagnostic on `google/gemma-3-1b-pt` (`P4_PLASTICITY_DIAG_REPORT.md`, exact Paper 3 Suite B2 stream `T0 -> T1..T6`, SHA-256 zero-leakage verified).

## Executive Summary and Novelty Verdict

Paper 3 (Dennis, 2026c) established that a single evolved sparse-DAG residual graft constrained to a fixed $K=8$ Gemma Scope 2 SAE decoder span with a calibrated radius cap ($\rho = 0.0382$) and 16D whitened reads maintains near-zero forgetting (`FgtKL = 0.00099` on Seed 42; 5-seed mean `0.00075` on `Gemma-3-1B`, `0.00301` on `Gemma-2-2B`) and near-zero Wikipedia collateral drift (`T6 WikiKL = 0.00063`, `maxPPL = 1.0011x` on Seed 42), but saturates at `25.5%` current Top-1 (`25.8%` final Top-1 on Seed 42; `25.3%-26.1%` across 5 seeds) on the six-task sequential live-LLM stream. That low-plasticity ceiling also masked any measurable separation between structured sparse-DAG Unified Factored Representation (UFR) grafts (`FgtKL = 0.00099` Seed 42, `0.00075` 5-seed G3 mean) and matched-edge random sparse masks (`FgtKL = 0.00119` Seed 42, `0.00085` 5-seed G3 mean; `0.00215` 5-seed G2 mean).

Our Seed-42 three-lever diagnostic (`P4_PLASTICITY_DIAG_REPORT.md`) resolved both limitations and exposed a distinct geometric trade-off in the residual stream:

1. **Breaking the Plasticity-Collateral Frontier via Task-Adaptive SAE Grafting (Lever 2a):** Raising the radius cap alone up to $\rho = 2.00$ at fixed $K = 8$ and 16D whitening stalled at `26.3%` (`CurT1`) for sparse UFR and `31.9%` for Dense MLP (1,208 parameters). Replacing the 16D bottleneck with full-residual reading at $K = 8$ raised `CurT1` to `36.5%`, and recruiting task-adaptive differential Gemma Scope 2 atoms at layer `L17` ($\rho = 1.00$) scaled monotonically across $m = 16$ (`46.9%`), $m = 64$ (`68.9%`), and $m = 256$ (`CurT1 = 79.3%`, `FinalT1 = 79.0%`, `BWT = -0.0020`, `FgtKL = 0.04009`, `T6 WikiKL = 0.00018`, `maxPPL = 1.0002x`, `Int-32 = 0.594`, `OrthLeak = 0.000`). On the same stream, eight-layer continual LoRA reached `CurT1 = 85.8%` but dropped to `FinalT1 = 51.7%` (`BWT = -0.3480`, `FgtKL = 2.57294`, `maxPPL = 1.4014x`, `0.0%` blind fluency pass), and O-LoRA dropped to `FinalT1 = 44.7%` (`BWT = -0.3577`, `FgtKL = 1.80544`, `Int-32 = 0.469`).
2. **Quantifying the Dual Role of SAE Dark Matter (Lever 3b):** Lifting the SAE-span write constraint under matched trigger dormancy raised `L17` `FinalT1` from `79.0%` to `78.8%` (rank-1, 20,754 parameters) and `85.0%` (rank-4, 62,244 parameters, `BWT = +0.0023`, `WikiKL = 0.00027`, `maxPPL = 1.0005x`), while requiring a `34.5%` smaller relative edit norm (`0.228` vs. `0.348` for `m = 256` SAE-span; `38.3%` smaller lift-normalized norm `0.0521` vs. `0.0844`). On rank-4 `L17` edits, the top-256 task SAE projection cosine was $\cos\psi_{256} = 0.5105$, leaving a `48.9%` projected-norm deficit ($1 - \cos\psi_{256}$, corresponding by Pythagoras to `73.9%` squared orthogonal energy $\sin^2\psi_{256}$ and `86.0%` Euclidean orthogonal amplitude $\sin\psi_{256}$; and a `72.1%` projected-norm deficit outside locally active SAE support), tripling the Engels-style SAE reconstruction dark-matter fraction from `0.099` to `0.320`. On 48-token KV-cached blind generation (`Pythia-160M` and `GPT-2`), however, the pure SAE-span graft (`m = 256`) matched the unedited base model at `50.0%` blind fluency pass (`rep3 = 0.262`, `100.0%` off-topic exact match), whereas free-residual `r = 4` writes fell to `37.5%` fluency pass (`rep3 = 0.329`) due to post-token-5 repetition looping.
3. **High-Plasticity UFR Modularity Separation (Lever 2b):** Inside the same unfrozen 384-atom dynamic SAE bank (`m = 64`, $\rho = 1.00$, continual Adam, no trigger freezing), block-structured Shared UFR achieved `FinalT1 = 0.345`, `BWT = -0.1611`, and `FgtKL = 3.70258`, separating from matched-edge Random Sparse-Mask (`FinalT1 = 0.224`, `BWT = -0.3512`, `2.18x` more negative BWT; `FgtKL = 4.60831`, `1.24x` higher) and Shared Dense MLP (`FinalT1 = 0.329`, `BWT = -0.3906`, `2.42x` more negative BWT; `FgtKL = 5.60277`, `1.51x` higher).

**Exact Novelty Verdict (Through December 2026):** Systematic verification across arXiv, NeurIPS, ICML, ICLR, ACL, EMNLP, NAACL, AAAI, COLING, UAI, TACL, and TMLR confirms that **zero published papers** occupy Paper 4's intersection. The closest individual neighbors address disjoint pieces: `GRACE` (Hartvigsen et al., 2023), `WISE` (Wang et al., 2024), `MELO` (Yu et al., 2024), and `BiSpace` (Che et al., 2026) perform trigger-gated or memory-routed lifelong editing without SAE concept-dictionary subspace regularization or dark-matter decomposition; `MicroEdit` (Wang et al., 2025) uses SAEs to localize backbone weight/neuron updates rather than frozen-weight residual grafting; `SAE-FD` (Zhang et al., 2026) uses SAEs for continual feature distillation; `Engels et al.` (2024) and `Muhamed et al.` (2025) characterize SAE dark matter for reconstruction and rare-concept discovery; and `Xie` (2025) and `Scalena et al.` (2024) study token-decay steering to curb repetition without linking repetition drift to dark-matter orthogonal edit norms. **No published study quantifies the dual operational role of SAE dark matter in continual residual-stream editing (higher short-horizon norm efficiency vs. degraded long-horizon generation fluency), pairs it with task-adaptive modular SAE grafting, and isolates high-plasticity structured UFR modularity from matched-edge random sparsity inside an unfrozen SAE bank.**

## 1. Trigger-Gated and Memory-Based Continual Model Editing (2022 to 2026)

Continual (lifelong) model editing asks how to inject a sequence of updates $T_1 \to \dots \to T_N$ into a pretrained LLM while preserving three competing properties formalized by `WISE` (Wang et al., 2024) as the "Impossible Triangle": **reliability** (acquiring and retaining edits), **generalization** (firing on unseen paraphrases and downstream inferences), and **locality** (leaving unrelated knowledge and language modeling untouched). Published approaches divide into direct parametric weight editors, external or activation-routed memory editors, and neuron-disentangled lifelong editors.

### 1.1 Direct Competitors to Lever 2a and Lever 3b: Memory-Based and Trigger-Gated Editors

Our Lever 2a (task-adaptive modular SAE-atom grafts gated by dormant triggers) and Lever 3b (trigger-gated key-value free-residual grafts) sit closest in architecture to activation-routed and memory-backed continual editors. Six primary systems define this competitor space:

1. **SERAC (Mitchell et al., ICML 2022, `arXiv:2206.06520`):** Stores explicit edit examples in an external non-parametric cache and uses a trained text-level scope classifier to route in-scope queries to a separate small counterfactual language model while routing out-of-scope queries to the frozen base model. Locality is strong when the scope classifier is accurate, but inference requires an auxiliary counterfactual network, cache memory scales as $\mathcal{O}(N)$, and scope classifiers fail on paraphrased or compositional inputs outside the training surface distribution.
2. **T-Patcher (Huang et al., ICLR 2023, `arXiv:2301.09785`):** Formalized Sequential Model Editing (SME) under the principle "one mistake worth one neuron." Rather than altering pretrained weights or running an external model, T-Patcher appends a small set of trainable neurons ("patches") to the final feed-forward network (FFN) layer for each mistake, using activation sparsity losses so new neurons stay inactive on unrelated prompts. Because patches live in unconstrained FFN weight space and grow linearly per mistake, activation spillover accumulates over long sequences and lacks any interpretable concept basis.
3. **GRACE (Hartvigsen et al., NeurIPS 2023, `arXiv:2211.11031`):** The closest structural precedent to our Lever 3b trigger-gated residual graft. GRACE inserts an adaptor module into a single frozen transformer layer containing a discrete codebook of activation keys $k_i \in \mathbb{R}^{d}$, learned deferral radii $\epsilon_i$, and unconstrained learned replacement/residual values $v_i \in \mathbb{R}^{d}$. During inference, if a hidden state $h$ falls inside the $\epsilon_i$-ball of key $k_i$ (measured via distance in raw hidden-state space), the adaptor replaces or perturbs the hidden state with $v_i$; otherwise it defers cleanly to the frozen layer. While GRACE preserves high locality and zero base-weight drift across thousands of sequential edits, follow-up evaluations (`WISE`, Wang et al., 2024; `BiSpace`, Che et al., 2026) establish three sharp weaknesses: (i) **poor paraphrase generalization**, because small $\epsilon$-balls reject reworded queries while larger $\epsilon$-balls trigger false-positive collisions; (ii) **unconstrained value vectors** $v_i \in \mathbb{R}^d$ with no on-manifold concept-dictionary regularization; and (iii) $\mathcal{O}(N)$ codebook lookup growth without shared modular representations.
4. **MELO (Yu et al., AAAI 2024, `arXiv:2312.11795`):** Extends the activation-key codebook concept to parameter-efficient weight adaptation. MELO packages edits into distinct dynamic LoRA blocks and indexes them via a neuron-indexed inner vector database; at inference, prompts whose internal activations match an indexed key dynamically activate the corresponding LoRA block. MELO lowers parameter overhead compared to external counterfactual models (`SERAC`) and outperforms GRACE on several sequential QA and classification benchmarks, yet its routed modules remain dense unconstrained weight-space LoRA blocks without SAE-span regularization, dark-matter auditing, or shared-weight modularity.
5. **WISE (Wang et al., NeurIPS 2024, `arXiv:2405.14768`):** Explicitly formulates the Reliability-Generalization-Locality triangle and introduces a dual parametric memory inside a target FFN layer: frozen **Main Memory** holds pretrained knowledge, while **Side Memory** stores lifelong edits across randomly masked sparse parameter shards that are periodically merged. An activation-based binary router decides per input whether to read from Main Memory or Side Memory. WISE improves paraphrase generalization over GRACE by storing edits parametrically in FFN weights, yet introduces two costs: (i) training, sharding, and merging Side Memory incurs heavy compute and remains sensitive to shard collisions over long edit streams; and (ii) routing errors cause either missed edits (false negatives) or side-memory leakage on unrelated prompts (false positives), with no SAE-level concept interpretability or dark-matter fluency analysis.
6. **RECIPE (Chen et al., EMNLP 2024, `arXiv:2405.03279`) and BiSpace (Che et al., 2026, `arXiv:2611.25861`):** RECIPE retrieves continuous soft prompts learned per edit to steer a frozen LLM without changing weights, avoiding base drift but exposing input-embedding soft-prompt sensitivity. BiSpace decouples retrieval from injection across two representation spaces: an external sentence encoder handles semantic query routing, while internal model injection uses compact sparse codebook values reconstructed on the fly, cutting per-entry storage to roughly `10.2%` of baselines and scaling to 16,000 sequential edits. BiSpace validates the practical utility of decoupling semantic triggering from sparse internal writes, yet relies on an external encoder network and generic compressed codebook values rather than the host LLM's own pretrained SAE dictionary or UFR circuit modularity.

### 1.2 Parametric Locate-and-Edit Methods, SAE-Assisted Editing, and 2024 to 2026 Collapse Critiques

In parallel with memory-based editors, parametric locate-and-edit methods modify middle-layer MLP weights directly:

- **Foundational Locate-and-Edit (`MEND`, `ROME`, `MEMIT`) and Unstructured/Long-Form Extensions (`UnKE`, `AnyEdit`):** `MEND` (Mitchell et al., ICLR 2022, `arXiv:2110.11309`) maps raw gradients into low-rank edits via a meta-learned hypernetwork. `ROME` (Meng et al., NeurIPS 2022, `arXiv:2202.05262`) and `MEMIT` (Meng et al., ICLR 2023, `arXiv:2210.07229`) solve closed-form least-squares updates on MLP down-projections for single or batched factual triples. Because single-token subject-key localization fails on multi-sentence or structured targets (an "efficacy barrier"), `UnKE` (Deng et al., ICLR 2025, `arXiv:2405.15349`) extended editing to unstructured paragraphs and `AnyEdit` (Jiang et al., ICML 2025, `arXiv:2502.05628`) introduced autoregressive chunked editing grounded in the chain rule of mutual information.
- **Sequential Collapse Evidence (2024 to 2026):** Three 2024 diagnostic studies established that repeated parametric weight edits are locally accurate but globally destructive. `Gupta et al.` (Findings of ACL 2024, `arXiv:2401.07453`) documented a two-phase transition from gradual erosion to abrupt catastrophic collapse (`ROME` failing between 100 and 1,000 edits; `MEMIT` failing near 1,500 edits on GPT-J and 4,000 on GPT-2 XL). `Gu et al.` (EMNLP 2024, `arXiv:2401.04700`) showed that factual edits erode general reasoning (`GSM8K`), NLI, and open-domain QA unless constrained by relative weight-change regularization (`RECT`). `Yang et al.` (Findings of ACL 2024, `arXiv:2402.09656`) uncovered the "Butterfly Effect," showing that even a few `ROME` edits can trigger perplexity collapse exceeding $10^6$ and introducing `ME-PPL` as a sensitive collapse indicator. Meanwhile, `MQuAKE` (Zhong et al., EMNLP 2023, `arXiv:2305.14795`) and `RippleEdits` (Cohen et al., TACL 2024, `arXiv:2307.12976`) showed that both locate-and-edit and cache-based editors struggle with multi-hop logical portability and subject aliasing.
- **Null-Space Projection and Its 2025 to 2026 Scaling Limits (`AlphaEdit`, `ENCORE`, `UltraEdit`, `AlphaEdit+`, `Liu et al. 2026`):** `AlphaEdit` (Fang et al., ICLR 2025, `arXiv:2410.02355`) projected MLP weight updates onto the null space of preserved-knowledge keys, raising average sequential editing performance by `+36.7%` across 2,000 to 3,000 edits. `ENCORE` (Gupta et al., 2025, `arXiv:2502.01636`) traced sequential collapse to progressive weight norm growth ("importance hacking") and stabilized up to 10,000 edits via norm regularization and early stopping. `UltraEdit` (Gu et al., TMLR 2026, `arXiv:2505.14679`) proposed training-, subject-, and memory-free single-step updates with lifelong feature normalization across a two-million-pair benchmark (`UltraEditBench`). Yet independent 2026 audits reveal hard mathematical and empirical boundaries for parametric null-space editing:
  1. `Suresh & Hariharan` (2026, `arXiv:2606.26783`) replicated `AlphaEdit` and stressed it from 2,000 to 10,000 sequential edits, proving that null-space protection is **bounded**: long horizons erode `BoolQ`, `HellaSwag`, and `XSTest` safety/refusal accuracy, and locate-then-edit gains do not transfer uniformly across newer LLM architectures.
  2. `AlphaEdit+` (Liu et al., Findings of ACL 2026) demonstrated that strict null-space projection turns brittle when sequential edits introduce conflicting or inconsistent knowledge.
  3. `Liu et al.` (2026, `arXiv:2611.33692`, *Rethinking Sequential Locate-Then-Edit: Optimality and Stability*) proved that finite-precision recursive updates in sequential locate-then-edit operators (including `AlphaEdit`) accumulate numerical error that diverges from the theoretical batch optimum over long horizons.
- **SAE-Assisted Lifelong Editing (`MicroEdit`, EMNLP 2025):** `Wang et al.` (EMNLP 2025, `10.18653/v1/2025.emnlp-main.1719`) introduced `MicroEdit`, which deploys an SAE to disentangle polysemantic knowledge representations and localize minimal neuron sets for lifelong updates, mitigating edit overshooting and knowledge entanglement on LLaMA and Mistral. In terms of architectural scope, `MicroEdit` uses SAEs to select *backbone neurons for direct weight modification* rather than keeping base weights 100% frozen under an additive SAE-span residual graft, and performs neither a dark-matter norm-efficiency vs. free-generation fluency analysis nor a UFR modularity control.

### 1.3 Exact Architectural Differentiation: Paper 4 vs. GRACE, WISE, MELO, AlphaEdit, MicroEdit, and BiSpace

| Method and Citation | Backbone Frozen? | Trigger / Routing Space | Write Substrate and Regularization | Paraphrase vs. Locality Mechanism | Dark-Matter / Fluency Audit? | Shared Modularity vs. Random Sparsity? |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **SERAC** (Mitchell et al., ICML 2022) | Yes | External text scope classifier | External counterfactual LM | Surface scope classifier; brittle OOD | No | No |
| **T-Patcher** (Huang et al., ICLR 2023) | Base frozen (appends FFN neurons) | Implicit activation sparsity of added FFN neurons | Unconstrained appended FFN neurons ($\mathcal{O}(N)$) | Sparsity penalty; spillover at scale | No | No |
| **GRACE** (Hartvigsen et al., NeurIPS 2023) | Yes | Raw layer-$l$ hidden-state $\epsilon$-ball codebook | Unconstrained dense value vector $v_i \in \mathbb{R}^d$ | High locality; narrow $\epsilon$-ball hurts paraphrase recall | No | No |
| **MELO** (Yu et al., AAAI 2024) | Yes | Neuron-indexed inner vector database | Per-edit dynamic LoRA weight blocks ($\mathcal{O}(N)$) | Vector-DB match; unconstrained LoRA subspace | No | No |
| **WISE** (Wang et al., NeurIPS 2024) | Main frozen (edits Side FFN) | Activation-threshold Main/Side binary router | Sharded/merged parametric FFN Side Memory | Parametric side memory aids paraphrases; router and merge drift | No | Random shard masks only (no UFR test) |
| **AlphaEdit** (Fang et al., ICLR 2025) | No (edits MLP weights) | None (unconditional weight update) | Null-space projected MLP delta $\Delta W P$ | Fails on conflicting facts (`AlphaEdit+`) and `2k-10k` horizon (`Suresh 2026`) | No | No |
| **MicroEdit** (Wang et al., EMNLP 2025) | No (localizes backbone neurons) | SAE-based polysemantic disentanglement | Minimal localized backbone neuron updates | Disentangles neuron updates; alters base weights | No | No |
| **BiSpace** (Che et al., 2026) | Yes | External sentence-transformer semantic space | Compact sparse internal codebook writes | External semantic encoder aids recall; requires auxiliary encoder | No | No |
| **Paper 4: Dynamic SAE-Atom Modular Grafting + Dark-Matter Audit (Ours)** | **Yes (100% frozen)** | **Internal dormant SAE-differential / normalized residual key gate (no external encoder)** | **Task-adaptive differential SAE decoder span $\mathrm{span}(D_{T_i}^{(m)})$ vs. matched-trigger free-residual control ($r \in \{1, 4\}$) + token-decay gating** | **Differential SAE atoms naturally suppress WikiText (`0.57%` FP) while encoding semantic concepts; stressed explicitly on unseen paraphrases and near-miss probes** | **Yes: exact `48.9%` projected-norm deficit (`73.9%` orthogonal energy $\sin^2\psi_{256}$), `34.5%` norm efficiency gap, and 48-token `50.0%` vs. `37.5%` fluency gap** | **Yes: unfrozen 384-atom Shared UFR achieves `2.18x` less negative BWT and `1.24x` lower FgtKL than matched-edge Random Sparse-Mask** |

Three exact distinctions separate our framework from `GRACE`, `WISE`, `MELO`, and `AlphaEdit`:
1. **Interpretable SAE Concept-Dictionary Subspace Regularization:** Unlike `GRACE` (unconstrained residual values $v_i \in \mathbb{R}^d$), `MELO` (unconstrained LoRA blocks), and `WISE` (unconstrained FFN side memory), Lever 2a restricts every additive perturbation $\Delta h_t$ strictly to the span of task-selected, differentially recruited pretrained SAE decoder atoms $\mathrm{span}(D_{T_i}^{(m)})$. Our Seed-42 48-token blind audit demonstrates why this subspace constraint matters operationally: whereas unconstrained trigger-gated writes (`l3b_kv_free_r4_l17`) achieve `85.0%` short-horizon `FinalT1`, they drop to `37.5%` free-generation fluency (`rep3 = 0.329`), while pure SAE-span writes (`m = 256`) preserve `50.0%` fluency (`rep3 = 0.262`, matching Base) at `79.0%` `FinalT1` and `1.0002x` `maxPPL`.
2. **Exact Dark-Matter Norm Decomposition at Matched Dormancy:** By holding the prompt trigger gate identical between Lever 2a (`SAE-span`) and Lever 3b (`KV-free`), Paper 4 isolates the exact contribution of the SAE orthogonal complement $\mathrm{span}(D_m)^\perp$ (SAE dark matter), separating trigger-routing accuracy from write-subspace geometry in a way no prior editing study has performed.
3. **High-Plasticity Shared-Bank UFR Modularity:** Whereas `WISE` uses random sparse masks purely for shard merging inside Side Memory and `GRACE`/`MELO` isolate edits completely via hard lookup tables, Paper 4's Lever 2b removes trigger freezing altogether inside a shared unfrozen 384-atom SAE bank and demonstrates that block-structured UFR topology separates cleanly from matched-edge random sparsity (`2.18x` less negative BWT) once plasticity exits Paper 3's low-amplitude regime.

## 2. SAE Dark Matter, Reconstruction Residuals, and Representation-Space Steering Limits (2024 to 2026)

### 2.1 SAE Dictionary Architecture and Scaling Milestones

Sparse autoencoders decompose residual activations $h \in \mathbb{R}^d$ into sparse linear combinations of overcomplete unit-norm decoder atoms $h \approx \sum_j a_j(h) d_j + b_{\mathrm{dec}}$. Key architectural foundations relevant to our multi-model Gemma-3-1B and Gemma-2-2B design include:
- **Scaling Monosemanticity and TopK/JumpReLU SAEs:** `Templeton et al.` (Anthropic, 2024) demonstrated causal monosemantic clamping on Claude 3 Sonnet while illustrating how unconditional clamping contaminates unrelated contexts. `Gao et al.` (2024, `arXiv:2406.04093`) established TopK SAE scaling laws; `Rajamanoharan et al.` (2024, `arXiv:2407.14435`) introduced JumpReLU SAEs with learned per-feature thresholds; `Lieberum et al.` (2024, `arXiv:2408.05147`) released `Gemma Scope` for Gemma 2; and `McDougall et al.` (Google DeepMind, December 2025) released `Gemma Scope 2` covering all Gemma 3 layers and sub-layers (`270M` to `27B`), which supplies our `L13`, `L17`, and `L22` 16k `l0_medium` dictionaries.
- **Matryoshka SAEs (Bussmann et al., ICML 2025, `arXiv:2503.17547`):** Train nested multi-scale SAE dictionaries simultaneously, reducing feature splitting and feature absorption. Benchmarking Paper 4 across both `Gemma Scope 2` 16k JumpReLU (`Gemma-3-1B`) and `32k Matryoshka` (`Gemma-2-2B`) directly tests whether the `48.9%` dark-matter norm fraction is an artifact of 16k JumpReLU width or a general geometric property that shrinks predictably with larger multi-scale dictionaries.

### 2.2 SAE Dark Matter, OOD Dictionary Breakdown, and Steering Benchmarks

Six 2024 to 2026 empirical and theoretical studies expose the exact limitations of SAE dictionaries that frame Paper 4's dark-matter discovery:

1. **Decomposing SAE Dark Matter (Engels, Smith, & Tegmark, TMLR 2024, `arXiv:2410.14670`):** Defined SAE "dark matter" as the reconstruction residual $e = h - \hat{h}_{\mathrm{SAE}}$. Over `90%` of $\|e\|_2$ is linearly predictable from $h$, while the remaining nonlinear residual stays roughly constant as SAE width increases and accounts proportionally for downstream cross-entropy degradation when $\hat{h}_{\mathrm{SAE}}$ replaces $h$. Our additive graft $h' = h + \Delta h$ avoids the base replacement tax entirely (`0.0` KL when dormant), yet Lever 3b reveals a complementary editing phenomenon: unconstrained optimal edits leave a `48.9%` projected-norm deficit ($1 - \cos\psi_{256}$) relative to $\mathrm{span}(D_{256})$ (`73.9%` squared orthogonal energy $\sin^2\psi_{256}$ in $\mathrm{span}(D_{256})^\perp$, `86.0%` orthogonal amplitude $\sin\psi_{256}$, and `72.1%` projected-norm deficit outside active SAE support) and triple the post-graft dark-matter ratio (`0.099 -> 0.320`).
2. **Decoding Rare-Concept Dark Matter (Muhamed, Diab, & Smith, Findings of NAACL 2025, `arXiv:2411.00743`):** Showed that general-purpose SAEs systematically miss rare subdomain concepts ("tail dark matter") and introduced Specialized SAEs (SSAEs) trained with dense retrieval curation and Tilted Empirical Risk Minimization (TERM), improving worst-group filtering by `12.5%` on Bias in Bios. This directly explains why fixed small general-purpose SAE subsets (`K = 8` in Paper 3) fail on novel continual tasks and motivates our task-adaptive differential atom recruitment (`m = 16 -> 64 -> 256`).
3. **OOD Compositional Breakdown of SAEs (Barin-Pacela, Joshi, Camacho, Lacoste-Julien, & Klindt, UAI 2026, PMLR Vol. 337, `arXiv:2603.28744`):** Investigated why linear probes and SAEs fail under out-of-distribution compositional shifts under superposition. While classical sparse coding (such as FISTA) enjoys compressed-sensing guarantees, amortizing inference into a fixed SAE encoder introduces an amortization gap that persists across scale. Through controlled decompositions on synthetic tasks, Pythia-70M, and Gemma-2-2B, Barin-Pacela et al. proved that the primary failure stems from **dictionary learning geometry** (misaligned dictionary directions) rather than amortized inference alone: replacing the encoder with exact per-sample iterative inference on the learned SAE dictionary does not eliminate the OOD error. This result provides a direct theoretical explanation for Paper 4's Lever 3b gap: even at `m = 256`, a pretrained dictionary misses task-specific edit directions (`48.9%` projected-norm deficit; `73.9%` orthogonal energy $\sin^2\psi_{256}$), creating an irreducible norm-efficiency gap relative to unconstrained residual writes.
4. **AxBench (Wu et al., ICML 2025, `arXiv:2501.17148`) and SAEBench (Karvonen et al., ICML 2025, `arXiv:2503.09532`):** `AxBench` benchmarked 500 concepts on Gemma-2-2B and Gemma-2-9B, showing that naive static SAE clamping (`0.151` to `0.177` overall steering score) trails `DiffMean` (`0.178` to `0.297`), `LoRA` (`0.637` to `0.641`), and `LoReFT` (`0.701` to `0.722`). `SAEBench` standardized eight evaluation metrics across over 200 trained SAEs (ReLU, TopK, BatchTopK, JumpReLU, Gated, P-anneal, Matryoshka) on Pythia-160M and Gemma-2-2B, proving that unsupervised reconstruction/L0 proxy gains do not reliably predict downstream disentanglement, unlearning, or steering utility, while Matryoshka SAEs lead on feature disentanglement as width grows.
5. **Rescuing SAE Steering via Output Selection, Negative Projections, and Interference Cancellation:** `Arad, Mueller, & Belinkov` (EMNLP 2025, `arXiv:2505.20063`) proved that ranking SAE latents by input activation selects poor steering vectors because high input-score and high causal output-score features rarely overlap; selecting by causal output score improves SAE steering by `2x` to `3x`. `Mayne, Yang, & Mahdi` (NeurIPS MINT 2024, `arXiv:2411.08790`) proved that standard non-negative SAE encoders fail to decompose steering vectors because steering requires signed negative projections. `Chalnev, Siu, & Conmy` (2024, `arXiv:2411.02193`, `SAE-TS`) showed that adding even one raw SAE decoder vector causes off-target superposition shifts and coherence degradation unless side effects are cancelled. `Farrell, Lau, & Conmy` (2024, `arXiv:2410.19278`) likewise found that SAE unlearning requires negative feature scaling rather than zero ablation, and `Tan et al.` (NeurIPS 2024, `arXiv:2407.12404`) documented pervasive per-input variance and up to `50%` anti-steerable reversals under static vectors.
6. **Manifold Geometry, Token-Wise Decay, and Fluency Preservation (`DAC`, `IDS`, `Xie 2025`, `Selective Steering`, `Manifold Steering`, `Angle-Norm`, `Morise 2026`):**
   - `Scalena, Sarti, & Nissim` (BlackboxNLP 2024, `arXiv:2406.17563`, `DAC`) showed that decaying steering strength across generation tokens prevents multi-property fluency collapse.
   - `Xie` (2025, `arXiv:2510.01246`, *A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering*) explicitly observed that constant-strength SAE steering across decoding steps traps models in **repetitive single-word loops**, and introduced a **token-wise decaying steering schedule** that eliminates repetition collapse while outperforming `MeanActDiff` on GSM8K, SVAMP, MAWPS, and ASDIV.
   - `Vogels et al.` (2025, `arXiv:2510.13285`, `IDS`) used Mahalanobis in-distribution capping to curb repetition; `Dang & Ngo` (Findings of ACL 2026, `arXiv:2601.19375`, `Selective Steering`) used discriminative layers and norm-preserving rotation; `Wurgaft et al.` (2026, `arXiv:2605.05115`) proved scaled isometry between curved activation and behavior manifolds; `Aparin & Gaintseva` (2026, `arXiv:2606.06735`) proved that angle encodes concept identity while moderate radial expansion cuts perplexity by up to `1.8x` relative to strict spherical locking; and `Morise` (2026, `arXiv:2611.01378`) incorporated Jensen-Shannon divergence fluency penalties into SAE steering design.
   - `SAILS` (Wang et al., 2025, `arXiv:2512.23260`), `SSPU` (Wang et al., 2025, `arXiv:2505.24428`), and `SALVE` (Flovik, 2025, `arXiv:2512.15938`) apply SAE subspaces to safety LoRA initialization, QR-projected unlearning, and mechanistic control, respectively, but none analyze continual multi-task residual grafting or the dark-matter efficiency-vs.-fluency trade-off.

### 2.3 Verification of the Dual Role of SAE Dark Matter Gap

Our literature search specifically tested whether **any published paper through December 2026 quantifies the dual role of SAE dark matter in editing**: (a) higher norm efficiency for short-horizon teacher-forced logit shifts when writing freely into $\mathrm{span}(D_{\mathrm{SAE}})^\perp$ (`34.5%` smaller edit norm and `+6.0` pp higher `FinalT1` in our `L17` diagnostic), traded directly against (b) degraded long-horizon autoregressive fluency and elevated repetition looping (`37.5%` vs. `50.0%` 48-token fluency pass, `rep3 = 0.329` vs. `0.262`) compared to SAE-span-regularized writes.

**Result:** **Zero published papers report or formalize this trade-off.** Existing papers establish the two adjacent pieces independently: `Engels et al.` (2024) and `Barin-Pacela et al.` (2026) show that SAE dictionaries omit real representational directions (dark matter and dictionary misalignment), while `Scalena et al.` (2024), `Xie` (2025), and `Vogels et al.` (2025) show that un-decayed or off-manifold residual interventions induce repetition loops during free decoding. Paper 4 connects these two threads directly and must include the `Xie` (2025) / `DAC` (2024) token-decay control in Suite C1 so that genuine dark-matter fluency regularization is cleanly separated from constant-step injection artifacts.

## 3. Continual Sparse PEFT, Representation Finetuning, and High-Plasticity Modularity (2023 to 2026)

### 3.1 Continual LoRA, Parameter Collision, Intruder Dimensions, and Representation Finetuning

Parameter-efficient continual learning has explored orthogonal weight subspaces, collision avoidance, single-adapter consolidation, sparse memory layers, and representation-space interventions:

- **Orthogonal and Collision-Avoiding Continual LoRA (`O-LoRA`, `InfLoRA`, `N-LoRA`, `SD-LoRA`, `MbF`, `Janus-LoRA`, `CoDe-LoRA`):** Following `LoRA` (Hu et al., ICLR 2022, `arXiv:2106.09685`), `O-LoRA` (Wang et al., Findings of EMNLP 2023, `arXiv:2310.14152`) constrained sequential task adapters to mutually orthogonal subspaces at $\mathcal{O}(N)$ parameter cost. `InfLoRA` (Liang & Li, CVPR 2024, `arXiv:2404.00228`) designed interference-free initializations aligned with prior-task orthogonal complements. `N-LoRA` (Yang et al., COLING 2025, pp. 4243-4259, `arXiv:2410.10179`) demonstrated that **parameter collision** (overlapping nonzero support across tasks), rather than subspace orthogonality alone, drives catastrophic forgetting, reducing collisions by orders of magnitude via sparse non-colliding LoRA subspaces. `SD-LoRA` (Wu et al., ICLR 2025, `arXiv:2501.13198`) decoupled low-rank magnitude and direction for rehearsal-free continual learning. Three 2026 studies pushed single-adapter continual LoRA further while exposing its structural ceiling: `Merge before Forget` (Qiao & Mahdavi, ICLR 2026, `arXiv:2512.23017`) consolidated sequential updates into one adapter via asymmetric merging; `Janus-LoRA` (Chen et al., ICML 2026, `arXiv:2605.28495`) diagnosed intra-LoRA factor misalignment where bilinear $\Delta W = B A$ updates violate initialization orthogonality; and `CoDe-LoRA` (Liu et al., EMNLP 2026, `arXiv:2610.08312`) formalized the **Orthogonality Dilemma**, showing strict orthogonality blocks positive transfer on overlapping tasks and exhausts available rank.
- **Spectral Pathology of Continual LoRA (`Biderman 2024`, `Shuttleworth 2024`):** `Biderman et al.` (TMLR 2024, `arXiv:2405.09673`) showed that LoRA learns less and forgets less than full fine-tuning on single tasks due to a `10x` to `100x` effective rank gap. `Shuttleworth et al.` (2024, `arXiv:2410.21228`) proved via SVD analysis that LoRA injects high-ranking singular vectors orthogonal to the pretrained spectrum (**intruder dimensions**) where forgetting concentrates; across sequential tasks, intruder dimensions accumulate so continually trained LoRA degrades the pretraining distribution *worse* than full fine-tuning. In our Seed-42 diagnostic, eight-layer continual LoRA confirmed this pathology (`FgtKL = 2.57294`, `maxPPL = 1.4014x`, `0.0%` blind fluency pass, `rep3 = 0.575`).
- **Sparse Memory Finetuning (`SMF`, Lin et al., 2025, `arXiv:2510.15103`):** Tested activation-localized sparse parameter updates directly in transformers equipped with pretrained external memory layers. Updating only memory slots strongly activated by new knowledge relative to pretraining background cut NaturalQuestions F1 forgetting from `89%` (full fine-tuning) and `71%` (LoRA) down to `11%` at matched acquisition. Unlike `SMF`, which requires custom memory-layer pretraining, Paper 4 achieves activation-localized sparse updating on **any frozen off-the-shelf LLM** using pretrained SAE dictionaries as the routing and write basis.
- **Representation Finetuning (`LoReFT`, `CoRe`) and SAE Feature Distillation (`SAE-FD`):** `LoReFT` (Wu et al., NeurIPS 2024, `arXiv:2404.03592`) learns dense low-rank affine residual interventions $\Phi(h) = h + R^\top(Wh + b - Rh)$ with `15x` to `65x` higher parameter efficiency than LoRA, but applies unconditionally across all prompts (`Off Exact Match = 0.0%` and `T6 WikiKL = 0.24578` for `p3_loreft_r4` on Seed 42) and forgets sequentially (`BWT = -0.2028`, `FgtKL = 1.22114`). `CoRe` (Luo et al., 2026, `arXiv:2603.11201`) adapts ReFT to continual learning with stability-plasticity objectives, but remains in dense unconstrained linear subspaces without SAE sparsity or off-topic dormancy. `SAE-FD` (Zhang et al., 2026, `arXiv:2605.25525`) uses a pretrained SAE's overcomplete basis for continual feature-distillation regularization (`52.70%` average accuracy, `-0.46%` BWT), confirming that SAE bases reduce superposition interference during continual learning, yet `SAE-FD` regularizes weight fine-tuning rather than grafting modular dormant residual circuits or analyzing dark-matter fluency trade-offs.

### 3.2 From FER vs. UFR Modularity to High-Plasticity Separation (Dennis Papers 1 to 3 and Paper 4)

A parallel foundational line connects network topology and representation factorization to continual forgetting:

- **Modular Neuroevolution and Optimizer Pathology:** `NEAT` (Stanley & Miikkulainen, 2002) evolves minimal sparse DAGs via structural complexification. `Clune, Mouret, & Lipson` (2013) showed that connection-cost pressure spontaneously produces modular topologies, and `Ellefsen, Mouret, & Clune` (2015) proved that such modularity reduces catastrophic forgetting by confining plasticity. On the optimization side, `Ashley, Ghiassian, & Sutton` (2021, `arXiv:2102.07686`) demonstrated that Adam often exacerbates catastrophic forgetting relative to vanilla SGD, and `Dohare et al.` (*Nature*, 2024) established progressive loss of plasticity under prolonged gradient descent.
- **FER vs. UFR and Factored Transformer Residual Streams:** `Kumar, Clune, Lehman, & Stanley` (2025, `arXiv:2505.11581`) formulated the Fractured Entangled Representation (FER) hypothesis, contrasting SGD-entangled features with open-ended Unified Factored Representations (UFR). `Shai et al.` (ICML 2026, `arXiv:2602.02385`) proved that pretrained transformers factor conditionally independent latent variables into orthogonal linear subspaces of the residual stream, grounding the residual stream plus SAE basis as a natural coordinate frame for modular grafting. `Lehman & Stanley` (2026, `arXiv:2611.11020`) tested the Representational Forgetting Hypothesis directly via `UFR+X` ablations (compatible edits vs. incompatible `Skull (X)` controls across Adam and SGD), but solely in synthetic 1D regression and 2D Picbreeder CPPNs.
- **Progression Across Dennis Papers 1 to 4:**
  - **Paper 1 (Dennis, 2026a):** *Expected Free Energy Picbreeder: Automated Open-Ended Visual Evolution and Emergent Unified Representations*. Used Expected Free Energy (RFF-BLR BALD + EoT) over frozen vision models (`DINOv2`, `CLIP`) to automate visual CPPN-NEAT evolution, yielding compact UFR circuits with up to `216x` lower sparse-DAG forgetting drift than behavioral-parity SGD twins.
  - **Paper 2 (Dennis, 2026b):** *LLM Latent-Space Picbreeder: Evolving Unified Factored Representations Inside Frozen Language Model Concept Spaces*. Ported Active-Inference neuroevolution into frozen LLM SAE concept manifolds (`Gemma-3-1B`, `Gemma-2-2B`) as an offline teacher-student environment, verifying lossless `LayerizedDAG` porting and offline `UFR+X` Adam vs. SGD double-dissociation.
  - **Paper 3 (Dennis, 2026c):** *Evolutionary Sparse-DAG Adapter Grafting into Frozen Language Models: On-Manifold Geometry, Continual Forgetting, and the Plasticity-Stability Frontier*. Grafted a single evolved sparse-DAG UFR circuit live into the frozen residual stream inside a fixed $K = 8$ SAE span ($\rho = 0.0382$), achieving `0.00063` `WikiKL` and `0.00099` `FgtKL` but hitting a `25.5%` plasticity ceiling where sparse UFR and random sparse masks were statistically indistinguishable.
  - **Paper 4 (This Program):** Diagnoses Paper 3's ceiling as a compound subspace-coverage and read-bottleneck limit, lifts pure SAE-span continual plasticity to `79.0%` (`85.0%` KV-free) at `<= 1.0005x` `maxPPL`, uncovers the dual plasticity-vs.-fluency role of SAE dark matter, and breaks Paper 3's low-plasticity mask in Lever 2b by demonstrating a `2.18x` BWT separation (`-0.1611` vs. `-0.3512`) between block-structured Shared UFR and matched-edge Random Sparse-Mask inside an unfrozen 384-atom SAE bank.

## 4. Sharpest Reviewer Objections and Stress-Test Requirements Matrix

Top-tier NeurIPS and ICML reviewers evaluating our Seed-42 diagnostic will target five specific failure modes documented across the `GRACE`, `WISE`, `AlphaEdit`, and `SAE` steering literatures. Each attack below maps directly to a mandatory experimental test for `p4-theory-bench` (`02_math_and_benchmark_plan.md`, Suites C1, C2, and C3).

### 4.1 The Five Toughest Reviewer Attacks

1. **Attack 1: Paraphrase Generalization and Trigger Recall Under Rewording (`GRACE` Vulnerability).**  
   *Objection:* Trigger-gated activation editors like `GRACE` achieve near-100% reliability and locality on in-distribution prompts precisely because tight key radii memorize prompt templates, then collapse on unseen paraphrases (`Wang et al., 2024`; `Tan et al., 2024`). Even on standard Seed-42 splits, `l17_mean_t1_t6_route_recall` was `90.6%` (`85.2%` to `96.9%`); under semantic rewording, recall could plummet unless SAE concept keys genuinely generalize better than raw residual cosine keys.
2. **Attack 2: Overlapping or Conflicting Task Triggers and Adversarial Near-Miss False Positives (`AlphaEdit+` and `WISE` Routing Vulnerability).**  
   *Objection:* Six disjoint tasks do not stress trigger collision. In our own Seed-42 `summary.json`, while Wikipedia dormancy was `99.43%` (`0.57%` false positives), `T0` already showed `6.84%` trigger-leak false positives (`l17_t0_leak_fp = 0.0684`). When incoming tasks share domains, entities, or conflicting updates (`AlphaEdit+`, Liu et al., 2026), or when benign prompts share lexical overlap with an edited entity ("near-miss" locality probes), dormant gates may misfire and corrupt unrelated outputs.
3. **Attack 3: Scaling Beyond 6 Tasks to 12 to 16 Sequential Edits (Short-Horizon Illusion).**  
   *Objection:* Sequential collapse in `ROME`, `MEMIT`, and `AlphaEdit` only emerges past critical task counts (`Gupta et al., 2024`; `Suresh & Hariharan, 2026`), and key-value codebooks suffer rising collision rates and parameter bloat as $N$ grows (`Che et al., 2026`). In addition, a 1-seed, 1-model (`Gemma-3-1B`) diagnostic cannot prove statistical reliability or cross-dictionary generality against `32k Matryoshka` SAEs (`Bussmann et al., 2025`; `Karvonen et al., 2025`).
4. **Attack 4: Direct Baseline Parity Against `GRACE`, `WISE`, and Continual PEFT (`LoReFT`, `O-LoRA`, `LoRA`).**  
   *Objection:* Comparing Lever 2a and Lever 3b only against Paper 3's `LoReFT`, `O-LoRA`, and `LoRA` leaves out the exact continual model-editing competitors (`GRACE`-style epsilon-ball activation codebooks and `WISE`-style dual-memory side-routed FFN editors) that already specialize in trigger-gated lifelong editing. Without head-to-head `GRACE` and `WISE` implementations on the exact same frozen backbones, data splits, and 48-token fluency audit, claims of breaking the plasticity-collateral frontier remain incomplete.
5. **Attack 5: Proving the SAE Fluency Regularizer Is Not an Artifact of 4-Token Supervision Without Token-Decay Gating (`Xie 2025` and `DAC 2024` Confound).**  
   *Objection:* In our Seed-42 Step-`T6` audit, `l3b_kv_free_r4_l17` dropped from `50.0%` to `37.5%` blind fluency (`rep3 = 0.329`) via digit looping after token 5. Because adapters were trained on 4-token target windows and injected with constant gain across all 48 generated tokens, a reviewer citing `DAC` (Scalena et al., 2024) and `Xie` (2025, `arXiv:2510.01246`) will argue that the fluency gap is a temporal-gating artifact rather than an intrinsic property of SAE dark matter. Only a controlled `2 x 2` factorial crossing Write Space (`SAE-span` vs. `Free-residual`) against Temporal Gating (`Constant` vs. `Token-Decay` / prefix-only gating) can isolate how much fluency preservation comes from the SAE concept subspace versus temporal decay.

### 4.2 Stress-Test Requirements Matrix for `p4-theory-bench`

| Reviewer Attack | Literature Precedent | Exact Required Benchmark Test (Target Suite in `02_math_and_benchmark_plan.md`) | Primary Metrics and Statistical Criterion | Honest Pass / Falsification Criterion |
| :--- | :--- | :--- | :--- | :--- |
| **1. Paraphrase Generalization and Trigger Recall** | `GRACE` (Hartvigsen et al., 2023); `WISE` (Wang et al., 2024); `Tan et al.` (2024) | **Suite C2 (`Para-T1` Eval):** Held-out unseen reworded prompts for all tasks $T_1..T_{12}$ (never used for training or trigger fitting), directly comparing SAE-differential keys vs. raw-residual `GRACE`-style cosine keys vs. hybrid keys on both `Gemma-3-1B` and `Gemma-2-2B` (5 seeds). | `Para-T1`, trigger recall under shift $\delta_{\mathrm{para}}$, `Para-Lift`, 5-seed `ddof=1` SD + Wilcoxon/sign $p$ + 10k bootstrap 95% CI. | SAE-differential or hybrid keys must beat raw-residual `GRACE` cosine keys on unseen `Para-T1` and route recall across 5 seeds; if raw cosine matches or beats SAE keys, report honestly and narrow routing claim to hybrid keys. |
| **2. Overlapping / Conflicting Triggers and Near-Miss False Positives** | `AlphaEdit+` (Liu et al., 2026); `WISE` (Wang et al., 2024); `CAST` (Lee et al., 2025) | **Suite C2 (Conflict + Near-Miss Eval):** Embed 4 semantically overlapping or conflicting task pairs (shared domain/entity prefix with updated target) inside $T_1..T_{12}$ plus lexical/domain near-miss off-target probes (same entity family, different query) and `Int-32` reasoning/refusal probes. | `NearMiss-KL`, `NearMiss-Exact`, false-positive trigger rate on near-misses and `T0`, post-conflict retention on overwritten vs. distinct pairs, `Int-32` delta. | Must keep `NearMiss-KL` orders of magnitude below `LoReFT`/`O-LoRA` and quantify exact conflict overwrite vs. false-positive trade-off (Theorem 3); report any residual `T0`/near-miss leakage transparently. |
| **3. Scaling to 12-16 Sequential Edits and Cross-Model / Cross-SAE Replication** | `Gupta et al.` (2024); `Suresh & Hariharan` (2026); `BiSpace` (2026); `Matryoshka` (Bussmann et al., 2025) | **Suites C1, C2, C3 (5 Seeds, 2 Models, 2 SAE Families):** Run all 5 seeds `[42, 137, 256, 512, 1024]` on BOTH `Gemma-3-1B` (`16k JumpReLU`) and `Gemma-2-2B` (`32k Matryoshka`, plus zero-download `16k GS1 L0=38/71` cross-SAE control at identical `G2 L20`); scale sequential stream to $T_1 \to \dots \to T_{12}$ with lightweight $N=16$ routing scaling probe (`T13..T16`). | Per-step `CurT1(t)`, `FinalT1(t)`, `BWT(t)`, `FgtKL(t)`, `WikiKL(t)`, `maxPPL(t)`, Step-`T12` 48-token `Pythia-160M`/`GPT-2` collapse, dark-matter decomposition (`16k` vs. `32k`). | No phase-transition collapse through $T_{12}$ (`maxPPL <= 1.03x`, `0%` collapse); dark-matter projected-norm deficit ($1-\cos\psi_{256}$) and orthogonal energy ($\sin^2\psi_{256}$) replicate on `32k Matryoshka` with strictly higher coverage than `16k GS1` at `G2 L20`. |
| **4. `GRACE` and `WISE` Direct Baseline Parity** | `GRACE` (Hartvigsen et al., 2023); `WISE` (Wang et al., 2024); `LoReFT` (Wu et al., 2024); `O-LoRA` (Wang et al., 2023) | **Suite C1 + C2 Baseline Matrix:** Implement apples-to-apples `GRACE`-style layer-inserted epsilon-ball codebook adaptor and `WISE`-style dual-memory side-FFN router on the exact same frozen `Gemma-3-1B` and `Gemma-2-2B` backbones, alongside `LoReFT-r4`, `O-LoRA-qv`, `LoRA-qv`, and Paper 3 anchors. | Matched `CurT1`, `FinalT1`, `Para-T1`, `BWT`, `FgtKL`, `WikiKL`, `NearMiss-KL`, active params, and 48-token fluency pass / `rep3`. | Dynamic SAE modular grafting must Pareto-dominate `LoReFT`/`O-LoRA`/`LoRA` on plasticity-vs.-collateral and separate cleanly from `GRACE` on paraphrase generalization and/or 48-token fluency, and from `WISE` on locality/collateral and interpretable SAE regularization. |
| **5. Disentangling SAE Fluency Regularization from Token-Decay Gating** | `Xie` (2025, `2510.01246`); `DAC` (Scalena et al., 2024); `Engels et al.` (2024); `Barin-Pacela et al.` (2026) | **Suite C1 (`2 x 2` Write-Space x Temporal-Gating Factorial):** Cross Write Space (`dyn_sae_m256` vs. `kv_free_r4`) with Temporal Gating (`Constant` $\lambda=0$ vs. `Token-Decay` $\alpha(s) = \exp(-\lambda \max(0, s - s_0))$ with $s = \max(0, t - t_{\mathrm{prompt}})$, default $s_0=3, \lambda=0.5$ plus $s_0=0$ prompt-boundary and prefix-only checks) across 5 seeds on both models, plus Suite C3 unfrozen Shared UFR vs. Random Sparse-Mask vs. Dense (Adam and Momentum-SGD). | 48-token `Pythia-160M` and `GPT-2` Z-scores, `ME-PPL`, `On rep3`, `Off Exact Match`, blind fluency pass rate, relative edit norm $\|\Delta h\|_2/\|h\|_2$, and full Pythagorean dark-matter ratios ($1-\cos\psi_m$, $\sin\psi_m = \|\Delta h_\perp\|_2 / \|\Delta h\|_2$, $\sin^2\psi_m$). | Directly tests Theorem 2: if token-decay rescues `kv_free_r4` fluency to match `dyn_sae_m256`, Paper 4 reports both mechanisms cleanly (SAE span acts as an intrinsic un-decayed fluency regularizer, while token-decay eliminates dark-matter rollout drift without sacrificing `85%` short-horizon plasticity). |

## 5. Master Verified Citation Registry (76 Primary Sources, 2002 to 2026)

Every entry below has been verified for exact authors, title, venue, year, and arXiv or Anthology identifier.

### A. Trigger-Gated, Memory-Based, and Sequential Model Editing (24 Papers)

| # | Citation | Title | Venue / Identifier | Role in Paper 4 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Mitchell et al. (2022a) | Fast Model Editing at Scale (`MEND`) | ICLR 2022 (`arXiv:2110.11309`) | Hypernetwork gradient editing baseline context |
| 2 | Mitchell et al. (2022b) | Memory-Based Model Editing at Scale (`SERAC`) | ICML 2022 (`arXiv:2206.06520`) | External scope-classifier + counterfactual model competitor |
| 3 | Meng et al. (2022) | Locating and Editing Factual Associations in GPT (`ROME`) | NeurIPS 2022 (`arXiv:2202.05262`) | Rank-1 MLP locate-and-edit anchor |
| 4 | Meng et al. (2023) | Mass-Editing Memory in a Transformer (`MEMIT`) | ICLR 2023 (`arXiv:2210.07229`) | Multi-layer batched MLP editing anchor |
| 5 | Huang et al. (2023) | Transformer-Patcher: One Mistake worth One Neuron (`T-Patcher`) | ICLR 2023 (`arXiv:2301.09785`) | Sequential editing by appending trainable FFN neurons |
| 6 | Hartvigsen et al. (2023) | Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors (`GRACE`) | NeurIPS 2023, Vol. 36, pp. 47934-47959 (`arXiv:2211.11031`) | Primary direct competitor to Lever 3b (codebook + $\epsilon$-ball deferral) |
| 7 | Zhong et al. (2023) | MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions | EMNLP 2023 (`arXiv:2305.14795`) | Multi-hop portability critique of model editing |
| 8 | Cohen et al. (2024) | Evaluating the Ripple Effects of Knowledge Editing in Language Models (`RippleEdits`) | TACL 2024, Vol. 12 (`arXiv:2307.12976`) | Logical consistency, aliasing, and portability gaps |
| 9 | Yu et al. (2024) | MELO: Enhancing Model Editing with Neuron-Indexed Dynamic LoRA | AAAI 2024 (`arXiv:2312.11795`) | Neuron-indexed vector-DB routed dynamic LoRA competitor |
| 10 | Gu et al. (2024) | Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue (`RECT`) | EMNLP 2024 (`arXiv:2401.04700`) | General-ability erosion (`GSM8K`, NLI, QA) under editing |
| 11 | Gupta et al. (2024) | Model Editing at Scale Leads to Gradual and Catastrophic Forgetting | Findings of ACL 2024 (`arXiv:2401.07453`) | Two-phase gradual-to-abrupt sequential collapse thresholds |
| 12 | Yang et al. (2024) | The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse | Findings of ACL 2024 (`arXiv:2402.09656`) | Few-edit `PPL > 10^6` collapse and `ME-PPL` metric |
| 13 | Chen et al. (2024) | Lifelong Knowledge Editing for LLMs with Retrieval-Augmented Continuous Prompt Learning (`RECIPE`) | EMNLP 2024 (`arXiv:2405.03279`) | Retrieval-routed continuous prompt lifelong editor |
| 14 | Wang et al. (2024) | WISE: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models | NeurIPS 2024, Vol. 37, pp. 53764-53797 (`arXiv:2405.14768`) | Primary competitor: Impossible Triangle, Main/Side memory + router |
| 15 | Deng et al. (2025) | Everything is Editable: Extend Knowledge Editing to Unstructured Data in Large Language Models (`UnKE`) | ICLR 2025 (`arXiv:2405.15349`) | Unstructured long-form knowledge editing extension |
| 16 | Fang et al. (2025) | AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models | ICLR 2025 (`arXiv:2410.02355`) | Null-space projected sequential MLP editing |
| 17 | Gupta et al. (2025) | Lifelong Knowledge Editing requires Better Regularization (`ENCORE`) | arXiv (`arXiv:2502.01636`) | Norm-growth ("importance hacking") diagnosis up to 10k edits |
| 18 | Jiang et al. (2025) | AnyEdit: Edit Any Knowledge Encoded in Language Models | ICML 2025 (`arXiv:2502.05628`) | Autoregressive chunked editing overcoming single-token barrier |
| 19 | Wang et al. (2025a) | MicroEdit: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing | EMNLP 2025 (`10.18653/v1/2025.emnlp-main.1719`) | Closest SAE-assisted lifelong editor (backbone neuron localization) |
| 20 | Gu et al. (2026) | UltraEdit: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models | TMLR 2026 (`arXiv:2505.14679`) | Lifelong feature normalization and `UltraEditBench` scaling |
| 21 | Suresh & Hariharan (2026) | Reproducibility Study of "AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models" | arXiv (`arXiv:2606.26783`) | Proves boundedness of AlphaEdit over 2k-10k edits (`BoolQ`, `XSTest`) |
| 22 | Liu et al. (2026a) | AlphaEdit+: Model Editing in the Presence of Conflicting and Inconsistent Knowledge | Findings of ACL 2026 | Conflicting-fact brittleness under strict null-space projection |
| 23 | Che et al. (2026) | Decoupled Knowledge Retrieval and Compact Memory Enable Reliable Lifelong Model Editing (`BiSpace`) | arXiv (`arXiv:2611.25861`) | Decoupled external semantic router + compact sparse internal writes |
| 24 | Liu et al. (2026b) | Rethinking Sequential Locate-Then-Edit: Optimality and Stability | arXiv (`arXiv:2611.33692`) | Finite-precision recursive error propagation in sequential locate-and-edit |

### B. SAE Dark Matter, Reconstruction Residuals, and Steering Fluency Limits (27 Papers)

| # | Citation | Title | Venue / Identifier | Role in Paper 4 |
| :-: | :--- | :--- | :--- | :--- |
| 25 | Templeton et al. (2024) | Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet | Anthropic Transformer Circuits (2024) | Causal SAE feature clamping and off-topic spillover |
| 26 | Gao et al. (2024) | Scaling and Evaluating Sparse Autoencoders | arXiv (`arXiv:2406.04093`) | TopK SAE scaling laws and reconstruction-sparsity frontier |
| 27 | Scalena et al. (2024) | Multi-property Steering of Large Language Models with Dynamic Activation Composition (`DAC`) | BlackboxNLP 2024 (`arXiv:2406.17563`) | Generation-step decay schedule preventing fluency collapse |
| 28 | Rajamanoharan et al. (2024) | Jumping Ahead: Improving Reconstruction Fidelity with JumpReLU Sparse Autoencoders | arXiv (`arXiv:2407.14435`) | JumpReLU architecture powering Gemma Scope 1 and 2 |
| 29 | Tan et al. (2024) | Analyzing the Generalization and Reliability of Steering Vectors | NeurIPS 2024 (`arXiv:2407.12404`) | Anti-steerability reversals and OOD paraphrase fragility |
| 30 | Lieberum et al. (2024) | Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2 | arXiv (`arXiv:2408.05147`) | Gemma-2-2B open SAE suite |
| 31 | Lee et al. (2025) | Programming Refusal with Conditional Activation Steering (`CAST`) | ICLR 2025 (`arXiv:2409.05907`) | Cosine condition-vector gated activation steering |
| 32 | Engels et al. (2024) | Decomposing The Dark Matter of Sparse Autoencoders | TMLR 2024 (`arXiv:2410.14670`) | Core SAE dark-matter decomposition (>90% linear, irreducible nonlinear CE cost) |
| 33 | Farrell et al. (2024) | Applying Sparse Autoencoders to Unlearn Knowledge in Language Models | arXiv (`arXiv:2410.19278`) | SAE unlearning requires negative feature scaling |
| 34 | Muhamed et al. (2025) | Decoding Dark Matter: Specialized Sparse Autoencoders for Interpreting Rare Concepts in Foundation Models (`SSAE`) | Findings of NAACL 2025 (`arXiv:2411.00743`) | Tail dark-matter concepts missed by general-purpose SAEs |
| 35 | Chalnev et al. (2024) | Improving Steering Vectors by Targeting Sparse Autoencoder Features (`SAE-TS`) | arXiv (`arXiv:2411.02193`) | Off-target SAE superposition side effects hurting coherence |
| 36 | Mayne et al. (2024) | Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors? | NeurIPS MINT 2024 (`arXiv:2411.08790`) | Non-negative SAE encoder blindness to signed steering projections |
| 37 | Wu et al. (2025a) | AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders | ICML 2025 (`arXiv:2501.17148`) | Static SAE clamping (`0.15-0.18`) vs. LoReFT (`0.70-0.72`) |
| 38 | Karvonen et al. (2025) | SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability | ICML 2025 (`arXiv:2503.09532`) | Eight-metric evaluation across 200+ SAEs; proxy-vs.-downstream gap |
| 39 | Bussmann et al. (2025) | Learning Multi-Level Features with Matryoshka Sparse Autoencoders | ICML 2025 (`arXiv:2503.17547`) | Multi-scale nested SAEs reducing splitting/absorption (`Gemma-2-2B` 32k) |
| 40 | Arad et al. (2025) | SAEs Are Good for Steering, If You Select the Right Features | EMNLP 2025 (`arXiv:2505.20063`) | Input-score vs. causal output-score SAE feature selection (`2-3x` gain) |
| 41 | Wang et al. (2025b) | Model Unlearning via Sparse Autoencoder Subspace Guided Projections (`SSPU`) | arXiv (`arXiv:2505.24428`) | QR-projected SAE subspace weight updates for unlearning |
| 42 | Xie (2025) | A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering | arXiv (`arXiv:2510.01246`) | Constant-strength steering repetition loops + token-wise decay fix |
| 43 | Vogels et al. (2025) | In-Distribution Steering: Balancing Control and Coherence in Language Model Generation (`IDS`) | arXiv (`arXiv:2510.13285`) | Mahalanobis in-distribution capping to prevent repetition collapse |
| 44 | McDougall et al. (2025) | Gemma Scope 2: Helping the AI Safety Community Deepen Understanding of Complex Language Model Behavior | Google DeepMind Technical Report (Dec 2025) | Gemma-3-1B JumpReLU SAE dictionaries (`L13`, `L17`, `L22`) |
| 45 | Flovik (2025) | SALVE: Sparse Autoencoder-Latent Vector Editing for Mechanistic Control of Neural Networks | arXiv (`arXiv:2512.15938`) | SAE-basis discovery and control pipeline (ResNet/ViT) |
| 46 | Wang et al. (2025c) | Interpretable Safety Alignment via SAE-Constructed Low-Rank Subspace Adaptation (`SAILS`) | arXiv (`arXiv:2512.23260`) | Monosemantic SAE subspace removes polysemantic LoRA error floor |
| 47 | Dang & Ngo (2026) | Selective Steering: Norm-Preserving Control Through Discriminative Layer Selection | Findings of ACL 2026 (`arXiv:2601.19375`) | Norm-preserving discriminative layer steering for <7B stability |
| 48 | Barin-Pacela et al. (2026) | Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation | UAI 2026, PMLR Vol. 337 (`arXiv:2603.28744`) | Dictionary-learning misalignment drives OOD compositional SAE failure |
| 49 | Wurgaft et al. (2026) | Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior | arXiv (`arXiv:2605.05115`) | Scaled isometry and off-manifold chord failure under large edits |
| 50 | Aparin & Gaintseva (2026) | A Geometric Account of Activation Steering through Angle-Norm Decomposition | arXiv (`arXiv:2606.06735`) | Angle encodes concept; controlled radial norm expansion avoids PPL spikes |
| 51 | Morise (2026) | Information-Theoretic Design of Sparse Autoencoder-Based Steering | arXiv (`arXiv:2611.01378`) | JSD-based fluency regularization for SAE steering |

### C. Continual Sparse PEFT, Representation Finetuning, Modularity, and Dennis Papers 1 to 3 (25 Papers)

| # | Citation | Title | Venue / Identifier | Role in Paper 4 |
| :-: | :--- | :--- | :--- | :--- |
| 52 | Stanley & Miikkulainen (2002) | Evolving Neural Networks through Augmenting Topologies (`NEAT`) | *Evolutionary Computation* 10(2): 99-127 | Foundational sparse complexifying topology evolution |
| 53 | Clune et al. (2013) | The Evolutionary Origins of Modularity | *Proc. Royal Society B* 280(1755): 20122863 | Connection-cost origin of modular sparse circuits |
| 54 | Ellefsen et al. (2015) | Neural Modularity Helps Organisms Evolve to Learn New Skills without Forgetting Old Skills | *PLOS Computational Biology* 11(4): e1004128 | Modularity isolates plasticity against catastrophic forgetting |
| 55 | Ashley et al. (2021) | Does the Adam Optimizer Exacerbate Catastrophic Forgetting? | arXiv (`arXiv:2102.07686`) | Adam second-moment continual forgetting vs. vanilla SGD |
| 56 | Hu et al. (2022) | LoRA: Low-Rank Adaptation of Large Language Models | ICLR 2022 (`arXiv:2106.09685`) | Foundational weight-space PEFT baseline |
| 57 | Wang et al. (2023) | Orthogonal Subspace Learning for Language Model Continual Learning (`O-LoRA`) | Findings of EMNLP 2023 (`arXiv:2310.14152`) | Primary continual PEFT baseline ($\mathcal{O}(N)$ orthogonal LoRA) |
| 58 | Liang & Li (2024) | InfLoRA: Interference-Free Low-Rank Adaptation for Continual Learning | CVPR 2024 (`arXiv:2404.00228`) | Interference-free subspace LoRA reparameterization |
| 59 | Wu et al. (2024) | ReFT: Representation Finetuning for Language Models (`LoReFT`) | NeurIPS 2024 (`arXiv:2404.03592`) | Primary dense residual-stream intervention baseline |
| 60 | Biderman et al. (2024) | LoRA Learns Less and Forgets Less | TMLR 2024 (`arXiv:2405.09673`) | Rank discrepancy and single-task OOD forgetting trade-off |
| 61 | Dohare et al. (2024) | Loss of Plasticity in Deep Continual Learning | *Nature* (2024) | Progressive plasticity loss under continual gradient descent |
| 62 | Yang et al. (2025) | Is Parameter Collision Hindering Continual Learning in LLMs? (`N-LoRA`) | COLING 2025, pp. 4243-4259 (`arXiv:2410.10179`) | Sparse non-colliding parameter subspaces vs. pure orthogonality |
| 63 | Shuttleworth et al. (2024) | LoRA vs Full Fine-tuning: An Illusion of Equivalence | arXiv (`arXiv:2410.21228`) | Sequential LoRA intruder-dimension accumulation |
| 64 | Wu et al. (2025b) | SD-LoRA: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning | ICLR 2025 (`arXiv:2501.13198`) | Magnitude/direction decoupled rehearsal-free continual LoRA |
| 65 | Kumar et al. (2025) | Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis | arXiv (`arXiv:2505.11581`) | FER (SGD) vs. UFR (evolutionary) representation dichotomy |
| 66 | Lin et al. (2025) | Continual Learning via Sparse Memory Finetuning (`SMF`) | arXiv (`arXiv:2510.15103`) | Activation-localized sparse updates cut forgetting from 89%/71% to 11% |
| 67 | Qiao & Mahdavi (2026) | Merge before Forget: A Single LoRA Continual Learning via Continual Merging (`MbF`) | ICLR 2026 (`arXiv:2512.23017`) | $\mathcal{O}(1)$ single-adapter continual LoRA via asymmetric merging |
| 68 | Shai et al. (2026) | Transformers Learn Factored Representations | ICML 2026, PMLR Vol. 306, pp. 109734-109764 (`arXiv:2602.02385`) | Pretrained residual streams factor independent variables into orthogonal subspaces |
| 69 | Luo et al. (2026) | Representation Finetuning for Continual Learning (`CoRe`) | arXiv (`arXiv:2603.11201`) | Continual ReFT baseline in dense low-rank residual subspaces |
| 70 | Zhang et al. (2026) | SAE-FD: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models | arXiv (`arXiv:2605.25525`) | Pretrained SAE basis as continual feature-distillation regularizer |
| 71 | Chen et al. (2026) | Janus-LoRA: A Balanced Low-Rank Adaptation for Continual Learning | ICML 2026 (`arXiv:2605.28495`) | Intra-LoRA factor misalignment and subspace encroachment |
| 72 | Liu et al. (2026c) | CoDe-LoRA: Mitigating the Orthogonality Dilemma in Continual Learning of LLMs via Knowledge Consolidation and Decoupling | EMNLP 2026 (`arXiv:2610.08312`) | Formalizes Orthogonality Dilemma on overlapping tasks |
| 73 | Lehman & Stanley (2026) | Unified Factored Representations Resist Catastrophic Forgetting | arXiv (`arXiv:2611.11020`) | Representational Forgetting Hypothesis (`UFR+X`, compatible vs. `Skull (X)`) |
| 74 | Dennis (2026a) | Expected Free Energy Picbreeder: Automated Open-Ended Visual Evolution and Emergent Unified Representations | Companion Manuscript (Paper 1) | Visual EFE-BALD UFR evolution foundation |
| 75 | Dennis (2026b) | LLM Latent-Space Picbreeder: Evolving Unified Factored Representations Inside Frozen Language Model Concept Spaces | Companion Manuscript (Paper 2) | Offline LLM SAE concept-manifold UFR evolution |
| 76 | Dennis (2026c) | Evolutionary Sparse-DAG Adapter Grafting into Frozen Language Models: On-Manifold Geometry, Continual Forgetting, and the Plasticity-Stability Frontier | Companion Manuscript (Paper 3) | Live residual-stream UFR grafting (`25.5%` fixed-span ceiling anchor) |

## 6. Ready-to-Use BibTeX Metadata for Paper 4

All 76 verified citations below are formatted consistently with the Paper 3 bibliography (`manuscripts/ufr_adapter_grafting/references.bib`) for direct inclusion in Paper 4.

```bibtex
% ============================================================================
% Paper 4 Verified Primary Bibliography (76 Entries, 2002-2026)
% ============================================================================

% === A. Trigger-Gated, Memory-Based, and Sequential Model Editing (24) ===

@inproceedings{mitchell2022mend,
  author    = {Mitchell, Eric and Lin, Charles and Bosselut, Antoine and Finn, Chelsea and Manning, Christopher D.},
  title     = {Fast Model Editing at Scale},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2022},
  note      = {arXiv:2110.11309}
}

@inproceedings{mitchell2022serac,
  author    = {Mitchell, Eric and Lin, Charles and Bosselut, Antoine and Manning, Christopher D. and Finn, Chelsea},
  title     = {Memory-Based Model Editing at Scale},
  booktitle = {Proceedings of the 39th International Conference on Machine Learning (ICML)},
  year      = {2022},
  note      = {arXiv:2206.06520}
}

@inproceedings{meng2022rome,
  author    = {Meng, Kevin and Bau, David and Andonian, Alex and Belinkov, Yonatan},
  title     = {Locating and Editing Factual Associations in {GPT}},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {35},
  year      = {2022},
  note      = {arXiv:2202.05262}
}

@inproceedings{meng2023memit,
  author    = {Meng, Kevin and Sharma, Arnab Sen and Andonian, Alex and Belinkov, Yonatan and Bau, David},
  title     = {Mass-Editing Memory in a Transformer},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2023},
  note      = {arXiv:2210.07229}
}

@inproceedings{huang2023tpatcher,
  author    = {Huang, Zeyu and Shen, Yikang and Zhang, Xiaofeng and Zhou, Jie and Rong, Wenge and Xiong, Zhang},
  title     = {{Transformer-Patcher}: One Mistake worth One Neuron},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2023},
  note      = {arXiv:2301.09785}
}

@inproceedings{hartvigsen2023grace,
  author    = {Hartvigsen, Thomas and Sankaranarayanan, Swami and Palangi, Hamid and Kim, Yoon and Ghassemi, Marzyeh},
  title     = {Aging with {GRACE}: Lifelong Model Editing with Discrete Key-Value Adaptors},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {36},
  pages     = {47934--47959},
  year      = {2023},
  note      = {arXiv:2211.11031}
}

@inproceedings{zhong2023mquake,
  author    = {Zhong, Zexuan and Wu, Zhengxuan and Manning, Christopher D. and Potts, Christopher and Chen, Danqi},
  title     = {{MQuAKE}: Assessing Knowledge Editing in Language Models via Multi-Hop Questions},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2023},
  note      = {arXiv:2305.14795}
}

@article{cohen2024rippleedits,
  author  = {Cohen, Roi and Biran, Eden and Yoran, Ori and Globerson, Amir and Geva, Mor},
  title   = {Evaluating the Ripple Effects of Knowledge Editing in Language Models},
  journal = {Transactions of the Association for Computational Linguistics (TACL)},
  volume  = {12},
  year    = {2024},
  note    = {arXiv:2307.12976}
}

@inproceedings{yu2024melo,
  author    = {Yu, Lang and Chen, Qin and Zhou, Jie and He, Liang},
  title     = {{MELO}: Enhancing Model Editing with Neuron-Indexed Dynamic {LoRA}},
  booktitle = {Proceedings of the AAAI Conference on Artificial Intelligence (AAAI)},
  year      = {2024},
  note      = {arXiv:2312.11795}
}

@inproceedings{gu2024harm,
  author    = {Gu, Jia-Chen and Xu, Hao-Xiang and Ma, Jun-Yu and Lu, Pan and Ling, Zhen-Hua and Chang, Kai-Wei and Peng, Nanyun},
  title     = {Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2024},
  note      = {arXiv:2401.04700}
}

@inproceedings{gupta2024forgetting,
  author    = {Gupta, Akshat and Rao, Anurag G. and Anumanchipalli, Gopala K.},
  title     = {Model Editing at Scale Leads to Gradual and Catastrophic Forgetting},
  booktitle = {Findings of the Association for Computational Linguistics (ACL)},
  year      = {2024},
  note      = {arXiv:2401.07453}
}

@inproceedings{yang2024butterfly,
  author    = {Yang, Wanli and Sun, Fei and Ma, Xinyu and Liu, Xun and Yin, Dawei and Cheng, Xueqi},
  title     = {The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse},
  booktitle = {Findings of the Association for Computational Linguistics (ACL)},
  year      = {2024},
  note      = {arXiv:2402.09656}
}

@inproceedings{chen2024recipe,
  author    = {Chen, Qizhou and Zhang, Taolin and He, Xiaofeng and Li, Dongyang and Wang, Chengyu and Huang, Longtao and Xue, Hui},
  title     = {Lifelong Knowledge Editing for {LLMs} with Retrieval-Augmented Continuous Prompt Learning},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2024},
  note      = {arXiv:2405.03279}
}

@inproceedings{wang2024wise,
  author    = {Wang, Peng and Li, Zexi and Zhang, Ningyu and Xu, Ziwen and Yao, Yunzhi and Jiang, Yong and Xie, Pengjun and Huang, Fei and Chen, Huajun},
  title     = {{WISE}: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {37},
  pages     = {53764--53797},
  year      = {2024},
  note      = {arXiv:2405.14768}
}

@inproceedings{deng2025unke,
  author    = {Deng, Jingcheng and Wei, Zihao and Pang, Liang and Ding, Hanxing and Shen, Huawei and Cheng, Xueqi},
  title     = {Everything is Editable: Extend Knowledge Editing to Unstructured Data in Large Language Models},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  note      = {arXiv:2405.15349}
}

@inproceedings{fang2025alphaedit,
  author    = {Fang, Junfeng and Jiang, Houcheng and Wang, Kun and Ma, Yunshan and Shi, Jie and Wang, Xiang and He, Xiangnan and Chua, Tat-Seng},
  title     = {{AlphaEdit}: Null-Space Constrained Knowledge Editing for Language Models},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  note      = {arXiv:2410.02355}
}

@article{gupta2025encore,
  author  = {Gupta, Akshat and Prateepamornkul, Phudish and Lu, Maojia and Alaa, Ahmed and Hartvigsen, Thomas and Anumanchipalli, Gopala},
  title   = {Lifelong Knowledge Editing requires Better Regularization},
  journal = {arXiv preprint arXiv:2502.01636},
  year    = {2025}
}

@inproceedings{jiang2025anyedit,
  author    = {Jiang, Houcheng and Fang, Junfeng and Zhang, Ningyu and Wan, Mingyang and Ma, Guojun and Wang, Xiang and He, Xiangnan and Chua, Tat-Seng},
  title     = {{AnyEdit}: Edit Any Knowledge Encoded in Language Models},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  note      = {arXiv:2502.05628}
}

@inproceedings{wang2025microedit,
  author    = {Wang, Shiqi and Wang, Qi and Niu, Runliang and Kong, He and Chang, Yi},
  title     = {{MicroEdit}: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2025},
  doi       = {10.18653/v1/2025.emnlp-main.1719}
}

@article{gu2026ultraedit,
  author  = {Gu, Xiaojie and Huang, Ziying and Gu, Jia-Chen and Zhang, Kai},
  title   = {{UltraEdit}: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models},
  journal = {Transactions on Machine Learning Research},
  year    = {2026},
  note    = {arXiv:2505.14679}
}

@article{suresh2026alphaedit,
  author  = {Suresh, A. K. and Hariharan, A.},
  title   = {Reproducibility Study of ``{AlphaEdit}: Null-Space Constrained Knowledge Editing for Language Models''},
  journal = {arXiv preprint arXiv:2606.26783},
  year    = {2026}
}

@inproceedings{liu2026alphaeditplus,
  author    = {Liu, Q. and Zhang, J. and Wu, O. and Ng, M. and Du, Y.},
  title     = {{AlphaEdit+}: Model Editing in the Presence of Conflicting and Inconsistent Knowledge},
  booktitle = {Findings of the Association for Computational Linguistics (ACL)},
  year      = {2026}
}

@article{che2026bispace,
  author  = {Che, Yue and Wang, Jingze and Chen, Guoyi and Wu, Yujie and Ran, Xuming and Xu, Mingkun},
  title   = {Decoupled Knowledge Retrieval and Compact Memory Enable Reliable Lifelong Model Editing},
  journal = {arXiv preprint arXiv:2611.25861},
  year    = {2026}
}

@article{liu2026rethinking,
  author  = {Liu, Bingqing and Liu, Wei and Deng, Zhiying and Wang, Jun and Li, Yuhua and Li, Ruixuan},
  title   = {Rethinking Sequential Locate-Then-Edit: Optimality and Stability},
  journal = {arXiv preprint arXiv:2611.33692},
  year    = {2026}
}

% === B. SAE Dark Matter, Reconstruction Residuals, and Steering Limits (27) ===

@article{templeton2024scaling,
  author  = {Templeton, Adly and Conerly, Tom and Marcus, Jonathan and Lindsey, Jack and Bricken, Trenton and Chen, Brian and others},
  title   = {Scaling Monosemanticity: Extracting Interpretable Features from {Claude} 3 Sonnet},
  journal = {Transformer Circuits Thread},
  year    = {2024}
}

@article{gao2024scaling,
  author  = {Gao, Leo and Dupr{\'e} la Tour, Tom and Tillman, Henk and Goh, Gabriel and Troll, Rajan and Radford, Alec and Sutskever, Ilya and Leike, Jan and Wu, Jeffrey},
  title   = {Scaling and Evaluating Sparse Autoencoders},
  journal = {arXiv preprint arXiv:2406.04093},
  year    = {2024}
}

@inproceedings{scalena2024dac,
  author    = {Scalena, Daniel and Sarti, Gabriele and Nissim, Malvina},
  title     = {Multi-property Steering of Large Language Models with Dynamic Activation Composition},
  booktitle = {Proceedings of the 7th BlackboxNLP Workshop},
  year      = {2024},
  note      = {arXiv:2406.17563}
}

@article{rajamanoharan2024jumprelu,
  author  = {Rajamanoharan, Senthooran and Lieberum, Tom and Sonnerat, Nicolas and Conmy, Arthur and Varma, Vikrant and Kram{\'a}r, J{\'a}nos and Nanda, Neel},
  title   = {Jumping Ahead: Improving Reconstruction Fidelity with {JumpReLU} Sparse Autoencoders},
  journal = {arXiv preprint arXiv:2407.14435},
  year    = {2024}
}

@inproceedings{tan2024reliability,
  author    = {Tan, Daniel and Chanin, David and Lynch, Aengus and Paige, Brooks and Kanoulas, Dimitrios and Garriga-Alonso, Adri{\`a} and Kirk, Robert},
  title     = {Analyzing the Generalization and Reliability of Steering Vectors},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {37},
  year      = {2024},
  note      = {arXiv:2407.12404}
}

@article{lieberum2024gemmascope,
  author  = {Lieberum, Tom and Rajamanoharan, Senthooran and Conmy, Arthur and Smith, Lewis and Sonnerat, Nicolas and Varma, Vikrant and Kram{\'a}r, J{\'a}nos and Dragan, Anca and Shah, Rohin and Nanda, Neel},
  title   = {{Gemma Scope}: Open Sparse Autoencoders Everywhere All At Once on {Gemma 2}},
  journal = {arXiv preprint arXiv:2408.05147},
  year    = {2024}
}

@inproceedings{lee2025cast,
  author    = {Lee, Bruce W. and Padhi, Inkit and Ramamurthy, Karthikeyan Natesan and Miehling, Erik and Dognin, Pierre L. and Nagireddy, Manish and Dhurandhar, Amit},
  title     = {Programming Refusal with Conditional Activation Steering},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  note      = {arXiv:2409.05907}
}

@article{engels2024darkmatter,
  author  = {Engels, Joshua and Smith, Logan Riggs and Tegmark, Max},
  title   = {Decomposing The Dark Matter of Sparse Autoencoders},
  journal = {Transactions on Machine Learning Research},
  year    = {2024},
  note    = {arXiv:2410.14670}
}

@article{farrell2024unlearn,
  author  = {Farrell, Eoin and Lau, Yeu-Tong and Conmy, Arthur},
  title   = {Applying Sparse Autoencoders to Unlearn Knowledge in Language Models},
  journal = {arXiv preprint arXiv:2410.19278},
  year    = {2024}
}

@inproceedings{muhamed2025decoding,
  author    = {Muhamed, Aashiq and Diab, Mona and Smith, Virginia},
  title     = {Decoding Dark Matter: Specialized Sparse Autoencoders for Interpreting Rare Concepts in Foundation Models},
  booktitle = {Findings of the Association for Computational Linguistics (NAACL)},
  year      = {2025},
  note      = {arXiv:2411.00743}
}

@article{chalnev2024saets,
  author  = {Chalnev, Sviatoslav and Siu, Matthew and Conmy, Arthur},
  title   = {Improving Steering Vectors by Targeting Sparse Autoencoder Features},
  journal = {arXiv preprint arXiv:2411.02193},
  year    = {2024}
}

@inproceedings{mayne2024sae,
  author    = {Mayne, Harry and Yang, Yushi and Mahdi, Adam},
  title     = {Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors?},
  booktitle = {NeurIPS Workshop on Mechanistic Interpretability (MINT)},
  year      = {2024},
  note      = {arXiv:2411.08790}
}

@inproceedings{wu2025axbench,
  author    = {Wu, Zhengxuan and Arora, Aryaman and Geiger, Atticus and Wang, Zheng and Huang, Jing and Jurafsky, Dan and Manning, Christopher D. and Potts, Christopher},
  title     = {{AxBench}: Steering {LLMs}? Even Simple Baselines Outperform Sparse Autoencoders},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  note      = {arXiv:2501.17148}
}

@inproceedings{karvonen2025saebench,
  author    = {Karvonen, Adam and Rager, Can and Lin, Johnny and Tigges, Curt and Bloom, Joseph and Chanin, David and Lau, Yeu-Tong and Farrell, Eoin and McDougall, Callum and Ayonrinde, Kola and Till, Demian and Wearden, Matthew and Conmy, Arthur and Marks, Samuel and Nanda, Neel},
  title     = {{SAEBench}: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  note      = {arXiv:2503.09532}
}

@inproceedings{bussmann2025matryoshka,
  author    = {Bussmann, Bart and Nabeshima, Noa and Karvonen, Adam and Nanda, Neel},
  title     = {Learning Multi-Level Features with {Matryoshka} Sparse Autoencoders},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  note      = {arXiv:2503.17547}
}

@inproceedings{arad2025output,
  author    = {Arad, Dana and Mueller, Aaron and Belinkov, Yonatan},
  title     = {{SAEs} Are Good for Steering, If You Select the Right Features},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2025},
  note      = {arXiv:2505.20063}
}

@article{wang2025sspu,
  author  = {Wang, Xu and Li, Zihao and Wang, Benyou and Hu, Yan and Zou, Difan},
  title   = {Model Unlearning via Sparse Autoencoder Subspace Guided Projections},
  journal = {arXiv preprint arXiv:2505.24428},
  year    = {2025}
}

@article{xie2025comparative,
  author  = {Xie, Jiaqing},
  title   = {A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering},
  journal = {arXiv preprint arXiv:2510.01246},
  year    = {2025}
}

@article{vogels2025ids,
  author  = {Vogels, A. and Wong, B. and Choho, Y. and Blangero, A. and Bhan, M.},
  title   = {In-Distribution Steering: Balancing Control and Coherence in Language Model Generation},
  journal = {arXiv preprint arXiv:2510.13285},
  year    = {2025}
}

@misc{mcdougall2025gemmascope2,
  author       = {McDougall, Callum and Conmy, Arthur and Kram{\'a}r, J{\'a}nos and Lieberum, Tom and Rajamanoharan, Senthooran and Nanda, Neel},
  title        = {{Gemma Scope 2}: Helping the {AI} Safety Community Deepen Understanding of Complex Language Model Behavior},
  howpublished = {Google DeepMind Technical Report},
  year         = {2025}
}

@article{flovik2025salve,
  author  = {Flovik, Vegard},
  title   = {{SALVE}: Sparse Autoencoder-Latent Vector Editing for Mechanistic Control of Neural Networks},
  journal = {arXiv preprint arXiv:2512.15938},
  year    = {2025}
}

@article{wang2025sails,
  author  = {Wang, D. and Ma, Q. and Shang, Y. and Lu, Z. and Xu, Z. and Ning, L. and Wu, H. and He, Z.},
  title   = {Interpretable Safety Alignment via {SAE}-Constructed Low-Rank Subspace Adaptation},
  journal = {arXiv preprint arXiv:2512.23260},
  year    = {2025}
}

@inproceedings{dang2026selective,
  author    = {Dang, Q.-A. and Ngo, C.},
  title     = {Selective Steering: Norm-Preserving Control Through Discriminative Layer Selection},
  booktitle = {Findings of the Association for Computational Linguistics (ACL)},
  year      = {2026},
  note      = {arXiv:2601.19375}
}

@inproceedings{barinpacela2026stop,
  author    = {Barin-Pacela, Vit{\'o}ria and Joshi, Shruti and Camacho, Isabela and Lacoste-Julien, Simon and Klindt, David},
  title     = {Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation},
  booktitle = {Proceedings of the 42nd Conference on Uncertainty in Artificial Intelligence (UAI)},
  series    = {PMLR},
  volume    = {337},
  year      = {2026},
  note      = {arXiv:2603.28744}
}

@article{wurgaft2026manifold,
  author  = {Wurgaft, Daniel and Rager, Can and Kowal, Matthew and Shyam, V. and Feucht, Sheridan and Bhalla, Usha and others},
  title   = {Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior},
  journal = {arXiv preprint arXiv:2605.05115},
  year    = {2026}
}

@article{aparin2026anglenorm,
  author  = {Aparin, Gleb and Gaintseva, Tatiana},
  title   = {A Geometric Account of Activation Steering through Angle-Norm Decomposition},
  journal = {arXiv preprint arXiv:2606.06735},
  year    = {2026}
}

@article{morise2026info,
  author  = {Morise, Hirofumi},
  title   = {Information-Theoretic Design of Sparse Autoencoder-Based Steering},
  journal = {arXiv preprint arXiv:2611.01378},
  year    = {2026}
}

% === C. Continual Sparse PEFT, Modularity, and Dennis Papers 1-3 (25) ===

@article{stanley2002neat,
  author  = {Stanley, Kenneth O. and Miikkulainen, Risto},
  title   = {Evolving Neural Networks through Augmenting Topologies},
  journal = {Evolutionary Computation},
  volume  = {10},
  number  = {2},
  pages   = {99--127},
  year    = {2002},
  doi     = {10.1162/106365602320169811}
}

@article{clune2013modularity,
  author  = {Clune, Jeff and Mouret, Jean-Baptiste and Lipson, Hod},
  title   = {The Evolutionary Origins of Modularity},
  journal = {Proceedings of the Royal Society B: Biological Sciences},
  volume  = {280},
  number  = {1755},
  pages   = {20122863},
  year    = {2013}
}

@article{ellefsen2015forgetting,
  author  = {Ellefsen, Kai Olav and Mouret, Jean-Baptiste and Clune, Jeff},
  title   = {Neural Modularity Helps Organisms Evolve to Learn New Skills without Forgetting Old Skills},
  journal = {PLOS Computational Biology},
  volume  = {11},
  number  = {4},
  pages   = {e1004128},
  year    = {2015},
  doi     = {10.1371/journal.pcbi.1004128}
}

@article{ashley2021adam,
  author  = {Ashley, Dylan R. and Ghiassian, Sina and Sutton, Richard S.},
  title   = {Does the {Adam} Optimizer Exacerbate Catastrophic Forgetting?},
  journal = {arXiv preprint arXiv:2102.07686},
  year    = {2021}
}

@inproceedings{hu2022lora,
  author    = {Hu, Edward J. and Shen, Yelong and Wallis, Phillip and Allen-Zhu, Zeyuan and Li, Yuanzhi and Wang, Shean and Wang, Lu and Chen, Weizhu},
  title     = {{LoRA}: Low-Rank Adaptation of Large Language Models},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2022},
  note      = {arXiv:2106.09685}
}

@inproceedings{wang2023olora,
  author    = {Wang, Xiao and Chen, Tianze and Ge, Qiming and Xia, Han and Bao, Rong and Zheng, Rui and Zhang, Qi and Gui, Tao and Huang, Xuanjing},
  title     = {Orthogonal Subspace Learning for Language Model Continual Learning},
  booktitle = {Findings of the Association for Computational Linguistics (EMNLP)},
  year      = {2023},
  note      = {arXiv:2310.14152}
}

@inproceedings{liang2024inflora,
  author    = {Liang, Yan-Shuo and Li, Wu-Jun},
  title     = {{InfLoRA}: Interference-Free Low-Rank Adaptation for Continual Learning},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2024},
  note      = {arXiv:2404.00228}
}

@inproceedings{wu2024reft,
  author    = {Wu, Zhengxuan and Arora, Aryaman and Wang, Zheng and Geiger, Atticus and Jurafsky, Dan and Manning, Christopher D. and Potts, Christopher},
  title     = {{ReFT}: Representation Finetuning for Language Models},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {37},
  year      = {2024},
  note      = {arXiv:2404.03592}
}

@article{biderman2024lora,
  author  = {Biderman, Dan and Portes, Jacob and Ortiz, Jose Javier Gonzalez and Paul, Mansheej and Greengard, Philip and Jennings, Connor and King, Daniel and Havens, Sam and Chiley, Vitaliy and Frankle, Jonathan and Blakeney, Cody and Cunningham, John P.},
  title   = {{LoRA} Learns Less and Forgets Less},
  journal = {Transactions on Machine Learning Research},
  year    = {2024},
  note    = {arXiv:2405.09673}
}

@article{dohare2024plasticity,
  author  = {Dohare, Shibhansh and Hernandez-Garcia, J. Fernando and Lan, Qingfeng and Rahman, Parash and Mahmood, A. Rupam and Sutton, Richard S.},
  title   = {Loss of Plasticity in Deep Continual Learning},
  journal = {Nature},
  year    = {2024}
}

@inproceedings{yang2025nlora,
  author    = {Yang, Shuo and Ning, Kun-Peng and Liu, Yu-Yang and Yao, Jia-Yu and Tian, Yong-Hong and Song, Yi-Bing and Yuan, Li},
  title     = {Is Parameter Collision Hindering Continual Learning in {LLMs}?},
  booktitle = {Proceedings of the 31st International Conference on Computational Linguistics (COLING)},
  pages     = {4243--4259},
  year      = {2025},
  note      = {arXiv:2410.10179}
}

@article{shuttleworth2024intruder,
  author  = {Shuttleworth, Reece and Andreas, Jacob and Torralba, Antonio and Sharma, Pratyusha},
  title   = {{LoRA} vs Full Fine-tuning: An Illusion of Equivalence},
  journal = {arXiv preprint arXiv:2410.21228},
  year    = {2024}
}

@inproceedings{wu2025sdlora,
  author    = {Wu, Y. and Piao, H. and Huang, L.-K. and Wang, R. and Li, W. and Pfister, H. and Meng, D. and Ma, K. and Wei, Y.},
  title     = {{SD-LoRA}: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  note      = {arXiv:2501.13198}
}

@article{kumar2025fer,
  author  = {Kumar, Akarsh and Clune, Jeff and Lehman, Joel and Stanley, Kenneth O.},
  title   = {Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis},
  journal = {arXiv preprint arXiv:2505.11581},
  year    = {2025}
}

@article{lin2025smf,
  author  = {Lin, Jessy and Zettlemoyer, Luke and Ghosh, Gargi and Yih, Wen-tau and Markosyan, Aram and Berges, Vincent-Pierre and O{\u{g}}uz, Barlas},
  title   = {Continual Learning via Sparse Memory Finetuning},
  journal = {arXiv preprint arXiv:2510.15103},
  year    = {2025}
}

@inproceedings{qiao2026mbf,
  author    = {Qiao, F. and Mahdavi, M.},
  title     = {Merge before Forget: A Single {LoRA} Continual Learning via Continual Merging},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2026},
  note      = {arXiv:2512.23017}
}

@inproceedings{shai2026factored,
  author    = {Shai, Adam and Amdahl-Culleton, Lucas and Christensen, Casper L. and Bigelow, Henry R. and Rosas, Fernando E. and Boyd, Alexander B. and Alt, Eric A. and Ray, Kyle J. and Riechers, Paul M.},
  title     = {Transformers Learn Factored Representations},
  booktitle = {Proceedings of the International Conference on Machine Learning (ICML)},
  series    = {PMLR},
  volume    = {306},
  pages     = {109734--109764},
  year      = {2026},
  note      = {arXiv:2602.02385}
}

@article{luo2026core,
  author  = {Luo, H. and Ran, X. and K{\"a}rkk{\"a}inen, T. and Xue, H. and Chen, Z. and Xu, Q. and Cong, F.},
  title   = {Representation Finetuning for Continual Learning},
  journal = {arXiv preprint arXiv:2603.11201},
  year    = {2026}
}

@article{zhang2026saefd,
  author  = {Zhang, Mingxu and Li, Yuhan and Li, Lujundong and Shen, Dazhong and Xiong, Hui and Sun, Ying},
  title   = {{SAE-FD}: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models},
  journal = {arXiv preprint arXiv:2605.25525},
  year    = {2026}
}

@inproceedings{chen2026januslora,
  author    = {Chen, C. and Zeng, P. and Guo, Y. and Gao, L. and Shen, H. and Song, J.},
  title     = {{Janus-LoRA}: A Balanced Low-Rank Adaptation for Continual Learning},
  booktitle = {Proceedings of the International Conference on Machine Learning (ICML)},
  year      = {2026},
  note      = {arXiv:2605.28495}
}

@inproceedings{liu2026codelora,
  author    = {Liu, M. and Fang, Q. and He, Y.},
  title     = {{CoDe-LoRA}: Mitigating the Orthogonality Dilemma in Continual Learning of {LLMs} via Knowledge Consolidation and Decoupling},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2026},
  note      = {arXiv:2610.08312}
}

@article{lehman2026ufr,
  author  = {Lehman, Joel and Stanley, Kenneth O.},
  title   = {Unified Factored Representations Resist Catastrophic Forgetting},
  journal = {arXiv preprint arXiv:2611.11020},
  year    = {2026}
}

@misc{dennis2026visual,
  author       = {Dennis, Robert C.},
  title        = {{Expected Free Energy Picbreeder}: Automated Open-Ended Visual Evolution and Emergent Unified Representations},
  year         = {2026},
  howpublished = {Companion Technical Manuscript}
}

@misc{dennis2026llm,
  author       = {Dennis, Robert C.},
  title        = {{LLM Latent-Space Picbreeder}: Evolving Unified Factored Representations Inside Frozen Language Model Concept Spaces},
  year         = {2026},
  howpublished = {Companion Technical Manuscript}
}

@misc{dennis2026graft,
  author       = {Dennis, Robert C.},
  title        = {Evolutionary Sparse-{DAG} Adapter Grafting into Frozen Language Models: On-Manifold Geometry, Continual Forgetting, and the Plasticity-Stability Frontier},
  year         = {2026},
  howpublished = {Companion Technical Manuscript}
}
```
