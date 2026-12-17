---
type: reference
title: "Steering Llama 2 via Contrastive Activation Addition"
aliases: ["panickssery2024caa"]
authors: ["Nina Panickssery (published as Nina Rimsky)", "Nick Gabrieli", "Julian Schulz", "Meg Tong", "Evan Hubinger", "Alexander Matt Turner"]
year: 2024
venue: "Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL 2024), Volume 1: Long Papers, pp. 15504-15522"
doi: "10.18653/v1/2024.acl-long.828"
arxiv: "2312.06681"
url: "https://doi.org/10.18653/v1/2024.acl-long.828"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Steering Llama 2 via Contrastive Activation Addition

> [!info] Citation
> Nina Panickssery (published as Nina Rimsky), Nick Gabrieli, Julian Schulz, Meg Tong, Evan Hubinger, Alexander Matt Turner (2024). *Steering Llama 2 via Contrastive Activation Addition*. Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL 2024), Volume 1: Long Papers, pp. 15504-15522. [DOI](https://doi.org/10.18653/v1/2024.acl-long.828), [arXiv](https://arxiv.org/abs/2312.06681)

arXiv abstract page and ACL Anthology record, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Contrastive Activation Addition (CAA) computes a steering vector as the mean difference of residual-stream activations between paired positive and negative examples of a behavior, then adds it with a positive or negative coefficient at every token position after the prompt.

## Problem & setting

Controlling specific behaviors of a chat model (for example sycophancy or hallucination) at inference time without finetuning.

## Key results

On Llama 2 Chat, with multiple-choice behavioral datasets and open-ended generation, CAA changes the targeted behaviors, works on top of finetuning and system prompts, and, per the abstract, costs little general capability.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) as a static activation-steering method: a fixed added direction cannot switch off on unrelated prompts. The manuscript's adapters are designed against exactly this, adding SAE-span directions only when a gate opens. The ACL Anthology record lists the first author as Nina Rimsky; the arXiv record and the manuscripts' bib entry use Nina Panickssery, the same author.

## Cross-links

[[mayne-2024-sae-steering-vectors]]; [[scalena-2024-dynamic-activation-composition]]; [[park-2024-linear-representation-hypothesis]].

## BibTeX

```bibtex
@inproceedings{panickssery2024caa,
  author        = {Panickssery, Nina and Gabrieli, Nick and Schulz, Julian and Tong, Meg and Hubinger, Evan and Turner, Alexander Matt},
  title         = {Steering Llama 2 via Contrastive Activation Addition},
  booktitle     = {Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  pages         = {15504--15522},
  eprint        = {2312.06681},
  archivePrefix = {arXiv},
  year          = {2024},
  doi           = {10.18653/v1/2024.acl-long.828}
}
```
