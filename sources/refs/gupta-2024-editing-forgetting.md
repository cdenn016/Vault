---
type: reference
title: "Model Editing at Scale leads to Gradual and Catastrophic Forgetting"
aliases: ["gupta2024forgetting"]
authors: ["Akshat Gupta", "Anurag Rao", "Gopala Anumanchipalli"]
year: 2024
venue: "Findings of the Association for Computational Linguistics: ACL 2024"
doi: "10.18653/v1/2024.findings-acl.902"
arxiv: "2401.07453"
url: "https://aclanthology.org/2024.findings-acl.902/"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Model Editing at Scale leads to Gradual and Catastrophic Forgetting

> [!info] Citation
> Gupta, A., Rao, A., Anumanchipalli, G. (2024). *Model Editing at Scale leads to Gradual and Catastrophic Forgetting*. Findings of the Association for Computational Linguistics: ACL 2024. [DOI](https://doi.org/10.18653/v1/2024.findings-acl.902), [arXiv](https://arxiv.org/abs/2401.07453)

Reading basis: arXiv abstract (arXiv API record, v4); DOI from the OpenAlex record; full text not read.

## TL;DR

Sequentially editing a language model with ROME or MEMIT makes it forget earlier edits and downstream abilities in two phases: a gradual, progressive phase followed by an abrupt, catastrophic one.

## Problem & setting

Model editors are usually evaluated on one or a few edits for reliability, specificity and generalization. The authors argue that practical editing requires many edits to the same model and evaluate ROME and MEMIT at scale.

## Key results

As facts are edited in sequence, the model continually forgets previously edited facts and its ability to perform downstream tasks. The gradual phase makes editing less effective as edits accumulate, and the catastrophic phase caps how far the methods scale. The paper also identifies other limitations of ROME and MEMIT at scale.

## Relevance to this research

Both LLM adapter manuscripts cite it for the two-phase, gradual-then-abrupt collapse of locate-and-edit methods under sequential editing. This is part of the case that parametric edits to base weights do not scale continually, motivating frozen backbones with gated, dormant-by-default residual adapters.

## Cross-links

[[gu-2024-model-editing-harms]]; [[gupta-2025-encore]]; [[fang-2025-alphaedit]]; [[liu-2026-alphaedit-plus]].

## BibTeX

```bibtex
@inproceedings{gupta2024forgetting,
  author    = {Gupta, Akshat and Rao, Anurag and Anumanchipalli, Gopala},
  title     = {Model Editing at Scale leads to Gradual and Catastrophic Forgetting},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2024},
  year      = {2024},
  doi       = {10.18653/v1/2024.findings-acl.902}
}
```
