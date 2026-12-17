---
type: reference
title: "Scaling Laws for Adversarial Attacks on Language Model Activations"
aliases: ["fort2023scaling"]
authors: ["Stanislav Fort"]
year: 2023
venue: "arXiv preprint"
doi: ""
arxiv: "2312.02780"
url: "https://arxiv.org/abs/2312.02780"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Scaling Laws for Adversarial Attacks on Language Model Activations

> [!info] Citation
> Fort, S. (2023). *Scaling Laws for Adversarial Attacks on Language Model Activations*. arXiv:2312.02780. [arXiv](https://arxiv.org/abs/2312.02780)

Reading basis: arXiv abstract (arXiv API record, v1); full text not read.

## TL;DR

An attacker who controls the activations of a small number of tokens in a language model can dictate the model's exact predictions for many subsequent tokens, and the number of controllable target tokens grows linearly with the number of attacked tokens.

## Problem & setting

The paper studies adversarial attacks that perturb internal activations of a language model rather than its input tokens. It measures how many subsequent tokens an attacker can force by controlling the activations of $a$ tokens, and it compares this with token-level attacks across model sizes. The setting is used as a test bed for the hypothesis that adversarial vulnerability comes from a mismatch between input and output dimensionality.

## Key results

The maximum number of controlled target tokens obeys $t_{\max} = \kappa a$. The "attack resistance" $\chi$, the number of input bits needed to control one output bit, stays roughly between 16 and 25 across two orders of magnitude of model size. Activation attacks are much stronger than token attacks, yet one bit of input control buys a similar number of output bits in both cases. The author points to multimodal and retrieval models, which inject data as activations, as an exposed attack surface.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites this paper, together with work on soft-prompt attacks, for the risk that unconstrained continuous residual or soft-prompt updates hijack a frozen model off its activation manifold. That risk motivates the graft design: an additive write confined to the span of a curated set of SAE decoder directions, with a dormancy gate and a held-out KL control, instead of a free residual vector.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@article{fort2023scaling,
  author  = {Fort, Stanislav},
  title   = {Scaling Laws for Adversarial Attacks on Language Model Activations},
  journal = {arXiv preprint arXiv:2312.02780},
  year    = {2023}
}
```
