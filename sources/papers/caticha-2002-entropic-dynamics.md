---
type: paper
title: "Entropic Dynamics"
aliases:
  - "Caticha 2002 Entropic Dynamics"
  - "caticha2002entropicdynamics"
authors:
  - "Caticha, Ariel"
year: 2002
arxiv: "gr-qc/0109068"
doi: "10.1063/1.1477054"
url: https://arxiv.org/abs/gr-qc/0109068
venue: "AIP Conference Proceedings 617 (MaxEnt 2001)"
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

# Entropic Dynamics

> [!info] Citation
> Ariel Caticha (2002). *Entropic Dynamics*. In R. L. Fry (ed.), *Bayesian Inference and Maximum Entropy Methods in Science and Engineering: 21st International Workshop (MaxEnt 2001)*, Baltimore, Maryland, August 4–9, 2001, AIP Conference Proceedings 617, pp. 302–313. [DOI](https://doi.org/10.1063/1.1477054). arXiv:gr-qc/0109068 (v1 September 19, 2001).

> [!note] Not the 2011 paper
> This is Caticha's 2001 conference paper on entropic dynamics as geodesic motion with an intrinsic time. It is distinct from [[caticha-2011-entropic-dynamics]] ("Entropic Dynamics, Time and Quantum Theory", J. Phys. A 2011), which derives quantum theory.

## Read depth and record check

Written from the abstract and arXiv v1 Sections 1 to 3 and Section 4 through Eq. (34); the remainder of Section 4 and the closing section were not read. The arXiv journal reference (AIP Conf. Proc. 617 (2002) 302) and DOI agree with Crossref and INSPIRE, which give pages 302–313; INSPIRE identifies the conference as the 21st International Workshop on Bayesian Inference and Maximum Entropy Methods in Science and Engineering (MaxEnt 2001), Baltimore, August 4–9, 2001. The editor, R. L. Fry, is taken from Caticha's own citation of this paper in arXiv:gr-qc/0508108; Crossref lists no editor.

## TL;DR

Caticha asks what dynamics follows from rules of inference alone: given an initial and a final state, what trajectory is the system expected to follow? States are macrostates labeled by expected values $A^\alpha$ of chosen variables, each carrying its maximum-entropy distribution $p(x|A)$, so the space of states inherits the Fisher–Rao metric $d\ell^2=g_{\alpha\beta}dA^\alpha dA^\beta$ (Eqs. 5, 6). Maximizing the entropy of a candidate intermediate state relative to the initial one, subject to the constraint that it lies $\omega$ times as far from the final state as from the initial state, yields $d\ell_i+d\ell_f=\Delta\ell$ for every $\omega$ (Eq. 16), so the expected trajectory is a geodesic of the Fisher–Rao metric. Nothing in the problem refers to an external time; Caticha defines an intrinsic time by unit speed, $d\tau=d\ell$, so that duration is the Fisher–Rao length of the change itself. The dynamics follows from a reparametrization-invariant Jacobi-type action $J=\int d\eta(g_{\alpha\beta}\dot A^\alpha\dot A^\beta)^{1/2}$ whose canonical Hamiltonian vanishes, with a constraint $h=\tfrac12g^{\alpha\beta}\pi_\alpha\pi_\beta-\tfrac12=0$ enforced by a multiplier $N$ that plays the role of a lapse; Caticha presents these as formal similarities with general relativity.

## Problem & setting

The paper continues Caticha's earlier treatment, in which knowledge of the initial state alone gave irreversible motion along the entropy gradient; here the final state is also given. Assumptions: the chosen variables carry all relevant information, the change between states is measured by distinguishability, and large changes are composed of many small ones (a continuous trajectory exists).

## Method

The maximum-entropy method with the prior set to the initial distribution, $S[A:A_i]=-\tfrac12g_{\alpha\beta}dA^\alpha dA^\beta$ to second order (Eq. 10), a Lagrange multiplier for the geometric constraint, and a canonical reformulation of the resulting geodesic action (Eqs. 17 to 34).

## Key results

Entropic dynamics: the expected trajectory between given states is a Fisher–Rao geodesic. Time is intrinsic and defined by the change, $d\tau=d\ell$, and intervals along the trajectory are known only after the motion is solved. The canonical structure (vanishing Hamiltonian, Hamiltonian constraint, lapse) parallels the reparametrization-invariant form of general relativity. No Lorentzian metric or temporal sign is constructed.

## Relevance to this research

Section 17 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/17_section.tex`) defines an information clock as the Fisher length of a regular statistical path, $\vartheta(t)=\int_0^t\sqrt{\dot\theta^aG_{ab}\dot\theta^b}ds$ (`eq:fisher_clock`), and states that it measures length, not signed displacement, and that information geometry does not by itself supply the ordering of a history or identify its length with physical proper time; it cites entropic-time constructions through [[caticha-2011-entropic-dynamics]]. Section 19 starts from the positivity of the covariant Fisher pullback (`eq:lor-fisher-positive`). In Caticha's proposal the temporal sign is not supplied at all: duration is a separately defined, positive Fisher–Rao arc length, and the resemblance to general relativity lies in the constraint structure, not in a signature.

> [!note] Editorial:
> Caticha's $d\tau=d\ell$ is the same arc length as the manuscript's information clock, introduced here for geodesic (reversible) entropic motion between given endpoints. The manuscript's clock is defined along any regular path, including natural-gradient flows for which $\dot\vartheta^2=-\eta\dot{\mathcal V}$ (`eq:clock_dissipation`), a relation to dissipation with no analogue in Caticha's geodesic motion between fixed endpoints. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Physics from Fisher information]], [[Maximum entropy]], [[Lorentzian signature from information]]
- Themes: [[Participatory realism and quantum foundations]], [[Emergent spacetime and holography]]
- Related sources: [[caticha-2011-entropic-dynamics]], [[caticha-2019-entropic-dynamics-qm]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@inproceedings{caticha2002entropicdynamics,
  author = {Caticha, Ariel},
  title = {Entropic Dynamics},
  booktitle = {Bayesian Inference and Maximum Entropy Methods in Science and Engineering: 21st International Workshop (MaxEnt 2001), Baltimore, Maryland, 4--9 August 2001},
  editor = {Fry, R. L.},
  series = {AIP Conference Proceedings},
  volume = {617},
  pages = {302--313},
  publisher = {AIP},
  year = {2002},
  doi = {10.1063/1.1477054},
  eprint = {gr-qc/0109068},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/gr-qc/0109068}
}
```
