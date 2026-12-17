---
type: reference
title: "AdapterFusion: Non-Destructive Task Composition for Transfer Learning"
aliases: ["pfeiffer2021adapterfusion"]
authors: ["Jonas Pfeiffer", "Aishwarya Kamath", "Andreas Rücklé", "Kyunghyun Cho", "Iryna Gurevych"]
year: 2021
venue: "Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2021): Main Volume, pp. 487-503"
doi: "10.18653/v1/2021.eacl-main.39"
arxiv: "2005.00247"
url: "https://doi.org/10.18653/v1/2021.eacl-main.39"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# AdapterFusion: Non-Destructive Task Composition for Transfer Learning

> [!info] Citation
> Jonas Pfeiffer, Aishwarya Kamath, Andreas Rücklé, Kyunghyun Cho, Iryna Gurevych (2021). *AdapterFusion: Non-Destructive Task Composition for Transfer Learning*. Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2021): Main Volume, pp. 487-503. [DOI](https://doi.org/10.18653/v1/2021.eacl-main.39), [arXiv](https://arxiv.org/abs/2005.00247)

arXiv abstract page (abstract and journal reference), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

AdapterFusion learns task-specific adapters separately (knowledge extraction) and then learns a fusion layer that combines them for a target task (knowledge composition), so multi-task knowledge is shared without destructive interference.

## Problem & setting

Sequential finetuning forgets catastrophically and multi-task learning has dataset-balancing problems.

## Key results

Separating extraction from composition lets the classifier use representations from multiple tasks without overwriting them. The abstract reports that on 16 NLU tasks AdapterFusion combines different types of knowledge at different layers of the model.

## Relevance to this research

Cited in the SAE adapter grafting manuscript (ufr_adapter_grafting) among parallel side modules that adapt frozen transformers without changing base weights, the lineage the manuscript's SAE-span grafts extend, with the difference that the graft's write subspace is a curated SAE decoder span and its activation is gated per input.

## Cross-links

[[luo-2026-core-representation-finetuning-continual]]; [[qiao-2026-merge-before-forget]]; [[Transfer learning]].

## BibTeX

```bibtex
@inproceedings{pfeiffer2021adapterfusion,
  author        = {Pfeiffer, Jonas and Kamath, Aishwarya and Rücklé, Andreas and Cho, Kyunghyun and Gurevych, Iryna},
  title         = {AdapterFusion: Non-Destructive Task Composition for Transfer Learning},
  booktitle     = {Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume},
  pages         = {487--503},
  eprint        = {2005.00247},
  archivePrefix = {arXiv},
  year          = {2021},
  doi           = {10.18653/v1/2021.eacl-main.39}
}
```
