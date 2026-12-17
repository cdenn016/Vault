---
type: reference
title: "GRAFT: Cross-Backbone LoRA Reuse for Continual Language and Multimodal Learning"
aliases: ["dinh2026graft"]
authors: ["Ha Pham Thien Dinh", "Ming Liu", "Jiesi Guo", "Matteo Vergani", "Kewen Liao"]
year: 2026
venue: "arXiv preprint; accepted at ALTA 2026 per the arXiv record"
doi: ""
arxiv: "2611.18638"
url: "https://arxiv.org/abs/2611.18638"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# GRAFT: Cross-Backbone LoRA Reuse for Continual Language and Multimodal Learning

> [!info] Citation
> Dinh, H. P. T., Liu, M., Guo, J., Vergani, M., Liao, K. (2026). *GRAFT: Cross-Backbone LoRA Reuse for Continual Language and Multimodal Learning*. arXiv:2611.18638. [arXiv](https://arxiv.org/abs/2611.18638)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read. The manuscripts' bib entry gives only the arXiv preprint; the arXiv record states acceptance at ALTA 2026.

## TL;DR

GRAFT reuses pretrained LoRA adapters across different backbones by retrieving the most relevant adapter from a modality-aware library and mapping it into the target model through a learned linear bridge between feature spaces.

## Problem & setting

Pretrained LoRA adapters can normally only be reused on the backbone they were trained on, which blocks transfer of capabilities from language models to multimodal models in continual learning.

## Key results

Evaluated on ten Super-NaturalInstructions text tasks transferred from Qwen2.5 to Qwen2.5-VL and on five multimodal tasks, GRAFT improves over randomly initialized LoRA adapters on most tasks.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites it only to distinguish names: it is one of two unrelated methods called GRAFT (cross-backbone LoRA transfer), mentioned so that the manuscript's evolutionary adapter grafting into frozen LLMs is not confused with it.

## Cross-links

[[biderman-2024-lora-forgets-less]]; [[chen-2026-janus-lora]]; [[Transfer learning]].
