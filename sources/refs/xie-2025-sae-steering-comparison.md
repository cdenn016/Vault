---
type: reference
title: "A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering"
aliases: ["xie2025comparative", "A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering"]
authors: ["Jiaqing Xie"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2510.01246"
url: "https://arxiv.org/abs/2510.01246"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering

> [!info] Citation
> Xie, J. (2025). *A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering*. arXiv:2510.01246. [arXiv](https://arxiv.org/abs/2510.01246)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Steering with the single most relevant SAE latent, with a strength that decays over generated tokens, avoids the surface-feature latents and degenerate repetition that top-k SAE steering with constant strength produces.

## Problem and setting

Top-k SAE latents selected for steering often encode surface features such as punctuation, and constant steering strength causes degenerate outputs.

## Key results

Steering a reasoning-related latent reliably induces step-by-step math reasoning, with an effect resembling a guiding prompt token. Against mean-activation-difference baselines, the SAE method is better on math reasoning benchmarks and on par on IF-Eval.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites the paper for token-decaying steering schedules, which it relates to its own zero-retrain decay of the edit over a target token window inside continual residual editing.

## Cross-links

[[Mechanistic interpretability of attention]]; [[vogels-2025-in-distribution-steering]]; [[wu-2025-axbench]]; [[templeton-2024-scaling-monosemanticity]].

## BibTeX

```bibtex
@article{xie2025comparative,
  author  = {Xie, Jiaqing},
  title   = {A Comparative Analysis of Sparse Autoencoder and Activation Difference in Language Model Steering},
  journal = {arXiv preprint arXiv:2510.01246},
  year    = {2025}
}
```
