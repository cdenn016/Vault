---
type: concept
title: "Bayesian Active Learning by Disagreement (BALD)"
aliases:
  - BALD
  - "Bayesian Active Learning by Disagreement"
tags:
  - cluster/vfe
  - cluster/info-geometry
  - project/transformer
status: draft
created: 2026-12-02
updated: 2026-12-02
---

# Bayesian Active Learning by Disagreement (BALD)

## Definition
**Bayesian Active Learning by Disagreement (BALD)** is an information-theoretic acquisition objective introduced by [[houlsby-2011-bald]] that selects a query $x$ to maximize the conditional [[Mutual information]] $I[\theta; y \mid x, \mathcal{D}]$ between an unseen observation $y$ and the model's latent parameters $\theta$ given observed data $\mathcal{D}$:

$$
\mathrm{BALD}(x) \;=\; I[\theta; y \mid x, \mathcal{D}]
\;=\; \underbrace{H[y \mid x, \mathcal{D}]}_{\text{total predictive entropy}}
\;-\; \underbrace{\mathbb{E}_{\theta \sim p(\theta \mid \mathcal{D})}\!\big[H[y \mid x, \theta]\big]}_{\text{expected aleatoric entropy}}.
$$

## Why it matters here
Directly computing expected parameter-entropy reduction $H[\theta \mid \mathcal{D}] - \mathbb{E}_{y \mid x, \mathcal{D}}[H[\theta \mid y, x, \mathcal{D}]]$ requires integrating entropies in high- or infinite-dimensional parameter space and performing $O(N_x N_y)$ hypothetical posterior updates. By the symmetry of mutual information, BALD moves all [[Entropy]] calculations into the low-dimensional output space $\mathcal{Y}$ and conditions $\theta$ solely on the current dataset $\mathcal{D}$ ($O(1)$ posterior updates) ([[houlsby-2011-bald]]).

Crucially, BALD isolates **epistemic uncertainty** (model disagreement) from **aleatoric uncertainty** (irreducible noise):
- An input $x$ scores high when the marginal prediction $p(y \mid x, \mathcal{D})$ is highly uncertain (large $H[y \mid x, \mathcal{D}]$) *while* individual parameter hypotheses $\theta \sim p(\theta \mid \mathcal{D})$ are confident (small $\mathbb{E}_\theta[H[y \mid x, \theta]]$), meaning different plausible models *disagree* about $y$.
- An input with purely irreducible noise ("noisy TV") has both high marginal entropy and high expected conditional entropy, so the two terms cancel and its BALD score stays low ([[houlsby-2011-bald]], [[burda-2018-rnd]]).

## Details
- **Gaussian Process classification and preference learning:** [[houlsby-2011-bald]] derives analytic / tight closed-form approximations for probit [[Gaussian process]] classification using a Gaussian posterior marginal $f_x \sim \mathcal{N}(\mu_{x,\mathcal{D}}, \sigma^2_{x,\mathcal{D}})$ and extends BALD to binary preference learning via a preference kernel.
- **Deep Ensemble approximation:** When $p(\theta \mid \mathcal{D})$ is approximated by an ensemble of $M$ heteroscedastic neural networks ([[lakshminarayanan-2017-deep-ensembles]]), total predictive uncertainty decomposes into the mean predicted variance (aleatoric) plus the variance of predicted means (epistemic), providing a scalable approximation to BALD in high-dimensional representation spaces (see [[Deep Ensembles]]).
- **Equivalence to Active-Inference parameter information gain:** In [[Expected Free Energy]] (EFE), the **parameter information gain (novelty / active learning)** term $\mathbb{E}_{Q(o, s \mid \pi)}[D_{\mathrm{KL}}[Q(A \mid o, s, \pi) \,\|\, Q(A)]] = I[A; o \mid s, \pi]$ formalized by [[schwartenbeck-2019-curiosity-exploration]] and [[friston-2016-active-inference-learning]] is the active-inference counterpart of BALD. Under flat prior preferences $p(o \mid C)$, minimizing EFE over parameter uncertainty reduces directly to maximizing BALD.

## Sources
- [[houlsby-2011-bald]]
- [[lakshminarayanan-2017-deep-ensembles]]
- [[schwartenbeck-2019-curiosity-exploration]]
- [[friston-2016-active-inference-learning]]

## See also
- [[Expected Free Energy]]
- [[Deep Ensembles]]
- [[Random Network Distillation (RND)]]
- [[Mutual information]]
- [[Entropy]]
- [[Epistemic exploration and open-ended visual evolution]]
