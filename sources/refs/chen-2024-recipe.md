---
type: reference
title: "Lifelong Knowledge Editing for LLMs with Retrieval-Augmented Continuous Prompt Learning"
aliases: ["chen2024recipe", "RECIPE"]
authors: ["Qizhou Chen", "Taolin Zhang", "Xiaofeng He", "Dongyang Li", "Chengyu Wang", "Longtao Huang", "Hui Xue"]
year: 2024
venue: "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP 2024), pages 13565-13580"
doi: "10.18653/v1/2024.emnlp-main.751"
arxiv: ""
url: "https://aclanthology.org/2024.emnlp-main.751/"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Lifelong Knowledge Editing for LLMs with Retrieval-Augmented Continuous Prompt Learning

> [!info] Citation
> Chen, Q., Zhang, T., He, X., Li, D., Wang, C., Huang, L., Xue, H. (2024). *Lifelong Knowledge Editing for LLMs with Retrieval-Augmented Continuous Prompt Learning*. EMNLP 2024, 13565-13580. [DOI](https://doi.org/10.18653/v1/2024.emnlp-main.751)

Reading basis: ACL Anthology abstract page and the OpenAlex abstract; full text not read.

## TL;DR

RECIPE edits a language model over a long sequence of updates by converting each knowledge statement into a short continuous prompt, retrieving the relevant prompt at query time, and gating retrieval with a learned Knowledge Sentinel threshold.

## Problem & setting

Single and batch editors degrade under lifelong editing because of catastrophic forgetting, and earlier retrieval-based editors integrate retrieved knowledge slowly.

## Key results

Knowledge statements become continuous prompts prefixed to the query embedding. The Knowledge Sentinel computes a dynamic threshold deciding whether the repository holds relevant knowledge, and the retriever and prompt encoder are trained jointly for reliability, generality and locality. The authors report better editing performance than baselines with preserved general ability and fast editing and inference.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it among trigger-gated, memory-based editors that defer matched prompts to auxiliary modules rather than modifying base weights. The manuscript positions its gated SAE-span adapters in the same family but distinguishes them by writing only within pretrained SAE concept subspaces.

## Cross-links

[[che-2026-bispace]]; [[fang-2025-alphaedit]]; [[cohen-2024-rippleedits]]; [[Memory-Augmented Networks]].
