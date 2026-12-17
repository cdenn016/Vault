---
type: reference
title: "SD-LoRA: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning"
aliases: ["wu2025sdlora", "SD-LoRA"]
authors: ["Yichen Wu", "Hongming Piao", "Long-Kai Huang", "Renzhen Wang", "Wanhua Li", "Hanspeter Pfister", "Deyu Meng", "Kede Ma", "Ying Wei"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2501.13198"
url: "https://arxiv.org/abs/2501.13198"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SD-LoRA: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning

> [!info] Citation
> Wu, Y., Piao, H., Huang, L.-K., Wang, R., Li, W., Pfister, H., Meng, D., Ma, K., Wei, Y. (2025). *SD-LoRA: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning*. ICLR 2025. [arXiv:2501.13198](https://arxiv.org/abs/2501.13198)

Reading basis: arXiv abstract page (abstract only); the ICLR venue is taken from the bib entry. Retrieved December 10, 2026.

## TL;DR

SD-LoRA separates the learning of the magnitude and the direction of LoRA components for class-incremental learning with foundation models, without a growing adapter pool, stored past data, or an adapter-selection step at inference.

## Problem and setting

Prompt- and LoRA-based continual learners usually grow pools of prompts or adapters or store old samples, which scales poorly with the number of tasks.

## Key results

Empirical and theoretical analysis indicates that SD-LoRA follows a low-loss path into a region where the low-loss sets of all learned tasks overlap, balancing stability and plasticity. Two more parameter-efficient variants are given, and experiments on several benchmarks and foundation models support the method.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites SD-LoRA as the decoupled-scaling variant in its survey of continual LoRA methods, the weight-space family whose global, all-token updates the manuscript contrasts with gated activation-space editing.

## Cross-links

[[wang-2023-o-lora]]; [[yang-2025-n-lora]]; [[shuttleworth-2024-lora-intruder-dimensions]].

## BibTeX

```bibtex
@inproceedings{wu2025sdlora,
  author    = {Wu, Yichen and Piao, Hongming and Huang, Long-Kai and Wang, Renzhen and Li, Wanhua and Pfister, Hanspeter and Meng, Deyu and Ma, Kede and Wei, Ying},
  title     = {{SD-LoRA}: Scalable Decoupled Low-Rank Adaptation for Class Incremental Learning},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  eprint    = {2501.13198},
  archivePrefix = {arXiv}
}
```
