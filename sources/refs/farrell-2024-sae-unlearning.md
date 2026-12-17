---
type: reference
title: "Applying Sparse Autoencoders to Unlearn Knowledge in Language Models"
aliases: ["farrell2024unlearn"]
authors: ["Eoin Farrell", "Yeu-Tong Lau", "Arthur Conmy"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2410.19278"
url: "https://arxiv.org/abs/2410.19278"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Applying Sparse Autoencoders to Unlearn Knowledge in Language Models

> [!info] Citation
> Farrell, E., Lau, Y.-T., Conmy, A. (2024). *Applying Sparse Autoencoders to Unlearn Knowledge in Language Models*. arXiv:2410.19278. [arXiv](https://arxiv.org/abs/2410.19278)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read.

## TL;DR

Individual interpretable SAE features related to biology can be used to unlearn a subset of WMDP-Bio questions in Gemma models with small side effects elsewhere, but multi-feature interventions do not yet match fine-tuning-based unlearning.

## Problem & setting

The paper tests whether SAE features can remove specific knowledge from a language model, using the biology subset of the Weapons of Mass Destruction Proxy benchmark on gemma-2b-it and gemma-2-2b-it.

## Key results

Negative scaling of feature activations is needed; zero ablation is ineffective. Intervening on several features at once can unlearn several topics, but with side effects similar to or larger than Representation Misdirection for Unlearning. The authors conclude that SAE quality or intervention techniques must improve for SAE unlearning to match fine-tuning methods.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it with other SAE-guided unlearning and latent-editing work as part of the steering literature on off-topic drift and coherence, the side-effect problem that its gated, SAE-span-confined adapters target.

## Cross-links

[[flovik-2025-salve]]; [[chalnev-2024-sae-targeted-steering]]; [[Mechanistic interpretability of attention]].
