---
type: reference
title: "The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks"
aliases: ["zhong2023clockpizza", "The Clock and the Pizza"]
authors: ["Ziqian Zhong", "Ziming Liu", "Max Tegmark", "Jacob Andreas"]
year: 2023
venue: "Advances in Neural Information Processing Systems (NeurIPS 2023)"
doi: ""
arxiv: "2306.17844"
url: "https://arxiv.org/abs/2306.17844"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks

> [!info] Citation
> Zhong, Z., Liu, Z., Tegmark, M., Andreas, J. (2023). *The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks*. NeurIPS 2023. [arXiv:2306.17844](https://arxiv.org/abs/2306.17844)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Networks trained on modular addition do not reliably rediscover one known algorithm: small changes in hyperparameters and initialization yield the familiar Clock algorithm, a new Pizza algorithm, more complex procedures, or several algorithms running in parallel.

## Problem and setting

Mechanistic interpretability work had found networks implementing known algorithms on algorithmic tasks. The paper asks whether such discovery is reliable, using modular addition as the test case.

## Key results

Algorithm discovery is sensitive to training details, and even simple learning problems admit a diversity of solutions, which the authors argue calls for new analysis tools.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper, with grokking work on modular arithmetic, as the algorithmic-task audits of how gradient-trained networks represent structure, and builds a cyclic-group torus environment with exact harmonic concepts as a companion to these studies, used to compare an evolved UFR student with gradient-trained controls.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Unified Factored Representation (UFR)]]; [[kumar-2025-fer]].

## BibTeX

```bibtex
@inproceedings{zhong2023clockpizza,
  author    = {Zhong, Ziqian and Liu, Ziming and Tegmark, Max and Andreas, Jacob},
  title     = {The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2023},
  eprint    = {2306.17844},
  archivePrefix = {arXiv}
}
```
