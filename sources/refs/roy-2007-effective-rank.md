---
type: reference
title: "The Effective Rank: A Measure of Effective Dimensionality"
aliases: ["roy2007effective"]
authors: ["Olivier Roy", "Martin Vetterli"]
year: 2007
venue: "Proceedings of the 15th European Signal Processing Conference (EUSIPCO 2007), Poznań, pp. 606-610"
doi: ""
arxiv: ""
url: "https://infoscience.epfl.ch/record/110188"
tags: [cluster/methodology, project/transformer, field/mathematics, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# The Effective Rank: A Measure of Effective Dimensionality

> [!info] Citation
> Olivier Roy, Martin Vetterli (2007). *The Effective Rank: A Measure of Effective Dimensionality*. Proceedings of the 15th European Signal Processing Conference (EUSIPCO 2007), Poznań, pp. 606-610. [Primary record](https://infoscience.epfl.ch/record/110188)

EPFL Infoscience record (abstract and bibliographic data), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

The effective rank of a matrix is the exponential of the Shannon entropy of its normalized singular values, $\mathrm{erank}(A)=\exp\big(-\sum_k p_k\log p_k\big)$ with $p_k=\sigma_k/\sum_j\sigma_j$, a real-valued extension of rank that takes values in $[1,Q]$.

## Problem & setting

Many signal processing algorithms tune parameters to make a matrix rank-deficient, but rank minimization is impractical because rank is integer-valued.

## Key results

The authors define the effective rank, prove some of its properties, give it an operational meaning through the coefficient rate of a stationary random process, and assess it in a practical scenario.

## Relevance to this research

Cited in the visual EFE Picbreeder manuscript (efe_picbreeder) and the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as the diversity measure for evolved archives and exploration: the effective rank of embedding sets or Gram matrices quantifies how many directions of the representation space a population occupies, a dimension-collapse diagnostic used alongside KoLeo entropy and IsoScore.

## Cross-links

[[sablayrolles-2019-koleo-spreading-vectors]]; [[rudman-2022-isoscore]]; [[Dimensionality reduction]]; [[Epistemic exploration and open-ended visual evolution]].

## BibTeX

```bibtex
@inproceedings{roy2007effective,
  author        = {Roy, Olivier and Vetterli, Martin},
  title         = {The Effective Rank: A Measure of Effective Dimensionality},
  booktitle     = {Proceedings of the 15th European Signal Processing Conference (EUSIPCO)},
  pages         = {606--610},
  year          = {2007}
}
```
