---
type: reference
title: "Loss of Plasticity in Deep Continual Learning"
aliases: ["dohare2024plasticity"]
authors: ["Shibhansh Dohare", "J. Fernando Hernandez-Garcia", "Qingfeng Lan", "Parash Rahman", "A. Rupam Mahmood", "Richard S. Sutton"]
year: 2024
venue: "Nature"
doi: "10.1038/s41586-024-07711-7"
arxiv: ""
url: "https://doi.org/10.1038/s41586-024-07711-7"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Loss of Plasticity in Deep Continual Learning

> [!info] Citation
> Dohare, S., Hernandez-Garcia, J. F., Lan, Q., Rahman, P., Mahmood, A. R., Sutton, R. S. (2024). *Loss of plasticity in deep continual learning*. Nature. [DOI](https://doi.org/10.1038/s41586-024-07711-7)

Reading basis: abstract (OpenAlex record of the Nature article, with DOI); full text not read.

## TL;DR

Standard deep-learning methods gradually lose plasticity in continual learning until they learn no better than a shallow network. Plasticity is kept only by algorithms that continually inject diversity, such as continual backpropagation, which reinitializes a small fraction of less-used units.

## Problem & setting

Deep networks are usually trained once and then frozen, whereas natural learning and many applications are continual. It had been unclear whether deep learning works at all in the continual setting.

## Key results

Using ImageNet-derived tasks and reinforcement-learning problems across many architectures and algorithm variants, the authors show progressive loss of plasticity. Continual backpropagation, a variant that randomly reinitializes a small fraction of less-used units, maintains plasticity indefinitely; the authors conclude that gradient descent alone is not enough for sustained deep learning.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript and the plasticity-collateral frontier manuscript cite it for the claim that prolonged gradient descent loses plasticity. It sets one side of the plasticity-stability trade-off that both manuscripts frame, and supports their interest in structure built by evolution rather than by continued dense gradient updates.

## Cross-links

[[ashley-2021-adam-forgetting]]; [[lehman-2026-ufr-forgetting]]; [[biderman-2024-lora-forgets-less]]; [[Unified Factored Representation (UFR)]].
