---
type: reference
title: "On the Pitfalls of Heteroscedastic Uncertainty Estimation with Probabilistic Neural Networks"
aliases: ["seitzer2022betanll", "beta-NLL", "Seitzer 2022"]
authors: ["Maximilian Seitzer", "Arash Tavakoli", "Dimitrije Antic", "Georg Martius"]
year: 2022
venue: "International Conference on Learning Representations (ICLR 2022)"
doi: ""
arxiv: "2203.09168"
url: "https://arxiv.org/abs/2203.09168"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# On the Pitfalls of Heteroscedastic Uncertainty Estimation with Probabilistic Neural Networks

> [!info] Citation
> Seitzer, M., Tavakoli, A., Antic, D., Martius, G. (2022). *On the Pitfalls of Heteroscedastic Uncertainty Estimation with Probabilistic Neural Networks*. ICLR 2022. [arXiv:2203.09168](https://arxiv.org/abs/2203.09168)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Training a network to output the mean and variance of a heteroscedastic Gaussian by maximizing the log-likelihood can converge to poor but stable fits. The paper traces this to the variance weighting inside the Gaussian negative log-likelihood and proposes $\beta$-NLL, which reweights each point by its predicted variance raised to the power $\beta$.

## Problem and setting

The setting is regression with a network that predicts $\mu(x)$ and $\sigma^2(x)$ and is trained on $\frac{1}{2}\log\sigma^2 + (y-\mu)^2/(2\sigma^2)$. Because the gradient for the mean is scaled by $1/\sigma^2$, points that the model assigns high variance receive little weight, and the fit can stall in regions it has given up on.

## Key results

The $\beta$-NLL loss multiplies each per-point loss by a stop-gradient copy of $\sigma^{2\beta}$; $\beta=0$ recovers the NLL and $\beta=1$ makes the mean gradient match mean squared error. On a synthetic example an intermediate $\beta$ removes the pathology, and across several domains the authors report better RMSE and log-likelihood with less sensitivity to hyperparameters.

## Relevance to this research

The visual EFE Picbreeder manuscript (`manuscripts/efe_picbreeder`) lists heteroscedastic $\beta$-NLL among practical neural uncertainty estimators next to deep ensembles and random network distillation, and uses an anchored $\beta$-NLL loss to train the members of its ensemble surrogate, whose per-member variances supply the aleatoric term that is separated from the epistemic (BALD) term of the expected free energy.

## Cross-links

[[Deep Ensembles]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[Expected Free Energy]]; [[lakshminarayanan-2017-deep-ensembles]]; [[burda-2018-rnd]]; [[houlsby-2011-bald]].

## BibTeX

```bibtex
@inproceedings{seitzer2022betanll,
  author    = {Seitzer, Maximilian and Tavakoli, Arash and Antic, Dimitrije and Martius, Georg},
  title     = {On the Pitfalls of Heteroscedastic Uncertainty Estimation with Probabilistic Neural Networks},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2022},
  eprint    = {2203.09168},
  archivePrefix = {arXiv}
}
```
