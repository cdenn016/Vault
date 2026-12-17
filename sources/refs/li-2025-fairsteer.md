---
type: reference
title: "FairSteer: Inference Time Debiasing for LLMs with Dynamic Activation Steering"
aliases: ["li2025fairsteer", "FairSteer"]
authors: ["Yichen Li", "Zhiting Fan", "Ruizhe Chen", "Xiaotang Gai", "Luqi Gong", "Yan Zhang", "Zuozhu Liu"]
year: 2025
venue: "Findings of the Association for Computational Linguistics: ACL 2025, 11293-11312"
doi: "10.18653/v1/2025.findings-acl.589"
arxiv: "2504.14492"
url: "https://aclanthology.org/2025.findings-acl.589/"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# FairSteer: Inference Time Debiasing for LLMs with Dynamic Activation Steering

> [!info] Citation
> Li, Y., Fan, Z., Chen, R., Gai, X., Gong, L., Zhang, Y., Liu, Z. (2025). *FairSteer: Inference Time Debiasing for LLMs with Dynamic Activation Steering*. Findings of the Association for Computational Linguistics: ACL 2025, 11293-11312. [DOI](https://doi.org/10.18653/v1/2025.findings-acl.589), [arXiv](https://arxiv.org/abs/2504.14492)

Reading basis: abstract (ACL Anthology record); full text not read.

## TL;DR

FairSteer debiases a language model at inference time by detecting biased activations with a linear probe and adding a steering vector only when the probe fires.

## Problem & setting

Prompt-based debiasing is unstable under prompt changes, and fine-tuning is costly and causes catastrophic forgetting. Motivated by the linear representation hypothesis, the authors find that fairness-related features are encoded in separable directions of the hidden activation space.

## Key results

The method has three steps: a lightweight linear classifier detects bias signatures in activations; debiasing steering vectors are computed from small sets of contrastive prompt pairs; and activations are adjusted with these vectors during inference when bias is detected. Evaluation on six models covers question answering, counterfactual input evaluation and open-ended generation.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites FairSteer as a conditional steering method that limits off-topic drift through a linear probe gate. It groups FairSteer with cosine-gated steering as linear threshold gates, which, in its account, scale linearly with the number of skills and lack nonlinear continual plasticity; the manuscript's graft instead evolves a shared sparse nonlinear circuit with an odd deadzone gate inside a curated SAE span.

## Cross-links

[[Mechanistic interpretability of attention]]; [[lee-2025-conditional-activation-steering]]; [[li-2023-inference-time-intervention]].

## BibTeX

```bibtex
@inproceedings{li2025fairsteer,
  author    = {Li, Yichen and Fan, Zhiting and Chen, Ruizhe and Gai, Xiaotang and Gong, Luqi and Zhang, Yan and Liu, Zuozhu},
  title     = {{FairSteer}: Inference Time Debiasing for {LLMs} with Dynamic Activation Steering},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2025},
  pages     = {11293--11312},
  year      = {2025},
  doi       = {10.18653/v1/2025.findings-acl.589}
}
```
