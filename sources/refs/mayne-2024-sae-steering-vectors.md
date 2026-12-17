---
type: reference
title: "Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors?"
aliases: ["mayne2024sae"]
authors: ["Harry Mayne", "Yushi Yang", "Adam Mahdi"]
year: 2024
venue: "NeurIPS 2024 Workshop on Foundation Model Interventions (MINT); also presented at the NeurIPS 2024 Interpretable AI workshop"
doi: ""
arxiv: "2411.08790"
url: "https://arxiv.org/abs/2411.08790"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors?

> [!info] Citation
> Harry Mayne, Yushi Yang, Adam Mahdi (2024). *Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors?* NeurIPS 2024 Workshop on Foundation Model Interventions (MINT); also presented at the NeurIPS 2024 Interpretable AI workshop. [arXiv](https://arxiv.org/abs/2411.08790)

arXiv abstract page and NeurIPS 2024 workshop listings, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Feeding a steering vector through a sparse autoencoder gives a misleading decomposition, for two reasons: steering vectors lie outside the input distribution the SAE was trained on, and they can have meaningful negative projections on feature directions, which a non-negative SAE encoder cannot represent.

## Problem & setting

Steering vectors control LLM behavior by adding a direction to the residual stream, but their mechanism is poorly understood. SAEs are a candidate tool for interpreting them, yet SAE-reconstructed steering vectors were reported to lose the steering effect of the original vectors.

## Key results

The paper identifies the two causes above (out-of-distribution inputs and negative feature projections) and argues that they limit the direct use of SAEs to interpret steering vectors.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) for non-negative encoder blindness: an SAE encoder with ReLU-type activations cannot express inhibitory (negative) steering directions. The SAE adapter grafting manuscript (ufr_adapter_grafting) uses this to motivate signed, bidirectional coefficients on decoder directions together with a bipolar deadzone gate that keeps exact zero output and zero derivative inside the dead band. The manuscripts' bib entry names the venue the NeurIPS Workshop on Mechanistic Interpretability (MINT); the NeurIPS 2024 listing names the MINT workshop Foundation Model Interventions.

## Cross-links

[[panickssery-2024-contrastive-activation-addition]]; [[rajamanoharan-2024-jumprelu-sae]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@inproceedings{mayne2024sae,
  author        = {Mayne, Harry and Yang, Yushi and Mahdi, Adam},
  title         = {Can Sparse Autoencoders Be Used to Decompose and Interpret Steering Vectors?},
  booktitle     = {NeurIPS 2024 Workshop on Foundation Model Interventions (MINT)},
  eprint        = {2411.08790},
  archivePrefix = {arXiv},
  year          = {2024}
}
```
