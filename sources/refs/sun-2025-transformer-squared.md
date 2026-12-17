---
type: reference
title: "Transformer-Squared: Self-adaptive LLMs"
aliases: ["sun2025transformer2", "Transformer-Squared", "Transformer^2", "Transformer-Squared: Self-adaptive LLMs"]
authors: ["Qi Sun", "Edoardo Cetin", "Yujin Tang"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2501.06252"
url: "https://arxiv.org/abs/2501.06252"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Transformer-Squared: Self-adaptive LLMs

> [!info] Citation
> Sun, Q., Cetin, E., Tang, Y. (2025). *Transformer-Squared: Self-adaptive LLMs*. ICLR 2025. [arXiv:2501.06252](https://arxiv.org/abs/2501.06252)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Transformer-Squared adapts an LLM to unseen tasks at inference by adjusting only the singular values of its weight matrices. A first pass identifies the task with a dispatch system, and a second pass mixes task-specific expert vectors, trained with reinforcement learning, to set the singular-value scaling.

## Problem and setting

Conventional fine-tuning is computationally costly and static. The paper seeks real-time task adaptation with few parameters by restricting adaptation to the singular components of existing weights.

## Key results

The authors report that the method outperforms LoRA with fewer parameters and transfers across architectures and modalities, including vision-language tasks.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites Transformer-Squared as an instance of gradient-free LLM adaptation through self-adaptive singular-value experts, next to evolution-strategy methods, as background for its evolutionary sparse adapter. The abstract states that the expert vectors are trained with reinforcement learning, a gradient-based policy optimization, so the description of the method as gradient-free does not match the paper; it is a parameter-efficient method that adapts at inference without further training, not a gradient-free one.

## Cross-links

[[Transformer interpretability and scaling]]; [[shuttleworth-2024-lora-intruder-dimensions]]; [[stanley-2002-neat]].

## BibTeX

```bibtex
@inproceedings{sun2025transformer2,
  author    = {Sun, Qi and Cetin, Edoardo and Tang, Yujin},
  title     = {Transformer-Squared: Self-adaptive {LLMs}},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  eprint    = {2501.06252},
  archivePrefix = {arXiv}
}
```
