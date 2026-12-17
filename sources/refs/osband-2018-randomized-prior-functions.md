---
type: reference
title: "Randomized Prior Functions for Deep Reinforcement Learning"
aliases: ["osband2018randomized"]
authors: ["Ian Osband", "John Aslanides", "Albin Cassirer"]
year: 2018
venue: "Advances in Neural Information Processing Systems 31 (NeurIPS 2018)"
doi: ""
arxiv: "1806.03335"
url: "https://arxiv.org/abs/1806.03335"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Randomized Prior Functions for Deep Reinforcement Learning

> [!info] Citation
> Ian Osband, John Aslanides, Albin Cassirer (2018). *Randomized Prior Functions for Deep Reinforcement Learning*. Advances in Neural Information Processing Systems 31 (NeurIPS 2018). [arXiv](https://arxiv.org/abs/1806.03335)

arXiv abstract page and NeurIPS 2018 proceedings listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Each member of a bootstrapped ensemble is the sum of a trainable network and a fixed, randomly initialized, untrainable prior network, which injects prior uncertainty that does not come from the observed data.

## Problem & setting

Popular uncertainty estimators for deep learning were built for fixed datasets and fit sequential decision problems poorly; bootstrap ensembles in particular have no mechanism for uncertainty that does not come from observed data, which matters for exploration in reinforcement learning.

## Key results

The randomized prior is shown to be efficient with linear representations, with simple illustrations for nonlinear ones, and the authors report that it scales to large problems better than earlier approaches.

## Relevance to this research

Cited in the visual EFE Picbreeder manuscript (efe_picbreeder) among practical neural uncertainty estimators, and as one ingredient of the neural observer it benchmarks against exact kernelized inference: an anchored, heteroscedastic RND ensemble whose members carry randomized prior functions. The randomized prior supplies epistemic variance away from observed data, the quantity that the BALD term of the expected free energy rewards.

## Cross-links

[[burda-2018-rnd]]; [[lakshminarayanan-2017-deep-ensembles]]; [[Random Network Distillation (RND)]]; [[Deep Ensembles]]; [[Bayesian Active Learning by Disagreement (BALD)]].

## BibTeX

```bibtex
@inproceedings{osband2018randomized,
  author        = {Osband, Ian and Aslanides, John and Cassirer, Albin},
  title         = {Randomized Prior Functions for Deep Reinforcement Learning},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume        = {31},
  eprint        = {1806.03335},
  archivePrefix = {arXiv},
  year          = {2018}
}
```
