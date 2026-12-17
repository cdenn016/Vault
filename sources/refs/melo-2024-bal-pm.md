---
type: reference
title: "Deep Bayesian Active Learning for Preference Modeling in Large Language Models"
aliases: ["melo2024balpm"]
authors: ["Luckeciano C. Melo", "Panagiotis Tigas", "Alessandro Abate", "Yarin Gal"]
year: 2024
venue: "Advances in Neural Information Processing Systems 37 (NeurIPS 2024)"
doi: ""
arxiv: "2406.10023"
url: "https://arxiv.org/abs/2406.10023"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Deep Bayesian Active Learning for Preference Modeling in Large Language Models

> [!info] Citation
> Luckeciano C. Melo, Panagiotis Tigas, Alessandro Abate, Yarin Gal (2024). *Deep Bayesian Active Learning for Preference Modeling in Large Language Models*. Advances in Neural Information Processing Systems 37 (NeurIPS 2024). [arXiv](https://arxiv.org/abs/2406.10023)

arXiv abstract page and NeurIPS 2024 poster listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

BAL-PM is a stochastic acquisition policy for choosing which prompt-completion pairs to send for human preference labels: it targets high epistemic uncertainty under the preference model and also maximizes the entropy of the acquired prompts in the LLM's feature space, to avoid redundant acquisitions.

## Problem & setting

Preference labeling is a bottleneck for aligning LLMs. Bayesian active learning should pick the most informative points, but earlier attempts for preference modeling underperformed, and the authors trace this to naive epistemic uncertainty estimates that acquire redundant samples.

## Key results

Adding a feature-space entropy term to the epistemic objective removes the redundancy. The abstract reports that BAL-PM needs 33% to 68% fewer preference labels on two human preference datasets and beats earlier stochastic Bayesian acquisition policies.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as an instance of epistemic, BALD-style acquisition entering LLM active learning, in the paragraph that places the manuscript's EFE selector (epistemic BALD plus pragmatic risk) in the active inference literature. BAL-PM's split between epistemic information gain and diversity in a frozen LLM feature space parallels the manuscript's use of an exact Bayesian observer over frozen residual-stream features with batch-aware acquisition.

## Cross-links

[[Bayesian Active Learning by Disagreement (BALD)]]; [[houlsby-2011-bald]]; [[Expected Free Energy]]; [[rahimi-2007-random-fourier-features]].

## BibTeX

```bibtex
@inproceedings{melo2024balpm,
  author        = {Melo, Luckeciano C. and Tigas, Panagiotis and Abate, Alessandro and Gal, Yarin},
  title         = {Deep Bayesian Active Learning for Preference Modeling in Large Language Models},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume        = {37},
  eprint        = {2406.10023},
  archivePrefix = {arXiv},
  year          = {2024}
}
```
