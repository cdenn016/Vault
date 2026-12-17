---
type: reference
title: "MELO: Enhancing Model Editing with Neuron-Indexed Dynamic LoRA"
aliases: ["yu2024melo", "MELO"]
authors: ["Lang Yu", "Qin Chen", "Jie Zhou", "Liang He"]
year: 2024
venue: "Proceedings of the 38th AAAI Conference on Artificial Intelligence (AAAI 2024)"
doi: ""
arxiv: "2312.11795"
url: "https://arxiv.org/abs/2312.11795"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# MELO: Enhancing Model Editing with Neuron-Indexed Dynamic LoRA

> [!info] Citation
> Yu, L., Chen, Q., Zhou, J., He, L. (2024). *MELO: Enhancing Model Editing with Neuron-Indexed Dynamic LoRA*. AAAI 2024. [arXiv:2312.11795](https://arxiv.org/abs/2312.11795)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

MELO is a plug-in model editor that stores edits in LoRA blocks and uses an internal vector database to index which blocks to activate for a given input, so edits apply only to targeted inputs.

## Problem and setting

Existing editors seldom cover all desired editing properties and can be computationally expensive.

## Key results

On sequential editing for document classification, question answering and hallucination correction, the authors report the best editing performance among compared methods with the fewest trainable parameters and lowest compute.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites MELO among memory-based, trigger-gated editors that avoid mutating base weights; MELO indexes dynamic LoRA blocks by a codebook, a discrete form of the input gating that the manuscript implements continuously in activation space.

## Cross-links

[[wang-2024-wise]]; [[wang-2025-microedit]]; [[yang-2024-butterfly-effect-editing]].

## BibTeX

```bibtex
@inproceedings{yu2024melo,
  author    = {Yu, Lang and Chen, Qin and Zhou, Jie and He, Liang},
  title     = {{MELO}: Enhancing Model Editing with Neuron-Indexed Dynamic {LoRA}},
  booktitle = {Proceedings of the AAAI Conference on Artificial Intelligence (AAAI)},
  year      = {2024},
  eprint    = {2312.11795},
  archivePrefix = {arXiv}
}
```
