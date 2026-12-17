---
type: reference
title: "Merge before Forget: A Single LoRA Continual Learning via Continual Merging"
aliases: ["qiao2026mbf"]
authors: ["Fuli Qiao", "Mehrdad Mahdavi"]
year: 2026
venue: "International Conference on Learning Representations (ICLR 2026)"
doi: ""
arxiv: "2512.23017"
url: "https://arxiv.org/abs/2512.23017"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Merge before Forget: A Single LoRA Continual Learning via Continual Merging

> [!info] Citation
> Fuli Qiao, Mehrdad Mahdavi (2026). *Merge before Forget: A Single LoRA Continual Learning via Continual Merging*. International Conference on Learning Representations (ICLR 2026). [arXiv](https://arxiv.org/abs/2512.23017)

arXiv abstract page and ICLR 2026 poster listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Continual learning with a single LoRA: each new task's LoRA is initialized from an orthogonal basis extracted from the previous one and then merged sequentially into one unified LoRA, with time-aware scaling that treats the asymmetric LoRA factors differently.

## Problem & setting

LoRA continual learning methods usually keep and freeze earlier LoRAs or generate replay representations, so memory grows with the number of tasks, and without an effective merging mechanism tasks interfere.

## Key results

The method keeps memory constant in the number of tasks, reduces interference between old and new tasks through orthogonal-basis initialization, and improves on asymmetric LoRA merging through adaptive scaling. The authors give a theoretical analysis of the design and experiments on continual learning benchmarks with Llama models.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the continual-merging approach to LoRA continual learning, in contrast to orthogonal-subspace methods whose adapter count grows linearly. The SAE adapter grafting manuscript (ufr_adapter_grafting) cites it for the claim that single-adapter merging remains order-sensitive; the abstract does not discuss task-order sensitivity, so that reading would need the full text to confirm.

## Cross-links

[[luo-2026-core-representation-finetuning-continual]]; [[pfeiffer-2021-adapterfusion]]; [[Transfer learning]].

## BibTeX

```bibtex
@inproceedings{qiao2026mbf,
  author        = {Qiao, Fuli and Mahdavi, Mehrdad},
  title         = {Merge before Forget: A Single LoRA Continual Learning via Continual Merging},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {2512.23017},
  archivePrefix = {arXiv},
  year          = {2026}
}
```
