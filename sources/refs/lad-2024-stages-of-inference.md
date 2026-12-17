---
type: reference
title: "The Remarkable Robustness of LLMs: Stages of Inference?"
aliases: ["lad2024stages", "Stages of inference"]
authors: ["Vedang Lad", "Jin Hwa Lee", "Wes Gurnee", "Max Tegmark"]
year: 2024
venue: "arXiv preprint 2024; Advances in Neural Information Processing Systems (NeurIPS 2025) per OpenAlex"
doi: ""
arxiv: "2406.19384"
url: "https://arxiv.org/abs/2406.19384"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# The Remarkable Robustness of LLMs: Stages of Inference?

> [!info] Citation
> Lad, V., Lee, J. H., Gurnee, W., Tegmark, M. (2024). *The Remarkable Robustness of LLMs: Stages of Inference?* arXiv:2406.19384. [arXiv](https://arxiv.org/abs/2406.19384)

Reading basis: arXiv abstract (arXiv API record, v3); full text not read. The manuscripts' bib entry gives an arXiv preprint; the OpenAlex record lists a NeurIPS 2025 conference version (DOI 10.52202/085713-4332), which was not checked against the proceedings.

## TL;DR

Language models keep most of their top-1 accuracy when adjacent layers are deleted or swapped, except at the earliest and final layers, which motivates a hypothesis of four depth-wise stages of inference.

## Problem & setting

The authors apply structural interventions at inference time, deleting and swapping adjacent layers without fine-tuning, across model families and sizes, and look at where performance degrades.

## Key results

Models retain 72 to 95 percent of their original top-1 accuracy. Interventions on early and final layers cause the most damage, while middle layers can be dropped with little effect. The proposed four stages are detokenization, feature engineering, prediction ensembling and residual sharpening, supported by behavioral and mechanistic evidence.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with work on layer-wise representation quality for the claim that mid-to-late layers encode linear concept geometries suited to discovery. The first stage of its SAE curation pipeline restricts SAE layers to a mid-to-late depth window on this basis.

## Cross-links

[[Transformer interpretability and scaling]]; [[Mechanistic interpretability of attention]]; [[lieberum-2024-gemma-scope]].

## BibTeX

```bibtex
@article{lad2024stages,
  author  = {Lad, Vedang and Lee, Jin Hwa and Gurnee, Wes and Tegmark, Max},
  title   = {The Remarkable Robustness of {LLMs}: Stages of Inference?},
  journal = {arXiv preprint arXiv:2406.19384},
  year    = {2024}
}
```
