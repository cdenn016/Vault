---
type: reference
title: "UltraEdit: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models"
aliases: ["gu2026ultraedit", "UltraEdit"]
authors: ["Xiaojie Gu", "Ziying Huang", "Jia-Chen Gu", "Kai Zhang"]
year: 2026
venue: "Transactions on Machine Learning Research"
doi: ""
arxiv: "2505.14679"
url: "https://arxiv.org/abs/2505.14679"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# UltraEdit: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models

> [!info] Citation
> Gu, X., Huang, Z., Gu, J.-C., Zhang, K. (2026). *UltraEdit: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models*. Transactions on Machine Learning Research. [arXiv](https://arxiv.org/abs/2505.14679)

Reading basis: arXiv abstract (arXiv API record, v3, whose comment states TMLR 2026); full text not read. The first arXiv version carried the title ending "in Large Language Models".

## TL;DR

UltraEdit computes each edit's parameter shift in one step from a hidden state and its gradient, with a lifelong normalization of feature statistics, and scales lifelong editing to millions of edits.

## Problem & setting

Lifelong editing must support many efficient updates while preserving existing capabilities. Earlier editing paradigms are said to fall short of practical lifelong adaptation at scale. UltraEdit needs no training, no subject identification and no external memory.

## Key results

The abstract reports editing more than seven times faster than the previous best method with four times less VRAM, editing a 7B model on a 24GB consumer GPU, the UltraEditBench dataset of over two million editing pairs, support for up to two million edits, and superior performance across five datasets and six models.

## Relevance to this research

The plasticity-collateral frontier manuscript lists UltraEdit among locate-and-edit and parametric editors that modify feed-forward weights directly, in contrast with the trigger-gated and memory-based editors that leave base weights untouched, and with its own gated adapters that write into pretrained SAE concept subspaces.

## Cross-links

[[jiang-2025-anyedit]]; [[deng-2025-unke]]; [[fang-2025-alphaedit]]; [[hartvigsen-2023-grace]].

## BibTeX

```bibtex
@article{gu2026ultraedit,
  author  = {Gu, Xiaojie and Huang, Ziying and Gu, Jia-Chen and Zhang, Kai},
  title   = {{UltraEdit}: Training-, Subject-, and Memory-Free Lifelong Editing in Language Models},
  journal = {Transactions on Machine Learning Research},
  year    = {2026},
  eprint  = {2505.14679},
  archivePrefix = {arXiv}
}
```
