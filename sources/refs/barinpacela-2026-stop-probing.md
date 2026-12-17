---
type: reference
title: "Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation"
aliases: ["barinpacela2026ood", "barinpacela2026stop"]
authors: ["Vitória Barin-Pacela", "Shruti Joshi", "Isabela Camacho", "Simon Lacoste-Julien", "David Klindt"]
year: 2026
venue: "Proceedings of the 42nd Conference on Uncertainty in Artificial Intelligence (UAI 2026), PMLR 337:364-412"
doi: ""
arxiv: "2603.28744"
url: "https://arxiv.org/abs/2603.28744"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation

> [!info] Citation
> Barin-Pacela, V., Joshi, S., Camacho, I., Lacoste-Julien, S., Klindt, D. (2026). *Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation*. UAI 2026, PMLR 337:364-412. [arXiv](https://arxiv.org/abs/2603.28744)

Reading basis: arXiv abstract (arXiv API record, v2, which notes a corrigendum relative to the published version); full text not read. The manuscripts carry two bib entries for this work. The entry barinpacela2026ood gives the first and third authors as Valentina Barin-Pacela and Ignacio Camacho; the primary record gives Vitória Barin-Pacela and Isabela Camacho, as the entry barinpacela2026stop does.

## TL;DR

Under superposition, concepts are projected from a higher-dimensional concept space into activation space, so linear decision boundaries need not survive. Sparse autoencoders amortize sparse inference into a fixed encoder, and the resulting gap makes them fail under out-of-distribution compositional shifts. The authors locate the failure in the learned dictionary rather than in the encoder.

## Problem & setting

The linear representation hypothesis treats activations as linear mixtures of concepts. Classical sparse coding recovers latent factors per sample with compressed-sensing guarantees; SAEs replace that iterative inference with one encoder pass. The question is whether this amortization limits compositional generalization.

## Key results

The amortization gap persists across training-set sizes, latent dimensions and sparsity levels. Replacing the SAE encoder with per-sample FISTA on the same dictionary does not close the gap, while an oracle dictionary does, so dictionary learning is the bottleneck. Experiments include real activations from Pythia-70M and Gemma-2-2B.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it for out-of-distribution amortization breakdown of SAE encoders, one of the gaps an evolutionary search against a frozen SAE probe can exploit, and answers it with an ISTA refinement check against the frozen decoder. The plasticity-collateral frontier manuscript cites it for compositional generalization gaps among the reasons naive SAE clamping underperforms.

## Cross-links

[[Compositional generalization]]; [[Probing classifiers]]; [[elhage-2022-toy-superposition]]; [[engels-2024-sae-dark-matter]]; [[Mechanistic interpretability of attention]].
