---
type: reference
title: "Selective Steering: Norm-Preserving Control Through Discriminative Layer Selection"
aliases: ["dang2026selective", "Selective Steering"]
authors: ["Quy-Anh Dang", "Chris Ngo"]
year: 2026
venue: "Findings of the Association for Computational Linguistics: ACL 2026"
doi: "10.18653/v1/2026.findings-acl.529"
arxiv: "2601.19375"
url: "https://doi.org/10.18653/v1/2026.findings-acl.529"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Selective Steering: Norm-Preserving Control Through Discriminative Layer Selection

> [!info] Citation
> Dang, Q.-A., Ngo, C. (2026). *Selective Steering: Norm-Preserving Control Through Discriminative Layer Selection*. Findings of ACL 2026. arXiv:2601.19375. [DOI](https://doi.org/10.18653/v1/2026.findings-acl.529), [arXiv](https://arxiv.org/abs/2601.19375)

Reading basis: abstract (OpenAlex records of the arXiv and Findings of ACL versions); full text not read.

## TL;DR

Selective Steering replaces additive activation steering with a norm-preserving rotation and applies it only at layers where the two classes have opposite-signed alignment with the feature direction.

## Problem & setting

Activation addition needs careful coefficient tuning and is sensitive to layer-dependent norms, directional ablation gives only binary control, and the existing implementation of Angular Steering breaks norm preservation, causing distribution shift and generation collapse in models under about 7B parameters.

## Key results

The method combines an exactly norm-preserving rotation formulation with discriminative layer selection. Across nine models the abstract reports higher attack success rates than prior steering methods (the application is eliciting harmful behavior for safety evaluation) with no perplexity violations and near-complete retention of benchmark capability.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript cite it, with the angle-norm decomposition literature, for the stability trade-off between changing a residual vector's direction and changing its norm, which their radial caps on the graft write address.

## Cross-links

[[aparin-2026-angle-norm-steering]]; [[abdullaev-2026-chars-steering]]; [[Mechanistic interpretability of attention]].
