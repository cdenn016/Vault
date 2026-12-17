---
type: reference
title: "Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2"
aliases: ["lieberum2024gemmascope", "Gemma Scope"]
authors: ["Tom Lieberum", "Senthooran Rajamanoharan", "Arthur Conmy", "Lewis Smith", "Nicolas Sonnerat", "Vikrant Varma", "János Kramár", "Anca Dragan", "Rohin Shah", "Neel Nanda"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2408.05147"
url: "https://arxiv.org/abs/2408.05147"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2

> [!info] Citation
> Lieberum, T., Rajamanoharan, S., Conmy, A., Smith, L., Sonnerat, N., Varma, V., Kramár, J., Dragan, A., Shah, R., Nanda, N. (2024). *Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2*. arXiv:2408.05147. [arXiv](https://arxiv.org/abs/2408.05147)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read.

## TL;DR

Gemma Scope is an open suite of JumpReLU sparse autoencoders trained on all layers and sublayers of Gemma 2 2B and 9B and on selected layers of Gemma 2 27B.

## Problem & setting

SAEs decompose a network's latent representations into sparse, seemingly interpretable features, but training a full suite is expensive, which limits research outside industry. The release targets that gap.

## Key results

The SAEs are trained mainly on the pretrained Gemma 2 models, with additional SAEs for instruction-tuned Gemma 2 9B for comparison. Each SAE is evaluated on standard metrics and the results are released, with weights on Hugging Face and an interactive demo on Neuronpedia.

## Relevance to this research

All three LLM manuscripts use Gemma Scope JumpReLU SAEs on Gemma 2 as one of their SAE families. The LLM Latent-Space Picbreeder manuscript uses them as the concept dictionary whose latents its curation pipeline filters, and compares flat JumpReLU dictionaries with nested Matryoshka ones for feature absorption. The adapter-grafting and plasticity-collateral frontier manuscripts use them, with Gemma Scope 2 and Matryoshka SAEs, to define the decoder spans within which their adapters write.

## Cross-links

[[Mechanistic interpretability of attention]]; [[gao-2024-scaling-sparse-autoencoders]]; [[bussmann-2025-matryoshka-sae]]; [[bussmann-2024-batchtopk]]; [[chanin-2024-feature-absorption]]; [[karvonen-2025-saebench]].

## BibTeX

```bibtex
@article{lieberum2024gemmascope,
  author  = {Lieberum, Tom and Rajamanoharan, Senthooran and Conmy, Arthur and Smith, Lewis and Sonnerat, Nicolas and Varma, Vikrant and Kram{\'a}r, J{\'a}nos and Dragan, Anca and Shah, Rohin and Nanda, Neel},
  title   = {{Gemma Scope}: Open Sparse Autoencoders Everywhere All At Once on {Gemma 2}},
  journal = {arXiv preprint arXiv:2408.05147},
  year    = {2024}
}
```
