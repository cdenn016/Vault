---
type: paper
title: "Geometry and Dynamics of Emergent Spacetime from Entanglement Spectrum"
aliases:
  - "Matsueda 2014 emergent spacetime from entanglement spectrum"
  - "Derivation of Gravitational Field Equation from Entanglement Entropy"
  - "matsueda-2014-fisher-geometry-imaginary-time"
authors:
  - "Matsueda, Hiroaki"
year: 2014
arxiv: 1408.5589
url: https://arxiv.org/abs/1408.5589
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

# Geometry and Dynamics of Emergent Spacetime from Entanglement Spectrum

> [!info] Citation
> Hiroaki Matsueda (2014). *Geometry and Dynamics of Emergent Spacetime from Entanglement Spectrum*. arXiv:1408.5589 [hep-th] (v1 August 24, 2014; v2 August 27, 2014; v3 August 3, 2015).

## Read depth and record check

Written from the abstract and arXiv v3 Sections I, II, III.1, III.2.1 to III.2.3, III.4 and III.5.1 to III.5.3 (the last up to the change to the coordinates $y$, Eq. 84). Section III.3 was seen only in its closing paragraph, and Section IV (the dynamics and the Einstein equation) and the summary were not read; statements about them come from the abstract. Neither the arXiv record nor INSPIRE lists a journal publication; no other bibliographic database was searched.

> [!warning] Metadata discrepancy
> The requested slug `matsueda-2014-fisher-geometry-imaginary-time` was a placeholder; the note is filed under the verified title as `matsueda-2014-emergent-spacetime-entanglement-spectrum`, with the placeholder kept as an alias. INSPIRE records a second arXiv title for this eprint, "Derivation of Gravitational Field Equation from Entanglement Entropy", presumably that of an earlier version; it is kept as an alias. The version history was not opened to confirm which version carried it.

## TL;DR

Matsueda studies the Fisher geometry of the entanglement spectrum of one-dimensional free fermions. The eigenvalues of the reduced density matrix of a block of length $L$ are argued to form an exponential family whose canonical parameters are nontrivial functions of the block size, the filling $\bar n$ and the time $t$, proposed as $(\theta^1,\theta^2,\theta^3)\sim(L^{-2},f''(\bar n,0)/L,t/t_0)$ (Eq. 19). The Fisher metric is then the Hessian of a potential $\psi$ identified with the entanglement entropy, and the choice $\psi=-\kappa\ln\{\theta^1-\tfrac12\sum_{i\geq2}(\theta^i)^2\}$ (Eq. 64) reproduces the logarithmic scaling $2\kappa\ln L$ with $\kappa=c/6$ and a quadratic growth in $t$ for $t\ll L$ (Eq. 69). In suitable coordinates the metric becomes hyperbolic space, which the paper calls anti-de Sitter spacetime with imaginary time, with a radial axis set by the block size and the UV information of the fermions on its boundary. According to the abstract, deformations of the spectrum near the conformal point map to fluctuations obeying the Einstein equation with a negative cosmological constant, read as an equation of state of the original quantum system.

## Problem & setting

The question is whether information geometry can reproduce features of the AdS/CFT correspondence: holographic entanglement entropy, the MERA-AdS relation, and entanglement thermodynamics. The input is a pure state of a critical lattice model, possibly evolving after a quench, its Schmidt decomposition, and the resulting entanglement Hamiltonian, which has the form of a thermal distribution.

## Method

Fisher metric of an exponential family (Section II, Eq. 7), Hessian structure and Legendre duality $\eta_\mu=\partial_\mu\psi=\langle F_\mu\rangle$ (Section III.4), the generalized first law $S=\psi-\theta^\alpha\partial_\alpha\psi$ (Eq. 54), and an explicit change of coordinates taking $\partial_\mu\partial_\nu\psi$ to the hyperbolic metric (Section III.5.3).

## Key results

Within the sections read: an exponential-family description of the free-fermion entanglement spectrum with time among the canonical parameters, a Hessian potential consistent with known entanglement-entropy scaling, and a hyperbolic Fisher metric. The temporal sign is addressed after Eq. (7): the diagonal Fisher components $g_{\mu\mu}=\langle(\partial_\mu\gamma)^2\rangle$ are nonnegative while the target AdS line element is Lorentzian, so the author takes imaginary time whenever a physical time is mapped onto one of the $\theta$; the time parameter $\theta^3=t/t_0$, with $t_0=L/m$, enters the potential with the same sign as the other transverse coordinates, and the resulting geometry is Euclidean AdS.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) begins from the same positivity, stated for the covariant Fisher pullback as `eq:lor-fisher-positive`, and concludes that a Lorentzian form needs an additional construction of a different type. In Matsueda's proposal the temporal sign is supplied by imaginary time: the positive Fisher geometry is kept and the time coordinate is declared Euclidean. The manuscript instead builds a Lorentzian form from the determinant on Hermitian moments of a declared complex rank-two channel and states that this removes the need for the former imaginary-time postulate (`sec:causal_cone_route`). Section 17's information clock (`eq:fisher_clock`) treats Fisher length along a path as a length, not a signed time, which is consistent with Matsueda's positivity remark.

> [!note] Editorial:
> Matsueda's time coordinate is a canonical parameter of a quantum state's entanglement spectrum, not the parameter of an inference flow, and its metric is a Fisher metric on that parameter space rather than a pullback along a section over a base. The paper repeats the choice of the author's 2013 preprint (arXiv:1310.1831) to accept Euclidean time; it does not offer a mechanism for the temporal sign. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Physics from Fisher information]], [[Exponential family]], [[Entanglement entropy]], [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@misc{matsueda2014emergentspacetime,
  author = {Matsueda, Hiroaki},
  title = {Geometry and Dynamics of Emergent Spacetime from Entanglement Spectrum},
  year = {2014},
  eprint = {1408.5589},
  archivePrefix = {arXiv},
  primaryClass = {hep-th},
  url = {https://arxiv.org/abs/1408.5589}
}
```
