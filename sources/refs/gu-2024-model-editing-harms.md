---
type: reference
title: "Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue"
aliases: ["gu2024harm", "RECT model editing"]
authors: ["Jia-Chen Gu", "Hao-Xiang Xu", "Jun-Yu Ma", "Pan Lu", "Zhen-Hua Ling", "Kai-Wei Chang", "Nanyun Peng"]
year: 2024
venue: "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP 2024)"
doi: "10.18653/v1/2024.emnlp-main.934"
arxiv: "2401.04700"
url: "https://aclanthology.org/2024.emnlp-main.934/"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue

> [!info] Citation
> Gu, J.-C., Xu, H.-X., Ma, J.-Y., Lu, P., Ling, Z.-H., Chang, K.-W., Peng, N. (2024). *Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue*. Proceedings of EMNLP 2024. [DOI](https://doi.org/10.18653/v1/2024.emnlp-main.934), [arXiv](https://arxiv.org/abs/2401.04700)

Reading basis: arXiv abstract (arXiv API record, v4); DOI from the OpenAlex record; full text not read.

## TL;DR

Factual model edits can degrade a language model's general abilities such as reasoning, natural language inference and question answering; a regularizer on the relative change in edited weights (RECT) reduces the damage.

## Problem & setting

Model editing updates a language model's knowledge without retraining, and is usually evaluated within the edited area. The authors evaluate four popular editing methods on three language models across eight representative tasks to measure side effects on general abilities.

## Key results

Current editors struggle to improve factuality and keep general abilities at the same time. The analysis attributes the side effects to excessive alteration of the original weights, which overfits the edited facts. RECT constrains the complexity of the weight update through its relative change and, according to the abstract, mitigates the side effects while retaining over 94% of editing performance.

## Relevance to this research

Both LLM adapter manuscripts cite it for the erosion of general reasoning and inference abilities under locate-and-edit parametric editing (ROME, MEMIT). With the two-phase forgetting result of Gupta et al., it forms the evidence that edits written into base weights accumulate collateral damage, which the manuscripts' gated residual adapters on frozen backbones are designed to avoid.

## Cross-links

[[gupta-2024-editing-forgetting]]; [[gupta-2025-encore]]; [[fang-2025-alphaedit]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{gu2024harm,
  author    = {Gu, Jia-Chen and Xu, Hao-Xiang and Ma, Jun-Yu and Lu, Pan and Ling, Zhen-Hua and Chang, Kai-Wei and Peng, Nanyun},
  title     = {Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue},
  booktitle = {Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing},
  year      = {2024},
  doi       = {10.18653/v1/2024.emnlp-main.934}
}
```
