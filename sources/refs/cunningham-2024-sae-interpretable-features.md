---
type: reference
title: "Sparse Autoencoders Find Highly Interpretable Features in Language Models"
aliases: ["cunningham2023sae"]
authors: ["Hoagy Cunningham", "Aidan Ewart", "Logan Riggs", "Robert Huben", "Lee Sharkey"]
year: 2024
venue: "International Conference on Learning Representations (ICLR 2024)"
doi: ""
arxiv: "2309.08600"
url: "https://arxiv.org/abs/2309.08600"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Sparse Autoencoders Find Highly Interpretable Features in Language Models

> [!info] Citation
> Cunningham, H., Ewart, A., Riggs, L., Huben, R., Sharkey, L. (2024). *Sparse Autoencoders Find Highly Interpretable Features in Language Models*. ICLR 2024. arXiv:2309.08600 (2023). [arXiv](https://arxiv.org/abs/2309.08600)

Reading basis: abstract (OpenAlex record of the ICLR version, linked to arXiv:2309.08600); full text not read.

## TL;DR

Sparse autoencoders trained to reconstruct a language model's internal activations learn sparsely activating directions that are more interpretable and monosemantic than those from alternative decompositions, and they localize causally relevant features more finely.

## Problem & setting

Polysemantic neurons are hypothesized to result from superposition, where a network represents more features than it has neurons by using an overcomplete set of directions. The paper tries to recover those directions with sparse dictionary learning.

## Key results

Learned features score higher on automated interpretability than directions from alternative methods, and on the indirect object identification task they pinpoint the features causally responsible for counterfactual behavior more finely than earlier decompositions. The authors present this as a scalable, unsupervised route to resolving superposition.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with the Anthropic dictionary-learning papers as the basis for SAE concept dictionaries over residual streams, which serve as the external concept space for its search.

## Cross-links

[[Mechanistic interpretability of attention]]; [[bricken-2023-monosemanticity]]; [[elhage-2022-toy-superposition]]; [[Dimensionality reduction]].
