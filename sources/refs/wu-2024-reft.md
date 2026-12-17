---
type: reference
title: "ReFT: Representation Finetuning for Language Models"
aliases: ["wu2024reft", "ReFT", "LoReFT", "Representation Finetuning"]
authors: ["Zhengxuan Wu", "Aryaman Arora", "Zheng Wang", "Atticus Geiger", "Dan Jurafsky", "Christopher D. Manning", "Christopher Potts"]
year: 2024
venue: "Advances in Neural Information Processing Systems (NeurIPS 2024)"
doi: ""
arxiv: "2404.03592"
url: "https://arxiv.org/abs/2404.03592"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# ReFT: Representation Finetuning for Language Models

> [!info] Citation
> Wu, Z., Arora, A., Wang, Z., Geiger, A., Jurafsky, D., Manning, C. D., Potts, C. (2024). *ReFT: Representation Finetuning for Language Models*. NeurIPS 2024. [arXiv:2404.03592](https://arxiv.org/abs/2404.03592)

Reading basis: arXiv abstract page (abstract only); the NeurIPS venue is taken from the bib entry. Retrieved December 10, 2026.

## TL;DR

Representation Finetuning (ReFT) keeps the base model frozen and learns task-specific interventions on hidden representations. Its main instance, LoReFT, intervenes within a learned low-rank linear subspace of the hidden representation.

## Problem and setting

Parameter-efficient fine-tuning updates a small set of weights. Since interpretability work shows that hidden representations carry rich semantics, the authors propose editing representations instead.

## Key results

LoReFT and a cheaper ablation are drop-in replacements for PEFT methods, with interventions reported to be 15 to 65 times more parameter-efficient than LoRA, and they give the best efficiency-performance trade-off on commonsense and arithmetic reasoning, instruction tuning and GLUE.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite LoReFT as the main representation-space alternative to weight-space LoRA: it adapts frozen transformers directly in activation space with high parameter efficiency, but its dense affine intervention is active on every prompt, shifts off-topic next-token distributions, and couples sequential updates in a shared subspace. The manuscripts' sparse, input-gated adapters are positioned against this.

## Cross-links

[[Mechanistic interpretability of attention]]; [[wu-2025-axbench]]; [[zhang-2020-side-tuning]]; [[shuttleworth-2024-lora-intruder-dimensions]].

## BibTeX

```bibtex
@inproceedings{wu2024reft,
  author    = {Wu, Zhengxuan and Arora, Aryaman and Wang, Zheng and Geiger, Atticus and Jurafsky, Dan and Manning, Christopher D. and Potts, Christopher},
  title     = {{ReFT}: Representation Finetuning for Language Models},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2024},
  eprint    = {2404.03592},
  archivePrefix = {arXiv}
}
```
