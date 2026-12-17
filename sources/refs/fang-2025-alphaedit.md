---
type: reference
title: "AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models"
aliases: ["fang2025alphaedit", "AlphaEdit"]
authors: ["Junfeng Fang", "Houcheng Jiang", "Kun Wang", "Yunshan Ma", "Jie Shi", "Xiang Wang", "Xiangnan He", "Tat-Seng Chua"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2410.02355"
url: "https://arxiv.org/abs/2410.02355"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models

> [!info] Citation
> Fang, J., Jiang, H., Wang, K., Ma, Y., Shi, J., Wang, X., He, X., Chua, T.-S. (2025). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. ICLR 2025. arXiv:2410.02355. [arXiv](https://arxiv.org/abs/2410.02355)

Reading basis: abstract (OpenAlex record of the ICLR version, linked to arXiv:2410.02355); full text not read.

## TL;DR

AlphaEdit projects a locate-then-edit weight perturbation onto the null space of the keys of preserved knowledge before applying it, so outputs on preserved knowledge are provably unchanged.

## Problem & setting

Locate-then-edit methods perturb located parameters to insert new facts, and the perturbation disrupts preserved knowledge, especially over sequential edits.

## Key results

The authors prove that the null-space projection leaves post-edit outputs on preserved knowledge unchanged. On LLaMA3, GPT2-XL and GPT-J, adding the projection (a single line of code) improves most locate-then-edit methods, by 36.7 percent on average according to the abstract.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript cite it as the representative null-space projection editor, which slows collateral decay but, according to later evaluations they cite, still degrades over long edit horizons. The null-space construction is the linear-algebraic analogue of their subspace containment of residual writes.

## Cross-links

[[deng-2025-unke]]; [[cohen-2024-rippleedits]]; [[che-2026-bispace]]; [[Grassmann Manifold]].
