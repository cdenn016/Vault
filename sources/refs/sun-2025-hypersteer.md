---
type: reference
title: "HyperSteer: Activation Steering at Scale with Hypernetworks"
aliases: ["sun2025hypersteer", "HyperSteer"]
authors: ["Jiuding Sun", "Sidharth Baskaran", "Zhengxuan Wu", "Michael Sklar", "Christopher Potts", "Atticus Geiger"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2506.03292"
url: "https://arxiv.org/abs/2506.03292"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# HyperSteer: Activation Steering at Scale with Hypernetworks

> [!info] Citation
> Sun, J., Baskaran, S., Wu, Z., Sklar, M., Potts, C., Geiger, A. (2025). *HyperSteer: Activation Steering at Scale with Hypernetworks*. arXiv:2506.03292. [arXiv](https://arxiv.org/abs/2506.03292)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

HyperSteer trains hypernetworks end to end to generate a steering vector from a natural-language steering prompt and the internal state of the steered model, removing the need to collect data and train a new supervised vector for each concept.

## Problem and setting

Unsupervised dictionary methods such as sparse autoencoders produce many steering vectors but without quality or coverage guarantees; supervised steering vectors are reliable but need new data and training per target. HyperSteer aims at supervised quality at scale.

## Key results

Scaled to thousands of steering prompts, HyperSteer outperforms prior activation-steering methods, including on held-out prompts, and performs comparably to steering by prompting.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) lists HyperSteer among conditional steering methods that reduce off-topic drift, here by a dense hypernetwork that makes the intervention input-dependent. The manuscript contrasts these with its own adapter, a single evolved sparse nonlinear circuit restricted to a curated sparse-autoencoder span and evaluated for continual forgetting.

## Cross-links

[[Mechanistic interpretability of attention]]; [[wu-2025-axbench]]; [[zhao-2025-adasteer]]; [[turner-2023-activation-addition]].

## BibTeX

```bibtex
@article{sun2025hypersteer,
  author  = {Sun, Jiuding and Baskaran, Sidharth and Wu, Zhengxuan and Sklar, Michael and Potts, Christopher and Geiger, Atticus},
  title   = {{HyperSteer}: Activation Steering at Scale with Hypernetworks},
  journal = {arXiv preprint arXiv:2506.03292},
  year    = {2025}
}
```
