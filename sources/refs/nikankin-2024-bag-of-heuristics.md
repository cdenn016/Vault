---
type: reference
title: "Arithmetic Without Algorithms: Language Models Solve Math With a Bag of Heuristics"
aliases: ["nikankin2024heuristics"]
authors: ["Yaniv Nikankin", "Anja Reusch", "Aaron Mueller", "Yonatan Belinkov"]
year: 2024
venue: "arXiv preprint"
doi: ""
arxiv: "2410.21272"
url: "https://arxiv.org/abs/2410.21272"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Arithmetic Without Algorithms: Language Models Solve Math With a Bag of Heuristics

> [!info] Citation
> Yaniv Nikankin, Anja Reusch, Aaron Mueller, Yonatan Belinkov (2024). *Arithmetic Without Algorithms: Language Models Solve Math With a Bag of Heuristics*. arXiv preprint. [arXiv](https://arxiv.org/abs/2410.21272)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Circuit analysis of LLM arithmetic finds neither a general algorithm nor memorization: a sparse set of MLP neurons each implement a simple heuristic (for example, firing when an operand lies in some range), and the unordered combination of these heuristics produces most correct answers.

## Problem & setting

Whether LLMs solve reasoning tasks with generalizable algorithms or by memorizing training data, using arithmetic as the test case.

## Key results

Causal analysis isolates a circuit explaining most arithmetic behavior; its important neurons are classified into heuristic types, and the bag of heuristics accounts for most of the models' accuracy across several LLMs. The mechanism appears as the main source of arithmetic accuracy early in training.

## Relevance to this research

Cited twice in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as evidence that SGD-trained LLM internals are fractured: arithmetic is implemented by overlapping heuristics in superposition instead of one clean factored mechanism. This supports the manuscript's premise that a frozen LLM's weights are fractured even though its residual-stream concept geometry is approximately linear.

## Cross-links

[[kumar-2025-fer]]; [[Unified Factored Representation (UFR)]]; [[park-2024-linear-representation-hypothesis]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@article{nikankin2024heuristics,
  author        = {Nikankin, Yaniv and Reusch, Anja and Mueller, Aaron and Belinkov, Yonatan},
  title         = {Arithmetic Without Algorithms: Language Models Solve Math With a Bag of Heuristics},
  journal       = {arXiv preprint arXiv:2410.21272},
  year          = {2024}
}
```
