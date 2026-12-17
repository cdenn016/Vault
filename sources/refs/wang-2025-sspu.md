---
type: reference
title: "Model Unlearning via Sparse Autoencoder Subspace Guided Projections"
aliases: ["wang2025sspu", "SSPU", "Model Unlearning via Sparse Autoencoder Subspace Guided Projections"]
authors: ["Xu Wang", "Zihao Li", "Benyou Wang", "Yan Hu", "Difan Zou"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2505.24428"
url: "https://arxiv.org/abs/2505.24428"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Model Unlearning via Sparse Autoencoder Subspace Guided Projections

> [!info] Citation
> Wang, X., Li, Z., Wang, B., Hu, Y., Zou, D. (2025). *Model Unlearning via Sparse Autoencoder Subspace Guided Projections*. arXiv:2505.24428. [arXiv](https://arxiv.org/abs/2505.24428)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

SAE-Guided Subspace Projection Unlearning (SSPU) removes targeted knowledge from a language model by selecting SAE features, building a subspace from them by QR decomposition, and running constrained optimization that pushes activations into an irrelevant subspace while preserving retained knowledge.

## Problem and setting

Existing unlearning methods (gradient fine-tuning, model editing, SAE steering) lack interpretability or fail under adversarial prompts.

## Key results

On the WMDP-Cyber forget set, evaluated also on MMLU, TruthfulQA and GSM8K, the authors report lower harmful-knowledge accuracy than the strongest baseline and lower malicious accuracy under jailbreak prompts.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites SSPU among SAE-guided unlearning and latent-editing methods, the steering line of work that uses SAE subspaces to localize interventions, which the manuscript connects to continual residual editing inside an SAE write subspace.

## Cross-links

[[wang-2025-sails]]; [[templeton-2024-scaling-monosemanticity]]; [[zhang-2026-sae-fd]].

## BibTeX

```bibtex
@article{wang2025sspu,
  author  = {Wang, Xu and Li, Zihao and Wang, Benyou and Hu, Yan and Zou, Difan},
  title   = {Model Unlearning via Sparse Autoencoder Subspace Guided Projections},
  journal = {arXiv preprint arXiv:2505.24428},
  year    = {2025}
}
```
