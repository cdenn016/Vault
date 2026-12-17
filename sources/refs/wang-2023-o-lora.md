---
type: reference
title: "Orthogonal Subspace Learning for Language Model Continual Learning"
aliases: ["wang2023olora", "O-LoRA", "Orthogonal Subspace Learning for Language Model Continual Learning"]
authors: ["Xiao Wang", "Tianze Chen", "Qiming Ge", "Han Xia", "Rong Bao", "Rui Zheng", "Qi Zhang", "Tao Gui", "Xuanjing Huang"]
year: 2023
venue: "Findings of the Association for Computational Linguistics: EMNLP 2023"
doi: ""
arxiv: "2310.14152"
url: "https://arxiv.org/abs/2310.14152"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Orthogonal Subspace Learning for Language Model Continual Learning

> [!info] Citation
> Wang, X., Chen, T., Ge, Q., Xia, H., Bao, R., Zheng, R., Zhang, Q., Gui, T., Huang, X. (2023). *Orthogonal Subspace Learning for Language Model Continual Learning*. Findings of EMNLP 2023. [arXiv:2310.14152](https://arxiv.org/abs/2310.14152)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

O-LoRA learns each new task in its own low-rank adaptation subspace, constrained to be orthogonal to the subspaces of earlier tasks, to reduce catastrophic forgetting in sequential fine-tuning of language models.

## Problem and setting

Language models fine-tuned on a sequence of tasks forget earlier ones. O-LoRA targets this without replaying stored user data and with few added parameters.

## Key results

On continual-learning benchmarks the authors report that O-LoRA outperforms prior methods and better preserves generalization to unseen tasks.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite O-LoRA as the representative orthogonal continual variant of weight-space LoRA: it still modifies projections globally across all tokens, and the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) notes that per-task orthogonal subspaces grow linearly with the number of tasks and meet an orthogonality dilemma when skills overlap. These limitations motivate the manuscripts' activation-space adapters gated by input.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[shuttleworth-2024-lora-intruder-dimensions]]; [[yang-2025-n-lora]]; [[wu-2025-sd-lora]].

## BibTeX

```bibtex
@inproceedings{wang2023olora,
  author    = {Wang, Xiao and Chen, Tianze and Ge, Qiming and Xia, Han and Bao, Rong and Zheng, Rui and Zhang, Qi and Gui, Tao and Huang, Xuanjing},
  title     = {Orthogonal Subspace Learning for Language Model Continual Learning},
  booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2023},
  year      = {2023},
  eprint    = {2310.14152},
  archivePrefix = {arXiv}
}
```
