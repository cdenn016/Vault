---
type: reference
title: "Is Parameter Collision Hindering Continual Learning in LLMs?"
aliases: ["yang2025nlora", "N-LoRA", "Is Parameter Collision Hindering Continual Learning in LLMs?"]
authors: ["Shuo Yang", "Kun-Peng Ning", "Yu-Yang Liu", "Jia-Yu Yao", "Yong-Hong Tian", "Yi-Bing Song", "Li Yuan"]
year: 2025
venue: "Proceedings of the 31st International Conference on Computational Linguistics (COLING 2025)"
doi: ""
arxiv: "2410.10179"
url: "https://arxiv.org/abs/2410.10179"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Is Parameter Collision Hindering Continual Learning in LLMs?

> [!info] Citation
> Yang, S., Ning, K.-P., Liu, Y.-Y., Yao, J.-Y., Tian, Y.-H., Song, Y.-B., Yuan, L. (2025). *Is Parameter Collision Hindering Continual Learning in LLMs?*. COLING 2025. [arXiv:2410.10179](https://arxiv.org/abs/2410.10179)

Reading basis: arXiv abstract page (abstract only); the COLING venue is taken from the bib entry. Retrieved December 10, 2026.

## TL;DR

Avoiding parameter collision, overlap between the parameters used by different tasks, matters more for continual learning in LLMs than orthogonality of updates. Non-collision LoRA (N-LoRA) exploits low collision rates and improves on O-LoRA.

## Problem and setting

Methods such as O-LoRA reduce forgetting by making task updates orthogonal. The authors argue the underlying factor is parameter collision.

## Key results

Theory and experiments indicate that low-collision parameters yield better orthogonality, with orthogonality sufficient but not necessary, and that multi-domain knowledge persists in low-collision subspaces. On continual-learning benchmarks N-LoRA outperforms prior methods with higher task orthogonality and lower collision.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites N-LoRA for parameter collision as a mechanism of interference among continual LoRA updates, one of the weight-space mitigation strategies that its activation-space gating is compared against.

## Cross-links

[[wang-2023-o-lora]]; [[wu-2025-sd-lora]]; [[shuttleworth-2024-lora-intruder-dimensions]].

## BibTeX

```bibtex
@inproceedings{yang2025nlora,
  author    = {Yang, Shuo and Ning, Kun-Peng and Liu, Yu-Yang and Yao, Jia-Yu and Tian, Yong-Hong and Song, Yi-Bing and Yuan, Li},
  title     = {Is Parameter Collision Hindering Continual Learning in {LLMs}?},
  booktitle = {Proceedings of the 31st International Conference on Computational Linguistics (COLING)},
  year      = {2025},
  eprint    = {2410.10179},
  archivePrefix = {arXiv}
}
```
