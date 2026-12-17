---
type: reference
title: "Inference-Time Intervention: Eliciting Truthful Answers from a Language Model"
aliases: ["li2023iti", "Inference-Time Intervention", "ITI"]
authors: ["Kenneth Li", "Oam Patel", "Fernanda Viégas", "Hanspeter Pfister", "Martin Wattenberg"]
year: 2023
venue: "Advances in Neural Information Processing Systems 36 (NeurIPS 2023)"
doi: ""
arxiv: "2306.03341"
url: "https://arxiv.org/abs/2306.03341"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Inference-Time Intervention: Eliciting Truthful Answers from a Language Model

> [!info] Citation
> Li, K., Patel, O., Viégas, F., Pfister, H., Wattenberg, M. (2023). *Inference-Time Intervention: Eliciting Truthful Answers from a Language Model*. Advances in Neural Information Processing Systems 36. [arXiv](https://arxiv.org/abs/2306.03341)

Reading basis: arXiv abstract (arXiv API record, v6, comment "NeurIPS 2023 spotlight"); full text not read.

## TL;DR

Shifting activations along "truthful" directions in a small number of attention heads at inference time substantially improves a language model's truthfulness.

## Problem & setting

Inference-Time Intervention (ITI) shifts model activations during inference along a set of directions across a limited number of attention heads, with the directions located from a few hundred examples.

## Key results

ITI substantially improves LLaMA models on TruthfulQA; on the instruction-finetuned Alpaca, truthfulness rises from 32.5% to 65.1%. There is a trade-off between truthfulness and helpfulness that is controlled by the intervention strength. The method is cheap, minimally invasive and data-efficient compared with RLHF. The authors suggest that models may represent the likelihood of truth internally even while producing falsehoods.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites ITI as one of the linear representation interventions, with Activation Addition, Representation Engineering and Contrastive Activation Addition, that steer behavior by adding fixed directions to intermediate residual states or attention heads. These static interventions are the baseline against which the manuscript's conditional, evolved SAE-span graft is positioned.

## Cross-links

[[Mechanistic interpretability of attention]]; [[lee-2025-conditional-activation-steering]]; [[li-2025-fairsteer]]; [[harkness-2026-input-dependent-steering]].

## BibTeX

```bibtex
@inproceedings{li2023iti,
  author    = {Li, Kenneth and Patel, Oam and Vi{\'e}gas, Fernanda and Pfister, Hanspeter and Wattenberg, Martin},
  title     = {Inference-Time Intervention: Eliciting Truthful Answers from a Language Model},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {36},
  year      = {2023}
}
```
