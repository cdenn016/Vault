---
type: reference
title: "All-but-the-Top: Simple and Effective Postprocessing for Word Representations"
aliases: ["mu2018allbuttop"]
authors: ["Jiaqi Mu", "Suma Bhat", "Pramod Viswanath"]
year: 2018
venue: "International Conference on Learning Representations (ICLR 2018)"
doi: ""
arxiv: "1702.01417"
url: "https://arxiv.org/abs/1702.01417"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# All-but-the-Top: Simple and Effective Postprocessing for Word Representations

> [!info] Citation
> Jiaqi Mu, Suma Bhat, Pramod Viswanath (2018). *All-but-the-Top: Simple and Effective Postprocessing for Word Representations*. International Conference on Learning Representations (ICLR 2018). [arXiv](https://arxiv.org/abs/1702.01417)

arXiv abstract page and ICLR 2018 poster listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Removing the common mean vector and projecting out a few dominant principal directions from word embeddings makes off-the-shelf representations better on lexical and sentence-level tasks.

## Problem & setting

Word embeddings such as word2vec and GloVe share a large common mean and a few dominating directions. Usual denoising drops the weakest singular directions; the authors propose the counterintuitive opposite.

## Key results

The postprocessing is validated on word similarity, concept categorization, word analogy, semantic textual similarity and text classification, across datasets, representation methods, hyperparameters and languages, and the processed embeddings beat the originals in each case according to the abstract.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) and the SAE adapter grafting manuscript (ufr_adapter_grafting) as the basis of the frozen whitening applied to anisotropic transformer residual streams before random Fourier features and the Bayesian observer. The LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) builds a shrinkage-regularized All-but-the-Top whitening projection, estimated once on a reference corpus and then frozen so the observer's Bayesian updates stay stationary. The ICLR 2018 listing names two authors (Jiaqi Mu, Pramod Viswanath); the arXiv record and the manuscripts' bib entry name three, adding Suma Bhat.

## Cross-links

[[rudman-2022-isoscore]]; [[rahimi-2007-random-fourier-features]]; [[Dimensionality reduction]]; [[Bayesian Active Learning by Disagreement (BALD)]].

## BibTeX

```bibtex
@inproceedings{mu2018allbuttop,
  author        = {Mu, Jiaqi and Bhat, Suma and Viswanath, Pramod},
  title         = {All-but-the-Top: Simple and Effective Postprocessing for Word Representations},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {1702.01417},
  archivePrefix = {arXiv},
  year          = {2018}
}
```
