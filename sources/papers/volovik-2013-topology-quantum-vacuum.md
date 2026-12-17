---
type: paper
title: "The Topology of the Quantum Vacuum"
aliases:
  - "Topology of quantum vacuum"
  - "Volovik 2013 topology of the quantum vacuum"
authors:
  - "Volovik, G. E."
year: 2013
arxiv: 1111.4627
doi: "10.1007/978-3-319-00266-8_14"
url: https://arxiv.org/abs/1111.4627
venue: "Lecture Notes in Physics 870 (Analogue Gravity Phenomenology), Springer"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - project/multi-agent
  - field/physics
created: 2026-12-14
---

# The Topology of the Quantum Vacuum

> [!info] Citation
> G. E. Volovik (2013). *The Topology of the Quantum Vacuum*. Chapter 14 in D. Faccio, F. Belgiorno, S. Cacciatori, V. Gorini, S. Liberati and U. Moschella (eds.), *Analogue Gravity Phenomenology: Analogue Spacetimes and Horizons, from Theory to Experiment*, Lecture Notes in Physics 870, Springer, pp. 343–383. [DOI](https://doi.org/10.1007/978-3-319-00266-8_14). arXiv:1111.4627 (v1 November 20, 2011; v6 July 4, 2012), titled "Topology of quantum vacuum".

## Read depth and record check

Written from the arXiv v6 abstract, the abstract of the published chapter (as printed in the book), and arXiv v6 Sections 1, 2.1 to 2.3, 3, 3.1 and the first part of 3.2 (Eqs. 1 to 6). Section numbers below follow the arXiv version; the published chapter numbers its sections 14.x. The later sections (gapped vacua, bulk-surface and bulk-vortex correspondence, emergent gravity, Hořava–Lifshitz scenarios) are known here only through the abstract. The arXiv journal reference reads Lecture Notes in Physics 870, 343–383 (2013), confirmed by INSPIRE and by the book's front matter, which gives the chapter DOI above. The arXiv comment describes the text as a draft chapter for the proceedings of the Como summer school on analogue gravity; INSPIRE lists it as a contribution to the 9th SIGRAV Graduate School on Analogue Gravity.

> [!warning] Metadata discrepancy
> The published chapter title is "The Topology of the Quantum Vacuum"; the arXiv title is "Topology of quantum vacuum". The book prints the author as Grigorii E. Volovik; arXiv and INSPIRE give G. E. Volovik. The DOI is absent from the arXiv and the arXiv-linked INSPIRE records and was taken from the book's front matter.

## TL;DR

The chapter reviews how momentum-space topology classifies quantum vacua, meaning ground states of fermionic systems at zero temperature, into universality classes characterized by topological invariants of the Green's function, evaluated on the imaginary frequency axis so that only protected singularities count. Fermi surfaces are nodes of codimension one with a winding-number invariant (Eq. 1). Fermi points are nodes of codimension three in $(\omega,\mathbf p)$ space with an integer invariant built from three factors of $G\partial G^{-1}$ (Eq. 2). Near a Fermi point with charge $N=\pm1$, the Atiyah–Bott–Shapiro construction gives the expansion $G^{-1}(p_\mu)=e^\beta_\alpha\Gamma^\alpha(p_\beta-p^{(0)}_\beta)+\dots$ with $\Gamma^\mu=(1,\sigma_x,\sigma_y,\sigma_z)$ (Eq. 3), a linear spectrum that induces effective Lorentz invariance with the matrix $e^\beta_\alpha$ in the role of a tetrad; continuous deformation brings it to $G^{-1}=i\omega+N\boldsymbol\sigma\cdot\mathbf p$ and the Weyl Hamiltonian $H_{\mathrm{eff}}=N\boldsymbol\sigma\cdot\mathbf p$ (Eqs. 4, 5). The chapter identifies the Weyl point with the conical level crossing of von Neumann and Wigner, where a two-fold degeneracy has codimension three and the three parameters are the momentum components. According to the abstract, the remainder treats gapped topological vacua, gapless boundary and vortex states, emergent gauge and gravitational fields in which the tetrad and spin connection are the collective variables (favoring Einstein–Cartan–Sciama–Kibble theory), and topological scenarios of Lorentz violation leading to Hořava–Lifshitz gravity.

## Problem & setting

The aim is to recover the Standard Model and general relativity as low-energy phenomena of a microscopic medium, using topology rather than symmetry as the organizing principle. The setting is a quantum many-fermion system with a Green's function $G(\omega,\mathbf p)$, matrix-valued in spin and band indices; condensed-matter examples (superfluid ³He-A, topological semimetals, graphene) are treated alongside the Standard Model vacuum.

## Method

Topological invariants of the propagator over surfaces enclosing a singularity in frequency-momentum space protect nodes against deformation, including interactions. The local form of the propagator near a protected node is read from the Atiyah–Bott–Shapiro construction and simplified by adiabatic deformation. Section 3.2 adds that multiplying the propagator by a power of $p^2+\omega^2$ (fermionic unparticles) leaves the invariant unchanged.

## Key results

Within the sections read: a Fermi point has codimension three; near a point with $N=\pm1$ the excitations are right- or left-handed Weyl fermions with an effective vierbein $e^\beta_\alpha$; the twofold degeneracy of the von Neumann–Wigner analysis has codimension three. The chapter's claims about emergent gravity and Lorentz violation were not read beyond the abstract.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) notes that the covariant Fisher pullback is positive semidefinite (`eq:lor-fisher-positive`) and obtains a Lorentzian form instead from the determinant on Hermitian $2\times2$ tensors of a declared complex rank-two communication sector, realized by classical second moments $M=\mathbb E[zz^\dagger]$. A Lorentzian tensor on a four-dimensional base then needs a soldering form $e:T\mathcal C\to\mathcal H(W)$ (`eq:lor-soldering`), which the section supplies as a hypothesis. Volovik's mechanism rests on different assumptions: quantum fermionic dynamics with a Hermitian Hamiltonian, a protected two-fold degeneracy, and linear expansion of the inverse propagator near it, from which both the cone and the tetrad are read off.

> [!note] Editorial:
> Volovik's $e^\beta_\alpha$ in Eq. (3) is the object that plays, in the dynamics of a Weyl point, the role the manuscript assigns to its soldering form: a matrix identifying four directions of the base (here frequency and momentum) with the Hermitian basis $\Gamma^\alpha$. In Volovik it is a coefficient of the linearized dynamics; in the manuscript it is an additional hypothesis, and the moment construction has no dynamics from which to read it. The codimension-three count for two-fold degeneracies is the same linear algebra as the manuscript's three traceless Hermitian directions. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Lorentzian signature from information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@incollection{volovik2013topologyquantumvacuum,
  author = {Volovik, G. E.},
  title = {The Topology of the Quantum Vacuum},
  booktitle = {Analogue Gravity Phenomenology: Analogue Spacetimes and Horizons, from Theory to Experiment},
  editor = {Faccio, Daniele and Belgiorno, Francesco and Cacciatori, Sergio and Gorini, Vittorio and Liberati, Stefano and Moschella, Ugo},
  series = {Lecture Notes in Physics},
  volume = {870},
  publisher = {Springer},
  pages = {343--383},
  year = {2013},
  doi = {10.1007/978-3-319-00266-8_14},
  eprint = {1111.4627},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1111.4627}
}
```
