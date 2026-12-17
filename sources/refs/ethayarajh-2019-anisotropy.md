---
type: reference
title: "How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings"
aliases: ["ethayarajh2019anisotropy"]
authors: ["Kawin Ethayarajh"]
year: 2019
venue: "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)"
doi: "10.18653/v1/D19-1006"
arxiv: ""
url: "https://doi.org/10.18653/v1/D19-1006"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings

> [!info] Citation
> Ethayarajh, K. (2019). *How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings*. EMNLP-IJCNLP 2019. [DOI](https://doi.org/10.18653/v1/D19-1006)

Reading basis: abstract (OpenAlex record of the ACL Anthology version); full text not read.

## TL;DR

Contextualized representations from ELMo, BERT and GPT-2 are anisotropic in every layer, and upper layers produce more context-specific representations.

## Problem & setting

The paper asks how contextual contextualized word representations really are: whether each word has effectively unlimited context-specific representations or a small set of sense-like ones.

## Key results

Representations of all words are not isotropic in any layer. Self-similarity of a word across contexts decreases in upper layers, so upper layers are more context specific. In all layers of all three models, on average less than five percent of the variance of a word's contextual representations is explained by a static embedding.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it as the first source for the collapse of residual-stream vectors into a narrow anisotropic cone. Under that collapse raw spherical kernels lose effective rank and the epistemic observer registers premature familiarity, the first of the obstacles the manuscript resolves with a frozen whitening transform. The evolutionary sparse-DAG adapter-grafting manuscript cites it in motivating frozen corpus whitening of residual vectors.

## Cross-links

[[Transformer interpretability and scaling]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[Kernel feature map]]; [[Mechanistic interpretability of attention]].
