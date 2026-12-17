---
type: reference
title: "Learning Multi-Level Features with Matryoshka Sparse Autoencoders"
aliases: ["bussmann2025matryoshka", "Matryoshka SAE"]
authors: ["Bart Bussmann", "Noa Nabeshima", "Adam Karvonen", "Neel Nanda"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2503.17547"
url: "https://arxiv.org/abs/2503.17547"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Learning Multi-Level Features with Matryoshka Sparse Autoencoders

> [!info] Citation
> Bussmann, B., Nabeshima, N., Karvonen, A., Nanda, N. (2025). *Learning Multi-Level Features with Matryoshka Sparse Autoencoders*. arXiv:2503.17547. [arXiv](https://arxiv.org/abs/2503.17547)

Reading basis: arXiv abstract (arXiv API record); full text not read.

## TL;DR

Matryoshka SAEs train several nested dictionaries of increasing size at once, requiring each smaller prefix to reconstruct the input on its own. Small prefixes learn general concepts and larger ones learn specific concepts, which reduces feature absorption.

## Problem & setting

As an SAE dictionary grows, sparsity pressure pushes general features to split or be absorbed into more specific children, so high-level concepts go missing or become distorted.

## Key results

Nested training organizes features hierarchically. On Gemma-2-2B and TinyStories the authors report better sparse probing and targeted concept erasure, more disentangled concept representations and less absorption, at a minor cost in reconstruction.

## Relevance to this research

All three LLM manuscripts use a Matryoshka BatchTopK dictionary on one backbone. The LLM Latent-Space Picbreeder manuscript compares nested Matryoshka dictionaries with flat JumpReLU ones to ask whether nesting suppresses hierarchical absorption during live evolution; the evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript cite it for the dictionary that defines their graft span on that backbone.

## Cross-links

[[Mechanistic interpretability of attention]]; [[chanin-2024-feature-absorption]]; [[bussmann-2024-batchtopk]]; [[Hierarchical generative model]].
