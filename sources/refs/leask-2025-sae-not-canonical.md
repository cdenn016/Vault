---
type: reference
title: "Sparse Autoencoders Do Not Find Canonical Units of Analysis"
aliases: ["leask2025noncanonical"]
authors: ["Patrick Leask", "Bart Bussmann", "Michael Pearce", "Joseph Bloom", "Curt Tigges", "Noura Al Moubayed", "Lee Sharkey", "Neel Nanda"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2502.04878"
url: "https://arxiv.org/abs/2502.04878"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Sparse Autoencoders Do Not Find Canonical Units of Analysis

> [!info] Citation
> Leask, P., Bussmann, B., Pearce, M., Bloom, J., Tigges, C., Al Moubayed, N., Sharkey, L., Nanda, N. (2025). *Sparse Autoencoders Do Not Find Canonical Units of Analysis*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2502.04878)

Reading basis: arXiv abstract (arXiv API record, v1, comment "Accepted to ICLR 2025"); full text not read.

## TL;DR

SAEs of different sizes do not converge on a unique, complete list of atomic features: smaller SAEs are incomplete and larger SAEs' latents decompose into combinations of smaller ones.

## Problem & setting

A hope of mechanistic interpretability is that SAEs recover a canonical set of units, unique, complete and atomic. The authors test this with two techniques. SAE stitching inserts or swaps latents from a larger SAE into a smaller one; meta-SAEs are SAEs trained on another SAE's decoder matrix.

## Key results

Stitching separates "novel latents", which improve the smaller SAE and so reveal its incompleteness, from "reconstruction latents" that substitute for existing ones. Meta-SAEs show that larger-SAE latents often decompose into combinations of smaller-SAE latents, so they are not atomic; for example, an "Einstein" latent decomposes into "scientist", "Germany" and "famous person". The authors suggest either pursuing other approaches to canonical units or choosing SAE size pragmatically per task.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it for the non-canonicity of SAE features, and its curation pipeline cites it, with feature-absorption work, in the stage that deduplicates features by decoder cosine and corpus co-activation clustering so that each concept is represented once.

## Cross-links

[[Mechanistic interpretability of attention]]; [[chanin-2024-feature-absorption]]; [[bussmann-2025-matryoshka-sae]]; [[heap-2025-random-transformer-autointerp]].

## BibTeX

```bibtex
@inproceedings{leask2025noncanonical,
  author    = {Leask, Patrick and Bussmann, Bart and Pearce, Michael and Bloom, Joseph and Tigges, Curt and Al Moubayed, Noura and Sharkey, Lee and Nanda, Neel},
  title     = {Sparse Autoencoders Do Not Find Canonical Units of Analysis},
  booktitle = {International Conference on Learning Representations},
  year      = {2025}
}
```
