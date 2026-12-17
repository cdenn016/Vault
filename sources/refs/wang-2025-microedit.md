---
type: reference
title: "MicroEdit: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing"
aliases: ["wang2025microedit", "MicroEdit"]
authors: ["Shiqi Wang", "Qi Wang", "Runliang Niu", "He Kong", "Yi Chang"]
year: 2025
venue: "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025), pp. 33882-33896"
doi: "10.18653/v1/2025.emnlp-main.1719"
arxiv: ""
url: "https://aclanthology.org/2025.emnlp-main.1719/"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# MicroEdit: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing

> [!info] Citation
> Wang, S., Wang, Q., Niu, R., Kong, H., Chang, Y. (2025). *MicroEdit: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing*. EMNLP 2025, 33882-33896. [DOI](https://doi.org/10.18653/v1/2025.emnlp-main.1719)

Reading basis: ACL Anthology abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

MicroEdit performs lifelong knowledge editing at the level of individual neurons, using a sparse autoencoder to disentangle knowledge representations so that only a minimal set of neurons is changed for each edit.

## Problem and setting

Lifelong editors suffer from edit overshooting, where an edit leaks into unrelated knowledge, and from polysemantic neurons that make a single fact hard to change cleanly.

## Key results

The authors report that restricting edits to SAE-identified neurons narrows each edit's scope, reduces interference, and outperforms prior methods on lifelong question-answering and hallucination editing with LLaMA and Mistral models.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites MicroEdit as a weight-space editor that localizes edits to disentangled backbone neurons, adjacent to its own use of sparse-autoencoder structure to localize interventions; the difference is that the manuscript writes into an SAE decoder span in activation space rather than editing neurons.

## Cross-links

[[wang-2024-wise]]; [[yu-2024-melo]]; [[templeton-2024-scaling-monosemanticity]].

## BibTeX

```bibtex
@inproceedings{wang2025microedit,
  author    = {Wang, Shiqi and Wang, Qi and Niu, Runliang and Kong, He and Chang, Yi},
  title     = {{MicroEdit}: Neuron-level Knowledge Disentanglement and Localization in Lifelong Model Editing},
  booktitle = {Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  pages     = {33882--33896},
  year      = {2025},
  doi       = {10.18653/v1/2025.emnlp-main.1719}
}
```
