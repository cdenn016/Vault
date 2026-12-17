---
type: reference
title: "Memory-Based Model Editing at Scale"
aliases: ["mitchell2022serac"]
authors: ["Eric Mitchell", "Charles Lin", "Antoine Bosselut", "Christopher D. Manning", "Chelsea Finn"]
year: 2022
venue: "Proceedings of the 39th International Conference on Machine Learning (ICML 2022)"
doi: ""
arxiv: "2206.06520"
url: "https://arxiv.org/abs/2206.06520"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Memory-Based Model Editing at Scale

> [!info] Citation
> Eric Mitchell, Charles Lin, Antoine Bosselut, Christopher D. Manning, Chelsea Finn (2022). *Memory-Based Model Editing at Scale*. Proceedings of the 39th International Conference on Machine Learning (ICML 2022). [arXiv](https://arxiv.org/abs/2206.06520)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

SERAC (Semi-Parametric Editing with a Retrieval-Augmented Counterfactual Model) stores edits in an explicit memory, uses a scope classifier to decide whether a new input falls under an edit, and routes in-scope inputs to a counterfactual model while leaving the base model untouched.

## Problem & setting

Parametric model editors struggle to model an edit's scope, mispredicting inputs loosely related to the edit, and often fail after many edits.

## Key results

Keeping edits in memory and learning to reason over them gives a higher-capacity editor; the paper also introduces three harder editing evaluation tasks.

## Relevance to this research

Cited in the continual-editing plasticity manuscript (p4_plasticity_frontier) as the first of the memory-based and trigger-gated editors that avoid base-weight mutation by deferring matched prompts to auxiliary modules. This is the family closest in spirit to the manuscript's gated SAE adapters, which also leave the base frozen and activate only on matching inputs, but gate on SAE feature activity inside the residual stream instead of on a separate classifier.

## Cross-links

[[mitchell-2022-mend]]; [[meng-2022-rome]]; [[Transfer learning]].

## BibTeX

```bibtex
@inproceedings{mitchell2022serac,
  author        = {Mitchell, Eric and Lin, Charles and Bosselut, Antoine and Manning, Christopher D. and Finn, Chelsea},
  title         = {Memory-Based Model Editing at Scale},
  booktitle     = {Proceedings of the 39th International Conference on Machine Learning (ICML)},
  eprint        = {2206.06520},
  archivePrefix = {arXiv},
  year          = {2022}
}
```
