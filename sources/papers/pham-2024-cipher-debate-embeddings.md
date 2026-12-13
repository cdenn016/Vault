---
type: paper
title: "Let Models Speak Ciphers: Multiagent Debate through Embeddings"
aliases:
  - "Pham et al. 2024"
  - "CIPHER (Pham et al.)"
authors:
  - Pham, Chau
  - Liu, Boyi
  - Yang, Yingxiang
  - Chen, Zhengyu
  - Liu, Tianyi
  - Yuan, Jianbo
  - Plummer, Bryan A.
  - Wang, Zhaoran
  - Yang, Hongxia
year: 2024
arxiv: "2310.06272"
url: https://arxiv.org/abs/2310.06272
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

# Let Models Speak Ciphers: Multiagent Debate through Embeddings

> [!info] Citation
> Pham, C., Liu, B., Yang, Y., Chen, Z., Liu, T., Yuan, J., Plummer, B. A., Wang, Z., & Yang, H. (2024). "Let Models Speak Ciphers: Multiagent Debate through Embeddings." *International Conference on Learning Representations (ICLR 2024)*. Preprint: [arXiv:2310.06272](https://arxiv.org/abs/2310.06272).

Reading basis: the abstract, Section 3.2 and the stated limitation of arXiv v2, read on December 13, 2026.

## TL;DR

In a debate among language models, sampling one token discards the model's distribution over the vocabulary. CIPHER removes the sampling step: each agent emits the probability-weighted average of token embeddings, and those vectors are fed to the other agents in place of text.

## Problem & setting

Multi-agent debate in natural language, as in [[du-2023-multiagent-debate]], transmits one sampled token per step. The paper asks whether transmitting the belief over the vocabulary carries more usable information.

## Method

At generation step $t$ the model produces a distribution $p^{(t)}$ over the vocabulary at temperature $T$. Instead of a sampled token, CIPHER emits
$$
\overline{\mathrm{emb}}^{(t)}=\sum_{i=1}^{V}p^{(t)}_{i}\,\mathrm{emb}_{i},
$$
which stays in the convex hull of the token embeddings, and feeds the sequence of such vectors back into the model and to the other debaters without passing through the tokenizer. At the end the embedding responses are converted to text by nearest-neighbor search over the vocabulary, and the answer of the lowest-temperature debater is taken as final.

## Key results

The abstract reports gains of 0.5 to 5.0% over natural-language debate on five reasoning tasks with several open-source models, with no change to model weights. The stated limitation is that all debaters must share a vocabulary; models with different tokenizers would need their embedding-vocabulary maps aligned.

## Relevance to this research

CIPHER transmits a belief, the categorical law over tokens, in place of a point sample, which is the same move as sending a Gaussian belief instead of its mean in [[GL(K) gauge-equivariant attention]]. Its shared-vocabulary requirement is a shared-frame requirement: the message is used in the receiver's coordinates exactly as sent. [[ramesh-2025-communicating-activations]] relaxes this with a fitted linear map. See [[Latent communication between language models]].

## Cross-links

- Concepts: [[Latent communication between language models]], [[Multi-agent debate]]
- Related sources: [[du-2023-multiagent-debate]], [[ramesh-2025-communicating-activations]], [[das-2019-tarmac]]

## BibTeX
```bibtex
@inproceedings{pham2024cipher,
  author    = {Pham, Chau and Liu, Boyi and Yang, Yingxiang and Chen, Zhengyu and Liu, Tianyi and Yuan, Jianbo and Plummer, Bryan A. and Wang, Zhaoran and Yang, Hongxia},
  title     = {Let Models Speak Ciphers: Multiagent Debate through Embeddings},
  booktitle = {International Conference on Learning Representations},
  year      = {2024},
  eprint    = {2310.06272},
  archivePrefix = {arXiv}
}
```
