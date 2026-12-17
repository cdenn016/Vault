---
type: reference
title: "Fast Model Editing at Scale"
aliases: ["mitchell2022mend"]
authors: ["Eric Mitchell", "Charles Lin", "Antoine Bosselut", "Chelsea Finn", "Christopher D. Manning"]
year: 2022
venue: "International Conference on Learning Representations (ICLR 2022)"
doi: ""
arxiv: "2110.11309"
url: "https://arxiv.org/abs/2110.11309"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Fast Model Editing at Scale

> [!info] Citation
> Eric Mitchell, Charles Lin, Antoine Bosselut, Chelsea Finn, Christopher D. Manning (2022). *Fast Model Editing at Scale*. International Conference on Learning Representations (ICLR 2022). [arXiv](https://arxiv.org/abs/2110.11309)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

MEND (Model Editor Networks using Gradient Decomposition) trains small auxiliary hypernetworks that transform the fine-tuning gradient of a single edit example into a local parameter update, using a low-rank decomposition of the gradient so the editors scale to very large models.

## Problem & setting

Fine-tuning on a single corrected input overfits, and earlier editors were either too expensive or ineffective on very large pretrained models, whose distributed representations make targeted edits hard.

## Key results

MEND learns to map one input and desired output to a weight edit that changes the target behavior while leaving other behavior intact; the low-rank gradient parameterization makes the editor networks tractable for models with billions of parameters.

## Relevance to this research

Cited in the continual-editing plasticity manuscript (p4_plasticity_frontier) as the meta-learning hypernetwork family of model editors that modify feed-forward weights directly, one of the parameter-mutating baselines against which the manuscript's frozen-base gated adapters are positioned.

## Cross-links

[[mitchell-2022-serac]]; [[meng-2022-rome]]; [[meng-2023-memit]].

## BibTeX

```bibtex
@inproceedings{mitchell2022mend,
  author        = {Mitchell, Eric and Lin, Charles and Bosselut, Antoine and Finn, Chelsea and Manning, Christopher D.},
  title         = {Fast Model Editing at Scale},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {2110.11309},
  archivePrefix = {arXiv},
  year          = {2022}
}
```
