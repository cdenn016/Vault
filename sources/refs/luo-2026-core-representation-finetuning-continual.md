---
type: reference
title: "Representation Finetuning for Continual Learning"
aliases: ["luo2026core"]
authors: ["Haihua Luo", "Xuming Ran", "Tommi Kärkkäinen", "Huiyan Xue", "Zhonghua Chen", "Qi Xu", "Fengyu Cong"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2603.11201"
url: "https://arxiv.org/abs/2603.11201"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Representation Finetuning for Continual Learning

> [!info] Citation
> Haihua Luo, Xuming Ran, Tommi Kärkkäinen, Huiyan Xue, Zhonghua Chen, Qi Xu, Fengyu Cong (2026). *Representation Finetuning for Continual Learning*. arXiv preprint. [arXiv](https://arxiv.org/abs/2603.11201)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

CoRe (Continual Representation Learning) moves parameter-efficient continual finetuning from weight space to representation space: task-specific interventions act in a low-rank linear subspace of hidden representations, with explicit objectives meant to keep past tasks stable while learning new ones.

## Problem & setting

Pretrained models in continual learning still need finetuning, and the usual parameter-efficient finetuning methods (adapters, LoRA and similar) operate on weights without explicit control over representation drift. The authors argue this makes them sensitive to domain shift and prone to catastrophic forgetting.

## Key results

CoRe performs interventions inside a low-rank subspace of the hidden states, which the authors say gives high parameter efficiency and stability for previous tasks. The abstract reports that CoRe outperforms prior state-of-the-art methods on several continual learning benchmarks and presents representation finetuning as a more interpretable continual learning paradigm.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the continual extension of low-rank representation finetuning (LoReFT): adaptation through regularized linear subspaces of the residual stream of a frozen transformer. Both manuscripts also act on the residual stream of a frozen model, but restrict the write subspace to a span of sparse autoencoder decoder directions with gated activation, so CoRe is the closest learned-linear-subspace comparison for that design.

## Cross-links

[[pfeiffer-2021-adapterfusion]]; [[qiao-2026-merge-before-forget]]; [[Transfer learning]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@article{luo2026core,
  author        = {Luo, Haihua and Ran, Xuming and Kärkkäinen, Tommi and Xue, Huiyan and Chen, Zhonghua and Xu, Qi and Cong, Fengyu},
  title         = {Representation Finetuning for Continual Learning},
  journal       = {arXiv preprint arXiv:2603.11201},
  year          = {2026}
}
```
