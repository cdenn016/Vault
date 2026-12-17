---
type: reference
title: "Steering Language Models With Activation Engineering"
aliases: ["turner2023actadd", "ActAdd", "Activation Addition", "Steering Language Models With Activation Engineering"]
authors: ["Alexander Matt Turner", "Lisa Thiergart", "Gavin Leech", "David Udell", "Juan J. Vazquez", "Ulisse Mini", "Monte MacDiarmid"]
year: 2023
venue: "arXiv preprint"
doi: ""
arxiv: "2308.10248"
url: "https://arxiv.org/abs/2308.10248"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Steering Language Models With Activation Engineering

> [!info] Citation
> Turner, A. M., Thiergart, L., Leech, G., Udell, D., Vazquez, J. J., Mini, U., MacDiarmid, M. (2023). *Steering Language Models With Activation Engineering*. arXiv:2308.10248. [arXiv](https://arxiv.org/abs/2308.10248)

Reading basis: arXiv abstract page of the current version (abstract only). Retrieved December 10, 2026.

The manuscripts' bib entry gives the fourth author as David S. Udell; the primary record gives David Udell.

## TL;DR

Activation Addition (ActAdd) steers a language model at inference by adding to the forward pass the difference of intermediate activations produced by a contrasting pair of prompts, such as "Love" and "Hate".

## Problem and setting

Prompting and fine-tuning do not fully expose or control what a model can do. The paper proposes activation engineering, inference-time modification of activations, as a lightweight alternative that needs no optimization.

## Key results

ActAdd controls high-level properties such as topic and sentiment while preserving performance on unrelated tasks, and the authors report state-of-the-art results on sentiment shift and detoxification with models including LLaMA-3 and OPT. A single prompt pair suffices.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites ActAdd among linear representation interventions that add a fixed direction to the residual stream. The manuscript's argument is that such static additions act on every prompt and cannot switch off on unrelated inputs, which its gated adapter is built to avoid.

## Cross-links

[[Mechanistic interpretability of attention]]; [[zou-2023-representation-engineering]]; [[tan-2024-steering-vector-reliability]]; [[sun-2025-hypersteer]].

## BibTeX

```bibtex
@article{turner2023actadd,
  author  = {Turner, Alexander Matt and Thiergart, Lisa and Leech, Gavin and Udell, David and Vazquez, Juan J. and Mini, Ulisse and MacDiarmid, Monte},
  title   = {Steering Language Models With Activation Engineering},
  journal = {arXiv preprint arXiv:2308.10248},
  year    = {2023}
}
```
