---
type: reference
title: "Everything is Editable: Extend Knowledge Editing to Unstructured Data in Large Language Models"
aliases: ["deng2025unke", "UnKE"]
authors: ["Jingcheng Deng", "Zihao Wei", "Liang Pang", "Hanxing Ding", "Huawei Shen", "Xueqi Cheng"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2405.15349"
url: "https://arxiv.org/abs/2405.15349"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Everything is Editable: Extend Knowledge Editing to Unstructured Data in Large Language Models

> [!info] Citation
> Deng, J., Wei, Z., Pang, L., Ding, H., Shen, H., Cheng, X. (2025). *Everything is Editable: Extend Knowledge Editing to Unstructured Data in Large Language Models*. ICLR 2025. arXiv:2405.15349. [arXiv](https://arxiv.org/abs/2405.15349)

Reading basis: abstract (OpenAlex record of the ICLR version, linked to arXiv:2405.15349); full text not read.

## TL;DR

UnKE extends locate-and-edit knowledge editing from structured triples to long-form unstructured knowledge by replacing local layer key-value storage with non-local block storage and term-driven optimization with cause-driven optimization.

## Problem & setting

Editors such as MEMIT assume knowledge is stored as local key-value pairs in single layers and optimize the representation of a located subject term. Much real-world knowledge is long, noisy and unstructured, and these assumptions fail for it.

## Key results

In the layer dimension, non-local block key-value storage increases the capacity of the key-value pairs and includes attention-layer knowledge. In the token dimension, cause-driven optimization edits the last token directly while preserving context. The abstract reports strong results on a new unstructured editing benchmark (UnKEBench) and on structured datasets.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it among locate-and-edit methods that modify feed-forward weights directly, the parametric editing family against which it sets residual writes confined to SAE concept subspaces.

## Cross-links

[[fang-2025-alphaedit]]; [[cohen-2024-rippleedits]]; [[Associative Memory]].
