---
type: reference
title: "OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code"
aliases: ["faldor2025omniepic", "OMNI-EPIC"]
authors: ["Maxence Faldor", "Jenny Zhang", "Antoine Cully", "Jeff Clune"]
year: 2025
venue: "International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2405.15568"
url: "https://arxiv.org/abs/2405.15568"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code

> [!info] Citation
> Faldor, M., Zhang, J., Cully, A., Clune, J. (2025). *OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code*. ICLR 2025. arXiv:2405.15568. [arXiv](https://arxiv.org/abs/2405.15568)

Reading basis: abstract (OpenAlex record of the ICLR version, linked to arXiv:2405.15568); full text not read.

## TL;DR

OMNI-EPIC uses foundation models to write code for new environments and reward functions that are learnable for the current agent and judged interesting by a model of human notions of interestingness, so it can in principle generate any simulatable task.

## Problem & setting

Open-ended algorithms need an unbounded supply of tasks, but existing environment generators are confined to hand-designed, narrow distributions.

## Key results

OMNI-EPIC extends OMNI with environments programmed in code, generating both environments and reward functions. The authors report a continual stream of new, interesting learning challenges.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript groups it with QDAIF as a foundation-model open-endedness framework whose notion of interestingness comes from prompted LLM judgment, which the manuscript describes as prone to style bias and replaces with a calibrated epistemic observer.

## Cross-links

[[bradley-2024-qdaif]]; [[earle-2026-vlm-picbreeder]]; [[Epistemic exploration and open-ended visual evolution]]; [[kumar-2024-asal]].
