---
type: reference
title: "Locating and Editing Factual Associations in GPT"
aliases: ["meng2022rome"]
authors: ["Kevin Meng", "David Bau", "Alex Andonian", "Yonatan Belinkov"]
year: 2022
venue: "Advances in Neural Information Processing Systems 35 (NeurIPS 2022)"
doi: ""
arxiv: "2202.05262"
url: "https://arxiv.org/abs/2202.05262"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Locating and Editing Factual Associations in GPT

> [!info] Citation
> Kevin Meng, David Bau, Alex Andonian, Yonatan Belinkov (2022). *Locating and Editing Factual Associations in GPT*. Advances in Neural Information Processing Systems 35 (NeurIPS 2022). [arXiv](https://arxiv.org/abs/2202.05262)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Causal tracing localizes factual recall in GPT models to middle-layer feed-forward modules acting at the subject's last token, and Rank-One Model Editing (ROME) exploits this by writing a new key-value association into one MLP weight matrix with a rank-one update.

## Problem & setting

How autoregressive transformers store and recall factual associations, and whether those associations can be edited directly in the weights.

## Key results

A causal intervention identifies neuron activations decisive for factual predictions and reveals a set of mid-layer feed-forward computations that mediate recall while processing subject tokens. ROME modifies those feed-forward weights to update specific facts. It is comparable to existing methods on zero-shot relation extraction editing and, on a new counterfactual-assertion dataset, keeps both specificity and generalization where other methods trade one for the other.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the canonical locate-and-edit method that mutates feed-forward weights directly. Both manuscripts cite the subsequent literature showing that such sequential weight edits degrade the model, and position additive, gated SAE-span adapters on a frozen base as the alternative that leaves base weights untouched.

## Cross-links

[[meng-2023-memit]]; [[mitchell-2022-mend]]; [[mitchell-2022-serac]]; [[liu-2026-sequential-locate-then-edit]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@inproceedings{meng2022rome,
  author        = {Meng, Kevin and Bau, David and Andonian, Alex and Belinkov, Yonatan},
  title         = {Locating and Editing Factual Associations in GPT},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume        = {35},
  eprint        = {2202.05262},
  archivePrefix = {arXiv},
  year          = {2022}
}
```
