---
type: reference
title: "Anisotropy Is Inherent to Self-Attention in Transformers"
aliases: ["godey2024anisotropy"]
authors: ["Nathan Godey", "Éric Villemonte de la Clergerie", "Benoît Sagot"]
year: 2024
venue: "Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2024), long papers"
doi: "10.18653/v1/2024.eacl-long.3"
arxiv: "2401.12143"
url: "https://aclanthology.org/2024.eacl-long.3/"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Anisotropy Is Inherent to Self-Attention in Transformers

> [!info] Citation
> Godey, N., de la Clergerie, É. V., Sagot, B. (2024). *Anisotropy Is Inherent to Self-Attention in Transformers*. Proceedings of EACL 2024 (long papers). [DOI](https://doi.org/10.18653/v1/2024.eacl-long.3), [arXiv](https://arxiv.org/abs/2401.12143)

Reading basis: arXiv abstract (arXiv API record, v2); DOI from the OpenAlex record; full text not read.

## TL;DR

Hidden representations of Transformers are anisotropic, packed into a narrow cone of high mutual cosine similarity, and the paper argues this is a property of Transformer models themselves rather than only of cross-entropy training on long-tailed token distributions.

## Problem & setting

The representation degeneration problem appears in many self-supervised Transformer models; in NLP it shows up as anisotropy. Earlier work attributed it to optimizing cross-entropy on long-tailed token distributions. The authors test language models with objectives that should not suffer from that cause, and Transformers trained on other modalities.

## Key results

Anisotropy appears in language models whose objectives should avoid the long-tail mechanism and in Transformers trained on non-text modalities. The authors conclude that anisotropy is inherent to Transformer-based models.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with work on rogue dimensions, massive activations and attention sinks for the fact that raw L2-normalized residual-stream vectors of a frozen language model collapse into a narrow anisotropic cone. The manuscript proves that spherical kernels on such vectors suffer spectral collapse and premature false familiarity in its Bayesian observer, and repairs the geometry with frozen All-but-the-Top shrinkage whitening before the random-feature posterior is fitted.

## Cross-links

[[Transformer Architecture]]; [[Mechanistic interpretability of attention]]; [[ethayarajh-2019-anisotropy]]; [[Bayesian Active Learning by Disagreement (BALD)]].

## BibTeX

```bibtex
@inproceedings{godey2024anisotropy,
  author    = {Godey, Nathan and de la Clergerie, {\'E}ric Villemonte and Sagot, Beno{\^i}t},
  title     = {Anisotropy Is Inherent to Self-Attention in Transformers},
  booktitle = {Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers)},
  year      = {2024},
  doi       = {10.18653/v1/2024.eacl-long.3}
}
```
