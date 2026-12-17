---
type: reference
title: "Does the Adam Optimizer Exacerbate Catastrophic Forgetting?"
aliases: ["ashley2021adam"]
authors: ["Dylan R. Ashley", "Sina Ghiassian", "Richard S. Sutton"]
year: 2021
venue: "arXiv preprint"
doi: ""
arxiv: "2102.07686"
url: "https://arxiv.org/abs/2102.07686"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Does the Adam Optimizer Exacerbate Catastrophic Forgetting?

> [!info] Citation
> Ashley, D. R., Ghiassian, S., Sutton, R. S. (2021). *Does the Adam Optimizer Exacerbate Catastrophic Forgetting?* arXiv:2102.07686. [arXiv](https://arxiv.org/abs/2102.07686)

Reading basis: arXiv abstract (arXiv API record, v4); full text not read.

## TL;DR

The choice of gradient-based optimizer has a significant effect on catastrophic forgetting, and in many testbeds plain SGD forgets less than Adam. Conclusions about forgetting are also sensitive to which forgetting metric is used.

## Problem & setting

Catastrophic forgetting is widely studied but poorly quantified, and it is unclear how design choices such as the optimizer affect it. The paper uses reinforcement-learning and supervised-learning testbeds to isolate the optimizer.

## Key results

Modern optimizers such as Adam frequently produce more forgetting than vanilla SGD. Four existing forgetting metrics are compared, and switching from one principled metric to another can reverse a study's conclusions, so the authors call for a more careful experimental methodology.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript both cite it, alongside loss-of-plasticity results, as evidence that forgetting in gradient-trained networks depends on the optimization procedure itself. That framing sets up their contrast between dense gradient adaptation and modular structure built by evolution.

## Cross-links

[[dohare-2024-loss-of-plasticity]]; [[lehman-2026-ufr-forgetting]]; [[Unified Factored Representation (UFR)]]; [[Natural gradient]].
