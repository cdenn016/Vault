---
type: paper
title: "Bayesian Active Learning for Classification and Preference Learning"
aliases:
  - "Houlsby et al. 2011"
  - "Houlsby 2011 BALD"
authors:
  - "Neil Houlsby"
  - "Ferenc Huszár"
  - "Zoubin Ghahramani"
  - "Máté Lengyel"
year: 2011
venue: "arXiv preprint (University of Cambridge)"
arxiv: "1112.5745"
url: "https://arxiv.org/abs/1112.5745"
tags:
  - cluster/vfe
  - cluster/info-geometry
  - project/transformer
  - field/cs-ml
  - field/statistics
created: 2026-12-02
updated: 2026-12-02
---

# Bayesian Active Learning for Classification and Preference Learning

> [!info] Citation
> Houlsby, N., Huszár, F., Ghahramani, Z., & Lengyel, M. (2011). *Bayesian Active Learning for Classification and Preference Learning*. [arXiv:1112.5745](https://arxiv.org/abs/1112.5745).

[Local PDF](../pdfs/houlsby-2011-bald.pdf), 17 pages; retrieved December 2, 2026 (arXiv:1112.5745v1 [stat.ML], 24 Dec 2011). Reading basis: extracted text of the main paper (pp. 1–14) read.

## TL;DR
Houlsby et al. introduce **Bayesian Active Learning by Disagreement (BALD)**, an information-theoretic active learning objective that selects queries maximizing expected information gain about latent model parameters $\theta$, $I[\theta; y \mid x, \mathcal{D}]$. By exploiting the symmetry of mutual information, BALD rewrites the intractable parameter-space entropy reduction entirely in low-dimensional output space as $H[y \mid x, \mathcal{D}] - \mathbb{E}_{\theta \sim p(\theta \mid \mathcal{D})}[H[y \mid x, \theta]]$, requiring only $O(1)$ posterior updates and separating epistemic model disagreement from irreducible aleatoric output noise.

## Problem & setting
In inductive Bayesian active learning (optimal experimental design), a learner with posterior $p(\theta \mid \mathcal{D})$ over latent parameters $\theta$ chooses queries $x \in \mathcal{X}$ to maximally reduce posterior parameter uncertainty $H[\theta \mid \mathcal{D}]$. Directly evaluating the myopic information gain
$$
\arg\max_x \; H[\theta \mid \mathcal{D}] - \mathbb{E}_{y \sim p(y \mid x, \mathcal{D})}\big[H[\theta \mid y, x, \mathcal{D}]\big] \qquad \text{(Eq. 1)}
$$
is intractable when $\theta$ is high-dimensional or infinite-dimensional (as in nonparametric [[Gaussian process]] classifiers) and naively requires $O(N_x N_y)$ hypothetical posterior updates across candidate inputs $N_x$ and outcomes $N_y$.

## Method
Recognizing that Eq. (1) equals the conditional [[Mutual information]] $I[\theta; y \mid x, \mathcal{D}]$, Houlsby et al. rewrite it in output space (Eq. 2):
$$
\arg\max_x \; H[y \mid x, \mathcal{D}] - \mathbb{E}_{\theta \sim p(\theta \mid \mathcal{D})}\big[H[y \mid x, \theta]\big]. \qquad \text{(Eq. 2)}
$$
This reformulation computes entropies only in the output space $\mathcal{Y}$ and conditions $\theta$ solely on the existing dataset $\mathcal{D}$ ($O(1)$ posterior updates). Intuitively, BALD selects inputs $x$ for which the marginal predictive distribution is maximally uncertain (high $H[y \mid x, \mathcal{D}]$) while individual parameter hypotheses under the posterior are confident (low $\mathbb{E}_{\theta}[H[y \mid x, \theta]]$), i.e. inputs where plausible models *disagree* rather than inputs with high irreducible label noise.

For [[Gaussian process]] classification with probit likelihood $y \mid x, f \sim \mathrm{Bernoulli}(\Phi(f(x)))$ and Gaussian posterior marginal $f_x \sim \mathcal{N}(\mu_{x,\mathcal{D}}, \sigma^2_{x,\mathcal{D}})$, the first term is exact, $H[y \mid x, \mathcal{D}] = h(\Phi(\mu_{x,\mathcal{D}}/\sqrt{\sigma^2_{x,\mathcal{D}} + 1}))$ (Eq. 3), and the second term admits a tight closed-form approximation via $h(\Phi(f_x)) \approx \exp(-f_x^2 / (\pi \ln 2))$ (Eq. 4). The paper further reduces binary preference learning to GPC via a preference kernel so BALD applies directly to active preference elicitation.

## Key results
Across synthetic and UCI classification benchmarks and preference-learning tasks, BALD matches or outperforms competing active learning criteria (including the Informative Vector Machine and decision-theoretic Bayes-risk approaches) at equal or lower computational cost, while making minimal approximations to the full information-theoretic objective.

## Relevance to this research
BALD's output-space identity $I[\theta; y \mid x, \mathcal{D}] = H[y \mid x, \mathcal{D}] - \mathbb{E}_{p(\theta\mid\mathcal{D})}[H[y \mid x, \theta]]$ is mathematically identical to the **epistemic value (parameter information gain / active learning)** term in [[Expected Free Energy]] (see [[schwartenbeck-2019-curiosity-exploration]], [[friston-2016-active-inference-learning]]). In an EFE-driven automated Picbreeder, evaluating BALD over an online Bayesian observer (e.g., heteroscedastic [[Deep Ensembles]] over frozen [[oquab-2023-dinov2]] / [[radford-2021-clip]] features) directly isolates reducible epistemic novelty while subtracting out irreducible aleatoric noise—preventing the evolutionary search from collapsing onto high-frequency "noisy-TV" visual static. See [[Bayesian Active Learning by Disagreement (BALD)]] and [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Concepts: [[Bayesian Active Learning by Disagreement (BALD)]], [[Expected Free Energy]], [[Mutual information]], [[Entropy]], [[Gaussian process]], [[Approximate Bayesian inference]]
- Methods: [[Deep Ensembles]], [[Random Network Distillation (RND)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[lakshminarayanan-2017-deep-ensembles]], [[schwartenbeck-2019-curiosity-exploration]], [[friston-2016-active-inference-learning]], [[burda-2018-rnd]]

## BibTeX
```bibtex
@article{houlsby2011bald,
  author  = {Houlsby, Neil and Husz{\'a}r, Ferenc and Ghahramani, Zoubin and Lengyel, M{\'a}t{\'e}},
  title   = {Bayesian Active Learning for Classification and Preference Learning},
  journal = {arXiv preprint arXiv:1112.5745},
  year    = {2011},
  eprint  = {1112.5745},
  archivePrefix = {arXiv},
  primaryClass  = {stat.ML}
}
```
