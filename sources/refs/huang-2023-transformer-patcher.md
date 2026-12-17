---
type: reference
title: "Transformer-Patcher: One Mistake worth One Neuron"
aliases: ["huang2023tpatcher", "T-Patcher", "Transformer-Patcher"]
authors: ["Zeyu Huang", "Yikang Shen", "Xiaofeng Zhang", "Jie Zhou", "Wenge Rong", "Zhang Xiong"]
year: 2023
venue: "International Conference on Learning Representations (ICLR 2023)"
doi: ""
arxiv: "2301.09785"
url: "https://arxiv.org/abs/2301.09785"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Transformer-Patcher: One Mistake worth One Neuron

> [!info] Citation
> Huang, Z., Shen, Y., Zhang, X., Zhou, J., Rong, W., Xiong, Z. (2023). *Transformer-Patcher: One Mistake worth One Neuron*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2301.09785)

Reading basis: arXiv abstract (arXiv API record, v1, comment "accepted in ICLR 2023"); full text not read.

## TL;DR

Transformer-Patcher fixes a stream of model mistakes one at a time by adding and training a few neurons in the last feed-forward layer per mistake.

## Problem & setting

Model editing work mostly fixes one mistake, but deployed models make mistakes continually. The authors define Sequential Model Editing (SME) and find that most existing editors perform poorly in that setting.

## Key results

Adding and training a few neurons in the last feed-forward layer corrects up to thousands of errors in sequence (reliability), generalizes to equivalent inputs (generality) and retains accuracy on unrelated inputs (locality), on classification and generation tasks. It outperforms fine-tuning and hypernetwork editors for SME.

## Relevance to this research

The plasticity-collateral frontier manuscript lists T-Patcher among memory-based and trigger-gated editors that defer matched prompts to auxiliary modules instead of mutating base weights; here the auxiliary module is a set of appended neurons, one or a few per mistake. It is a precedent for the manuscript's gated adapters, whose units are activated only by their trigger region.

## Cross-links

[[hartvigsen-2023-grace]]; [[chen-2024-recipe]]; [[gupta-2024-editing-forgetting]].

## BibTeX

```bibtex
@inproceedings{huang2023tpatcher,
  author    = {Huang, Zeyu and Shen, Yikang and Zhang, Xiaofeng and Zhou, Jie and Rong, Wenge and Xiong, Zhang},
  title     = {{Transformer-Patcher}: One Mistake worth One Neuron},
  booktitle = {International Conference on Learning Representations},
  year      = {2023}
}
```
