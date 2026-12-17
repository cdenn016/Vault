---
type: reference
title: "Decomposing The Dark Matter of Sparse Autoencoders"
aliases: ["engels2024darkmatter", "SAE dark matter"]
authors: ["Joshua Engels", "Logan Riggs", "Max Tegmark"]
year: 2024
venue: "Transactions on Machine Learning Research (per the arXiv record); arXiv preprint 2024"
doi: ""
arxiv: "2410.14670"
url: "https://arxiv.org/abs/2410.14670"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Decomposing The Dark Matter of Sparse Autoencoders

> [!info] Citation
> Engels, J., Riggs, L., Tegmark, M. (2024). *Decomposing The Dark Matter of Sparse Autoencoders*. arXiv:2410.14670; published in TMLR. [arXiv](https://arxiv.org/abs/2410.14670)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read. The manuscripts' bib entry gives the second author as Logan Smith and the venue as an arXiv preprint; the primary record gives Logan Riggs and states publication in TMLR.

## TL;DR

The part of a language-model activation that an SAE fails to reconstruct, its dark matter, is studied directly. Much of the error vector is linearly predictable from the input activation, and the remaining nonlinear error behaves differently.

## Problem & setting

SAEs leave unexplained variance in activations. The paper asks what that residual is: unlearned features, noise, or structure of a different kind.

## Key results

About half of the error vector, and most of its norm, can be linearly predicted from the initial activation, and per-token error norms scale predictably with SAE size. The nonlinear part contains fewer not-yet-learned features, SAEs trained on it are worse, and it accounts for a proportional share of the downstream loss increase when SAE reconstructions are spliced in. Gradient pursuit at inference reduces nonlinear error slightly; linear maps from earlier-layer SAE outputs reduce it more.

## Relevance to this research

All three LLM manuscripts use it. The LLM Latent-Space Picbreeder manuscript adds a penalty on relative reconstruction error to guard against out-of-distribution SAE dark matter. The evolutionary sparse-DAG adapter-grafting manuscript designs its graft as an additive perturbation to avoid the dark-matter loss incurred by replacing residuals with reconstructions. The plasticity-collateral frontier manuscript makes the split of a residual write into its in-dictionary part and its dark-matter complement a central quantity in its account of the trade-off between generalization and fluency.

## Cross-links

[[Mechanistic interpretability of attention]]; [[dunefsky-2024-transcoders]]; [[chanin-2024-feature-absorption]]; [[barinpacela-2026-stop-probing]].
