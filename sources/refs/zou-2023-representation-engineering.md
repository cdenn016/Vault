---
type: reference
title: "Representation Engineering: A Top-Down Approach to AI Transparency"
aliases: ["zou2023repe", "RepE", "Representation Engineering"]
authors: ["Andy Zou", "Long Phan", "Sarah Chen", "James Campbell", "Phillip Guo", "Richard Ren", "Alexander Pan", "Xuwang Yin", "Mantas Mazeika", "Ann-Kathrin Dombrowski", "Shashwat Goel", "Nathaniel Li", "Michael J. Byun", "Zifan Wang", "Alex Mallen", "Steven Basart", "Sanmi Koyejo", "Dawn Song", "Matt Fredrikson", "J. Zico Kolter", "Dan Hendrycks"]
year: 2023
venue: "arXiv preprint"
doi: ""
arxiv: "2310.01405"
url: "https://arxiv.org/abs/2310.01405"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Representation Engineering: A Top-Down Approach to AI Transparency

> [!info] Citation
> Zou, A., Phan, L., Chen, S., Campbell, J., Guo, P., Ren, R., et al. (2023). *Representation Engineering: A Top-Down Approach to AI Transparency*. arXiv:2310.01405. [arXiv](https://arxiv.org/abs/2310.01405)

Reading basis: arXiv API abstract (abstract only). Retrieved December 10, 2026.

## TL;DR

Representation engineering (RepE) analyzes and controls deep networks through population-level representations of high-level concepts rather than individual neurons or circuits, drawing on top-down approaches from cognitive neuroscience.

## Problem and setting

Bottom-up mechanistic interpretability works at the level of neurons and circuits. RepE proposes reading and steering representations of concepts such as honesty or harmlessness directly.

## Key results

The paper provides baselines and initial analyses showing that simple RepE methods help monitor and manipulate safety-relevant properties of LLMs, including honesty, harmlessness and power-seeking.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites RepE among linear representation interventions that steer behavior by adding fixed directions to residual states, the static baseline class against which its gated, sparse adapter is defined.

## Cross-links

[[Mechanistic interpretability of attention]]; [[turner-2023-activation-addition]]; [[tan-2024-steering-vector-reliability]].

## BibTeX

```bibtex
@article{zou2023repe,
  author  = {Zou, Andy and Phan, Long and Chen, Sarah and Campbell, James and Guo, Phillip and Ren, Richard and Pan, Alexander and Yin, Xuwang and Mazeika, Mantas and Dombrowski, Ann-Kathrin and Goel, Shashwat and Li, Nathaniel and Byun, Michael J. and Wang, Zifan and Mallen, Alex and Basart, Steven and Koyejo, Sanmi and Song, Dawn and Fredrikson, Matt and Kolter, J. Zico and Hendrycks, Dan},
  title   = {Representation Engineering: A Top-Down Approach to {AI} Transparency},
  journal = {arXiv preprint arXiv:2310.01405},
  year    = {2023}
}
```
