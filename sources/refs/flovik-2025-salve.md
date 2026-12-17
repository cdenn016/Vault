---
type: reference
title: "SALVE: Sparse Autoencoder-Latent Vector Editing for Mechanistic Control of Neural Networks"
aliases: ["flovik2025salve", "SALVE"]
authors: ["Vegard Flovik"]
year: 2025
venue: "arXiv preprint; accepted to the ICLR 2026 Trustworthy AI Workshop per the arXiv record"
doi: ""
arxiv: "2512.15938"
url: "https://arxiv.org/abs/2512.15938"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SALVE: Sparse Autoencoder-Latent Vector Editing for Mechanistic Control of Neural Networks

> [!info] Citation
> Flovik, V. (2025). *SALVE: Sparse Autoencoder-Latent Vector Editing for Mechanistic Control of Neural Networks*. arXiv:2512.15938. [arXiv](https://arxiv.org/abs/2512.15938)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read.

## TL;DR

SALVE learns a sparse, model-native feature basis with an L1-regularized autoencoder, validates the features with a saliency method, and turns them into permanent weight-space edits that modulate class-defining and cross-class features.

## Problem & setting

The paper aims to connect feature discovery in mechanistic interpretability to actionable model editing in one "discover, validate, and control" framework.

## Key results

Features are validated with Grad-FAM, a feature-level saliency map. Using the autoencoder's structure, the method performs permanent weight-space interventions with continuous control, and derives a critical suppression threshold quantifying each class's reliance on its dominant feature. Experiments use ResNet-18 and ViT-B/16.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it with SAE-guided unlearning as latent editing through SAE features, part of the related work on controlling side effects of SAE-based interventions.

## Cross-links

[[farrell-2024-sae-unlearning]]; [[Mechanistic interpretability of attention]].
