---
type: reference
title: "Improving Steering Vectors by Targeting Sparse Autoencoder Features"
aliases: ["chalnev2024saets", "SAE-TS"]
authors: ["Sviatoslav Chalnev", "Matthew Siu", "Arthur Conmy"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2411.02193"
url: "https://arxiv.org/abs/2411.02193"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Improving Steering Vectors by Targeting Sparse Autoencoder Features

> [!info] Citation
> Chalnev, S., Siu, M., Conmy, A. (2024). *Improving Steering Vectors by Targeting Sparse Autoencoder Features*. arXiv:2411.02193. [arXiv](https://arxiv.org/abs/2411.02193)

Reading basis: arXiv abstract (arXiv API record); full text not read.

## TL;DR

SAEs are used to measure the downstream effect of any steering vector on SAE features, and that measurement is used to construct SAE-Targeted Steering (SAE-TS), which hits a chosen feature while limiting side effects.

## Problem & setting

The effects of steering vectors from Contrastive Activation Addition, or of directly adding an SAE latent, are hard to anticipate because a vector added at one layer is mixed by later layers into unintended features.

## Key results

Measuring the causal effect of interventions through SAE features gives a way to understand any steering vector; SAE-TS uses it to find vectors that target specific features while minimizing unintended effects. The abstract reports a better balance of steering strength and coherence than CAA and direct SAE feature steering across tasks.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites it for downstream superposition side effects of SAE clamping and states that zero orthogonal leakage at the write layer does not prevent later frozen attention and MLP layers from mixing the write into unrelated directions, which is why it adds a downstream tail-KL stability theorem. The plasticity-collateral frontier manuscript cites the same side effects.

## Cross-links

[[Mechanistic interpretability of attention]]; [[arad-2025-sae-output-features]]; [[elhage-2022-toy-superposition]]; [[aparin-2026-angle-norm-steering]].
