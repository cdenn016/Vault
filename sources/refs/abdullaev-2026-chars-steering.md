---
type: reference
title: "Concept Heterogeneity-aware Representation Steering"
aliases: ["abdullaev2026chars", "CHaRS"]
authors: ["Laziz U. Abdullaev", "Noelle Y. L. Wong", "Ryan T. Z. Lee", "Shiqi Jiang", "Khoi N. M. Nguyen", "Tan M. Nguyen"]
year: 2026
venue: "International Conference on Machine Learning (ICML 2026)"
doi: ""
arxiv: "2603.02237"
url: "https://arxiv.org/abs/2603.02237"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Concept Heterogeneity-aware Representation Steering

> [!info] Citation
> Abdullaev, L. U., Wong, N. Y. L., Lee, R. T. Z., Jiang, S., Nguyen, K. N. M., Nguyen, T. M. (2026). *Concept Heterogeneity-aware Representation Steering*. ICML 2026. [arXiv](https://arxiv.org/abs/2603.02237)

Reading basis: arXiv abstract (arXiv API record, journal reference ICML 2026); full text not read.

## TL;DR

The paper recasts activation steering of language models as optimal transport between Gaussian-mixture models of source and target representations, replacing a single global steering vector with an input-dependent, kernel-weighted combination of cluster-level shifts.

## Problem & setting

Most steering methods add one global direction obtained by difference-in-means over contrastive prompts. The authors observe that this is the optimal transport map between two distributions that differ only in their first moment, so it implicitly assumes the concept is represented homogeneously across the residual space. Real LLM representations are clustered and context dependent, which makes a global direction brittle.

## Key results

Source and target activations are modeled as Gaussian mixtures and steering is posed as a discrete optimal transport problem between semantic clusters. Barycentric projection of the transport plan yields an explicit input-dependent steering map. The abstract reports that the resulting method, CHaRS, improves behavior control over global steering across a range of experimental settings.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript lists CHaRS among conditional steering methods that reduce off-topic drift (here through heterogeneous optimal transport) and contrasts all of them with its own construction, a single shared-weight sparse nonlinear module evolved in a curated SAE decoder span and gated for off-topic dormancy. The theoretical contrast is between a fixed or retrieved additive shift and a learned, input-gated residual map.

## Cross-links

[[Optimal transport]]; [[Mechanistic interpretability of attention]]; [[aparin-2026-angle-norm-steering]]; [[dang-2026-selective-steering]].
