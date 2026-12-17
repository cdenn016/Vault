---
type: reference
title: "When Should an LLM Steering Edit Depend on the Input?"
aliases: ["harkness2026input"]
authors: ["Rachael Harkness", "Konrad Rawlik"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2611.04757"
url: "https://arxiv.org/abs/2611.04757"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# When Should an LLM Steering Edit Depend on the Input?

> [!info] Citation
> Harkness, R., Rawlik, K. (2026). *When Should an LLM Steering Edit Depend on the Input?* arXiv:2611.04757. [arXiv](https://arxiv.org/abs/2611.04757)

Reading basis: arXiv abstract (arXiv API record, v1); full text not read.

## TL;DR

An activation-steering edit should depend on the input exactly when the target state varies within the class a query requests; retrieving a per-query destination from stored states then beats a fixed steering direction.

## Problem & setting

Contrastive Activation Addition adds one fixed direction, the difference of class means, to every input. Conditioning on the requested class accounts for between-class variation in the required displacement but not for within-class variation, which no rule reading only the source state can express. The authors interpolate between these baselines with a retrieved destination, the mean of the $k$ stored states nearest the query inside the requested class; at $k$ equal to the class size this reduces to the class-conditional difference of means.

## Key results

On six substitution corpora (word-level and clause-level edits) and an external benchmark, input-dependent steering outperforms fixed-direction steering when the destination varies within the class, and retrieval wins at every layer of every substitution corpus in two models. Word-level edits work best in the first tenth of the network with few neighbors, clause-level edits at any depth from the class mean. Where the class determines the answer, the class mean suffices, while a fixed direction still fails. Four quantities computed from the states alone identify the regime.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript lists input-dependent retrieval among conditional steering methods that reduce off-topic drift. Its own graft is also input-dependent, but through an evolved nonlinear circuit gated on curated SAE features rather than through retrieval of stored states.

## Cross-links

[[Mechanistic interpretability of attention]]; [[lee-2025-conditional-activation-steering]]; [[li-2025-fairsteer]]; [[li-2023-inference-time-intervention]].

## BibTeX

```bibtex
@article{harkness2026input,
  author  = {Harkness, Rachael and Rawlik, Konrad},
  title   = {When Should an {LLM} Steering Edit Depend on the Input?},
  journal = {arXiv preprint arXiv:2611.04757},
  year    = {2026}
}
```
