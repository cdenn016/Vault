---
type: paper
title: "Three-dimensionality of space and the quantum bit: an information-theoretic approach"
aliases:
  - "Müller and Masanes 2013"
  - "Mueller Masanes 2013 three-dimensionality of space and the qubit"
authors:
  - "Müller, Markus P."
  - "Masanes, Lluis"
year: 2013
arxiv: 1206.0630
doi: "10.1088/1367-2630/15/5/053040"
url: https://arxiv.org/abs/1206.0630
venue: "New Journal of Physics"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - project/multi-agent
  - field/physics
  - field/mathematics
created: 2026-12-14
---

# Three-dimensionality of space and the quantum bit: an information-theoretic approach

> [!info] Citation
> Markus P. Müller and Lluis Masanes (2013). *Three-dimensionality of space and the quantum bit: an information-theoretic approach*. New Journal of Physics 15, 053040. [DOI](https://doi.org/10.1088/1367-2630/15/5/053040). arXiv:1206.0630 (v1 June 4, 2012; v4 May 8, 2013).

## Read depth and record check

Written from the arXiv abstract and the main text of arXiv v4: Sections I to III in full, the opening of Section IV, the closing paragraphs of Section V, and Sections VI and VII, including the statements of Theorems 1, 2 and 3. The proofs deferred to Appendix A and to the companion papers the authors cite were not read. The arXiv record carries the journal reference New J. Phys. 15, 053040 (2013) and the DOI above, matching the requested metadata. The arXiv metadata transliterates the first author as "Mueller"; the paper's own reference list writes "M. P. Müller".

## TL;DR

The paper asks why the state space of a quantum two-level system (the Bloch ball) and physical space are both three-dimensional and Euclidean. It works in the framework of convex state spaces (general probabilistic theories) and does not assume quantum theory. Space has $d$ dimensions with a fixed flat background, and all laboratories, systems and devices are at rest relative to one another, so relativistic effects are set aside by assumption. Alice must send a spatial direction to Bob, with whom she shares no coordinate system, by preparing copies of a system that Bob measures with a rotatable device. Four postulates govern this "direction bit": every direction can be encoded and recovered in the limit of many copies (encoding); no further information can be encoded without adding noise to the directional information (minimality); observables on pairs of systems add uniquely, which is equivalent to local tomography; and two direction bits admit a continuous one-parameter group of reversible transformations that is not a product of local ones (interaction). Theorem 1 shows that the state space of a direction bit is a $d$-dimensional unit ball. Theorem 2 shows that Postulates 1 to 4 force $d=3$. Theorem 3 shows that the pair is then two-qubit quantum theory with unitary time evolution, so a Hamiltonian exists. The authors attribute the special role of $d=3$ to the fact that the stabilizer $\mathrm{SO}(d-1)$ of a direction is Abelian only for $d=3$ (for $d\geq3$).

## Problem & setting

The question is the relation between geometry and probability, approached through tasks that are possible or impossible. The setting assumes outcome probabilities that depend continuously on the orientation of a macroscopic device, a group representation $R\mapsto G_R$ of $\mathrm{SO}(d)$ on the state space of the transmitted system, and composite systems with product states and product effects. The authors place the work in the line of axiomatic reconstructions of quantum theory (Hardy and later work) and of quantum reference frames, and they cite von Weizsäcker's ur theory, Penrose's twistor program and Wootters' work on distinguishability as earlier ideas linking qubit state space to space.

## Method

Postulates 1 and 2 are used to show that any encoding state is invariant under the stabilizer of the encoded direction, to construct a standard protocol based on the difference $L_z(\omega)=\mathcal M_z(\omega)-\mathcal M_{-z}(\omega)$, and to show that every state is a mixture of an optimal codeword and a rotation-invariant maximally mixed state. After an affine reparametrization the group acts orthogonally and the state space is the full unit ball of dimension $D=d$. For pairs, local tomography fixes $\dim\Omega_{AB}=(d+1)^2-1$. Probability bounds on circuits that prepare a pure product state, evolve it with $e^{tX}$ and measure a product effect give equality and inequality constraints on the global Lie algebra; for $d\neq3$ only sums $X=X^A+X^B$ survive, so Postulate 4 fails.

## Key results

Theorem 1: the direction bit state space is a $d$-ball. Theorem 2: Postulates 1 to 4 imply $d=3$. Theorem 3: for $d=3$ the joint state space is the set of $4\times4$ density matrices and evolution is $\rho\mapsto U(t)\rho U(t)^\dagger$. Section V, read only in part, argues that observers can use outcome probabilities to define local spatial coordinates on which the generalized rotations act orthogonally. The paper makes no statement about time, boosts or the Lorentz group.

## Relevance to this research

Section 19 of the PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]], `manuscripts/pifb2/19_section.tex`) obtains Lorentz geometry from a two-component communication sector. Its opening states that the covariant Fisher pullback is positive semidefinite (`eq:lor-fisher-positive`), so a Lorentzian form needs a construction of a different type. The construction supposes a complex vector bundle $W$ of complex rank two, which the section calls a conditional specialization not derived from variational free energy, and works with classical second moments $M=\mathbb E[zz^\dagger]$ of an ordinary random message $z\in\mathbb C^2$; it states that these Hermitian matrices are not assumed to be quantum density operators. The determinant of the Hermitian coordinates then gives the Minkowski form, and Theorem `thm:lor-hermitian-cover` gives $\mathrm{SL}(2,\mathbb C)\to\mathrm{SO}^+(1,3)$ and, for $\mathrm{GL}(2,\mathbb C)$, the conformal Lorentz group $\mathbb R_{>0}\mathrm{SO}^+(1,3)$.

Müller and Masanes reach a two-level system and three directions from a communication task, but under different assumptions: an operational probabilistic theory whose reconstruction yields quantum theory and a qubit, a flat background space of given dimension, and observers at relative rest. They derive the qubit and $d=3$; the manuscript assumes the complex rank-two channel and derives only the algebraic Lorentz structure, keeping the probabilities classical.

> [!note] Editorial:
> The Bloch-ball rotations $\mathrm{SO}(3)$ of Müller and Masanes are the unitary subgroup $\mathrm{SU}(2)\subset\mathrm{SL}(2,\mathbb C)$ acting by congruence on trace-normalized Hermitian matrices; the manuscript's moment construction keeps the trace free, which is what makes room for boosts and the determinant form. The paper therefore bears on the spatial (rotation) part of the manuscript's representation and on the question of why the retained sector should have two complex components, not on the temporal sign. For an operational route from quantum communication to the Lorentz group itself see [[hohn-2016-lorentz-quantum-communication]]; for the classical coherency-matrix realization of the same Minkowski form see [[han-1997-stokes-minkowski]]. See also [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Lorentzian signature from information]]
- Themes: [[Participatory realism and quantum foundations]], [[Emergent spacetime and holography]]
- Related sources: [[hohn-2016-lorentz-quantum-communication]], [[han-1997-stokes-minkowski]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@article{muller2013threedimensionality,
  author = {M{\"u}ller, Markus P. and Masanes, Lluis},
  title = {Three-dimensionality of space and the quantum bit: an information-theoretic approach},
  journal = {New Journal of Physics},
  volume = {15},
  pages = {053040},
  year = {2013},
  doi = {10.1088/1367-2630/15/5/053040},
  eprint = {1206.0630},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1206.0630}
}
```
