---
type: reference
title: "Gemma Scope 2: Technical Paper"
aliases: ["mcdougall2025gemmascope2"]
authors: ["Callum McDougall", "Arthur Conmy", "János Kramár", "Tom Lieberum", "Senthooran Rajamanoharan", "Neel Nanda"]
year: 2025
venue: "Google DeepMind technical report (released with the December 19, 2025 Gemma Scope 2 announcement; the report header is dated 2025-09-16)"
doi: ""
arxiv: ""
url: "https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Gemma Scope 2: Technical Paper

> [!info] Citation
> Callum McDougall, Arthur Conmy, János Kramár, Tom Lieberum, Senthooran Rajamanoharan, Neel Nanda (2025). *Gemma Scope 2: Technical Paper*. Google DeepMind technical report (released with the December 19, 2025 Gemma Scope 2 announcement; the report header is dated 2025-09-16). [Primary record](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf)

First page of the technical report (title block, author list, abstract, start of the introduction), the Google DeepMind announcement post, and the Hugging Face model card, retrieved December 10, 2026. Reading basis: abstract and first page.

## TL;DR

Gemma Scope 2 is an open suite of JumpReLU sparse autoencoders and skip-transcoders trained on all layers and sub-layers of the Gemma 3 models (270M, 1B, 4B, 12B and 27B), plus multi-layer models (cross-layer transcoders) for circuit analyses that span layers.

## Problem & setting

SAE work has moved from single-layer dictionaries toward model biology and multi-step circuits. Training full, high-quality SAE suites remains expensive, and most prior releases (including the first Gemma Scope, for Gemma 2) focused on single-layer settings.

## Key results

The release covers pretrained and instruction-tuned Gemma 3 variants, with SAEs and transcoders at every layer; the announcement adds Matryoshka training, skip-transcoders and cross-layer transcoders, and tools aimed at chat-model behaviors such as refusals, jailbreaks and chain-of-thought faithfulness. The report itself catalogs which dictionaries were trained at which sites and layers.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder), the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the source of the Gemma 3 JumpReLU SAE dictionaries that the manuscripts read from and write through: the SAE feature basis is the coordinate system for the latent-space Picbreeder's calibrated feature readouts and for the adapters' decoder-span write subspace. The continual-editing plasticity manuscript (p4_plasticity_frontier) cites it for the input convention of these SAEs (no decoder-bias subtraction at the encoder input); that detail was not checked against the portion of the report read here. The manuscripts' bib entry gives the title of the announcement post (Gemma Scope 2: Helping the AI Safety Community Deepen Understanding of Complex Language Model Behavior); the report's own title is Gemma Scope 2: Technical Paper.

## Cross-links

[[rajamanoharan-2024-jumprelu-sae]]; [[nanda-2023-grokking-progress-measures]]; [[Mechanistic interpretability of attention]]; [[Transformer interpretability and scaling]].

## BibTeX

```bibtex
@techreport{mcdougall2025gemmascope2,
  author        = {McDougall, Callum and Conmy, Arthur and Kramár, János and Lieberum, Tom and Rajamanoharan, Senthooran and Nanda, Neel},
  title         = {Gemma Scope 2: Technical Paper},
  institution   = {Google DeepMind},
  url           = {https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf},
  year          = {2025}
}
```
