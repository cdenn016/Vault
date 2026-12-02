---
type: paper
title: "Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles"
aliases:
  - "Lakshminarayanan et al. 2017"
  - "Lakshminarayanan 2017 Deep Ensembles"
authors:
  - "Balaji Lakshminarayanan"
  - "Alexander Pritzel"
  - "Charles Blundell"
year: 2017
venue: "Advances in Neural Information Processing Systems 30 (NeurIPS 2017)"
arxiv: "1612.01474"
url: "https://arxiv.org/abs/1612.01474"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
  - field/statistics
created: 2026-12-02
updated: 2026-12-02
---

# Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles

> [!info] Citation
> Lakshminarayanan, B., Pritzel, A., & Blundell, C. (2017). *Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles*. In *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*. [arXiv:1612.01474](https://arxiv.org/abs/1612.01474).

[Local PDF](../pdfs/lakshminarayanan-2017-deep-ensembles.pdf), 15 pages; retrieved December 2, 2026 (arXiv:1612.01474v3 [stat.ML], 4 Nov 2017). Reading basis: extracted text of the main paper (pp. 1–10) read.

## TL;DR
Lakshminarayanan, Pritzel, and Blundell propose **Deep Ensembles** as a simple, parallelizable, non-Bayesian alternative to approximate Bayesian neural networks for predictive uncertainty estimation. By training $M$ independently randomly initialized probabilistic networks on the full dataset using a proper scoring rule (heteroscedastic Gaussian negative log-likelihood for regression, softmax cross-entropy for classification) with optional adversarial smoothing, Deep Ensembles match or outperform variational BNNs and MC-dropout in calibration and out-of-distribution (OOD) uncertainty, and naturally decompose total predictive variance into aleatoric and epistemic components.

## Problem & setting
Standard deep neural networks achieve high accuracy but produce poorly calibrated, overconfident predictions—especially under dataset shift or on out-of-distribution inputs. Approximate Bayesian neural networks (Laplace, MCMC, variational Bayes as in [[blundell-2015-weight-uncertainty]], MC-dropout) require nontrivial training modifications, depend heavily on prior and approximation quality, and scale poorly. The authors seek a drop-in, scalable recipe evaluated on proper scoring rules (NLL, Brier score) and OOD shift detection up to ImageNet scale.

## Method
The Deep Ensembles recipe (Section 2, Algorithm 1) combines three ingredients:
1. **Proper scoring rule objective:** Each member network $m \in \{1,\dots,M\}$ (default $M=5$) outputs a predictive distribution $p_{\theta_m}(y \mid x)$. For regression, the network outputs both mean $\mu_\theta(x)$ and variance $\sigma^2_\theta(x) > 0$ (via softplus plus a small floor $10^{-6}$) trained under the heteroscedastic Gaussian negative log-likelihood (Eq. 1):
$$
-\log p_\theta(y_n \mid x_n) = \frac{\log \sigma^2_\theta(x_n)}{2} + \frac{(y_n - \mu_\theta(x_n))^2}{2\sigma^2_\theta(x_n)} + \text{const}.
$$
2. **Optional adversarial training:** Fast Gradient Sign Method (FGSM) perturbations $x' = x + \epsilon\,\mathrm{sign}(\nabla_x \ell(\theta_m, x, y))$ ($\epsilon = 1\%$ of feature range) locally smooth the predictive distribution.
3. **Random-initialization ensembling (no bagging):** Each member is trained independently on the *full* dataset with independent random parameter initialization and data shuffling (the authors find bootstrap bagging hurts performance because each member sees only $\approx 63.2\%$ unique examples).

The ensemble predictive distribution is the uniformly weighted mixture $p(y \mid x) = M^{-1}\sum_{m=1}^M p_{\theta_m}(y \mid x)$. For regression, moment-matching this Gaussian mixture to a single Gaussian yields (p. 5):
$$
\mu_*(x) = \frac{1}{M}\sum_{m=1}^M \mu_{\theta_m}(x), \qquad
\sigma_*^2(x) = \underbrace{\frac{1}{M}\sum_{m=1}^M \sigma_{\theta_m}^2(x)}_{\text{aleatoric (mean predicted variance)}} + \underbrace{\frac{1}{M}\sum_{m=1}^M \mu_{\theta_m}^2(x) - \mu_*^2(x)}_{\text{epistemic (variance of predicted means)}}.
$$

## Key results
On toy 1D regression ($y = x^3 + \epsilon$), UCI regression benchmarks, MNIST/SVHN/NotMNIST OOD detection, and ImageNet classification, Deep Ensembles consistently achieve lower NLL and Brier score than MC-dropout and probabilistic backpropagation, and exhibit sharper uncertainty increases on unseen OOD classes—even with $M = 5$ networks. The authors also show that training an MSE ensemble without learned heteroscedastic variance produces inferior predictive uncertainty compared to NLL-trained ensembles.

## Relevance to this research
The law-of-total-variance decomposition of a heteroscedastic Deep Ensemble directly operationalizes the epistemic-vs-aleatoric split required by [[Bayesian Active Learning by Disagreement (BALD)]] ([[houlsby-2011-bald]]) and [[Expected Free Energy]] ([[schwartenbeck-2019-curiosity-exploration]]). For an online Bayesian observer scoring candidate CPPN phenotypes in frozen [[oquab-2023-dinov2]] / [[radford-2021-clip]] embedding space, the ensemble mean-variance term $\mathrm{Var}_m[\mu_{\theta_m}(x)]$ (or Gaussian mixture BALD mutual information) provides a fast, differentiable, scalable epistemic-value signal that separates reducible novelty from irreducible observation noise. See [[Deep Ensembles]] and [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Methods: [[Deep Ensembles]], [[Random Network Distillation (RND)]]
- Concepts: [[Bayesian Active Learning by Disagreement (BALD)]], [[Expected Free Energy]], [[Approximate Bayesian inference]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[houlsby-2011-bald]], [[blundell-2015-weight-uncertainty]], [[burda-2018-rnd]], [[schwartenbeck-2019-curiosity-exploration]]

## BibTeX
```bibtex
@inproceedings{lakshminarayanan2017deepensembles,
  author    = {Lakshminarayanan, Balaji and Pritzel, Alexander and Blundell, Charles},
  title     = {Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles},
  booktitle = {Advances in Neural Information Processing Systems 30 (NeurIPS 2017)},
  pages     = {6402--6413},
  year      = {2017},
  eprint    = {1612.01474},
  archivePrefix = {arXiv},
  primaryClass  = {stat.ML}
}
```
