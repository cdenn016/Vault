---
type: paper
title: "Improving Factuality and Reasoning in Language Models through Multiagent Debate"
aliases:
  - "Du et al. 2023"
  - "Multiagent debate (Du et al.)"
authors:
  - Du, Yilun
  - Li, Shuang
  - Torralba, Antonio
  - Tenenbaum, Joshua B.
  - Mordatch, Igor
year: 2023
arxiv: "2305.14325"
url: https://arxiv.org/abs/2305.14325
tags:
  - cluster/multi-agent
  - project/multi-agent
  - field/cs-ml
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Improving Factuality and Reasoning in Language Models through Multiagent Debate

> [!info] Citation
> Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2023). "Improving Factuality and Reasoning in Language Models through Multiagent Debate." Preprint: [arXiv:2305.14325](https://arxiv.org/abs/2305.14325).

Reading basis: the abstract and the introduction of arXiv v1, read on December 13, 2026.

## TL;DR

Several instances of a language model each propose an answer, read the other instances' answers and reasoning, and revise over several rounds until they reach a common answer. The paper reports gains in mathematical and strategic reasoning and in factual validity over single-model baselines.

## Problem & setting

Prompting methods such as chain of thought, verification and self-consistency act on one model instance. The paper proposes a complementary procedure that uses several instances and needs only black-box access to generations.

## Method

Given a query, each instance generates a candidate answer. Each instance then reads and critiques the responses of all the others and updates its own answer, and the step repeats for several rounds. The same procedure and prompt templates are used for all tasks.

## Key results

The introduction reports that debate outperforms zero-shot chain of thought and reflection on six reasoning, factuality and question-answering tasks, that both several agents and several rounds matter, that the population almost always converges on one answer, and that cases occur in which all instances begin wrong and arrive at the correct answer.

## Relevance to this research

This is the reference protocol for text exchange among language-model agents and the baseline against which latent channels are compared in [[pham-2024-cipher-debate-embeddings]] and [[ramesh-2025-communicating-activations]]. Later studies qualify its claims: [[choi-2025-debate-or-vote]] attributes most of the gain to voting, and [[wynn-2025-talk-isnt-always-cheap]] reports degradation in mixed-capability groups. See [[Multi-agent debate]].

> [!warning] Contradiction
> [[du-2023-multiagent-debate]] reports that debate improves accuracy and that both agents and rounds contribute; [[choi-2025-debate-or-vote]] reports that majority voting accounts for most of the gain and that debate alone does not raise expected correctness in its model, and [[wynn-2025-talk-isnt-always-cheap]] reports accuracy falling over rounds in mixed groups. The studies differ in tasks, models and group composition. Unresolved.

## Cross-links

- Concepts: [[Multi-agent debate]], [[Probabilistic opinion pooling]]
- Related sources: [[choi-2025-debate-or-vote]], [[wynn-2025-talk-isnt-always-cheap]], [[pham-2024-cipher-debate-embeddings]], [[ramesh-2025-communicating-activations]]

## BibTeX
```bibtex
@misc{du2023improving,
  author = {Du, Yilun and Li, Shuang and Torralba, Antonio and Tenenbaum, Joshua B. and Mordatch, Igor},
  title  = {Improving Factuality and Reasoning in Language Models through Multiagent Debate},
  year   = {2023},
  eprint = {2305.14325},
  archivePrefix = {arXiv}
}
```
