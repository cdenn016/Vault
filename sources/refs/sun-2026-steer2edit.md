---
type: reference
title: "Steer2Edit: From Activation Steering to Component-Level Editing"
aliases: ["sun2026steer2edit", "Steer2Edit"]
authors: ["Chung-En Sun", "Ge Yan", "Zimo Wang", "Tsui-Wei Weng"]
year: 2026
venue: "Advances in Neural Information Processing Systems (NeurIPS 2026)"
doi: ""
arxiv: "2602.09870"
url: "https://arxiv.org/abs/2602.09870"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Steer2Edit: From Activation Steering to Component-Level Editing

> [!info] Citation
> Sun, C.-E., Yan, G., Wang, Z., Weng, T.-W. (2026). *Steer2Edit: From Activation Steering to Component-Level Editing*. NeurIPS 2026. [arXiv:2602.09870](https://arxiv.org/abs/2602.09870)

Reading basis: arXiv abstract page (abstract only); the arXiv comment states acceptance to NeurIPS 2026. Retrieved December 10, 2026.

## TL;DR

Steer2Edit converts a steering vector into training-free rank-1 weight edits on individual attention heads and MLP neurons, using the vector as a diagnostic for which components carry a behavior rather than applying a uniform shift to the hidden state at inference.

## Problem and setting

Activation steering applies a fixed global intervention, which gives poor trade-offs between controlling an attribute and preserving utility because behaviors are often carried by a small, heterogeneous set of components.

## Key results

The rank-1 component edits keep the standard forward pass and remain compatible with parallel inference. At matched downstream performance the authors report better attribute-utility trade-offs for safety alignment, hallucination mitigation and reasoning-length reduction.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites Steer2Edit for the permanent redistribution of a steering direction into component weights, the last item in its review of conditional and geometric steering methods, before stating that none of those methods evolves a sparse nonlinear circuit inside a curated SAE span or evaluates continual forgetting.

## Cross-links

[[Mechanistic interpretability of attention]]; [[turner-2023-activation-addition]]; [[wurgaft-2026-manifold-steering]].

## BibTeX

```bibtex
@inproceedings{sun2026steer2edit,
  author    = {Sun, Chung-En and Yan, Ge and Wang, Zimo and Weng, Tsui-Wei},
  title     = {{Steer2Edit}: From Activation Steering to Component-Level Editing},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2026},
  eprint    = {2602.09870},
  archivePrefix = {arXiv}
}
```
