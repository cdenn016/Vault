---
type: paper
title: "Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?"
aliases:
  - "Choi et al. 2025"
  - "Debate or Vote"
authors:
  - Choi, Hyeong Kyu
  - Zhu, Xiaojin
  - Li, Sharon
year: 2025
arxiv: null
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/934252acd87f254d5d4672fbde283bd2-Abstract-Conference.html
tags:
  - cluster/multi-agent
  - cluster/social-physics
  - cluster/social-physics/opinion-dynamics
  - project/multi-agent
  - project/social-physics
  - field/cs-ml
  - field/statistics
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?

> [!info] Citation
> Choi, H. K., Zhu, X., & Li, S. (2025). "Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?" *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)*. DOI: 10.52202/085713-3405.

Reading basis: the abstract on the proceedings page, read on December 13, 2026. The proof and the experiments were not read.

## TL;DR

Multi-agent debate is separated into majority voting and the exchange between agents. Voting alone accounts for most of the gain usually credited to debate, and a stochastic-process model of debate makes the agents' belief trajectories a martingale, so the exchange does not raise expected correctness.

## Problem & setting

Multi-agent debate improves language-model performance in several reports, but which component produces the improvement was unclear. The paper compares debate with majority voting over the agents' initial answers on seven benchmarks.

## Method

The empirical part disentangles the two components. The theoretical part models debate as a stochastic process over agents' beliefs and proves a martingale property for the belief trajectories. Guided by the model, the paper then tests interventions that bias the belief update toward correction.

## Key results

Majority voting accounts for most of the performance gain attributed to debate across the seven benchmarks. Under the model, debate alone does not improve expected correctness. Interventions that bias updates toward correction improve debate. The authors conclude that simple ensembling remains a strong and more reliable alternative in many settings.

## Relevance to this research

The martingale statement is the language-model counterpart of a classical point about pooling: averaging opinions redistributes belief among agents and cannot add evidence that no agent holds. Gains must come from independent evidence being combined, which is the content of voting over independent initial answers, or from an update rule that is biased toward truth. [[Decentralized Bayesian inference]] states the same requirement as an evidence-lineage condition, and [[Probabilistic opinion pooling]] gives the pooling axioms. See [[Multi-agent debate]].

> [!note] Editorial: The paper's martingale result holds in its own model of debate, whose assumptions were not read here. The link to pooling theory is an interpretation.

## Cross-links

- Concepts: [[Multi-agent debate]], [[Probabilistic opinion pooling]], [[Decentralized Bayesian inference]]
- Related sources: [[du-2023-multiagent-debate]], [[wynn-2025-talk-isnt-always-cheap]], [[golub-2010-naive-learning-social]]

## BibTeX
```bibtex
@inproceedings{choi2025debate,
  author    = {Choi, Hyeong Kyu and Zhu, Xiaojin and Li, Sharon},
  title     = {Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {38},
  year      = {2025},
  doi       = {10.52202/085713-3405}
}
```
