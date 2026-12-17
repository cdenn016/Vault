---
type: reference
title: "Multi-property Steering of Large Language Models with Dynamic Activation Composition"
aliases: ["scalena2024dac"]
authors: ["Daniel Scalena", "Gabriele Sarti", "Malvina Nissim"]
year: 2024
venue: "Proceedings of the 7th BlackboxNLP Workshop: Analyzing and Interpreting Neural Networks for NLP, pp. 577-603"
doi: "10.18653/v1/2024.blackboxnlp-1.34"
arxiv: "2406.17563"
url: "https://doi.org/10.18653/v1/2024.blackboxnlp-1.34"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Multi-property Steering of Large Language Models with Dynamic Activation Composition

> [!info] Citation
> Daniel Scalena, Gabriele Sarti, Malvina Nissim (2024). *Multi-property Steering of Large Language Models with Dynamic Activation Composition*. Proceedings of the 7th BlackboxNLP Workshop: Analyzing and Interpreting Neural Networks for NLP, pp. 577-603. [DOI](https://doi.org/10.18653/v1/2024.blackboxnlp-1.34), [arXiv](https://arxiv.org/abs/2406.17563)

arXiv abstract page (with DOI and journal reference), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Dynamic Activation Composition modulates the strength of one or more activation-steering vectors token by token during generation using an information-theoretic criterion, keeping the steered properties while limiting damage to fluency.

## Problem & setting

Activation steering had been evaluated mostly on a single property in synthetic settings; the best steering intensity turns out to depend on the property and must hold up throughout generation.

## Key results

An evaluation of several steering strategies shows the property dependence of optimal parameters. The proposed dynamic composition keeps strong conditioning in multi-property steering while minimizing its effect on generation fluency.

## Relevance to this research

Cited in the continual-editing plasticity manuscript (p4_plasticity_frontier) as the dynamic, per-token decay of steering intensity, the prior work closest to the manuscript's zero-retrain target-window token decay for gated SAE writes, which addresses the same trade-off between conditioning strength and fluency.

## Cross-links

[[morise-2026-information-theoretic-sae-steering]]; [[panickssery-2024-contrastive-activation-addition]].

## BibTeX

```bibtex
@inproceedings{scalena2024dac,
  author        = {Scalena, Daniel and Sarti, Gabriele and Nissim, Malvina},
  title         = {Multi-property Steering of Large Language Models with Dynamic Activation Composition},
  booktitle     = {Proceedings of the 7th BlackboxNLP Workshop: Analyzing and Interpreting Neural Networks for NLP},
  pages         = {577--603},
  eprint        = {2406.17563},
  archivePrefix = {arXiv},
  year          = {2024},
  doi           = {10.18653/v1/2024.blackboxnlp-1.34}
}
```
