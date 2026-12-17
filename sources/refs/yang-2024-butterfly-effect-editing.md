---
type: reference
title: "The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse"
aliases: ["yang2024butterfly", "The Butterfly Effect of Model Editing", "HardEdit"]
authors: ["Wanli Yang", "Fei Sun", "Xinyu Ma", "Xun Liu", "Dawei Yin", "Xueqi Cheng"]
year: 2024
venue: "Findings of the Association for Computational Linguistics: ACL 2024"
doi: ""
arxiv: "2402.09656"
url: "https://arxiv.org/abs/2402.09656"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse

> [!info] Citation
> Yang, W., Sun, F., Ma, X., Liu, X., Yin, D., Cheng, X. (2024). *The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse*. Findings of ACL 2024. [arXiv:2402.09656](https://arxiv.org/abs/2402.09656)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

A single knowledge edit can collapse a language model's general abilities, and under sequential editing nearly all methods collapse within a few edits. Perplexity tracks downstream degradation closely and serves as a cheap proxy for detecting collapse.

## Problem and setting

Editing evaluations had focused on whether target facts change, not on damage to general capability. Full benchmark evaluation after every edit is too costly.

## Key results

Perplexity change correlates with downstream task performance, so it is proposed as a surrogate. Sequential editing with hard cases collapses nearly all tested methods after few edits. The authors release HardEdit, a GPT-3.5-generated dataset of such cases.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite the paper for few-edit perplexity explosions of locate-and-edit methods, tracked by a perplexity-based measure (ME-PPL in the manuscripts), as part of the case that sequential weight edits accumulate collateral damage that gated activation-space adapters are meant to avoid.

## Cross-links

[[suresh-2026-alphaedit-reproducibility]]; [[wang-2024-wise]]; [[zhong-2023-mquake]].

## BibTeX

```bibtex
@inproceedings{yang2024butterfly,
  author    = {Yang, Wanli and Sun, Fei and Ma, Xinyu and Liu, Xun and Yin, Dawei and Cheng, Xueqi},
  title     = {The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2024},
  year      = {2024},
  eprint    = {2402.09656},
  archivePrefix = {arXiv}
}
```
