---
type: reference
title: "BatchTopK Sparse Autoencoders"
aliases: ["bussmann2024batchtopk", "BatchTopK SAE"]
authors: ["Bart Bussmann", "Patrick Leask", "Neel Nanda"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2412.06410"
url: "https://arxiv.org/abs/2412.06410"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# BatchTopK Sparse Autoencoders

> [!info] Citation
> Bussmann, B., Leask, P., Nanda, N. (2024). *BatchTopK Sparse Autoencoders*. arXiv:2412.06410. [arXiv](https://arxiv.org/abs/2412.06410)

Reading basis: arXiv abstract (arXiv API record); full text not read.

## TL;DR

BatchTopK relaxes the per-sample top-k constraint of TopK sparse autoencoders to a batch-level constraint, so the number of active latents can vary across samples while the average sparsity is fixed.

## Problem & setting

TopK SAEs keep exactly k latents active per sample, which forces the same sparsity on easy and hard inputs. JumpReLU SAEs avoid this but need their sparsity tuned indirectly through hyperparameter sweeps.

## Key results

BatchTopK selects the top activations across a whole batch, allocating more latents to some samples and fewer to others. On GPT-2 Small and Gemma 2 2B it reconstructs activations better than TopK at equal average sparsity and is comparable to JumpReLU, with the advantage that average sparsity is set directly.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites BatchTopK in its account of SAE architectures, and the evolutionary sparse-DAG adapter-grafting manuscript cites it for the Matryoshka BatchTopK dictionary attached to one of its two frozen backbones. The architecture determines which sparse code defines the concept span in which the evolved module reads and writes.

## Cross-links

[[Mechanistic interpretability of attention]]; [[bussmann-2025-matryoshka-sae]]; [[bricken-2023-monosemanticity]].
