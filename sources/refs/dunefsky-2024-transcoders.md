---
type: reference
title: "Transcoders Find Interpretable LLM Feature Circuits"
aliases: ["dunefsky2024transcoders"]
authors: ["Jacob Dunefsky", "Philippe Chlenski", "Neel Nanda"]
year: 2024
venue: "Advances in Neural Information Processing Systems 37 (NeurIPS 2024)"
doi: "10.52202/079017-0768"
arxiv: ""
url: "https://doi.org/10.52202/079017-0768"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Transcoders Find Interpretable LLM Feature Circuits

> [!info] Citation
> Dunefsky, J., Chlenski, P., Nanda, N. (2024). *Transcoders Find Interpretable LLM Feature Circuits*. NeurIPS 2024. [DOI](https://doi.org/10.52202/079017-0768)

Reading basis: abstract (OpenAlex record of the NeurIPS version); full text not read.

## TL;DR

Transcoders approximate a dense MLP sublayer with a wider, sparsely activating MLP, which makes weights-based circuit analysis through MLP sublayers tractable and factorizes circuits into input-dependent and input-invariant terms.

## Problem & setting

SAE features are linear combinations of many neurons, each with its own nonlinearity, so tracing circuits through MLP sublayers either yields intractably large circuits or fails to separate local from global behavior.

## Key results

Transcoders trained on models of 120M, 410M and 1.4B parameters match SAEs on sparsity, faithfulness and human interpretability, and are used to reverse-engineer previously unknown circuits, including in a greater-than comparison task.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites it as an example of replacing residual states with SAE or transcoder reconstructions, which pays the reconstruction-error cost described by the SAE dark-matter literature; the graft avoids that cost by being a strictly additive perturbation on the unmodified residual.

## Cross-links

[[Mechanistic interpretability of attention]]; [[engels-2024-sae-dark-matter]]; [[bricken-2023-monosemanticity]].
