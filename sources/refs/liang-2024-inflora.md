---
type: reference
title: "InfLoRA: Interference-Free Low-Rank Adaptation for Continual Learning"
aliases: ["liang2024inflora", "InfLoRA"]
authors: ["Yan-Shuo Liang", "Wu-Jun Li"]
year: 2024
venue: "Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2024)"
doi: ""
arxiv: "2404.00228"
url: "https://arxiv.org/abs/2404.00228"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# InfLoRA: Interference-Free Low-Rank Adaptation for Continual Learning

> [!info] Citation
> Liang, Y.-S., Li, W.-J. (2024). *InfLoRA: Interference-Free Low-Rank Adaptation for Continual Learning*. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition. [arXiv](https://arxiv.org/abs/2404.00228)

Reading basis: arXiv abstract (arXiv API record, v3, comment "Accepted by ... CVPR 2024"); full text not read.

## TL;DR

InfLoRA continually fine-tunes a frozen pretrained model through injected low-rank parameters whose effect is confined to a subspace designed so that each new task does not interfere with old ones.

## Problem & setting

Continual learning must balance stability on old tasks with plasticity for new ones. Parameter-efficient fine-tuning methods for continual learning mostly ignore interference of new tasks with old tasks. InfLoRA reparameterizes the pretrained weights with a few injected parameters and shows that tuning them equals tuning the pretrained weights within a subspace.

## Key results

The subspace is designed to eliminate interference of the new task with old tasks, giving a good stability-plasticity trade-off, and InfLoRA outperforms prior continual learning methods on multiple datasets.

## Relevance to this research

Both LLM adapter manuscripts cite InfLoRA with O-LoRA as orthogonal-subspace continual adapters. The adapter-grafting manuscript notes their linear growth in adapter count with tasks and, through CoDe-LoRA, the orthogonality dilemma on overlapping skills; the plasticity-collateral frontier manuscript lists InfLoRA among continual LoRA variants that mitigate parameter collision. Both contrast this weight-space isolation with residual writes confined to SAE concept subspaces.

## Cross-links

[[hu-2022-lora]]; [[liu-2026-code-lora]]; [[chen-2026-janus-lora]]; [[biderman-2024-lora-forgets-less]].

## BibTeX

```bibtex
@inproceedings{liang2024inflora,
  author    = {Liang, Yan-Shuo and Li, Wu-Jun},
  title     = {{InfLoRA}: Interference-Free Low-Rank Adaptation for Continual Learning},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  year      = {2024}
}
```
