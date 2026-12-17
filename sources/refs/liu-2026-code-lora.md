---
type: reference
title: "CoDe-LoRA: Mitigating the Orthogonality Dilemma in Continual Learning of LLMs via Knowledge Consolidation and Decoupling"
aliases: ["liu2026codelora", "CoDe-LoRA"]
authors: ["Maoqi Liu", "Quan Fang", "Yufei He"]
year: 2026
venue: "Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing, 27223-27239"
doi: "10.18653/2026.emnlp-main.1188"
arxiv: "2610.08312"
url: "https://aclanthology.org/2026.emnlp-main.1188/"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# CoDe-LoRA: Mitigating the Orthogonality Dilemma in Continual Learning of LLMs via Knowledge Consolidation and Decoupling

> [!info] Citation
> Liu, M., Fang, Q., He, Y. (2026). *CoDe-LoRA: Mitigating the Orthogonality Dilemma in Continual Learning of LLMs via Knowledge Consolidation and Decoupling*. Proceedings of EMNLP 2026, 27223-27239. [ACL Anthology](https://aclanthology.org/2026.emnlp-main.1188/), [arXiv](https://arxiv.org/abs/2610.08312)

Reading basis: abstract (ACL Anthology record); full text not read. The DOI is recorded as the ACL Anthology lists it.

## TL;DR

Orthogonal-subspace continual LoRA isolates tasks so strictly that related tasks cannot share representations; CoDe-LoRA splits learning into consolidation of shared knowledge and decoupling of task-specific knowledge.

## Problem & setting

Continual learning methods for language models such as O-LoRA place each task's low-rank update in an orthogonal subspace to prevent forgetting. The authors call the resulting failure the "Orthogonality Dilemma": rigid isolation blocks the transfer and accumulation of shared representations across semantically related tasks.

## Key results

CoDe-LoRA is replay-free. It consolidates universal knowledge with an adaptive null-space projection and decouples task-specific knowledge with semantic routing. The authors report that it outperforms prior methods on several continual learning benchmarks.

## Relevance to this research

Both LLM adapter manuscripts cite it for the orthogonality dilemma: weight-space continual adapters that keep tasks orthogonal forget or fail to transfer when task subspaces overlap. The adapter-grafting manuscript uses this, with spectral intruder dimensions and linear adapter growth, to motivate an additive graft confined to a curated SAE span and gated off on unrelated prompts. The plasticity-collateral frontier manuscript lists it among continual LoRA variants in its related work.

## Cross-links

[[hu-2022-lora]]; [[liang-2024-inflora]]; [[chen-2026-janus-lora]]; [[biderman-2024-lora-forgets-less]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{liu2026codelora,
  author    = {Liu, Maoqi and Fang, Quan and He, Yufei},
  title     = {{CoDe-LoRA}: Mitigating the Orthogonality Dilemma in Continual Learning of {LLMs} via Knowledge Consolidation and Decoupling},
  booktitle = {Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages     = {27223--27239},
  year      = {2026}
}
```
