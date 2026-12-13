---
type: paper
title: "Communicating Activations Between Language Model Agents"
aliases:
  - "Ramesh and Li 2025"
  - "Activation communication (Ramesh and Li)"
authors:
  - Ramesh, Vignav
  - Li, Kenneth
year: 2025
arxiv: "2501.14082"
url: https://arxiv.org/abs/2501.14082
tags:
  - cluster/multi-agent
  - cluster/attention
  - project/multi-agent
  - project/transformer
  - field/cs-ml
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Communicating Activations Between Language Model Agents

> [!info] Citation
> Ramesh, V., & Li, K. (2025). "Communicating Activations Between Language Model Agents." *Proceedings of the 42nd International Conference on Machine Learning*, PMLR **267**, 51094-51116. Preprint: [arXiv:2501.14082](https://arxiv.org/abs/2501.14082).

Reading basis: the abstract, Section 3.1, the limitations paragraph and Appendix B.5 of arXiv v2, read on December 13, 2026. The experimental sections were not read in full.

## TL;DR

Two language models communicate by passing an intermediate activation instead of text. The receiver's forward pass is paused at a layer, its last-token activation is combined with the sender's last-token activation from some layer, and the pass continues to decoding. The paper reports gains over natural-language debate at a fraction of the compute.

## Problem & setting

Natural-language exchange between language-model agents costs inference that grows with the number of agents and messages, and decoding to tokens discards information held in the activations. The setting has a model $A$ holding knowledge, in its prompt or its weights, that a model $B$ needs for a task.

## Method

With prompts $x_A$ and $x_B$, run $B$ to layer $j$ to obtain $h_{B,j}$, run $A$ to layer $k$ to obtain $h_{A,k}$, replace the last-token activation of $B$ by $f(a,b)$ with $a=(h_{A,k})_{t_A}$ and $b=(h_{B,j})_{t_B}$, and continue $B$'s pass. Three non-learned choices are considered: $f=a+b$ (sum), $f=\tfrac12(a+b)$ (mean) and $f=a$ (replace). When the two activation spaces differ, a linear map $W\in\mathbb R^{d_B\times d_A}$ is learned once per model pair on general text by mean-squared error and applied to $a$ before $f$; it adds no task-specific parameters. Appendix B.5 extends the scheme to two instances of one model by sampling a completion from $A$ with temperature and grafting the last-token activation of that completion.

## Key results

The abstract reports up to 27.0% improvement over natural-language communication across datasets with less than one quarter of the compute, on multi-player coordination games and reasoning benchmarks. The limitations paragraph states that without the learned map the method needs aligned embedding spaces, and that among different models of the LLaMA family no map was needed. It does not require a shared tokenizer, in contrast to [[pham-2024-cipher-debate-embeddings]].

## Relevance to this research

The learned matrix $W$ is a transport between the private coordinates of two agents, fitted from inputs that both models read. In the terms of [[GL(K) gauge-equivariant attention]] it is a link between two frames, and the three choices of $f$ are receiver rules with fixed gain. The paper supplies no routing rule among several senders, no uncertainty on the message and no account of evidence held by both agents; those are the places where the multi-agent theory makes definite proposals. See [[Latent communication between language models]].

> [!note] Editorial: The identification of $W$ with a frame-to-frame link is an interpretation. The paper fits one map per ordered pair of models; a hub design with one map per model into a shared reference space is not tested.

## Cross-links

- Concepts: [[Latent communication between language models]], [[GL(K) gauge-equivariant attention]], [[Communication-constrained inference]]
- Related sources: [[pham-2024-cipher-debate-embeddings]], [[chen-2025-model-stitching-linear-features]], [[moschella-2022-relative-representations]], [[du-2023-multiagent-debate]], [[das-2019-tarmac]]

## BibTeX
```bibtex
@inproceedings{ramesh2025communicating,
  author    = {Ramesh, Vignav and Li, Kenneth},
  title     = {Communicating Activations Between Language Model Agents},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {267},
  pages     = {51094--51116},
  year      = {2025},
  eprint    = {2501.14082},
  archivePrefix = {arXiv}
}
```
