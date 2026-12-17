---
type: reference
title: "Spreading Vectors for Similarity Search"
aliases: ["sablayrolles2019koleo"]
authors: ["Alexandre Sablayrolles", "Matthijs Douze", "Cordelia Schmid", "Hervé Jégou"]
year: 2019
venue: "International Conference on Learning Representations (ICLR 2019)"
doi: ""
arxiv: "1806.03198"
url: "https://arxiv.org/abs/1806.03198"
tags: [cluster/methodology, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Spreading Vectors for Similarity Search

> [!info] Citation
> Alexandre Sablayrolles, Matthijs Douze, Cordelia Schmid, Hervé Jégou (2019). *Spreading Vectors for Similarity Search*. International Conference on Learning Representations (ICLR 2019). [arXiv](https://arxiv.org/abs/1806.03198)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Instead of adapting a quantizer to the data, a network is trained to adapt the data to a fixed quantizer on the hypersphere, using a uniformity regularizer derived from the Kozachenko-Leonenko differential entropy estimator (the KoLeo regularizer, $-\frac1n\sum_i\log\min_{j\ne i}\|z_i-z_j\|$) combined with a locality-aware triplet loss.

## Problem & setting

Indexing methods discretize data distributions by learning quantizer parameters on training data; the authors reverse this so that a fixed, parameter-free quantizer can be used.

## Key results

The KoLeo term spreads embeddings uniformly on the sphere while the triplet loss keeps neighborhoods, and the end-to-end approach outperforms most learned quantization methods on the reported benchmarks.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) (and the same nearest-neighbor entropy is used in the visual EFE Picbreeder manuscript (efe_picbreeder)) as the KoLeo entropy diagnostic for exploration: the mean log nearest-neighbor distance of an archive's embeddings estimates its differential entropy up to constants, so it tracks whether the search spreads over the representation space or collapses.

## Cross-links

[[roy-2007-effective-rank]]; [[rudman-2022-isoscore]]; [[oquab-2023-dinov2]].

## BibTeX

```bibtex
@inproceedings{sablayrolles2019koleo,
  author        = {Sablayrolles, Alexandre and Douze, Matthijs and Schmid, Cordelia and Jégou, Hervé},
  title         = {Spreading Vectors for Similarity Search},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {1806.03198},
  archivePrefix = {arXiv},
  year          = {2019}
}
```
