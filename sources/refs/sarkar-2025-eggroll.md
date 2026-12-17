---
type: reference
title: "Evolution Strategies at the Hyperscale"
aliases: ["sarkar2025eggroll"]
authors: ["Bidipta Sarkar", "Mattie Fellows", "Juan Agustin Duque", "Alistair Letcher", "Antonio León Villares", "Anya Sims", "Clarisse Wibault", "Dmitry Samsonov", "Dylan Cope", "Jarek Liesen", "Kang Li", "Lukas Seier", "Theo Wolf", "Uljad Berdica", "Valentin Mohl", "Alexander David Goldie", "Aaron Courville", "Karin Sevegnani", "Shimon Whiteson", "Jakob Nicolaus Foerster"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2511.16652"
url: "https://arxiv.org/abs/2511.16652"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Evolution Strategies at the Hyperscale

> [!info] Citation
> Bidipta Sarkar, Mattie Fellows, Juan Agustin Duque, Alistair Letcher, Antonio León Villares, Anya Sims, et al. (2025). *Evolution Strategies at the Hyperscale*. arXiv preprint. [arXiv](https://arxiv.org/abs/2511.16652)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

EGGROLL (Evolution Guided GeneRal Optimisation via Low-rank Learning) makes evolution strategies efficient on GPUs at billion-parameter scale by structuring each population member's perturbation as a rank-$r$ matrix.

## Problem & setting

Naive ES with unstructured random perturbations has low arithmetic intensity in batched matrix multiplication and becomes prohibitively expensive for large models and populations.

## Key results

The abstract reports a hundredfold training speedup for billion-parameter models at large population sizes, reaching up to 91% of pure batch-inference throughput. A theoretical analysis of Gaussian ES in high dimension shows a linearizing effect and consistency between EGGROLL and ES as parameter dimension grows. Experiments include stable pretraining of integer-only nonlinear recurrent language models, competitiveness with GRPO for LLM reasoning post-training, and parity with ES in tabula rasa RL.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) as low-rank hyperscale ES, next to full-parameter ES, in the account of gradient-free LLM adaptation. Low-rank perturbation is the structural parallel to the manuscript's low-dimensional, SAE-span adapter search on a frozen base.

## Cross-links

[[qiu-2026-evolution-strategies-llm-finetuning]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@article{sarkar2025eggroll,
  author        = {Sarkar, Bidipta and Fellows, Mattie and Duque, Juan Agustin and Letcher, Alistair and Villares, Antonio León and Sims, Anya and Wibault, Clarisse and Samsonov, Dmitry and Cope, Dylan and Liesen, Jarek and Li, Kang and Seier, Lukas and Wolf, Theo and Berdica, Uljad and Mohl, Valentin and Goldie, Alexander David and Courville, Aaron and Sevegnani, Karin and Whiteson, Shimon and Foerster, Jakob Nicolaus},
  title         = {Evolution Strategies at the Hyperscale},
  journal       = {arXiv preprint arXiv:2511.16652},
  year          = {2025}
}
```
