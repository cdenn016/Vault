---
type: reference
title: "A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights"
aliases: ["sah2026cpu"]
authors: ["Tanmay Sah"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2611.26450"
url: "https://arxiv.org/abs/2611.26450"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights

> [!info] Citation
> Tanmay Sah (2026). *A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights*. arXiv preprint. [arXiv](https://arxiv.org/abs/2611.26450)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Closed-form, zero-gradient circuit-grafting primitives compile exact deterministic computation, such as multi-digit arithmetic and Boolean circuits, directly into the weights of pretrained language models with no training examples and no runtime hooks, while bounding normalization drift and keeping natural-language competence.

## Problem & setting

Pretrained LMs remain unreliable at exact multi-digit arithmetic without gradient finetuning or external tools.

## Key results

The construction combines two-layer quadrature over gated MLP layers to absorb per-token RMSNorm scaling, cross-token scale cancellation through specially constructed attention and state-space shifts, and width extension with norm compensation and tied unembeddings. An automated compiler synthesizes signed arithmetic circuits in constant depth together with Boolean majority and parity circuits; the abstract reports exact or near-exact accuracy on several open models while changing a very small fraction of weights.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) as zero-gradient circuit compilation: an exact symbolic circuit embedded into pretrained weights by construction. It is the analytic counterpart to the manuscript's grafts, which also add capability to a frozen model without backpropagation, but by additive writes in an SAE decoder span instead of new weights.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@article{sah2026cpu,
  author        = {Sah, Tanmay},
  title         = {A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights},
  journal       = {arXiv preprint arXiv:2611.26450},
  year          = {2026}
}
```
