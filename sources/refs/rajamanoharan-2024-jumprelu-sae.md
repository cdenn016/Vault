---
type: reference
title: "Jumping Ahead: Improving Reconstruction Fidelity with JumpReLU Sparse Autoencoders"
aliases: ["rajamanoharan2024jumprelu"]
authors: ["Senthooran Rajamanoharan", "Tom Lieberum", "Nicolas Sonnerat", "Arthur Conmy", "Vikrant Varma", "János Kramár", "Neel Nanda"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2407.14435"
url: "https://arxiv.org/abs/2407.14435"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Jumping Ahead: Improving Reconstruction Fidelity with JumpReLU Sparse Autoencoders

> [!info] Citation
> Senthooran Rajamanoharan, Tom Lieberum, Nicolas Sonnerat, Arthur Conmy, Vikrant Varma, János Kramár, Neel Nanda (2024). *Jumping Ahead: Improving Reconstruction Fidelity with JumpReLU Sparse Autoencoders*. arXiv preprint. [arXiv](https://arxiv.org/abs/2407.14435)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

JumpReLU SAEs replace the ReLU of a vanilla sparse autoencoder with a discontinuous JumpReLU (zero below a learned threshold, identity above it), trained with straight-through estimators, and train the $L_0$ sparsity directly instead of an $L_1$ proxy.

## Problem & setting

SAEs must reconstruct language-model activations faithfully while staying sparse enough to be interpretable, and the two objectives conflict; $L_1$ penalties cause shrinkage.

## Key results

On Gemma 2 9B activations, JumpReLU SAEs reach state-of-the-art reconstruction fidelity at a given sparsity compared with Gated and TopK SAEs, without loss of interpretability in manual and automated studies, and are as cheap to train and run as vanilla SAEs.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder), the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the SAE architecture of the Gemma Scope dictionaries the manuscripts use. The thresholded activation matters in the theory: the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) analyzes how a naive LogSumExp over all JumpReLU latents is captured by high-frequency hub features, which motivates its calibrated feature readout, and the adapters' deadzone gates mirror the JumpReLU idea of exact zero below a threshold.

## Cross-links

[[mcdougall-2025-gemma-scope-2]]; [[mayne-2024-sae-steering-vectors]]; [[muhamed-2025-specialized-sae-dark-matter]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@article{rajamanoharan2024jumprelu,
  author        = {Rajamanoharan, Senthooran and Lieberum, Tom and Sonnerat, Nicolas and Conmy, Arthur and Varma, Vikrant and Kramár, János and Nanda, Neel},
  title         = {Jumping Ahead: Improving Reconstruction Fidelity with JumpReLU Sparse Autoencoders},
  journal       = {arXiv preprint arXiv:2407.14435},
  year          = {2024}
}
```
