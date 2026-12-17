---
type: reference
title: "Whitening Sentence Representations for Better Semantics and Faster Retrieval"
aliases: ["su2021whitening", "BERT-whitening", "Whitening Sentence Representations for Better Semantics and Faster Retrieval"]
authors: ["Jianlin Su", "Jiarun Cao", "Weijie Liu", "Yangyiwen Ou"]
year: 2021
venue: "arXiv preprint"
doi: ""
arxiv: "2103.15316"
url: "https://arxiv.org/abs/2103.15316"
tags: [cluster/attention, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Whitening Sentence Representations for Better Semantics and Faster Retrieval

> [!info] Citation
> Su, J., Cao, J., Liu, W., Ou, Y. (2021). *Whitening Sentence Representations for Better Semantics and Faster Retrieval*. arXiv:2103.15316. [arXiv](https://arxiv.org/abs/2103.15316)

Reading basis: arXiv API abstract (abstract only). Retrieved December 10, 2026.

The manuscripts' bib entry gives the fourth author as Yangyi Ou; the primary record gives Yangyiwen Ou.

## TL;DR

Applying a classical whitening transform to BERT sentence embeddings corrects their anisotropy, gives sentence-similarity results competitive with flow-based isotropy methods, and allows dimensionality reduction that cuts storage and speeds retrieval.

## Problem and setting

Sentence embeddings from pretrained encoders such as BERT are anisotropic, occupying a narrow cone, which limits how well cosine similarity reflects semantics. Earlier fixes used learned flows to make the distribution more isotropic.

## Key results

Whitening (centering by the mean and transforming by the inverse square root of the covariance, optionally truncated to leading components) matches or improves the flow-based approach on the reported tasks while reducing dimension.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) uses frozen whitening with All-but-the-Top shrinkage as the preprocessing that repairs residual-stream anisotropy before its random-feature Bayesian linear regression and BALD scoring, and cites this paper for that whitening step. the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites it for frozen corpus whitening of residual activations that reduces the mean cosine between random states. In both cases the whitening is fit once and frozen, because the language-model manuscript argues that refitting it online breaks posterior monotonicity.

## Cross-links

[[Bayesian Active Learning by Disagreement (BALD)]]; [[Transformer interpretability and scaling]]; [[timkey-2021-rogue-dimensions]]; [[sun-2024-massive-activations]].

## BibTeX

```bibtex
@article{su2021whitening,
  author  = {Su, Jianlin and Cao, Jiarun and Liu, Weijie and Ou, Yangyiwen},
  title   = {Whitening Sentence Representations for Better Semantics and Faster Retrieval},
  journal = {arXiv preprint arXiv:2103.15316},
  year    = {2021}
}
```
