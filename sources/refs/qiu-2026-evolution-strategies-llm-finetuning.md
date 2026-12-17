---
type: reference
title: "Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning"
aliases: ["qiu2026es"]
authors: ["Xin Qiu", "Yulu Gan", "Conor F. Hayes", "Qiyao Liang", "Yinggan Xu", "Roberto Dailey", "Elliot Meyerson", "Babak Hodjat", "Risto Miikkulainen"]
year: 2026
venue: "International Conference on Machine Learning (ICML 2026)"
doi: ""
arxiv: "2509.24372"
url: "https://arxiv.org/abs/2509.24372"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning

> [!info] Citation
> Xin Qiu, Yulu Gan, Conor F. Hayes, Qiyao Liang, Yinggan Xu, Roberto Dailey, et al. (2026). *Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning*. International Conference on Machine Learning (ICML 2026). [arXiv](https://arxiv.org/abs/2509.24372)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Evolution strategies are applied to full-parameter finetuning of billion-parameter LLMs without dimensionality reduction, and are reported to compete with or beat reinforcement-learning finetuning.

## Problem & setting

RL is the dominant LLM finetuning paradigm, and ES was widely believed not to scale to modern model sizes.

## Key results

The abstract reports the first successful full-parameter ES finetuning at billion-parameter scale, with advantages over established RL implementations in tolerance to long-horizon and delayed rewards, consistency across base models, reduced susceptibility to reward hacking, and training stability.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) as evidence that gradient-free, evolutionary adaptation of LLMs now scales, in the paragraph linking evolutionary LLM adaptation to unified factored representations. The manuscript's adapters are searched over without backpropagation through the base, so full-parameter ES is the large-scale relative of that design choice.

## Cross-links

[[sarkar-2025-eggroll]]; [[Unified Factored Representation (UFR)]]; [[kumar-2025-fer]].

## BibTeX

```bibtex
@inproceedings{qiu2026es,
  author        = {Qiu, Xin and Gan, Yulu and Hayes, Conor F. and Liang, Qiyao and Xu, Yinggan and Dailey, Roberto and Meyerson, Elliot and Hodjat, Babak and Miikkulainen, Risto},
  title         = {Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning},
  booktitle     = {Proceedings of the International Conference on Machine Learning (ICML)},
  eprint        = {2509.24372},
  archivePrefix = {arXiv},
  year          = {2026}
}
```
