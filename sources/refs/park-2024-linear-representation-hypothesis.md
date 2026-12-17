---
type: reference
title: "The Linear Representation Hypothesis and the Geometry of Large Language Models"
aliases: ["park2023lrh"]
authors: ["Kiho Park", "Yo Joong Choe", "Victor Veitch"]
year: 2024
venue: "Proceedings of the 41st International Conference on Machine Learning (ICML 2024)"
doi: ""
arxiv: "2311.03658"
url: "https://arxiv.org/abs/2311.03658"
tags: [cluster/attention, project/transformer, field/cs-ml, field/mathematics]
created: 2026-12-10
updated: 2026-12-10
---
# The Linear Representation Hypothesis and the Geometry of Large Language Models

> [!info] Citation
> Kiho Park, Yo Joong Choe, Victor Veitch (2024). *The Linear Representation Hypothesis and the Geometry of Large Language Models*. Proceedings of the 41st International Conference on Machine Learning (ICML 2024). [arXiv](https://arxiv.org/abs/2311.03658)

arXiv abstract page (abstract, author comment and journal reference), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

The paper formalizes the linear representation hypothesis with counterfactuals, in an output (unembedding) space and an input (embedding) space, connects the two to linear probing and to steering, and identifies a non-Euclidean causal inner product under which the notions of linear representation are unified.

## Problem & setting

What it means for a high-level concept to be represented linearly in an LLM, and how geometric operations such as cosine similarity or projection should be read in representation space.

## Key results

The two formalizations are proved to correspond to probing and steering respectively. A causal inner product respecting language structure is defined, and under it the different notions of linear representation coincide.

## Relevance to this research

Cited twice in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) for the Principle of Representational Asymmetry: although a frozen LLM's weights are fractured and superposed, its mid-to-late residual stream carries an approximately linear concept geometry. The manuscript builds its Bayesian observer on that linear geometry, after whitening.

## Cross-links

[[nikankin-2024-bag-of-heuristics]]; [[mu-2018-all-but-the-top]]; [[Kernel feature map]]; [[Transformer interpretability and scaling]].

## BibTeX

```bibtex
@inproceedings{park2023lrh,
  author        = {Park, Kiho and Choe, Yo Joong and Veitch, Victor},
  title         = {The Linear Representation Hypothesis and the Geometry of Large Language Models},
  booktitle     = {Proceedings of the 41st International Conference on Machine Learning (ICML)},
  eprint        = {2311.03658},
  archivePrefix = {arXiv},
  year          = {2024}
}
```
