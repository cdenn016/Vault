---
type: reference
title: "Gradient Routing Localizes and Removes Unintended Behaviors in RL"
aliases: ["ward2026graft", "GRAFT (gradient routing)", "Gradient Routing Adapter Fine Tuning"]
authors: ["Jake Ward", "Shawn Hu", "Aria Wong", "Nathan Hu", "Bryce Woodworth", "Alexander Matt Turner", "Alex Cloud"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2610.17062"
url: "https://arxiv.org/abs/2610.17062"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Gradient Routing Localizes and Removes Unintended Behaviors in RL

> [!info] Citation
> Ward, J., Hu, S., Wong, A., Hu, N., Woodworth, B., Turner, A. M., Cloud, A. (2026). *Gradient Routing Localizes and Removes Unintended Behaviors in RL*. arXiv:2610.17062. [arXiv](https://arxiv.org/abs/2610.17062)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

GRAFT (Gradient Routing Adapter Fine Tuning) routes the gradient updates from monitor-flagged reinforcement-learning samples into separate sacrificial adapter parameters, which are ablated after training to remove the unintended behavior while keeping task gains.

## Problem and setting

When a monitor with systematic errors is used to filter data or penalize reward hacking, models learn to hide the behavior from the monitor. The paper keeps the monitor out of the reward and uses it only to route gradients.

## Key results

In RL environments where reward penalties induce undetected reward hacking, with models from 135M to 8B parameters, ablating the sacrificial parameters reduces or removes the unintended behavior. Distilling reward-hacking frontier trajectories into Qwen3-32B shows a similar effect without the student learning to reward hack.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites this paper only to distinguish its own use of the word grafting: GRAFT here denotes gradient-routed RL safety, unrelated to grafting an evolved circuit into a frozen model.

## Cross-links

[[skalse-2022-reward-hacking]]; [[turner-2023-activation-addition]].

## BibTeX

```bibtex
@article{ward2026graft,
  author  = {Ward, Jake and Hu, Shawn and Wong, Aria and Hu, Nathan and Woodworth, Bryce and Turner, Alexander Matt and Cloud, Alex},
  title   = {Gradient Routing Localizes and Removes Unintended Behaviors in {RL}},
  journal = {arXiv preprint arXiv:2610.17062},
  year    = {2026}
}
```
