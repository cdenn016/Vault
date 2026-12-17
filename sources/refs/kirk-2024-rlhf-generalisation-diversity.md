---
type: reference
title: "Understanding the Effects of RLHF on LLM Generalisation and Diversity"
aliases: ["kirk2024rlhf"]
authors: ["Robert Kirk", "Ishita Mediratta", "Christoforos Nalmpantis", "Jelena Luketina", "Eric Hambro", "Edward Grefenstette", "Roberta Raileanu"]
year: 2024
venue: "International Conference on Learning Representations (ICLR 2024)"
doi: ""
arxiv: "2310.06452"
url: "https://arxiv.org/abs/2310.06452"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Understanding the Effects of RLHF on LLM Generalisation and Diversity

> [!info] Citation
> Kirk, R., Mediratta, I., Nalmpantis, C., Luketina, J., Hambro, E., Grefenstette, E., Raileanu, R. (2024). *Understanding the Effects of RLHF on LLM Generalisation and Diversity*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2310.06452)

Reading basis: arXiv abstract (arXiv API record, v3); venue from the OpenAlex record; full text not read.

## TL;DR

RLHF generalizes better than supervised fine-tuning under distribution shift but substantially reduces output diversity, a trade-off between generalization and diversity in current fine-tuning methods.

## Problem & setting

The paper analyzes how each stage of the RLHF pipeline (supervised fine-tuning, reward modeling and RLHF) affects out-of-distribution generalization and output diversity, across two base models on summarization and instruction-following tasks.

## Key results

RLHF generalizes better than SFT to new inputs, more so as the train-test shift grows. RLHF significantly reduces output diversity relative to SFT across a variety of measures.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it for RLHF mode collapse, the loss of output diversity after preference tuning. This is the reason it uses a pre-RLHF base language model, with no chat template, as the semantic mutator that proposes new candidate texts during evolution, since the mutator's diversity bounds what the exploratory selector can find.

## Cross-links

[[Epistemic exploration and open-ended visual evolution]]; [[gao-2023-reward-model-overoptimization]]; [[friedman-2023-vendi-score]].

## BibTeX

```bibtex
@inproceedings{kirk2024rlhf,
  author    = {Kirk, Robert and Mediratta, Ishita and Nalmpantis, Christoforos and Luketina, Jelena and Hambro, Eric and Grefenstette, Edward and Raileanu, Roberta},
  title     = {Understanding the Effects of {RLHF} on {LLM} Generalisation and Diversity},
  booktitle = {International Conference on Learning Representations},
  year      = {2024}
}
```
