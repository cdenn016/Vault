---
type: paper
title: "Computational mechanisms of curiosity and goal-directed exploration"
aliases:
  - "Schwartenbeck et al. 2019"
  - "Schwartenbeck 2019 curiosity"
authors:
  - "Philipp Schwartenbeck"
  - "Johannes Passecker"
  - "Tobias U. Hauser"
  - "Thomas H. B. FitzGerald"
  - "Martin Kronbichler"
  - "Karl J. Friston"
year: 2019
venue: "eLife, 8, e41703"
doi: "10.7554/eLife.41703"
url: "https://doi.org/10.7554/eLife.41703"
version: "bioRxiv preprint 10.1101/411272 (posted 7 September 2018, 39 pages). Published in eLife 8:e41703 (2019)."
tags:
  - cluster/vfe
  - project/transformer
  - field/neuroscience
  - field/cs-ml
  - field/statistics
created: 2026-12-02
updated: 2026-12-02
---

# Computational mechanisms of curiosity and goal-directed exploration

> [!info] Citation
> Schwartenbeck, P., Passecker, J., Hauser, T. U., FitzGerald, T. H. B., Kronbichler, M., & Friston, K. J. (2019). *Computational mechanisms of curiosity and goal-directed exploration*. *eLife*, 8, e41703. https://doi.org/10.7554/eLife.41703 (Preprint: bioRxiv `10.1101/411272`).

[Local PDF](../pdfs/schwartenbeck-2019-curiosity-exploration.pdf), 39 pages; retrieved December 2, 2026 (bioRxiv preprint `10.1101/411272`, 7 Sep 2018). Reading basis: extracted text of the theoretical framework and simulation setup (pp. 1–14) read.

## TL;DR
Schwartenbeck et al. dissect how goal-directed curiosity and exploration emerge from minimizing [[Expected Free Energy]] (EFE) in [[Active Inference]], distinguishing two qualitatively different epistemic imperatives: **hidden-state exploration (active inference / salience)**, which drives agents toward unambiguous cues that resolve uncertainty about the current hidden state $s$, and **model-parameter exploration (active learning / novelty)**, which drives agents toward uncertain contingencies that resolve uncertainty about the generative model's parameters $A$ (observation likelihoods).

## Problem & setting
Adaptive agents must trade off exploitation (maximizing utility / preferred outcomes) against exploration (resolving uncertainty), and empirical evidence indicates humans combine random exploration with directed, uncertainty-sensitive exploration. Formally, an agent can face two levels of uncertainty (analogous to unexpected vs. expected uncertainty, or epistemic vs. aleatoric uncertainty): uncertainty about the *current hidden state* given a known model, and uncertainty about the *model parameters* (causal contingencies) themselves.

## Method
In a discrete-time POMDP generative model with likelihood matrix $A$ ($P(o_t \mid s_t, A)$, equipped with Dirichlet concentration priors), policy-dependent transitions $B(u)$, outcome preferences $C$, and policy precision $\gamma$, perception minimizes [[Variational free energy]] $F = D_{\mathrm{KL}}[Q(x) \,\|\, P(x)] - \mathbb{E}_{Q(x)}[\ln P(\tilde{o} \mid x)]$ while policies are selected via $P(\pi) = \sigma(-\gamma G(\pi))$ where $G(\pi) = \sum_\tau G(\pi, \tau)$ is the [[Expected Free Energy]].

When approximate posterior beliefs cover both hidden states $s_\tau$ and likelihood parameters $A$ ($Q(o_\tau, s_\tau, A \mid \pi) = P(o_\tau \mid s_\tau, A) Q(s_\tau \mid \pi) Q(A)$), EFE decomposes into three distinct terms:
1. **Pragmatic (extrinsic) value:** alignment of predicted outcomes with prior preferences $C$.
2. **State information gain (salience / active inference):** expected KL divergence $\mathbb{E}_{Q(o_\tau \mid \pi)}[D_{\mathrm{KL}}[Q(s_\tau \mid o_\tau, \pi) \,\|\, Q(s_\tau \mid \pi)]]$, motivating sampling of unambiguous, diagnostic cues to infer hidden states.
3. **Parameter information gain (novelty / active learning):** expected KL divergence $\mathbb{E}_{Q(o_\tau, s_\tau \mid \pi)}[D_{\mathrm{KL}}[Q(A \mid o_\tau, s_\tau, \pi) \,\|\, Q(A)]]$, motivating sampling of unexplored contingencies to reduce uncertainty over model parameters ("salience is to inference as novelty is to learning").

Random exploration is separately controlled by the policy/action precision hyperparameters ($\beta, \alpha$).

## Key results
Using two-armed bandit simulations comparing safe-low vs. risky-unknown rewards (with optional contextual cues), the authors demonstrate that: (i) parameter information gain drives curiosity-driven *active learning* that initially favors the novel risky option until its reward contingencies are learned, then smoothly transitions to exploitation; (ii) state information gain drives *active inference* that seeks informative context cues before choosing; and (iii) varying prior preference precision and policy precision reproduces distinct individual profiles spanning purely exploitative, random-exploratory, and goal-directed epistemic agents.

## Relevance to this research
Schwartenbeck et al. provide the exact formal bridge between [[Expected Free Energy]] in active inference and [[Bayesian Active Learning by Disagreement (BALD)]] ([[houlsby-2011-bald]]): the **parameter information gain (novelty / active learning)** term in EFE is precisely the expected mutual information $I[A; o \mid \pi]$ between observations and model parameters—which BALD rewrites in output space as marginal predictive entropy minus expected aleatoric entropy. In an EFE-driven automated Picbreeder, when preferences $C$ are flat (pure open-ended exploration), minimizing EFE reduces directly to maximizing parameter information gain over the online Bayesian observer's world model, while adding a peaked preference prior $C$ (e.g., via [[radford-2021-clip]] text alignment) smoothly interpolates into goal-directed discovery. See [[Expected Free Energy]] and [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Concepts: [[Expected Free Energy]], [[Active Inference]], [[Variational free energy]], [[Bayesian Active Learning by Disagreement (BALD)]], [[Mutual information]]
- Methods: [[Free-energy principle active inference]], [[Deep Ensembles]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[friston-2015-active-inference-epistemic-value]], [[friston-2016-active-inference-learning]], [[friston-2017-active-inference-process-theory]], [[smith-2022-active-inference-tutorial]], [[houlsby-2011-bald]], [[millidge-2021-whence-expected-free-energy]]

## BibTeX
```bibtex
@article{schwartenbeck2019curiosity,
  author  = {Schwartenbeck, Philipp and Passecker, Johannes and Hauser, Tobias U. and FitzGerald, Thomas H. B. and Kronbichler, Martin and Friston, Karl J.},
  title   = {Computational mechanisms of curiosity and goal-directed exploration},
  journal = {eLife},
  volume  = {8},
  pages   = {e41703},
  year    = {2019},
  doi     = {10.7554/eLife.41703}
}
```
