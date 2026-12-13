---
type: concept
title: "Multi-agent debate"
aliases:
  - "Multiagent debate"
  - "LLM debate"
  - "Language-model debate"
tags:
  - cluster/multi-agent
  - cluster/social-physics
  - cluster/social-physics/social-influence
  - project/multi-agent
  - project/social-physics
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Multi-agent debate

## Definition

Multi-agent debate is a procedure in which several language-model instances each answer a query, read one another's answers and reasoning, and revise over a number of rounds before a final answer is taken, usually by consensus or majority vote. It was introduced by [[du-2023-multiagent-debate]] and needs only black-box access to the models.

## Evidence

[[du-2023-multiagent-debate]] reports gains over single-model baselines on reasoning and factuality tasks, with both the number of agents and the number of rounds contributing, and convergence of the group on one answer.

Two later studies qualify this. [[choi-2025-debate-or-vote]] separates majority voting from the exchange between agents, finds that voting alone accounts for most of the gain, and proves in a stochastic-process model of debate that agents' belief trajectories form a martingale, so the exchange does not raise expected correctness. [[wynn-2025-talk-isnt-always-cheap]] studies groups that mix stronger and weaker models and finds accuracy falling over rounds, with more changes from correct to incorrect than the reverse, including when the stronger models are the majority.

> [!warning] Contradiction
> [[du-2023-multiagent-debate]] reports that debate improves accuracy and that rounds contribute; [[choi-2025-debate-or-vote]] and [[wynn-2025-talk-isnt-always-cheap]] report that the exchange adds little beyond voting or lowers accuracy. Tasks, models and group composition differ across the studies. Unresolved.

## Reading through pooling and fusion theory

> [!note] Editorial: The following connects the language-model findings to results elsewhere in the vault. The debate papers do not make these connections, and language-model outputs are not posteriors of a declared model.

Three classical points bear on the findings. First, repeated averaging converges to a consensus fixed by the influence network and not by the accuracy of the initial opinions ([[Probabilistic opinion pooling]], [[Opinion dynamics]], [[golub-2010-naive-learning-social]]), which is consistent with a weaker participant degrading a stronger one. Second, agents that treat repeated or correlated reports as independent overweight them ([[demarzo-2003-persuasion-bias-social]], [[enke-2019-correlation-neglect-belief]]). Third, the batch posterior of agents that share a prior carries the correction $p_0^{1-n}$ ([[Decentralized Bayesian inference]]); instances of one base model share far more than a prior, so agreement among them is weak evidence.

The same points suggest what an exchange would need in order to add information: messages that carry observations the receiver lacks, with their provenance, and a receiver rule that weights a source by its reliability and not by its agreement with the receiver. [[catal-2025-belief-sharing-blessing]] makes the corresponding distinction between sharing posteriors and sharing likelihoods for active-inference agents, and [[Federated inference]] records the double counting that posterior sharing permits.

Channels that transmit vectors in place of text are treated in [[Latent communication between language models]].

## Sources

- [[du-2023-multiagent-debate]]: the original procedure and its reported gains.
- [[choi-2025-debate-or-vote]]: voting accounts for most of the gain; martingale model of debate.
- [[wynn-2025-talk-isnt-always-cheap]]: degradation over rounds in mixed-capability groups.
- [[pham-2024-cipher-debate-embeddings]]: debate through expected token embeddings.
- [[ramesh-2025-communicating-activations]]: activation exchange compared against text debate.

## See also

- [[Latent communication between language models]]
- [[Probabilistic opinion pooling]]
- [[Decentralized Bayesian inference]]
- [[Social influence and conformity]]
- [[Collective active inference]]
- [[Collective agents literature map]]
