---
type: paper
title: "Emergent General Relativity from Fisher Information Metric"
aliases:
  - "Matsueda 2013 emergent general relativity from Fisher information"
authors:
  - "Matsueda, Hiroaki"
year: 2013
arxiv: 1310.1831
url: https://arxiv.org/abs/1310.1831
venue: "arXiv preprint"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - cluster/info-geometry
  - project/multi-agent
  - field/physics
  - field/mathematics
created: 2026-12-14
---

# Emergent General Relativity from Fisher Information Metric

> [!info] Citation
> Hiroaki Matsueda (2013). *Emergent General Relativity from Fisher Information Metric*. arXiv:1310.1831 [gr-qc] (v1 October 7, 2013; v2 December 26, 2013; 20 pages).

## Read depth and record check

Written from the abstract and arXiv v2 Sections I, II, III, IV.1, IV.2 and IV.3 up to Eq. (76). The rest of Section IV.3 (the approximation leading to the energy-momentum tensor) and Section V (discussion) were not read. Neither the arXiv record nor INSPIRE lists a journal publication, so the note treats the work as a preprint; no other bibliographic database was searched.

## TL;DR

Matsueda treats the parameters $\theta$ of a probability distribution of a statistical-mechanical or quantum system as coordinates of an emergent classical space with the Fisher metric $g_{\mu\nu}=\langle\partial_\mu\gamma\partial_\nu\gamma\rangle$, where $\gamma=-\ln p$ is called the spectrum and $S=\langle\gamma\rangle$ the entropy (Eqs. 3 to 5). He computes the Christoffel symbols, Ricci tensor and Einstein tensor of this metric in closed form as statistical averages (Eq. 43). For exponential families the metric is Hessian, $g_{\mu\nu}=\partial_\mu\partial_\nu\psi$, and the Einstein tensor reduces to $G_{\mu\nu}=X_{\mu\nu}-\tfrac12g_{\mu\nu}g^{\alpha\beta}X_{\alpha\beta}$ with $X$ quadratic in the skewness tensor $T_{\lambda\mu\nu}$ (Eqs. 71 to 73); he then rewrites $X$ so that $\psi$, identified with entropy data, appears as a classical scalar field with an energy-momentum-like tensor. For the Gaussian family the metric is hyperbolic and satisfies $G_{\mu\nu}=-\Lambda g_{\mu\nu}=-\Lambda\langle\partial_\mu\gamma\partial_\nu\gamma\rangle$ with $\Lambda<0$ (Eqs. 46 to 48). The abstract proposes reading the Einstein equation as an equation for coarse-grained states of the underlying microscopic system.

## Problem & setting

The motivation is the link between entropy, entanglement and gravity (black-hole entropy, entanglement thermodynamics, the thermodynamic readings of Einstein's equation by Padmanabhan, Jacobson and others), and the use of Fisher or Bures metrics as a common local structure of relative entropies. The paper notes that its discrete-case relative entropy presupposes a common eigenbasis and suggests that quantum critical systems are the safe case.

## Method

Direct computation of the Levi-Civita connection and curvature of the Fisher metric, written through moments of derivatives of $\gamma$, followed by specialization to exponential families, where the metric is the covariance of the sufficient statistics and $\partial_\lambda g_{\mu\nu}=\partial_\lambda\partial_\mu\partial_\nu\psi$.

## Key results

An exact expression for the Einstein tensor of a Fisher metric (Eq. 43), its exponential-family form (Eq. 71), and the identification of the Gaussian case with a constant negative-curvature vacuum. The temporal direction is addressed in the text after Eq. (50): for the multivariate Gaussian, identifying one of the means with time gives a positive metric component, so the system always has a Euclidean time axis. The author relates this to imaginary time in finite-temperature field theory and states that a Wick rotation of a mean is not available because the distribution must remain real.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) opens with the positivity of the covariant Fisher pullback, $h^\omega_q(v,v)=g^F_q(D^\omega q(v),D^\omega q(v))\geq0$ (`eq:lor-fisher-positive`), and concludes that a Lorentzian form needs a construction of a different type. Section 18 proves the same positivity and the rank statement for the pullback $G^\omega_i$ (`prop:physical_pullback_scope`) and adds that neither a positive tensor nor a Lorentzian extension becomes gravitational dynamics merely by computing its curvature. In Matsueda's proposal the temporal sign is supplied by imaginary time: he accepts the positivity and declares the time axis Euclidean. The manuscript's Section 19 states that its determinant construction removes the need for the former imaginary-time postulate (`sec:causal_cone_route`).

> [!note] Editorial:
> Matsueda's geometry lives on a parameter space whose coordinates are declared to be spacetime coordinates, while the manuscript's tensor is a pullback along a section over a contextual base through a chosen connection. His Einstein-tensor identity is an exact curvature computation for a Fisher metric; whether it is a field equation is the separate question that Section 18 of the manuscript flags, and the part of the paper that would argue for it was not read. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Physics from Fisher information]], [[Exponential family]], [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[padmanabhan-2010-thermodynamical-gravity]], [[frieden-1998-physics-fisher]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@misc{matsueda2013emergentgr,
  author = {Matsueda, Hiroaki},
  title = {Emergent General Relativity from {F}isher Information Metric},
  year = {2013},
  eprint = {1310.1831},
  archivePrefix = {arXiv},
  primaryClass = {gr-qc},
  url = {https://arxiv.org/abs/1310.1831}
}
```
