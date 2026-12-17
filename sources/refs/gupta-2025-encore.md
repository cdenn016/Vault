---
type: reference
title: "Lifelong Knowledge Editing requires Better Regularization"
aliases: ["gupta2025encore", "ENCORE"]
authors: ["Akshat Gupta", "Phudish Prateepamornkul", "Maochuan Lu", "Ahmed Alaa", "Thomas Hartvigsen", "Gopala Anumanchipalli"]
year: 2025
venue: "Findings of the Association for Computational Linguistics: EMNLP 2025, 22653-22675"
doi: "10.18653/v1/2025.findings-emnlp.1234"
arxiv: "2502.01636"
url: "https://aclanthology.org/2025.findings-emnlp.1234/"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Lifelong Knowledge Editing requires Better Regularization

> [!info] Citation
> Gupta, A., Prateepamornkul, P., Lu, M., Alaa, A., Hartvigsen, T., Anumanchipalli, G. (2025). *Lifelong Knowledge Editing requires Better Regularization*. Findings of the Association for Computational Linguistics: EMNLP 2025, 22653-22675. [DOI](https://doi.org/10.18653/v1/2025.findings-emnlp.1234), [arXiv](https://arxiv.org/abs/2502.01636)

Reading basis: abstract (ACL Anthology record and arXiv API record, v2); full text not read. The manuscripts' bib entry gives the third author as Maojia Lu and the venue as an arXiv preprint; the primary record gives Maochuan Lu and Findings of EMNLP 2025.

## TL;DR

Sequential locate-then-edit degrades a model because internal activations are over-optimized and the edited matrices' norms keep growing; early stopping and a Frobenius-norm constraint reduce much of it. The manuscripts cite the method under the name ENCORE.

## Problem & setting

Locate-then-edit methods degrade models during sequential editing. The authors recast these methods as a two-step fine-tuning process, which lets them identify where the degradation comes from.

## Key results

Degradation has two causes: over-optimization of internal activations and continuous norm growth of the edited matrices. Two regularizers, Most-Probable Early Stopping (MPES) and an explicit Frobenius norm constraint, applied at the right points, substantially reduce degradation. Combined, they scale locate-then-edit methods to 10,000 edits while cutting editing time by 42 to 61 percent.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it with AlphaEdit as a regularization method that slows collateral decay in sequential editing, while later evaluations still find residual degradation over long edit sequences. It is a reference point for the manuscript's question of how much collateral damage a continual editor incurs per unit of new behavior.

## Cross-links

[[gupta-2024-editing-forgetting]]; [[gu-2024-model-editing-harms]]; [[fang-2025-alphaedit]]; [[liu-2026-alphaedit-plus]].

## BibTeX

```bibtex
@inproceedings{gupta2025encore,
  author    = {Gupta, Akshat and Prateepamornkul, Phudish and Lu, Maochuan and Alaa, Ahmed and Hartvigsen, Thomas and Anumanchipalli, Gopala},
  title     = {Lifelong Knowledge Editing requires Better Regularization},
  booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2025},
  pages     = {22653--22675},
  year      = {2025},
  doi       = {10.18653/v1/2025.findings-emnlp.1234}
}
```
