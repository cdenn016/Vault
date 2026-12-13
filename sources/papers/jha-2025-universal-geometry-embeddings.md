---
type: paper
title: "Harnessing the Universal Geometry of Embeddings"
aliases:
  - "Jha et al. 2025"
  - "vec2vec"
authors:
  - Jha, Rishi
  - Zhang, Collin
  - Shmatikov, Vitaly
  - Morris, John X.
year: 2025
arxiv: "2505.12540"
url: https://arxiv.org/abs/2505.12540
tags:
  - cluster/gauge-theory
  - cluster/multi-agent
  - project/transformer
  - project/multi-agent
  - field/cs-ml
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Harnessing the Universal Geometry of Embeddings

> [!info] Citation
> Jha, R., Zhang, C., Shmatikov, V., & Morris, J. X. (2025). "Harnessing the Universal Geometry of Embeddings." *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)*. Preprint: [arXiv:2505.12540](https://arxiv.org/abs/2505.12540).

Reading basis: the abstract, the introduction and Sections 2 and 3 of arXiv v3, read on December 13, 2026.

## TL;DR

The method, vec2vec, translates text embeddings from one model's vector space to another's with no paired data and no access to the source encoder. Each space has an adapter into a shared latent space and an adapter out of it, and the system is trained with adversarial and cycle-consistency losses.

## Problem & setting

Different embedding models place the same text in incompatible vector spaces. Given a collection of embeddings from an unknown encoder $M_1$ and query access to a different encoder $M_2$, the goal is a translation into the space of $M_2$. The paper frames this as a constructive form of the hypothesis that sufficiently large models converge to a common representation.

## Method

Input adapters $A_1,A_2$ map each embedding space into a latent space of dimension $Z$, a shared backbone $T$ acts on the latent, and output adapters $B_1,B_2$ map back. Translations are $F_1=B_2\circ T\circ A_1$ and $F_2=B_1\circ T\circ A_2$, and reconstructions are $R_i=B_i\circ T\circ A_i$. The components are residual multilayer perceptrons. Training combines adversarial losses at the embedding and latent levels with reconstruction, cycle-consistency and a vector-space-preservation loss on pairwise relationships. Each model is trained on embeddings of disjoint sets of one million 64-token sequences.

## Key results

The introduction reports cosine similarity as high as 0.92 between translated embeddings and the ground-truth vectors in the target space, and perfect matching on over 8,000 shuffled embeddings, across model pairs with different architectures, parameter counts and training data. Translated embeddings support attribute inference and inversion, which the paper presents as a security consequence.

## Relevance to this research

The architecture is a hub: one map per model into a shared reference space, with every pairwise translation a composite through it. The multi-agent theory's results on learned translations say that a hub code is consistent around every cycle by construction and transfers to pairs that were never fitted together, while independently learned pairwise translations are generically inconsistent. The method is also an instance of ungrounded learning, since no paired data is used; the theory's statement for the linear-Gaussian case is that such learning identifies a code only up to the symmetries of the content distribution. See [[Latent communication between language models]].

> [!note] Editorial: The hub and gauge readings are interpretations. The paper's adapters are nonlinear and its guarantees are empirical; the linear-Gaussian identification results do not apply to it directly.

## Cross-links

- Concepts: [[Latent communication between language models]], [[Graph synchronization and connection Laplacians]]
- Related sources: [[moschella-2022-relative-representations]], [[chen-2025-model-stitching-linear-features]], [[ramesh-2025-communicating-activations]]

## BibTeX
```bibtex
@inproceedings{jha2025harnessing,
  author    = {Jha, Rishi and Zhang, Collin and Shmatikov, Vitaly and Morris, John X.},
  title     = {Harnessing the Universal Geometry of Embeddings},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {38},
  year      = {2025},
  eprint    = {2505.12540},
  archivePrefix = {arXiv}
}
```
