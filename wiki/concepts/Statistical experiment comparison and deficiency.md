---
type: concept
title: Statistical Experiment Comparison and Deficiency
aliases:
  - Blackwell comparison
  - Blackwell order
  - Statistical deficiency
tags:
  - cluster/info-geometry
  - cluster/multi-agent
  - project/transformer
  - project/multi-agent
status: stable
created: 2026-08-10
updated: 2026-12-14
---

# Statistical Experiment Comparison and Deficiency

## Definition

A statistical experiment is a parameter-indexed family $E=\{P_\theta:\theta\in\Theta\}$. Experiment $E$ Blackwell-dominates $F=\{Q_\theta\}$ when there exists **one parameter-independent Markov kernel** $K$ such that

$$Q_\theta=P_\theta K\qquad\text{for every }\theta\in\Theta.$$

Operationally, $F$ is a garbling of $E$: any decision rule using $F$ can be simulated from $E$. Under the relevant regularity and decision-class assumptions, this coincides with $E$ having no larger optimal risk for every decision problem.

## Why it matters

This order distinguishes exact recovery from preservation of a selected statistic. A decoder that works only for one prior, one parameter value, or one distribution is not a Blackwell recovery channel. Equality of one divergence, one downstream accuracy, or one Fisher direction is likewise insufficient because universal experiment comparison quantifies over a separating class of decisions.

## Details

A standard quantitative relaxation is the one-sided deficiency

$$\delta(E,F)=\inf_K\sup_{\theta\in\Theta}
  \left\lVert Q_\theta-P_\theta K\right\rVert_{\mathrm{TV}},$$

with conventions varying by normalization and direction. This formula is recorded as a **Le Cam-style future-reading lead**: the present source set directly verifies Blackwell’s exact comparison and the modern information–risk bridge, not a complete theory of deficiency distance. Because the relation is directional, approximate simulation of $F$ from $E$ and approximate simulation of $E$ from $F$ are separate obligations.

Data processing supplies necessary monotonicity checks—divergences and decision information cannot improve after a channel—but a single equality rarely supplies the common reverse kernel needed for experiment equivalence. Entropy-rate preservation under a Markov aggregation is also a different statement: it concerns path coding, not every parameter-indexed decision problem.

## Linear normal experiments

For linear normal experiments the Blackwell order has a closed form. With $X\sim N(A'\beta,\sigma^2I)$ and $\sigma^2$ known, $\mathcal E_A$ is more informative than $\mathcal E_B$ exactly when $AA'-BB'$ is nonnegative definite; with $\sigma^2$ unknown a sample-size condition is added ([[hansen-1974-linear-normal-experiments]]). With known covariances $V_A,V_B$ the criterion is that $A'V_A^{-1}A-B'V_B^{-1}B$ be nonnegative definite, so the sufficiency order is the Loewner order of the Fisher information matrices ([[goel-2003-experiment-always-better]]). On Hermitian $2\times2$ matrices the Loewner order is the causal order of the determinant form ([[sunder-2010-double-cones-intervals]]), which links this order to [[Lorentzian signature from information]]; the complex circular case is a specialization the sources do not state.

## In this work

For multi-agent recovery or coarse-graining, specify the experiment: the parameter family, observation law, coarse channel, and allowed decoder. Then test a single held-out recovery kernel across the family and report the decision/loss class. KL or Fisher contraction should be described as a data-processing diagnostic unless a common reconstruction kernel and uniform error bound are established. Citation alone does not close the project’s recovery obligation.

## Sources

- [[blackwell-1953-experiment-comparison]]
- [[williamson-2024-information-risk-bridge]]
- [[geiger-2013-kl-aggregation]]
- [[geiger-temmel-2013-information-preserving-aggregation]]
- [[hansen-1974-linear-normal-experiments]] — Blackwell comparison of linear normal experiments by a nonnegative-definite difference.
- [[goel-2003-experiment-always-better]] — the same criterion with known covariances, read as the Loewner order of Fisher information matrices.
- [[sunder-2010-double-cones-intervals]] — positive Hermitian $2\times2$ matrices as the future cone; Loewner intervals as causal double cones.

## See also

- [[Sufficient statistics]]
- [[Coarse Graining]]
- [[Fisher information metric]]
- [[Renormalization group flow]]
