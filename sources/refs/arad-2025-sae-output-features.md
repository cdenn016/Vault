---
type: reference
title: "SAEs Are Good for Steering -- If You Select the Right Features"
aliases: ["arad2025output"]
authors: ["Dana Arad", "Aaron Mueller", "Yonatan Belinkov"]
year: 2025
venue: "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)"
doi: "10.18653/v1/2025.emnlp-main.519"
arxiv: "2505.20063"
url: "https://doi.org/10.18653/v1/2025.emnlp-main.519"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SAEs Are Good for Steering -- If You Select the Right Features

> [!info] Citation
> Arad, D., Mueller, A., Belinkov, Y. (2025). *SAEs Are Good for Steering -- If You Select the Right Features*. EMNLP 2025. [DOI](https://doi.org/10.18653/v1/2025.emnlp-main.519), [arXiv](https://arxiv.org/abs/2505.20063)

Reading basis: abstract (arXiv API record and the OpenAlex record of the ACL Anthology version); full text not read.

## TL;DR

Sparse-autoencoder features split into input features, which track patterns in the tokens that activate them, and output features, which have an interpretable effect on what the model generates. Selecting features by an output score makes SAE steering competitive with supervised steering.

## Problem & setting

SAE steering usually picks a latent by inspecting the inputs that activate it. Activation patterns alone do not describe a feature's causal effect on the output distribution, so a feature can look interpretable and still steer poorly.

## Key results

The authors define input and output scores, show that high values of both rarely co-occur in one feature, and report that filtering out features with low output scores improves SAE steering by a factor of two to three, bringing it level with existing supervised methods.

## Relevance to this research

This distinction is load-bearing in three of the manuscripts. The LLM Latent-Space Picbreeder manuscript uses logit-lens output-causal alignment as one stage of its SAE curation pipeline and lists input-output mismatch among the shallow triggers an evolutionary search can exploit in a frozen SAE probe. The evolutionary sparse-DAG adapter-grafting manuscript confines its additive graft to a span of SAE decoder atoms screened for causal output effect, and the plasticity-collateral frontier manuscript cites the same mismatch as one reason naive SAE clamping underperforms.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Probing classifiers]]; [[chalnev-2024-sae-targeted-steering]]; [[bricken-2023-monosemanticity]]; [[Unified Factored Representation (UFR)]].
