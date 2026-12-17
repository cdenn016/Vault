---
type: reference
title: "Universal and Transferable Adversarial Attacks on Aligned Language Models"
aliases: ["zou2023gcg", "GCG", "Greedy Coordinate Gradient", "Universal and Transferable Adversarial Attacks on Aligned Language Models"]
authors: ["Andy Zou", "Zifan Wang", "Nicholas Carlini", "Milad Nasr", "J. Zico Kolter", "Matt Fredrikson"]
year: 2023
venue: "arXiv preprint"
doi: ""
arxiv: "2307.15043"
url: "https://arxiv.org/abs/2307.15043"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Universal and Transferable Adversarial Attacks on Aligned Language Models

> [!info] Citation
> Zou, A., Wang, Z., Carlini, N., Nasr, M., Kolter, J. Z., Fredrikson, M. (2023). *Universal and Transferable Adversarial Attacks on Aligned Language Models*. arXiv:2307.15043. [arXiv](https://arxiv.org/abs/2307.15043)

Reading basis: arXiv API abstract (abstract only). Retrieved December 10, 2026.

## TL;DR

A combination of greedy and gradient-based search over tokens (Greedy Coordinate Gradient) finds adversarial suffixes that make aligned language models produce objectionable content, and suffixes optimized on several open models transfer to black-box commercial models.

## Problem and setting

Earlier jailbreaks relied on manual prompt engineering and were brittle. The paper automates the search for a suffix that maximizes the probability of an affirmative response to harmful queries.

## Key results

Suffixes trained on many prompts and on Vicuna-7B and 13B induce objectionable content in ChatGPT, Bard, Claude and open models such as LLaMA-2-Chat, Pythia and Falcon.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites GCG as the canonical discrete-trigger attack: evolutionary search over text against frozen probes can likewise discover short token triggers, which the manuscript counters with discrete wrapper smoothing. It also uses GCG as a comparison method for producing targeted behavior changes.

## Cross-links

[[skalse-2022-reward-hacking]]; [[zhao-2025-adasteer]].

## BibTeX

```bibtex
@article{zou2023gcg,
  author  = {Zou, Andy and Wang, Zifan and Carlini, Nicholas and Nasr, Milad and Kolter, J. Zico and Fredrikson, Matt},
  title   = {Universal and Transferable Adversarial Attacks on Aligned Language Models},
  journal = {arXiv preprint arXiv:2307.15043},
  year    = {2023}
}
```
