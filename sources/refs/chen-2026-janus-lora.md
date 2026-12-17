---
type: reference
title: "Janus-LoRA: A Balanced Low-Rank Adaptation for Continual Learning"
aliases: ["chen2026januslora", "Janus-LoRA"]
authors: ["Cheng Chen", "Pengpeng Zeng", "Yuyu Guo", "Lianli Gao", "Heng Tao Shen", "Jingkuan Song"]
year: 2026
venue: "International Conference on Machine Learning (ICML 2026)"
doi: ""
arxiv: "2605.28495"
url: "https://arxiv.org/abs/2605.28495"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Janus-LoRA: A Balanced Low-Rank Adaptation for Continual Learning

> [!info] Citation
> Chen, C., Zeng, P., Guo, Y., Gao, L., Shen, H. T., Song, J. (2026). *Janus-LoRA: A Balanced Low-Rank Adaptation for Continual Learning*. ICML 2026. arXiv:2605.28495. [arXiv](https://arxiv.org/abs/2605.28495)

Reading basis: abstract (OpenAlex record of the ICML version, linked to arXiv:2605.28495); full text not read.

## TL;DR

In LoRA-based continual learning, the composite update produced by independently updated low-rank factors violates orthogonality to the subspace of earlier tasks. Janus-LoRA restores it with a closed-form gradient rectification and protects plasticity with a decoupled margin loss.

## Problem & setting

Continual LoRA methods keep new updates orthogonal to a task-specific subspace holding previous knowledge. The authors show that the product of the separately updated factors A and B systematically breaks this orthogonality, and that enforcing it naively costs plasticity.

## Key results

Gradient Rectification is a closed-form correction that decouples the factor updates and enforces orthogonality against a historical subspace estimated online. A Decoupled Margin Loss pushes new feature representations away from old ones to create low-interference regions for new learning. The abstract reports gains on continual learning benchmarks.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites it for intra-LoRA factor misalignment as a failure of orthogonal-subspace continual LoRA, and the plasticity-collateral frontier manuscript cites it among balanced factor-update methods. Both use the continual-LoRA family as the weight-space comparison class for residual grafting in a frozen model.

## Cross-links

[[biderman-2024-lora-forgets-less]]; [[dinh-2026-graft-lora-reuse]]; [[Transfer learning]]; [[Grassmann Manifold]].
