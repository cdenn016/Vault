---
type: reference
title: "Defining and Characterizing Reward Hacking"
aliases: ["skalse2022rewardhacking", "Defining and Characterizing Reward Hacking"]
authors: ["Joar Skalse", "Nikolaus H. R. Howe", "Dmitrii Krasheninnikov", "David Krueger"]
year: 2022
venue: "Advances in Neural Information Processing Systems (NeurIPS 2022)"
doi: ""
arxiv: "2209.13085"
url: "https://arxiv.org/abs/2209.13085"
tags: [cluster/vfe, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Defining and Characterizing Reward Hacking

> [!info] Citation
> Skalse, J., Howe, N. H. R., Krasheninnikov, D., Krueger, D. (2022). *Defining and Characterizing Reward Hacking*. NeurIPS 2022. [arXiv:2209.13085](https://arxiv.org/abs/2209.13085)

Reading basis: arXiv API abstract (abstract only); the NeurIPS venue is taken from the bib entry and was not checked against the proceedings page. Retrieved December 10, 2026.

## TL;DR

The paper gives a formal definition of reward hacking: a proxy reward is unhackable relative to a true reward on a policy set if raising expected proxy return can never lower expected true return. Because return is linear in state-action visit counts, unhackability is a very strong condition.

## Problem and setting

Reward hacking is the failure in which optimizing an imperfect proxy reward produces poor performance under the true reward. The authors ask whether proxies can be made safe by simplification, for example by dropping reward terms or merging nearly equivalent outcomes.

## Key results

Over the set of all stochastic policies, two reward functions are unhackable only if one of them is constant. For deterministic policies and finite sets of stochastic policies, nontrivial unhackable pairs always exist, and the paper gives necessary and sufficient conditions for simplifications, an important special case. The authors conclude that there is a tension between specifying narrow tasks by reward and aligning systems with human values.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper, with Goodhart-type results, for the observation that evolutionary search acts as a black-box adversary against frozen sparse-autoencoder probes used as fitness signals, and lists reward hacking among the failure modes its selector is designed to counter. The citation is to the general definition of proxy over-optimization, not to a result about probes.

## Cross-links

[[Expected Free Energy]]; [[Epistemic exploration and open-ended visual evolution]]; [[zou-2023-gcg]].

## BibTeX

```bibtex
@inproceedings{skalse2022rewardhacking,
  author    = {Skalse, Joar and Howe, Nikolaus H. R. and Krasheninnikov, Dmitrii and Krueger, David},
  title     = {Defining and Characterizing Reward Hacking},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2022},
  eprint    = {2209.13085},
  archivePrefix = {arXiv}
}
```
