---
type: paper
title: "Relative Representations Enable Zero-Shot Latent Space Communication"
aliases:
  - "Moschella et al. 2022"
  - "Relative representations (Moschella et al.)"
authors:
  - Moschella, Luca
  - Maiorca, Valentino
  - Fumero, Marco
  - Norelli, Antonio
  - Locatello, Francesco
  - Rodolà, Emanuele
year: 2022
arxiv: "2209.15430"
url: https://arxiv.org/abs/2209.15430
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

# Relative Representations Enable Zero-Shot Latent Space Communication

> [!info] Citation
> Moschella, L., Maiorca, V., Fumero, M., Norelli, A., Locatello, F., & Rodolà, E. (2022). "Relative representations enable zero-shot latent space communication." Preprint: [arXiv:2209.15430](https://arxiv.org/abs/2209.15430) (v2, March 2023).

Reading basis: the abstract, the introduction and Section 3.1 of arXiv v2, read on December 13, 2026.

## TL;DR

Independently trained networks give the same data different latent coordinates, but the angles between encodings are approximately preserved. Representing each sample by its similarities to a fixed set of anchor samples gives coordinates that are invariant to those differences, so components trained in different latent spaces can be composed without further training.

## Problem & setting

Random initialization, data order and hyperparameters change a network's latent space even when data, task and architecture are fixed. The paper observes empirically that the resulting spaces agree up to a nearly isometric transformation, which blocks direct reuse of components across trainings.

## Method

Choose anchors $a^{(1)},\dots,a^{(|\mathbb A|)}$ from the data. The relative representation of a sample $x$ with encoding $e_x$ is
$$
r_x=\bigl(\operatorname{sim}(e_x,e_{a^{(1)}}),\dots,\operatorname{sim}(e_x,e_{a^{(|\mathbb A|)}})\bigr),
$$
with cosine similarity as the similarity function. Cosine similarity is unchanged when one angle-preserving transformation is applied to all encodings, so $r_x$ is invariant to rotations, reflections and rescalings of the latent space. When data come from two domains with a partial correspondence, anchors are chosen in correspondence across the domains (parallel anchors); anchors may also come from outside the training distribution.

## Key results

The abstract reports zero-shot stitching of encoders and decoders trained separately, and comparison of latent spaces across settings, validated on images, text and graphs, for classification and reconstruction, with convolutional, graph and transformer architectures.

## Relevance to this research

Anchors are shared referents, and the relative representation is a coordinate system that does not depend on the private frame of the network that produced the encoding. This is the same role that reference moments play in [[GL(K) gauge-equivariant attention]], with the invariance group restricted to angle-preserving maps. Parallel anchors are grounded pairs in the sense of the dictionary-learning results of the multi-agent theory: what both parties observe fixes the translation between them. See [[Latent communication between language models]] and [[Graph synchronization and connection Laplacians]].

> [!note] Editorial: The paper's invariance is to isometries and rescalings, established empirically for the networks studied. A general linear frame change is not covered by cosine similarity to anchors.

## Cross-links

- Concepts: [[Latent communication between language models]], [[GL(K) gauge-equivariant attention]], [[Graph synchronization and connection Laplacians]]
- Related sources: [[jha-2025-universal-geometry-embeddings]], [[chen-2025-model-stitching-linear-features]], [[ramesh-2025-communicating-activations]]

## BibTeX
```bibtex
@misc{moschella2022relative,
  author = {Moschella, Luca and Maiorca, Valentino and Fumero, Marco and Norelli, Antonio and Locatello, Francesco and Rodol{\`a}, Emanuele},
  title  = {Relative representations enable zero-shot latent space communication},
  year   = {2022},
  eprint = {2209.15430},
  archivePrefix = {arXiv}
}
```
