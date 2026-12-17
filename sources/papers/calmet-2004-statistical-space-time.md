---
type: paper
title: "Metric on a Statistical Space-Time"
aliases:
  - "Calmet and Calmet 2004"
  - "Calmet Calmet 2004 metric on a statistical space-time"
authors:
  - "Calmet, Jacques"
  - "Calmet, Xavier"
year: 2004
arxiv: "math-ph/0403043"
url: https://arxiv.org/abs/math-ph/0403043
venue: "Unresolved (arXiv journal-ref: Transactions on Circuits and Systems 10(3), 2267-2271, 2004)"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - cluster/info-geometry
  - project/multi-agent
  - field/physics
  - field/mathematics
  - field/statistics
created: 2026-12-14
---

# Metric on a Statistical Space-Time

> [!info] Citation
> Jacques Calmet and Xavier Calmet (2004). *Metric on a Statistical Space-Time*. arXiv:math-ph/0403043 (v1 March 22, 2004; 7 pages). Journal reference as given on arXiv: Transactions on Circuits and Systems, 10(3), pp. 2267–2271, 2004.

## Read depth and record check

Written from the arXiv abstract and the full text of v1 (Sections 1 to 4 and references). The publication venue could not be confirmed.

> [!warning] Metadata discrepancy
> The arXiv journal reference reads "Transactions on Circuits and Systems, 10(3), pp. 2267-2271, 2004". The ULB institutional repository records the same paper as IEEE Transactions on Circuits and Systems, 10(3), 2267–2271, with ISSN 0098-4094. The ACM Digital Library (doi:10.5555/1376299.1376310, seen only in a search summary because the page refused access) and the KIT publication repository list it instead in ISTASC'04, Proceedings of the 4th WSEAS International Conference on Systems Theory and Scientific Computation (WSEAS, December 2004), KIT giving pages 1–8. These records do not agree, and none was confirmed against a publisher's page, so the BibTeX entry below cites the arXiv eprint and records the arXiv journal reference as a note.

## TL;DR

Following Rosen's suggestion that points lose meaning at short distances, the authors replace each spacetime point by a probability distribution $p_\theta(x)$ over four coordinates and take the Fisher information matrix on the parameter manifold as the metric of a statistical spacetime (Eqs. 8 to 10). A three-dimensional isotropic Gaussian with width $a$ gives $g_{ij}=a^{-2}\delta_{ij}$. They then ask whether the construction can produce the Lorentzian signature $\mathrm{diag}(-1,1,1,1)$ and observe that $g_{00}=\int p_\theta^{-1}(\partial_{\theta^0}p_\theta)^2d^4x=-1$ has no solution for a real probability distribution, since the integrand is nonnegative. To escape this they admit complex-valued distributions, citing non-Hermitian quantum mechanics, and take the ansatz $p_\theta(x)=(2\pi a^2)^{-2}\exp\{-[(t-i\theta_0)^2+\sum_i(x^i-\theta_i)^2]/2a^2\}$ (Eq. 13), which is normalized and gives $g_{\mu\nu}=\mathrm{diag}(-1,1,1,1)$ after rescaling by $a^2$ (Eq. 18). They suggest that the Lorentzian metric may reflect a non-Hermitian nature of quantum gravity and that the special status of time can be tied to the imaginary parameter $i\theta_0$.

## Problem & setting

The question is how to define distance when a point is replaced by a statistical state, as an alternative to noncommutative geometry and Connes' distance. The setting is a parametric family of distributions on $\mathbb R^4$ with the Kullback–Leibler number as the starting divergence and its second-order expansion as the metric.

## Method

Second-order expansion of the Kullback number to obtain the Fisher information matrix; explicit evaluation for Gaussian families; an analytic continuation of the temporal mean, $\theta_0\to i\theta_0$, in the time direction.

## Key results

A Fisher metric for a Gaussian statistical spacetime, the observation that a real law cannot give a negative diagonal Fisher component, and a complex Gaussian ansatz that reproduces the Minkowski metric.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) opens with the positivity of the covariant Fisher pullback of a normalized law (`eq:lor-fisher-positive`) and concludes that a Lorentzian form requires a construction of a different type. Calmet and Calmet state the same obstruction for $g_{00}$ and in their proposal supply the temporal sign through complex-valued distributions, with the time direction carrying an imaginary mean. The manuscript's construction is different in kind: it keeps ordinary probability laws and lets the random message itself be complex, $z\in\mathbb C^2$, forming the Hermitian second moment $M=\mathbb E[zz^\dagger]$ (`eq:lor-classical-moment`) and reading the Lorentzian form from its determinant (`eq:lor-determinant`), under a declared complex rank-two channel.

> [!note] Editorial:
> For a complex $p_\theta$ the integrand $p^{-1}(\partial p)^2$ is not the square of a real score, so Calmet and Calmet's Eq. (12) is no longer a variance and the positivity argument does not apply; their Lorentzian metric comes from leaving the class of probability laws, not from a new property of Fisher geometry. The manuscript avoids this by putting the complex structure in the sample space (complex-valued messages with a real law) and by building the indefinite form from moments rather than from a Fisher tensor. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Physics from Fisher information]], [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[frieden-1998-physics-fisher]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@misc{calmet2004statisticalspacetime,
  author = {Calmet, Jacques and Calmet, Xavier},
  title = {Metric on a Statistical Space-Time},
  year = {2004},
  eprint = {math-ph/0403043},
  archivePrefix = {arXiv},
  primaryClass = {math-ph},
  url = {https://arxiv.org/abs/math-ph/0403043},
  note = {arXiv journal-ref: Transactions on Circuits and Systems 10(3), 2267--2271 (2004); venue not confirmed against a publisher record}
}
```
