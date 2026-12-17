---
type: reference
title: "Massive Activations in Large Language Models"
aliases: ["sun2024massive", "Massive Activations in Large Language Models"]
authors: ["Mingjie Sun", "Xinlei Chen", "J. Zico Kolter", "Zhuang Liu"]
year: 2024
venue: "Conference on Language Modeling (COLM 2024)"
doi: ""
arxiv: "2402.17762"
url: "https://arxiv.org/abs/2402.17762"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Massive Activations in Large Language Models

> [!info] Citation
> Sun, M., Chen, X., Kolter, J. Z., Liu, Z. (2024). *Massive Activations in Large Language Models*. COLM 2024. [arXiv:2402.17762](https://arxiv.org/abs/2402.17762)

Reading basis: arXiv API abstract (abstract only). Retrieved December 10, 2026.

## TL;DR

A very small number of hidden-state activations in large language models take values orders of magnitude larger than the rest. Their values are nearly input-independent, they act as indispensable bias terms, and they concentrate attention on the tokens that carry them.

## Problem and setting

The paper documents where these massive activations occur across many LLMs (specific dimensions and tokens, such as the starting token) and what role they play.

## Key results

Massive activations are widespread, nearly constant across inputs, and function as bias terms; they produce attention concentration on their tokens and an implicit bias in the self-attention output. Similar activations appear in Vision Transformers.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper among the sources of residual-stream anisotropy (with rogue dimensions, attention sinks and anisotropy studies): a few massive outlier coordinates dominate raw L2-normalized residual vectors. Its theorem on spectral collapse and premature false familiarity of spherical kernels under cone anisotropy takes this as its premise, motivating the frozen whitening applied before epistemic scoring.

## Cross-links

[[Transformer interpretability and scaling]]; [[Mechanistic interpretability of attention]]; [[xiao2024efficient-streaming-llm]]; [[timkey-2021-rogue-dimensions]]; [[su-2021-whitening-sentence-representations]].

## BibTeX

```bibtex
@inproceedings{sun2024massive,
  author    = {Sun, Mingjie and Chen, Xinlei and Kolter, J. Zico and Liu, Zhuang},
  title     = {Massive Activations in Large Language Models},
  booktitle = {Conference on Language Modeling (COLM)},
  year      = {2024},
  eprint    = {2402.17762},
  archivePrefix = {arXiv}
}
```
