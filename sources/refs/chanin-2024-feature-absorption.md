---
type: reference
title: "A is for Absorption: Studying Feature Splitting and Absorption in Sparse Autoencoders"
aliases: ["chanin2024absorption"]
authors: ["David Chanin", "James Wilken-Smith", "Tomáš Dulka", "Hardik Bhatnagar", "Satvik Golechha", "Joseph Bloom"]
year: 2024
venue: "arXiv preprint; accepted at NeurIPS 2025 (oral) per the arXiv record"
doi: ""
arxiv: "2409.14507"
url: "https://arxiv.org/abs/2409.14507"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# A is for Absorption: Studying Feature Splitting and Absorption in Sparse Autoencoders

> [!info] Citation
> Chanin, D., Wilken-Smith, J., Dulka, T., Bhatnagar, H., Golechha, S., Bloom, J. (2024). *A is for Absorption: Studying Feature Splitting and Absorption in Sparse Autoencoders*. arXiv:2409.14507; NeurIPS 2025. [arXiv](https://arxiv.org/abs/2409.14507)

Reading basis: arXiv abstract (arXiv API record, v6); full text not read. The manuscripts' bib entry gives only the arXiv preprint; the arXiv record states the paper was accepted at NeurIPS 2025 (oral).

## TL;DR

When the true features form a hierarchy, sparsity optimization makes an SAE parent feature fail to fire where it should and instead get absorbed into its children. The paper names this feature absorption and gives a metric for it.

## Problem & setting

Feature splitting, where a general feature divides into finer ones as the dictionary grows, had been read as benign. The authors test whether seemingly monosemantic features actually fire on all instances of their concept.

## Key results

Seemingly monosemantic features have systematic holes, and the missing activation is absorbed into child features. Absorption is caused by the sparsity objective whenever features are hierarchical, it appears across hundreds of LLM SAEs, and varying SAE size or sparsity does not remove it.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript uses absorption twice: as a source of feature-splitting mass bias in a naive LogSumExp score over all SAE latents, one of the traps its theorem on SAE scoring addresses, and as the reason it deduplicates curated latents by decoder cosine and co-activation clustering. It also motivates the comparison of nested Matryoshka against flat dictionaries.

## Cross-links

[[Mechanistic interpretability of attention]]; [[bussmann-2025-matryoshka-sae]]; [[bricken-2023-monosemanticity]]; [[engels-2024-sae-dark-matter]].
