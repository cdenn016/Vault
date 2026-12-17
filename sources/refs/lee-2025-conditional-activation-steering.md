---
type: reference
title: "Programming Refusal with Conditional Activation Steering"
aliases: ["lee2025cast", "CAST", "Conditional Activation Steering"]
authors: ["Bruce W. Lee", "Inkit Padhi", "Karthikeyan Natesan Ramamurthy", "Erik Miehling", "Pierre Dognin", "Manish Nagireddy", "Amit Dhurandhar"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2409.05907"
url: "https://arxiv.org/abs/2409.05907"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Programming Refusal with Conditional Activation Steering

> [!info] Citation
> Lee, B. W., Padhi, I., Ramamurthy, K. N., Miehling, E., Dognin, P., Nagireddy, M., Dhurandhar, A. (2025). *Programming Refusal with Conditional Activation Steering*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2409.05907)

Reading basis: arXiv abstract (arXiv API record, v3, comment "ICLR 2025, Spotlight"); full text not read.

## TL;DR

Conditional Activation Steering (CAST) applies or withholds an activation-steering vector depending on whether the input's hidden-state pattern matches a condition, which allows rules such as "if the input is about X, refuse".

## Problem & setting

Activation steering changes behavior on every input, which limits it where selective responses are needed, such as content moderation or domain-specific assistants. CAST rests on the observation that different categories of prompts activate distinct patterns in the hidden states.

## Key results

CAST lets a user program behavior with conditional rules (for example, refuse if the input is about hate speech or adult content, or refuse if it is not about legal advice), selectively changing responses to targeted content while leaving other responses normal, with no weight optimization.

## Relevance to this research

Both LLM adapter manuscripts cite CAST as the cosine-condition gate for steering. The adapter-grafting manuscript groups it with FairSteer as a linear threshold gate that, in its account, scales linearly with skill count and lacks nonlinear continual plasticity, which motivates its evolved nonlinear graft with an odd deadzone gate. The plasticity-collateral frontier manuscript cites it among steering methods that address off-topic drift and generation coherence.

## Cross-links

[[Mechanistic interpretability of attention]]; [[li-2025-fairsteer]]; [[li-2023-inference-time-intervention]]; [[harkness-2026-input-dependent-steering]]; [[dang-2026-selective-steering]].

## BibTeX

```bibtex
@inproceedings{lee2025cast,
  author    = {Lee, Bruce W. and Padhi, Inkit and Ramamurthy, Karthikeyan Natesan and Miehling, Erik and Dognin, Pierre and Nagireddy, Manish and Dhurandhar, Amit},
  title     = {Programming Refusal with Conditional Activation Steering},
  booktitle = {International Conference on Learning Representations},
  year      = {2025}
}
```
