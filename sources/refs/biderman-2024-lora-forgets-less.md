---
type: reference
title: "LoRA Learns Less and Forgets Less"
aliases: ["biderman2024lora"]
authors: ["Dan Biderman", "Jacob Portes", "Jose Javier Gonzalez Ortiz", "Mansheej Paul", "Philip Greengard", "Connor Jennings", "Daniel King", "Sam Havens", "Vitaliy Chiley", "Jonathan Frankle", "Cody Blakeney", "John P. Cunningham"]
year: 2024
venue: "Transactions on Machine Learning Research (August 2024, Featured Certification)"
doi: ""
arxiv: "2405.09673"
url: "https://openreview.net/forum?id=aloEru2qCG"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# LoRA Learns Less and Forgets Less

> [!info] Citation
> Biderman, D., Portes, J., Gonzalez Ortiz, J. J., et al. (2024). *LoRA Learns Less and Forgets Less*. Transactions on Machine Learning Research. arXiv:2405.09673. [arXiv](https://arxiv.org/abs/2405.09673)

Reading basis: arXiv abstract (arXiv API record, v2, which states TMLR acceptance); full text not read.

## TL;DR

Compared with full finetuning on programming and mathematics, LoRA learns the target domain less well but preserves the base model's performance outside that domain better, and full finetuning learns perturbations of much higher rank than typical LoRA configurations.

## Problem & setting

LoRA trains only low-rank perturbations of selected weight matrices. The paper compares it with full finetuning in both instruction finetuning and continued pretraining regimes, measuring target-domain learning and forgetting of source-domain abilities.

## Key results

In standard low-rank settings LoRA substantially underperforms full finetuning on the target domain but forgets less, more than weight decay or dropout do as regularizers, and keeps generations more diverse. Full finetuning learns perturbations whose rank is ten to one hundred times that of typical LoRA, which may explain the gap. The authors close with best practices for LoRA finetuning.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites it for the distinct forgetting regime of sequential LoRA updates and the plasticity-collateral frontier manuscript for the learn-less-forget-less profile of continual low-rank adaptation. Both use it to place their bounded SAE-span grafts on the plasticity-stability axis against weight-space PEFT.

## Cross-links

[[Transfer learning]]; [[chen-2026-janus-lora]]; [[dinh-2026-graft-lora-reuse]]; [[dohare-2024-loss-of-plasticity]].
