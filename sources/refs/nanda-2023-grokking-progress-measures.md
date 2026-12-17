---
type: reference
title: "Progress Measures for Grokking via Mechanistic Interpretability"
aliases: ["nanda2023grokking"]
authors: ["Neel Nanda", "Lawrence Chan", "Tom Lieberum", "Jess Smith", "Jacob Steinhardt"]
year: 2023
venue: "International Conference on Learning Representations (ICLR 2023)"
doi: ""
arxiv: "2301.05217"
url: "https://arxiv.org/abs/2301.05217"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Progress Measures for Grokking via Mechanistic Interpretability

> [!info] Citation
> Neel Nanda, Lawrence Chan, Tom Lieberum, Jess Smith, Jacob Steinhardt (2023). *Progress Measures for Grokking via Mechanistic Interpretability*. International Conference on Learning Representations (ICLR 2023). [arXiv](https://arxiv.org/abs/2301.05217)

arXiv abstract page and ICLR 2023 listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Small transformers that grok modular addition are fully reverse-engineered: they compute addition with discrete Fourier transforms and trigonometric identities, converting addition into rotation about a circle. The recovered mechanism defines continuous progress measures that split training into memorization, circuit formation and cleanup.

## Problem & setting

Emergent capabilities look discontinuous. The authors ask whether continuous progress measures can be found by reverse-engineering the learned algorithm into components.

## Key results

The Fourier-multiplication algorithm is confirmed through activations, weights and ablations. Tracking its components shows that grokking is the gradual amplification of structured mechanisms followed by removal of memorizing components, rather than a sudden shift.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as an algorithmic grokking audit, cited with the clock-and-pizza work, in the paragraph that frames unified-factored versus fractured-entangled representations. The manuscript uses a modular-arithmetic transformer as a teacher whose internal algorithm is known, which is the setting this paper reverse-engineered.

## Cross-links

[[kumar-2025-fer]]; [[Unified Factored Representation (UFR)]]; [[elhage-2021-transformer-circuits-framework]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@inproceedings{nanda2023grokking,
  author        = {Nanda, Neel and Chan, Lawrence and Lieberum, Tom and Smith, Jess and Steinhardt, Jacob},
  title         = {Progress Measures for Grokking via Mechanistic Interpretability},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {2301.05217},
  archivePrefix = {arXiv},
  year          = {2023}
}
```
