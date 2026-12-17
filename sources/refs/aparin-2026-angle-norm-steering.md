---
type: reference
title: "A Geometric Account of Activation Steering through Angle-Norm Decomposition"
aliases: ["aparin2026anglenorm"]
authors: ["Georgii Aparin", "Tatiana Gaintseva"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2606.06735"
url: "https://arxiv.org/abs/2606.06735"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# A Geometric Account of Activation Steering through Angle-Norm Decomposition

> [!info] Citation
> Aparin, G., Gaintseva, T. (2026). *A Geometric Account of Activation Steering through Angle-Norm Decomposition*. arXiv:2606.06735. [arXiv](https://arxiv.org/abs/2606.06735)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read. The manuscripts' bib entry gives the first author as Gleb Aparin; the primary record gives Georgii Aparin.

## TL;DR

Activation-steering interventions are decomposed into an angular part (alignment of a token with a concept direction) and a radial part (the hidden-state norm). Concepts live mainly in angular structure, but the norm still governs the stability and downstream effects of steering.

## Problem & setting

Additive steering adds a scaled vector to the residual stream; spherical steering methods rotate instead, on the assumption that the norm carries no concept information. The paper runs a controlled study to separate the angular and radial effects of each intervention.

## Key results

Across seven language models, steering methods are found to differ mainly in how they couple angle change and norm change. Concepts are represented primarily angularly, which supports the motivation for spherical methods, while norm changes matter for stability. The authors recommend parameterizing steering by separate angular and radial components rather than one additive coefficient.

## Relevance to this research

Both the evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript cite it, with related work on selective norm-preserving steering, for the angle-norm stability trade-off. Their residual grafts bound the write vector with a relative radial cap, which is the design choice this geometry bears on: how much of an intervention changes direction and how much changes the residual norm.

## Cross-links

[[Mechanistic interpretability of attention]]; [[dang-2026-selective-steering]]; [[abdullaev-2026-chars-steering]]; [[chalnev-2024-sae-targeted-steering]].
