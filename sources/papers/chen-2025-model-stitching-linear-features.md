---
type: paper
title: "Transferring Linear Features Across Language Models With Model Stitching"
aliases:
  - "Chen et al. 2025"
  - "Model stitching for linear features (Chen et al.)"
authors:
  - Chen, Alan
  - Merullo, Jack
  - Stolfo, Alessandro
  - Pavlick, Ellie
year: 2025
arxiv: "2506.06609"
url: https://arxiv.org/abs/2506.06609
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

# Transferring Linear Features Across Language Models With Model Stitching

> [!info] Citation
> Chen, A., Merullo, J., Stolfo, A., & Pavlick, E. (2025). "Transferring Linear Features Across Language Models With Model Stitching." Preprint: [arXiv:2506.06609](https://arxiv.org/abs/2506.06609).

Reading basis: the abstract, the introduction and the method section of arXiv v2, read on December 13, 2026.

## TL;DR

Affine maps between the residual streams of two language models transfer represented features from one model to the other. The maps carry sparse autoencoders, probes and steering vectors across models of different sizes within a family.

## Problem & setting

If two models represent features as directions in similarly organized spaces, a simple map between their latent spaces should carry interpretable features across. The paper studies decoder-only language models from one family with different hidden dimensions $d_B\ge d_A$.

## Method

Two affine stitches are trained together, one in each direction,
$$
\mathcal T_\uparrow:h_A\mapsto h_AP_\uparrow+b_\uparrow,\qquad
\mathcal T_\downarrow:h_B\mapsto h_BP_\downarrow+b_\downarrow,
$$
between a fixed residual-stream layer of $A$ and the layer of $B$ that maximizes average correlation under singular vector canonical correlation analysis. The loss is the mean-squared reconstruction error in both directions plus a penalty, with relative strength $\alpha$, that makes $\mathcal T_\downarrow\circ\mathcal T_\uparrow$ and $\mathcal T_\uparrow\circ\mathcal T_\downarrow$ close to the identity. The stitches are trained on within-family pairs in Pythia, GPT-2 and Gemma-2.

## Key results

The abstract reports that small and large models learn similar representation spaces, that a sparse autoencoder transferred from a small model and used as initialization makes training on the larger model about 50% cheaper, that transferred probes and steering vectors recover ground-truth performance, and that semantic and structural features transfer differently while some classes of functional features keep their roles.

## Relevance to this research

The pair of stitches is a link between two residual streams together with its approximate inverse, fitted from activations of both models on the same tokens. With unequal widths the maps are rectangular, so the composite in one direction is close to a projection and the smaller model's space plays the role of a shared reference. That is the structure a rectangular frame has in [[GL(K) gauge-equivariant attention]]. The transfer of sparse-autoencoder dictionaries bears on whether such a dictionary can serve as a common code for [[Unified Factored Representation (UFR)]] components across models. See [[Latent communication between language models]].

> [!note] Editorial: The paper trains stitches within a model family and across sizes. Transfer between families is not established by it.

## Cross-links

- Concepts: [[Latent communication between language models]], [[GL(K) gauge-equivariant attention]], [[Unified Factored Representation (UFR)]]
- Related sources: [[moschella-2022-relative-representations]], [[jha-2025-universal-geometry-embeddings]], [[ramesh-2025-communicating-activations]]

## BibTeX
```bibtex
@misc{chen2025transferring,
  author = {Chen, Alan and Merullo, Jack and Stolfo, Alessandro and Pavlick, Ellie},
  title  = {Transferring Linear Features Across Language Models With Model Stitching},
  year   = {2025},
  eprint = {2506.06609},
  archivePrefix = {arXiv}
}
```
