---
type: reference
title: "BatchBALD: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning"
aliases: ["kirsch2019batchbald", "BatchBALD"]
authors: ["Andreas Kirsch", "Joost van Amersfoort", "Yarin Gal"]
year: 2019
venue: "Advances in Neural Information Processing Systems 32 (NeurIPS 2019)"
doi: ""
arxiv: "1906.08158"
url: "https://arxiv.org/abs/1906.08158"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# BatchBALD: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning

> [!info] Citation
> Kirsch, A., van Amersfoort, J., Gal, Y. (2019). *BatchBALD: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning*. Advances in Neural Information Processing Systems 32. [arXiv](https://arxiv.org/abs/1906.08158)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read.

## TL;DR

BatchBALD scores a batch of candidate points by the joint mutual information between their labels and the model parameters, rather than summing per-point BALD scores, which avoids acquiring redundant points.

## Problem & setting

In deep Bayesian active learning, acquiring the top-$b$ points by individual BALD score selects similar, redundant points, sometimes doing worse than random acquisition. BatchBALD is a tractable approximation to the mutual information $I(y_1,\dots,y_b;\theta)$ between a batch and the parameters.

## Key results

The acquisition is computed by a greedy linear-time algorithm with a $1 - 1/e$ approximation guarantee, amenable to dynamic programming and caching. Accounting for dependencies within a batch gives state-of-the-art data efficiency on standard benchmarks.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript builds its parent selection on BatchBALD's principle. Its observer is a Bayesian linear regression on random Fourier features, for which conditional BALD information gain is exact in closed form; to pick several parents per generation without duplicating near-clones it performs sequential rank-1 Woodbury downdates of the posterior inside each generation's draw, a closed-form analogue of greedy batch acquisition. The manuscript cites BatchBALD with DPPs as the submodular batching tools that have entered language-model active learning.

## Cross-links

[[Bayesian Active Learning by Disagreement (BALD)]]; [[Expected Free Energy]]; [[Mutual information]]; [[houlsby-2011-bald]]; [[kulesza-2012-determinantal-point-processes]]; [[liu-2020-sngp]].

## BibTeX

```bibtex
@inproceedings{kirsch2019batchbald,
  author    = {Kirsch, Andreas and van Amersfoort, Joost and Gal, Yarin},
  title     = {{BatchBALD}: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {32},
  year      = {2019}
}
```
