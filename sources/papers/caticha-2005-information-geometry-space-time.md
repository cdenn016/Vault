---
type: paper
title: "The Information Geometry of Space and Time"
aliases:
  - "Caticha 2005 information geometry of space and time"
  - "Statistical geometrodynamics (Caticha 2005)"
authors:
  - "Caticha, Ariel"
year: 2005
arxiv: "gr-qc/0508108"
doi: "10.1063/1.2149814"
url: https://arxiv.org/abs/gr-qc/0508108
venue: "AIP Conference Proceedings 803 (MaxEnt 2005)"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - cluster/info-geometry
  - project/multi-agent
  - field/physics
  - field/statistics
  - field/mathematics
created: 2026-12-14
---

# The Information Geometry of Space and Time

> [!info] Citation
> Ariel Caticha (2005). *The Information Geometry of Space and Time*. In *Bayesian Inference and Maximum Entropy Methods in Science and Engineering: 25th International Workshop (MaxEnt 2005)*, San Jose, California, August 7–12, 2005, AIP Conference Proceedings 803, pp. 355–365. [DOI](https://doi.org/10.1063/1.2149814). arXiv:gr-qc/0508108 (v1 August 26, 2005; v2 September 8, 2005).

## Read depth and record check

Written from the full text of arXiv v2 (abstract, Sections 1 to 5, references and footnotes). The arXiv record gives the DOI but no journal reference; Crossref and INSPIRE give AIP Conf. Proc. 803, pp. 355–365 (2005), and INSPIRE identifies the conference as MaxEnt 2005, San Jose, August 7–12, 2005. The proceedings editors were not verified and are omitted.

## TL;DR

Caticha proposes a statistical geometrodynamics for empty space. Space is probed by a dust of identical test particles whose positions carry an irreducible uncertainty attributed to space itself, so each point $x$ carries a distribution $p(y|x)$, Gaussian by maximum entropy with mean $x$ and small covariance. The distance between neighboring points is their Fisher–Rao distinguishability, $d\lambda^2=\gamma_{ij}(x)dx^idx^j$ (Eq. 2), which the paper notes is positive definite. Because $d\lambda$ is dimensionless and measures length in units of the local uncertainty, information geometry fixes only the conformal geometry of space; a physical metric $g_{ij}=\sigma^2\gamma_{ij}$ needs an extra, arbitrary scale field $\sigma(x)$, which becomes a gauge freedom. The macrostate of space is a product over points, and change between successive states is measured again with the Fisher–Rao metric on the $\gamma_{ij}$, $G^{ijkl}=\tfrac14(\gamma^{ik}\gamma^{jl}+\gamma^{il}\gamma^{jk})$ (Eq. 9). Matching points between successive states by maximum entropy over shifts $\beta^i$ yields $\nabla_l\dot\gamma^{kl}=0$, which Caticha compares with the diffeomorphism constraint of the Hamiltonian formulation of general relativity. The entropic dynamics makes each local metric follow a geodesic in its own configuration space, independently of the interpolating function $\omega(x)$; Caticha reads this foliation invariance as many-fingered time and "a rudimentary form of local Lorentz invariance". The conclusion conjectures that $\sigma(x)$ can be chosen so that the evolving space sweeps out a four-dimensional spacetime, the Gauss–Codazzi embedding conditions, in which gauge the model would coincide with general relativity; the relation to general relativity is left to future work.

## Problem & setting

The question is whether the geometry of space is the macroscopic manifestation of a microscopic statistical structure, and whether geometrodynamics can be derived from principles of inference. The model has no matter, no rulers and no clocks; correlations between points are ignored (footnote 3).

## Method

Fisher–Rao metric of a location family for spatial distance; Fisher–Rao metric on the space of local Gaussian states for change; maximum entropy for the best-matching shift and for the selection of intermediate states (Eqs. 21 to 28); an action $J=\int dt\int dx\gamma^{1/2}(G^{ijkl}\dot\gamma_{ij}\dot\gamma_{kl})^{1/2}$ reproducing the equations (Eq. 29).

## Key results

A model in which the degrees of freedom specify the conformal geometry of space, with gauge symmetry under spatial diffeomorphisms and under scale transformations, no external time, and time reversibility. The paper uses the Fisher–Rao metric twice, to distinguish neighboring points (space) and to distinguish successive states (duration), and offers this as an account of why space and time differ physically. No Lorentzian signature is derived; spacetime is conjectured to follow from a gauge choice.

## Relevance to this research

Section 18 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/18_section.tex`) defines the contextual Fisher pullback $G^\omega_i(v,w)=g^F(D^\omega\zeta_i(v),D^\omega\zeta_i(w))$ (`eq:induced_metric_full`) and proves it positive semidefinite (`prop:physical_pullback_scope`); Section 19 restates this positivity as `eq:lor-fisher-positive` and concludes that a Lorentzian form requires an additional construction of a different type. In Caticha's proposal the Fisher–Rao metric is the positive definite metric of space, and the temporal direction is a separately defined Fisher–Rao measure of change between successive states; a relativistic spacetime, and with it the temporal sign, is conjectured to follow from a choice of the scale gauge, not constructed.

> [!note] Editorial:
> Caticha's $\gamma_{ij}$ is a Fisher pullback along the section $x\mapsto p(\cdot|x)$ of a location family, the simplest case of the manuscript's construction. His remark that $d\lambda$ is dimensionless and fixes only a conformal geometry parallels Section 18's statement that the pullback line element is dimensionless and needs a calibration or an independently derived scale, and Section 19's statement that the determinant first supplies a conformal Lorentzian tensor whose scale field is additional geometric information. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Physics from Fisher information]], [[Statistical manifold]], [[Maximum entropy]], [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[caticha-2011-entropic-dynamics]], [[caticha-2019-entropic-dynamics-qm]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@inproceedings{caticha2005informationgeometry,
  author = {Caticha, Ariel},
  title = {The Information Geometry of Space and Time},
  booktitle = {Bayesian Inference and Maximum Entropy Methods in Science and Engineering: 25th International Workshop (MaxEnt 2005), San Jose, California, 7--12 August 2005},
  series = {AIP Conference Proceedings},
  volume = {803},
  pages = {355--365},
  publisher = {AIP},
  year = {2005},
  doi = {10.1063/1.2149814},
  eprint = {gr-qc/0508108},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/gr-qc/0508108}
}
```
