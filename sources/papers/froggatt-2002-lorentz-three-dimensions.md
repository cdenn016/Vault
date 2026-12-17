---
type: paper
title: "Derivation of Lorentz invariance and three space dimensions in generic field theory"
aliases:
  - "Froggatt and Nielsen 2002"
  - "froggatt-2005-lorentz-three-dimensions"
authors:
  - "Froggatt, C. D."
  - "Nielsen, H. B."
year: 2002
arxiv: "hep-ph/0211106"
url: https://arxiv.org/abs/hep-ph/0211106
venue: "Bled Workshops in Physics (What comes beyond the Standard Model, Bled, July 2002)"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - project/multi-agent
  - field/physics
created: 2026-12-14
---

# Derivation of Lorentz invariance and three space dimensions in generic field theory

> [!info] Citation
> C. D. Froggatt and H. B. Nielsen (2002). *Derivation of Lorentz invariance and three space dimensions in generic field theory*. Bled Workshops in Physics 3, No. 4, 1–19, in the proceedings of the workshops "What comes beyond the Standard Model" 2000, 2001, 2002, Vol. 2, Part I (arXiv:hep-ph/0301029). arXiv:hep-ph/0211106 (v1 November 7, 2002), preprint GUTPA/02/10/01. No DOI.

## Read depth and record check

Written from the abstract and the full text of arXiv v1, Sections 1 to 4.2, 5.3 to 5.8 and 6, including Eqs. (1) to (16) and (29) to (36). Sections 4.3 to 5.2, which carry the bosonic (Maxwell) derivation and the bosonic form of the "homolumo-gap" argument, were read only at their boundaries. The arXiv text announces publication in the proceedings of the July 2002 Bled workshop "What comes beyond the Standard Model"; INSPIRE records that publication as Bled Workshops Phys. 3 (2002) No. 4, pp. 1–19, with no DOI.

> [!warning] Metadata discrepancy
> The requested slug carried the year 2005. The verified publication is 2002, so the note is filed as `froggatt-2002-lorentz-three-dimensions` with the old slug kept as an alias. INSPIRE lists a different 2005 paper by the same authors, "Derivation of Poincaré invariance from general quantum field theory", Annalen der Physik (INSPIRE volume 517), p. 115, doi:10.1002/andp.200410134, arXiv:hep-th/0501149; that paper was not opened and is not the source summarized here.

## TL;DR

Within their "random dynamics" program, the authors start from a free quantum field theory with no Lorentz invariance, $D>3$ spatial dimensions, a rudimentary momentum conservation, and Hermitian (Majorana or $\pi^0$ type) field components. For both bosons and fermions the equations of motion take the common form $\dot\xi_i(\vec p)=\sum_k A_{ik}(\vec p)\xi_k(\vec p)$ with $A$ real and antisymmetric, so the frequencies $\omega$ are the real eigenvalues of the Hermitian matrix $iA$ and come in pairs $\pm\omega$. A low-energy observer only sees excitations near a level degeneracy. For fermions, a hypothesized "homolumo-gap effect" (the Fermi level settles where the level density is lowest) selects the case of $n=2$ relevant complex components. Linearizing a generic Hermitian $2\times2$ Hamiltonian at the degeneracy gives $H=\sigma^aV^i_a(p_i-p_{0i})+\sigma^0\omega(\vec p_0)$ (Eq. 32); removing a common velocity $V_0$ by the change of coordinates $x'^i=x^i-tV_0^i$ turns it into the Weyl Hamiltonian $\vec\sigma\cdot\vec P$ with $P_a=V^i_a(p_i-p_{0i})$ (Eqs. 33 to 35). The energy then depends on only three combinations of the $D$ momenta, the velocity in the remaining $D-3$ directions is constant and can be set to zero, and the authors conclude that the number of spatial dimensions equals the number of Pauli matrices. The bosonic analogue, via an effective real antisymmetric $3\times3$ matrix, yields the Maxwell equations in three spatial dimensions.

## Problem & setting

