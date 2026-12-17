---
type: reference
title: "Random Features for Large-Scale Kernel Machines"
aliases: ["rahimi2007rff"]
authors: ["Ali Rahimi", "Benjamin Recht"]
year: 2007
venue: "Advances in Neural Information Processing Systems 20 (NIPS 2007)"
doi: ""
arxiv: ""
url: "https://papers.nips.cc/paper/3182-random-features-for-large-scale-kernel-machines"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics, field/mathematics]
created: 2026-12-10
updated: 2026-12-10
---
# Random Features for Large-Scale Kernel Machines

> [!info] Citation
> Ali Rahimi, Benjamin Recht (2007). *Random Features for Large-Scale Kernel Machines*. Advances in Neural Information Processing Systems 20 (NIPS 2007). [Primary record](https://papers.nips.cc/paper/3182-random-features-for-large-scale-kernel-machines)

NeurIPS proceedings abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Kernel machines are accelerated by mapping inputs to a randomized low-dimensional feature space whose inner products approximate a chosen shift-invariant kernel, then running fast linear methods. Random Fourier features sample frequencies from the kernel's spectral density (Bochner's theorem) and apply sinusoids; random binning features are the second construction.

## Problem & setting

Kernel methods scale poorly with dataset size because they work with the Gram matrix; linear methods are fast but less expressive.

## Key results

The paper gives convergence bounds for approximating various radial basis kernels with the random features and reports that linear learners on these features match or beat state-of-the-art large-scale kernel machines on classification and regression tasks.

## Relevance to this research

Cited in the visual EFE Picbreeder manuscript (efe_picbreeder), the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) and the SAE adapter grafting manuscript (ufr_adapter_grafting) for the frozen multi-scale random Fourier feature map that lifts normalized embeddings on the unit sphere into a fixed $p$-dimensional feature space. In that space Bayesian linear regression is exact and conjugate, so BALD has a closed form, posterior precision updates are rank-$M$ Woodbury updates, and the finite-rank memory does not forget. This is a finite-dimensional approximation of a Gaussian process with a sum of RBF kernels at several lengthscales.

## Cross-links

[[Kernel feature map]]; [[Gaussian process]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[houlsby-2011-bald]]; [[Expected Free Energy]].

## BibTeX

```bibtex
@inproceedings{rahimi2007rff,
  author        = {Rahimi, Ali and Recht, Benjamin},
  title         = {Random Features for Large-Scale Kernel Machines},
  booktitle     = {Advances in Neural Information Processing Systems (NIPS)},
  volume        = {20},
  pages         = {1177--1184},
  year          = {2007}
}
```
