---
type: method
title: "Deep Ensembles"
aliases:
  - "Heteroscedastic Deep Ensembles"
  - "Deep ensemble"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
status: draft
created: 2026-12-02
updated: 2026-12-02
---

# Deep Ensembles

## What it is
A simple, parallelizable method for predictive uncertainty estimation in neural networks introduced by [[lakshminarayanan-2017-deep-ensembles]], combining independently initialized probabilistic networks trained with proper scoring rules and optional adversarial smoothing.

## How it works
1. **Proper scoring rule training:** Each of $M$ networks (default $M=5$) outputs a predictive distribution $p_{\theta_m}(y \mid x)$ and minimizes a negative proper scoring rule—softmax cross-entropy for classification, or heteroscedastic Gaussian negative log-likelihood for regression where the network predicts both mean $\mu_{\theta_m}(x)$ and variance $\sigma^2_{\theta_m}(x) > 0$ ([[lakshminarayanan-2017-deep-ensembles]]):
$$
-\log p_\theta(y \mid x) = \frac{\log \sigma^2_\theta(x)}{2} + \frac{(y - \mu_\theta(x))^2}{2\sigma^2_\theta(x)} + \text{const}.
$$
2. **Independent random initialization on the full dataset:** Members are initialized independently and trained on the entire dataset with random minibatch shuffling (without bootstrap bagging, which [[lakshminarayanan-2017-deep-ensembles]] finds degrades performance).
3. **Optional adversarial smoothing:** FGSM perturbations smooth local predictive distributions around observed data.
4. **Mixture prediction and variance decomposition:** Predictions are combined as a uniform mixture $p(y \mid x) = M^{-1}\sum_{m=1}^M p_{\theta_m}(y \mid x)$. Moment-matching the Gaussian mixture for regression yields the law-of-total-variance decomposition ([[lakshminarayanan-2017-deep-ensembles]]):
$$
\mu_*(x) = \frac{1}{M}\sum_{m=1}^M \mu_{\theta_m}(x), \qquad
\sigma_*^2(x) = \underbrace{\frac{1}{M}\sum_{m=1}^M \sigma_{\theta_m}^2(x)}_{\text{aleatoric}} + \underbrace{\frac{1}{M}\sum_{m=1}^M \big(\mu_{\theta_m}(x) - \mu_*(x)\big)^2}_{\text{epistemic}}.
$$

## Strengths / limitations
- **Strengths:** Simple to implement, trivially parallelizable, scales to ImageNet, requires minimal hyperparameter tuning, and consistently matches or outperforms variational Bayesian neural networks ([[blundell-2015-weight-uncertainty]]) and MC-dropout in calibration (NLL, Brier score) and out-of-distribution uncertainty detection ([[lakshminarayanan-2017-deep-ensembles]]).
- **Limitations:** Memory and inference cost scale linearly with ensemble size $M$; represents a finite set of modes rather than a full continuous Bayesian posterior, and without proper regularization or prior anchoring, members can drift similarly far from the data manifold.

## Relation to this work
Heteroscedastic Deep Ensembles provide a practical, scalable online Bayesian observer for computing [[Bayesian Active Learning by Disagreement (BALD)]] and the epistemic-value term of [[Expected Free Energy]]: the variance of member means directly estimates epistemic disagreement while the mean predicted variance estimates irreducible aleatoric noise. See [[Epistemic exploration and open-ended visual evolution]] and contrast with [[Random Network Distillation (RND)]].

## Sources
- [[lakshminarayanan-2017-deep-ensembles]]
- [[blundell-2015-weight-uncertainty]]
- [[houlsby-2011-bald]]

## See also
- [[Bayesian Active Learning by Disagreement (BALD)]]
- [[Random Network Distillation (RND)]]
- [[Expected Free Energy]]
- [[Approximate Bayesian inference]]
- [[Epistemic exploration and open-ended visual evolution]]
