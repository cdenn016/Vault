---
type: reference
title: "Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors"
aliases: ["hartvigsen2023grace", "GRACE"]
authors: ["Thomas Hartvigsen", "Swami Sankaranarayanan", "Hamid Palangi", "Yoon Kim", "Marzyeh Ghassemi"]
year: 2023
venue: "Advances in Neural Information Processing Systems 36 (NeurIPS 2023)"
doi: ""
arxiv: "2211.11031"
url: "https://arxiv.org/abs/2211.11031"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors

> [!info] Citation
> Hartvigsen, T., Sankaranarayanan, S., Palangi, H., Kim, Y., Ghassemi, M. (2023). *Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors*. Advances in Neural Information Processing Systems 36. [arXiv](https://arxiv.org/abs/2211.11031)

Reading basis: arXiv abstract (arXiv API record, v5, comment "Accepted to NeurIPS 2023"); full text not read.

## TL;DR

GRACE edits a deployed model by writing new key-value mappings into a discrete local codebook in its latent space, leaving the weights unchanged, and supports thousands of sequential edits.

## Problem & setting

Deployed language models decay as inputs shift, user needs change and knowledge goes stale. Existing editors degrade quickly over many sequential edits. GRACE makes spot fixes on a stream of errors with minimal impact on unrelated inputs.

## Key results

GRACE is presented as the first method enabling thousands of sequential edits using only streaming errors. On T5, BERT and GPT models it gives state-of-the-art performance in making and retaining edits while generalizing to unseen inputs.

## Relevance to this research

The plasticity-collateral frontier manuscript cites GRACE among memory-based and trigger-gated editors that avoid mutating base weights by routing matched prompts to an auxiliary module, here an activation codebook with $\epsilon$-ball keys. The manuscript's gated SAE adapters share the design principle of dormancy outside a trigger region, with the trigger defined by curated SAE feature activity rather than a codebook radius.

## Cross-links

[[huang-2023-transformer-patcher]]; [[chen-2024-recipe]]; [[gupta-2024-editing-forgetting]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{hartvigsen2023grace,
  author    = {Hartvigsen, Thomas and Sankaranarayanan, Swami and Palangi, Hamid and Kim, Yoon and Ghassemi, Marzyeh},
  title     = {Aging with {GRACE}: Lifelong Model Editing with Discrete Key-Value Adaptors},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {36},
  year      = {2023}
}
```