The goal is to obtain Lorentz invariance and the number of spatial dimensions as low-energy consequences of a generic, unstructured fundamental theory. Assumed: second quantization with a Fock space, bilinear (free) Hamiltonians, rudimentary translational symmetry, real antisymmetric $A(\vec p)$ depending smoothly on momentum parameters, and a low-energy regime where a first-order Taylor expansion in $\vec p-\vec p_0$ holds. The large reference momentum $\vec p_0$ acts as a conserved charge at low energy, which the authors use to justify complex fermion fields and a Fermi surface.

## Method

The spectrum of a momentum-dependent antisymmetric matrix is analyzed near degeneracies, keeping only the nearby levels (Section 4). The fermionic case is split by the number $n$ of components relevant at the Fermi surface (Sections 5.3 to 5.8): $n=0$ is an insulator invisible to the low-energy observer, $n=1$ and $n\geq3$ give metallic, smooth level densities, and $n=2$ gives a Weyl cone with level density $\rho\propto\omega_{\mathrm{new}}^2$ (Eq. 36), favored by the homolumo-gap assumption. Footnote 4 notes that if the common velocity $V_0$ is very large compared with the $V_a$, the two sides of the upper cone can fall on opposite sides of the tip energy.

## Key results

In the free approximation the theory yields the Weyl equation for fermions and Maxwell-type equations for bosons, each with a $3+1$ dispersion relation; the derived dimension count is $n^2-1=3$ traceless Hermitian $2\times2$ matrices for fermions and three independent entries of a real antisymmetric $3\times3$ matrix for bosons (Section 6.2). The authors list the weaknesses themselves (Section 6.1): different particle species need not select the same three dimensions or the same metric, interactions are not treated, and the extra dimensions remain with constant velocities. The homolumo-gap step is described by them as a strong and possibly suspicious assumption.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) starts from the positivity of the covariant Fisher pullback (`eq:lor-fisher-positive`) and builds a Lorentzian form of a different type: the determinant of Hermitian $2\times2$ coordinates, $\det X=(x^0)^2-\sum_a(x^a)^2$ (`eq:lor-determinant`), on classical second moments $M=\mathbb E[zz^\dagger]$ of a complex rank-two message, with the complex rank two declared as a channel hypothesis rather than derived. Froggatt and Nielsen use the same Pauli decomposition of Hermitian $2\times2$ matrices but under different assumptions: quantum fields with skew (Hamiltonian) dynamics, a two-level sector selected near a degeneracy by the homolumo-gap effect, and linearization in momentum. Their cone is a dispersion (characteristic) cone of the dynamics; the momentum-dependent part of the identity component $\sigma^0$ is removed by a common velocity shift and its constant part by measuring energy from the degeneracy.

> [!note] Editorial:
> The manuscript itself separates the two kinds of cone. Its Section 19 warns that "a positive moment is not a causal update" and ends by asking for a selected complex rank-two statistic whose evolution has the derived null cone as its characteristic cone. Froggatt and Nielsen supply a statement of that characteristic-cone type, but only for Hamiltonian quantum dynamics near a two-fold degeneracy and with the two-level selection assumed; it is not a result about classical second moments or about gradient (variational free energy) flows. Their $D-3$ momentum-independent directions resemble the radical $\ker e$ of the degenerate base tensor that Section 19 obtains from a surjective soldering when $\dim\mathcal C>4$; their removal of the momentum-dependent $\sigma^0$ term by a common velocity has no counterpart in the manuscript's determinant construction, where the $\sigma_0$ coefficient $x^0$ is the timelike component. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[han-1997-stokes-minkowski]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@article{froggatt2002lorentzthreedimensions,
  author = {Froggatt, C. D. and Nielsen, H. B.},
  title = {Derivation of {L}orentz invariance and three space dimensions in generic field theory},
  journal = {Bled Workshops in Physics},
  volume = {3},
  number = {4},
  pages = {1--19},
  year = {2002},
  note = {Proceedings to the workshops ``What comes beyond the Standard Model'' 2000, 2001, 2002, Vol. 2, Part I; arXiv:hep-ph/0301029},
  eprint = {hep-ph/0211106},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/hep-ph/0211106}
}
```
