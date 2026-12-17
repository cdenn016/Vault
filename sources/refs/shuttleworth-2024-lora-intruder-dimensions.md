---
type: reference
title: "LoRA vs Full Fine-tuning: An Illusion of Equivalence"
aliases: ["shuttleworth2024intruder", "LoRA vs Full Fine-tuning: An Illusion of Equivalence", "intruder dimensions"]
authors: ["Reece Shuttleworth", "Jacob Andreas", "Antonio Torralba", "Pratyusha Sharma"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2410.21228"
url: "https://arxiv.org/abs/2410.21228"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# LoRA vs Full Fine-tuning: An Illusion of Equivalence

> [!info] Citation
> Shuttleworth, R., Andreas, J., Torralba, A., Sharma, P. (2024). *LoRA vs Full Fine-tuning: An Illusion of Equivalence*. arXiv:2410.21228. [arXiv](https://arxiv.org/abs/2410.21228)

Reading basis: arXiv API abstract of v3 (abstract only). Retrieved December 10, 2026.

## TL;DR

LoRA and full fine-tuning reach similar task accuracy but change the pretrained weight matrices differently: LoRA introduces new high-ranking singular vectors, called intruder dimensions, which full fine-tuning does not, and these dimensions cause the forgetting that LoRA does exhibit.

## Problem and setting

The paper compares the singular value decompositions of weight matrices after LoRA and after full fine-tuning of pretrained language models, asking whether the two solutions are equivalent beyond their downstream accuracy.

## Key results

LoRA-trained matrices contain intruder dimensions absent under full fine-tuning. The paper extends the observation that LoRA forgets less than full fine-tuning and finds that the forgetting it does show is localized in the intruder dimensions: scaling their singular values down after training improves modeling of the pretraining distribution at a small cost in task performance. Under sequential (continual) fine-tuning LoRA models accumulate intruder dimensions and perform worse.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite the paper for the accumulation of spectral intruder dimensions under sequential weight-space LoRA updates, as a motivation for adapters that act in a restricted activation subspace instead of on global projections. One sentence in the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) says the degradation of the pretraining distribution is more severe than under full fine-tuning; the abstract reports that LoRA forgets less than full fine-tuning in the single-task comparison and states the harm only for accumulation under continual fine-tuning, so that comparative claim is not supported by the abstract.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[Transformer interpretability and scaling]].

## BibTeX

```bibtex
@article{shuttleworth2024intruder,
  author  = {Shuttleworth, Reece and Andreas, Jacob and Torralba, Antonio and Sharma, Pratyusha},
  title   = {{LoRA} vs Full Fine-tuning: An Illusion of Equivalence},
  journal = {arXiv preprint arXiv:2410.21228},
  year    = {2024}
}
```
