---
type: reference
title: "LoRA: Low-Rank Adaptation of Large Language Models"
aliases: ["hu2022lora", "LoRA", "Low-Rank Adaptation"]
authors: ["Edward J. Hu", "Yelong Shen", "Phillip Wallis", "Zeyuan Allen-Zhu", "Yuanzhi Li", "Shean Wang", "Lu Wang", "Weizhu Chen"]
year: 2022
venue: "International Conference on Learning Representations (ICLR 2022)"
doi: ""
arxiv: "2106.09685"
url: "https://openreview.net/forum?id=nZeVKeeFYf9"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# LoRA: Low-Rank Adaptation of Large Language Models

> [!info] Citation
> Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., Chen, W. (2022). *LoRA: Low-Rank Adaptation of Large Language Models*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2106.09685), [OpenReview](https://openreview.net/forum?id=nZeVKeeFYf9)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read.

## TL;DR

LoRA freezes pretrained weights and trains a low-rank update $\Delta W = BA$ in each layer, cutting trainable parameters by orders of magnitude without added inference latency.

## Problem & setting

Full fine-tuning of very large models (GPT-3 175B is the running example) is impractical to deploy per task. LoRA injects trainable rank-decomposition matrices into each Transformer layer while keeping the pretrained weights fixed.

## Key results

Relative to fine-tuning GPT-3 175B with Adam, LoRA reduces trainable parameters by a factor of 10,000 and GPU memory by a factor of three. It matches or exceeds fine-tuning quality on RoBERTa, DeBERTa, GPT-2 and GPT-3, with higher training throughput and, unlike adapters, no extra inference latency. The paper also studies rank deficiency in language model adaptation.

## Relevance to this research

Both LLM adapter manuscripts use LoRA as the reference weight-space adapter. They cite it for global modification of projections across all tokens, and with follow-up work for its continual-learning profile: learning less and forgetting less, accumulating spectral intruder dimensions over sequential tasks, and facing an orthogonality dilemma on overlapping tasks. The manuscripts' gated SAE-span adapters are positioned as residual-space alternatives that are dormant on unrelated prompts.

## Cross-links

[[houlsby-2019-adapters]]; [[liang-2024-inflora]]; [[liu-2026-code-lora]]; [[biderman-2024-lora-forgets-less]]; [[chen-2026-janus-lora]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{hu2022lora,
  author    = {Hu, Edward J. and Shen, Yelong and Wallis, Phillip and Allen-Zhu, Zeyuan and Li, Yuanzhi and Wang, Shean and Wang, Lu and Chen, Weizhu},
  title     = {{LoRA}: Low-Rank Adaptation of Large Language Models},
  booktitle = {International Conference on Learning Representations},
  year      = {2022},
  url       = {https://openreview.net/forum?id=nZeVKeeFYf9}
}
```
