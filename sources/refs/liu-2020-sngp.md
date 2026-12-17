---
type: reference
title: "Simple and Principled Uncertainty Estimation with Deterministic Deep Learning via Distance Awareness"
aliases: ["liu2020sngp", "SNGP", "Spectral-normalized Neural Gaussian Process"]
authors: ["Jeremiah Zhe Liu", "Zi Lin", "Shreyas Padhy", "Dustin Tran", "Tania Bedrax-Weiss", "Balaji Lakshminarayanan"]
year: 2020
venue: "Advances in Neural Information Processing Systems 33 (NeurIPS 2020)"
doi: ""
arxiv: "2006.10108"
url: "https://arxiv.org/abs/2006.10108"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Simple and Principled Uncertainty Estimation with Deterministic Deep Learning via Distance Awareness

> [!info] Citation
> Liu, J. Z., Lin, Z., Padhy, S., Tran, D., Bedrax-Weiss, T., Lakshminarayanan, B. (2020). *Simple and Principled Uncertainty Estimation with Deterministic Deep Learning via Distance Awareness*. Advances in Neural Information Processing Systems 33. [arXiv](https://arxiv.org/abs/2006.10108)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read.

## TL;DR

SNGP gives a single deterministic network distance-aware uncertainty by spectrally normalizing its weights and replacing the output layer with a Gaussian process.

## Problem & setting

Bayesian neural networks and deep ensembles estimate predictive uncertainty well but are costly in memory and inference. Formalizing uncertainty quantification as a minimax learning problem, the authors identify input distance awareness, the ability to quantify how far a test input is from the training data, as a necessary condition for minimax-optimal uncertainty in a single network.

## Key results

The Spectral-normalized Neural Gaussian Process (SNGP) adds a weight normalization step during training and a Gaussian-process output layer. On vision and language understanding tasks with Wide-ResNet and BERT, it is competitive with deep ensembles in prediction, calibration and out-of-domain detection and outperforms other single-model approaches.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with random Fourier features as the scalable uncertainty machinery behind its Bayesian observer, a Bayesian linear regression on random Fourier features of whitened concept embeddings whose conditional BALD information gain is exact in closed form.

## Cross-links

[[Gaussian process]]; [[Deep Ensembles]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[lakshminarayanan-2017-deep-ensembles]]; [[kirsch-2019-batchbald]].

## BibTeX

```bibtex
@inproceedings{liu2020sngp,
  author    = {Liu, Jeremiah Zhe and Lin, Zi and Padhy, Shreyas and Tran, Dustin and Bedrax-Weiss, Tania and Lakshminarayanan, Balaji},
  title     = {Simple and Principled Uncertainty Estimation with Deterministic Deep Learning via Distance Awareness},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {33},
  year      = {2020}
}
```
