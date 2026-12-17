---
type: reference
title: "SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks"
aliases: ["robey2023smoothllm"]
authors: ["Alexander Robey", "Eric Wong", "Hamed Hassani", "George J. Pappas"]
year: 2023
venue: "arXiv preprint"
doi: ""
arxiv: "2310.03684"
url: "https://arxiv.org/abs/2310.03684"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks

> [!info] Citation
> Alexander Robey, Eric Wong, Hamed Hassani, George J. Pappas (2023). *SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks*. arXiv preprint. [arXiv](https://arxiv.org/abs/2310.03684)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

SmoothLLM defends against jailbreaks by randomly perturbing several copies of an input prompt at the character level and aggregating the model's responses, exploiting the brittleness of adversarially generated prompts to such perturbations.

## Problem & setting

Aligned LLMs can be jailbroken by adversarial prompts into producing objectionable content.

## Key results

The abstract reports state-of-the-art robustness against GCG, PAIR, RandomSearch and AmpleGCG jailbreaks, resistance to adaptive GCG attacks, a small but non-negligible robustness-performance trade-off, and compatibility with any LLM.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) for discrete wrapper smoothing: the manuscript generalizes expectation over transformations (EoT) to the discrete setting by averaging the observer's readout over random prompt wrappers, which guards its fitness signal against prompt fragility and adversarial triggers in the way randomized smoothing guards a classifier.

## Cross-links

[[sclar-2024-prompt-formatting-sensitivity]]; [[schwinn-2024-soft-prompt-threats]].

## BibTeX

```bibtex
@article{robey2023smoothllm,
  author        = {Robey, Alexander and Wong, Eric and Hassani, Hamed and Pappas, George J.},
  title         = {SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks},
  journal       = {arXiv preprint arXiv:2310.03684},
  year          = {2023}
}
```
