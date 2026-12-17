---
type: reference
title: "In-Distribution Steering: Balancing Control and Coherence in Language Model Generation"
aliases: ["vogels2025ids", "IDS", "In-Distribution Steering"]
authors: ["Arthur Vogels", "Benjamin Wong", "Yann Choho", "Annabelle Blangero", "Milan Bhan"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2510.13285"
url: "https://arxiv.org/abs/2510.13285"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# In-Distribution Steering: Balancing Control and Coherence in Language Model Generation

> [!info] Citation
> Vogels, A., Wong, B., Choho, Y., Blangero, A., Bhan, M. (2025). *In-Distribution Steering: Balancing Control and Coherence in Language Model Generation*. arXiv:2510.13285. [arXiv](https://arxiv.org/abs/2510.13285)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

In-Distribution Steering (IDS) sets the activation-steering strength per input according to where the input lies relative to the data distribution in representation space, instead of using a fixed strength.

## Problem and setting

Fixed-strength activation steering either gives weak control or, when pushed, degrades the plausibility and coherence of generated text.

## Key results

The authors report strong accuracy on classification tasks and coherent generation without collapse, but the abstract gives no figures.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites IDS among in-distribution or dynamic schedules for steering strength, the thread of steering research concerned with coherence, which the manuscript links to its own analysis of residual editing with a target-window token-decay schedule.

## Cross-links

[[Mechanistic interpretability of attention]]; [[xie-2025-sae-steering-comparison]]; [[tan-2024-steering-vector-reliability]].

## BibTeX

```bibtex
@article{vogels2025ids,
  author  = {Vogels, Arthur and Wong, Benjamin and Choho, Yann and Blangero, Annabelle and Bhan, Milan},
  title   = {In-Distribution Steering: Balancing Control and Coherence in Language Model Generation},
  journal = {arXiv preprint arXiv:2510.13285},
  year    = {2025}
}
```
