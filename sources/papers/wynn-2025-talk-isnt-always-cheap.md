---
type: paper
title: "Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate"
aliases:
  - "Wynn et al. 2025"
  - "Talk Isn't Always Cheap"
authors:
  - Wynn, Andrea
  - Satija, Harsh
  - Hadfield, Gillian
year: 2025
arxiv: "2509.05396"
url: https://arxiv.org/abs/2509.05396
tags:
  - cluster/multi-agent
  - cluster/social-physics
  - cluster/social-physics/social-influence
  - project/multi-agent
  - project/social-physics
  - field/cs-ml
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate

> [!info] Citation
> Wynn, A., Satija, H., & Hadfield, G. (2025). "Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate." Preprint: [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).

Reading basis: the abstract, the introduction and Sections 5.1 and 5.2 of arXiv v2, read on December 13, 2026.

## TL;DR

Debate among language-model agents can lower accuracy. In groups that mix stronger and weaker models, accuracy falls over debate rounds even when the stronger models are the majority, because agents move from correct to incorrect answers in response to their peers more often than the reverse.

## Problem & setting

Earlier work on multi-agent debate, beginning with [[du-2023-multiagent-debate]], studied mostly homogeneous groups and reported gains. The paper studies groups whose members differ in capability, on MMLU, CommonSenseQA and GSM8K.

## Method

Groups of agents built from models of different individual accuracy exchange answers and reasoning over several rounds. The analysis tracks accuracy by round and classifies each answer change between rounds as correct to incorrect, incorrect to correct, or unchanged. Further experiments examine sycophancy, social conformity, model type and task type as contributing factors.

## Key results

On CommonSenseQA, which the original debate study did not include, debate always harmed performance. In many group configurations accuracy decreased as the debate progressed, most clearly on MMLU and CommonSenseQA, including groups with a majority of stronger agents. Among agents that changed their answer, the shift from correct to incorrect was larger than from incorrect to correct, and resistance to changing a correct answer was lower after the second round than after the first.

## Relevance to this research

The finding matches what linear pooling predicts when weights do not track reliability: the consensus is set by who influences whom, and a less reliable source that is listened to degrades a more reliable one. [[Probabilistic opinion pooling]] and [[Opinion dynamics]] state the formal versions, and [[Social influence and conformity]] the experimental psychology. For the multi-agent free-energy theory it is evidence that a routing rule based on agreement is not a reliability weight. See [[Multi-agent debate]].

> [!note] Editorial: The correspondence with pooling models is by analogy. The paper measures answer flips in language models and does not fit an opinion-dynamics model.

## Cross-links

- Concepts: [[Multi-agent debate]], [[Social influence and conformity]], [[Probabilistic opinion pooling]], [[Opinion dynamics]]
- Related sources: [[du-2023-multiagent-debate]], [[choi-2025-debate-or-vote]], [[golub-2010-naive-learning-social]], [[demarzo-2003-persuasion-bias-social]]

## BibTeX
```bibtex
@misc{wynn2025talk,
  author = {Wynn, Andrea and Satija, Harsh and Hadfield, Gillian},
  title  = {Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate},
  year   = {2025},
  eprint = {2509.05396},
  archivePrefix = {arXiv}
}
```
