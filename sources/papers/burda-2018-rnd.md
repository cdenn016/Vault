---
type: paper
title: "Exploration by Random Network Distillation"
aliases:
  - "Burda et al. 2018"
  - "Burda 2018 RND"
authors:
  - "Yuri Burda"
  - "Harrison Edwards"
  - "Amos Storkey"
  - "Oleg Klimov"
year: 2018
venue: "International Conference on Learning Representations (ICLR 2019)"
arxiv: "1810.12894"
url: "https://arxiv.org/abs/1810.12894"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# Exploration by Random Network Distillation

> [!info] Citation
> Burda, Y., Edwards, H., Storkey, A., & Klimov, O. (2018). *Exploration by Random Network Distillation*. In *International Conference on Learning Representations (ICLR 2019)*. [arXiv:1810.12894](https://arxiv.org/abs/1810.12894).

[Local PDF](../pdfs/burda-2018-rnd.pdf), 17 pages; retrieved December 2, 2026 (arXiv:1810.12894v1 [cs.LG], 30 Oct 2018). Reading basis: extracted text of the main paper (pp. 1–12) read.

## TL;DR
Burda et al. introduce **Random Network Distillation (RND)**, a scalable exploration bonus for deep reinforcement learning defined as the MSE prediction error $\|\hat{f}(x; \theta) - f(x)\|^2$ of a trained predictor network $\hat{f}$ attempting to match the output of a fixed, randomly initialized target network $f$. Because $f$ is a deterministic function of the current observation inside the predictor's model class, RND eliminates both environment stochasticity ("noisy-TV" aleatoric attractors) and model misspecification as sources of prediction error, enabling strong performance on hard sparse-reward Atari games including Montezuma's Revenge.

## Problem & setting
Exploration bonuses based on forward-dynamics prediction error attract agents toward irreducible environment stochasticity—the "noisy-TV" problem—where prediction error remains permanently high despite repeated visitation. Information-gain or learning-progress bonuses avoid this trap but are expensive to scale to massively parallel RL environments. The authors decompose prediction error into four sources (Section 2.2.1): (1) *amount of training data* (epistemic uncertainty—desirable), (2) *stochasticity* (aleatoric uncertainty—undesirable), (3) *model misspecification*, and (4) *learning dynamics*.

## Method
RND defines two neural networks mapping observations $x \in \mathcal{O}$ to embeddings in $\mathbb{R}^k$:
- A **fixed, randomly initialized target network** $f: \mathcal{O} \to \mathbb{R}^k$.
- A **predictor network** $\hat{f}(\cdot; \theta): \mathcal{O} \to \mathbb{R}^k$ trained by gradient descent on experience collected by the agent to minimize the MSE $\|\hat{f}(x; \theta) - f(x)\|^2$.

The intrinsic exploration bonus at observation $x$ is this distillation MSE. Because $f$ is deterministic and belongs to the same architecture family as $\hat{f}$, factors (2) and (3) vanish, leaving prediction error driven primarily by lack of prior training data near $x$. Section 2.2.2 connects RND to randomized prior functions (Osband et al. 2018): training $\hat{f}$ to cancel a random prior $f_{\theta^*}$ yields an ensemble-like posterior spread whose error reflects epistemic uncertainty. To combine intrinsic and extrinsic rewards cleanly in PPO, the authors introduce a dual value-head architecture allowing separate discount factors and non-episodic intrinsic returns alongside episodic extrinsic returns.

## Key results
On hard-exploration Atari games, RND-PPO without human demonstrations or emulator state achieves better-than-average human performance on Montezuma's Revenge—regularly exploring 22 of 24 rooms on level 1 and occasionally completing level 1—and sets state-of-the-art scores on Venture and Gravitar. Even pure intrinsic RND (zero extrinsic reward) discovers more than half the rooms in Montezuma's Revenge.

## Relevance to this research
RND is a canonical **epistemic-novelty baseline** alongside [[Bayesian Active Learning by Disagreement (BALD)]] ([[houlsby-2011-bald]]) and heteroscedastic [[Deep Ensembles]] ([[lakshminarayanan-2017-deep-ensembles]]). In an automated Picbreeder operating in frozen [[oquab-2023-dinov2]] / [[radford-2021-clip]] embedding space, RND provides an ultra-cheap, single-forward-pass proxy for epistemic novelty that avoids stochastic-dynamics traps, but—unlike BALD/EFE—lacks an explicit probabilistic posterior, does not separate heteroscedastic input/representation ambiguity, and depends on the inductive bias of the random target projection rather than task-relevant generative structure. See [[Random Network Distillation (RND)]] and [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Methods: [[Random Network Distillation (RND)]], [[Deep Ensembles]]
- Concepts: [[Expected Free Energy]], [[Bayesian Active Learning by Disagreement (BALD)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[houlsby-2011-bald]], [[lakshminarayanan-2017-deep-ensembles]], [[schwartenbeck-2019-curiosity-exploration]], [[kumar-2024-asal]]

## BibTeX
```bibtex
@inproceedings{burda2018rnd,
  author    = {Burda, Yuri and Edwards, Harrison and Storkey, Amos and Klimov, Oleg},
  title     = {Exploration by Random Network Distillation},
  booktitle = {International Conference on Learning Representations (ICLR 2019)},
  year      = {2019},
  eprint    = {1810.12894},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}
```
