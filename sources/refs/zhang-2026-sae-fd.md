---
type: reference
title: "SAE-FD: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models"
aliases: ["zhang2026saefd", "SAE-FD"]
authors: ["Mingxu Zhang", "Yuhan Li", "Lujundong Li", "Dazhong Shen", "Hui Xiong", "Ying Sun"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2605.25525"
url: "https://arxiv.org/abs/2605.25525"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SAE-FD: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models

> [!info] Citation
> Zhang, M., Li, Y., Li, L., Shen, D., Xiong, H., Sun, Y. (2026). *SAE-FD: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models*. arXiv:2605.25525. [arXiv](https://arxiv.org/abs/2605.25525)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

SAE-FD regularizes continual learning of LLMs in the sparse feature space of a pretrained sparse autoencoder instead of in dense weight, gradient or output space, so that protection of old knowledge targets less entangled features.

## Problem and setting

Regularization-based continual learning constrains dense representations, where feature superposition makes it hard to protect old knowledge without blocking new learning.

## Key results

On two continual-learning benchmarks across three architectures the authors report that SAE-FD outperforms existing regularization methods in average accuracy and backward transfer.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites SAE-FD as an activation-space continual-learning method that, like its own approach, uses SAE features as the coordinates in which interference is controlled; SAE-FD does this by distillation-style regularization rather than by gating an additive adapter.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[templeton-2024-scaling-monosemanticity]]; [[wu-2024-reft]]; [[wang-2025-sspu]].

## BibTeX

```bibtex
@article{zhang2026saefd,
  author  = {Zhang, Mingxu and Li, Yuhan and Li, Lujundong and Shen, Dazhong and Xiong, Hui and Sun, Ying},
  title   = {{SAE-FD}: Sparse Autoencoder Feature Distillation for Continual Learning of Large Language Models},
  journal = {arXiv preprint arXiv:2605.25525},
  year    = {2026}
}
```
