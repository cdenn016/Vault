---
type: reference
title: "Decoupled Knowledge Retrieval and Compact Memory Enable Reliable Lifelong Model Editing"
aliases: ["che2026bispace", "BiSpace"]
authors: ["Yue Che", "Jingze Wang", "Guoyi Chen", "Yujie Wu", "Xuming Ran", "Mingkun Xu"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2611.25861"
url: "https://arxiv.org/abs/2611.25861"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Decoupled Knowledge Retrieval and Compact Memory Enable Reliable Lifelong Model Editing

> [!info] Citation
> Che, Y., Wang, J., Chen, G., Wu, Y., Ran, X., Xu, M. (2026). *Decoupled Knowledge Retrieval and Compact Memory Enable Reliable Lifelong Model Editing*. arXiv:2611.25861. [arXiv](https://arxiv.org/abs/2611.25861)

Reading basis: arXiv abstract (arXiv API record, v1). The arXiv listing writes the third author as "Chen Guoyi"; the bib entry's reading (given name Guoyi, family name Chen) is kept. Full text not read.

## TL;DR

BiSpace is a memory-based lifelong editor that retrieves relevant edits in an external semantic space and injects them into the internal representation space of the LLM through sparse, storage-efficient updates.

## Problem & setting

Memory-based editors keep base parameters fixed, but their storage grows linearly with the number of edits and their retrieval degrades as edits accumulate.

## Key results

Decoupling retrieval from injection across two representation spaces shrinks per-entry storage to about a tenth of the original and remains stable over long edit sequences (up to 16K edits). On a harder benchmark the abstract reports an improvement in overall performance of more than 23 percent over existing methods.

## Relevance to this research

The plasticity-collateral frontier manuscript lists it with SERAC, GRACE, WISE and RECIPE among trigger-gated and memory-based editors that avoid mutating base weights, and notes that none of them constrains residual writes to pretrained SAE concept subspaces. That constraint is the manuscript's distinguishing design choice.

## Cross-links

[[chen-2024-recipe]]; [[fang-2025-alphaedit]]; [[Memory-Augmented Networks]]; [[Associative Memory]].
