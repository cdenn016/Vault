---
type: reference
title: "Information-Theoretic Design of Sparse Autoencoder-Based Steering"
aliases: ["morise2026info"]
authors: ["Hirofumi Morise"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2611.01378"
url: "https://arxiv.org/abs/2611.01378"
tags: [cluster/info-geometry, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Information-Theoretic Design of Sparse Autoencoder-Based Steering

> [!info] Citation
> Hirofumi Morise (2026). *Information-Theoretic Design of Sparse Autoencoder-Based Steering*. arXiv preprint. [arXiv](https://arxiv.org/abs/2611.01378)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

SAE-based steering is designed and monitored through the Jensen-Shannon divergence between empirical SAE feature-firing distributions: steering vectors are built to move the state toward a dataset-induced target firing distribution, and the same divergence monitors departure from valid language.

## Problem & setting

Adding small SAE-derived vectors to hidden states is a cheap way to steer LLMs, but choosing effective interventions is hard and lacks a principled objective.

## Key results

The framework derives an analytic divergence response for virtually shifted states and uses it to construct steering vectors toward the target firing distribution. The abstract reports a demonstration on a question-mode generation task, teacher-forced pulse experiments showing structured downstream divergence responses in later layers, and an application to a safety-related target-contrast setting.

## Relevance to this research

Cited in the continual-editing plasticity manuscript (p4_plasticity_frontier) in the list of steering approaches that address off-topic drift and generation coherence, as the information-theoretic entry. The manuscript's own steering-side concern is fluency and collateral drift of gated SAE-span writes, measured as divergence from the base model off trigger, so the JSD-on-firing-distributions objective is a neighboring formalization.

## Cross-links

[[scalena-2024-dynamic-activation-composition]]; [[panickssery-2024-contrastive-activation-addition]]; [[mayne-2024-sae-steering-vectors]].

## BibTeX

```bibtex
@article{morise2026info,
  author        = {Morise, Hirofumi},
  title         = {Information-Theoretic Design of Sparse Autoencoder-Based Steering},
  journal       = {arXiv preprint arXiv:2611.01378},
  year          = {2026}
}
```
