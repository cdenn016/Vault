---
type: reference
title: "All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality"
aliases: ["timkey2021rogue", "All Bark and No Bite", "rogue dimensions"]
authors: ["William Timkey", "Marten van Schijndel"]
year: 2021
venue: "Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP 2021)"
doi: ""
arxiv: "2109.04404"
url: "https://arxiv.org/abs/2109.04404"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality

> [!info] Citation
> Timkey, W., van Schijndel, M. (2021). *All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality*. EMNLP 2021. [arXiv:2109.04404](https://arxiv.org/abs/2109.04404)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Cosine similarity and Euclidean distance between contextual embeddings of BERT and GPT-2 are dominated by one to three rogue dimensions, which are often not the dimensions that drive model behavior. Simple postprocessing such as standardization corrects this.

## Problem and setting

Similarity measures that worked for static word embeddings are routinely applied to contextual language-model representations. The paper asks whether they measure what they are taken to measure there.

## Key results

A handful of high-variance dimensions dominate the similarity scores; standardizing the representations removes their effect and reveals the underlying representational quality. The authors conclude that similarity-based analyses must account for these dimensions.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper for rogue dimensions as one cause of the narrow anisotropic cone of raw L2-normalized residual vectors. Its spectral-collapse theorem for spherical kernels builds on this, and the manuscript's frozen whitening before random-feature BALD scoring is the corresponding repair.

## Cross-links

[[Transformer interpretability and scaling]]; [[sun-2024-massive-activations]]; [[xiao2024efficient-streaming-llm]]; [[su-2021-whitening-sentence-representations]]; [[Bayesian Active Learning by Disagreement (BALD)]].

## BibTeX

```bibtex
@inproceedings{timkey2021rogue,
  author    = {Timkey, William and van Schijndel, Marten},
  title     = {All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality},
  booktitle = {Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2021},
  eprint    = {2109.04404},
  archivePrefix = {arXiv}
}
```
