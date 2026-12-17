---
type: paper
title: "An operational approach to spacetime symmetries: Lorentz transformations from quantum communication"
aliases:
  - "Höhn and Müller 2016"
  - "Hoehn Mueller 2016 Lorentz from quantum communication"
authors:
  - "Höhn, Philipp A."
  - "Müller, Markus P."
year: 2016
arxiv: 1412.8462
url: https://arxiv.org/abs/1412.8462
doi: "10.1088/1367-2630/18/6/063026"
venue: "New Journal of Physics"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - cluster/gauge-theory
  - project/multi-agent
  - field/physics
  - field/philosophy
created: 2026-12-14
---

# An operational approach to spacetime symmetries: Lorentz transformations from quantum communication

> [!info] Citation
> Höhn, Philipp A. and Müller, Markus P. (2016). *An operational approach to spacetime symmetries: Lorentz transformations from quantum communication*. New Journal of Physics 18, 063026. doi:10.1088/1367-2630/18/6/063026. arXiv:1412.8462 (v1 December 2014, v6 March 2018).

Written from the arXiv abstract page and the v5 full text of Sections 1, 2 (through Definition 2.1), 3.4 to 3.5 (Theorem 3.6 and its concrete realization), and 4 (through Lemma 4.4 and Definition 4.5). The statement of Theorem 4.12 was read only as an excerpt. Bibliographic data checked against the arXiv record, which carries the journal reference and DOI.

## TL;DR

Two observers who have never met ask how much information they must exchange to agree on descriptions of local physics, with quantum theory assumed in each laboratory and no spacetime structure assumed. The relation between their descriptions is defined operationally as the smallest group of translations between "distinguished encodings" that physics lets them achieve. With a qubit whose observables can be measured on many other systems in the same universal devices, that group is O(3) (Theorem 3.6). When measurement outcomes are physical magnitudes rather than labels, universal devices must preserve the order between observables and the zero observable, and the group becomes the orthochronous Lorentz group times a global scale (Theorem 4.12).

## Problem and setting

Alice sends Bob a classical description of a physical system; Bob prepares and returns it. If their encodings differ, Alice must apply the translation T = φ_B ∘ φ_A⁻¹ to her request, and this T is read as the relation between their reference frames (Section 2, Figure 1). A subgroup of translations is "achievable" if each observer can ensure by physical means that she uses an encoding from a common distinguished set, and "minimal" if no smaller achievable subgroup exists (Definition 2.1). The authors state that they derive reference-frame transformations as a first step and do not attempt to derive the spacetime geometry itself.

## Method

Section 3 assumes that many quantum systems share "universally measurable" observables, organized in a universal measurability graph with roots. If the smallest root has Hilbert-space dimension d, the minimal translating group is the group of unitary and antiunitary conjugations PUA(d); for a qubit root this is O(3), with implementable part SO(3), and every system on which all qubit observables are universally measurable carries a projective representation of SO(3) (Theorem 3.6). Stern–Gerlach devices realize the universal spin measurements, and a large coherent spin ensemble can define the direction without presupposing space.

Section 4 drops the idealization that outcomes are bare labels. A Stern–Gerlach deflection depends on the particle's speed, so qubits come in "types" that the same device measures differently. The family of universal devices is constrained by order preservation, M₁(S) ≤ M₂(S) implies M₁(S′) ≤ M₂(S′) (Eq. 4.1), and by a unique zero measurement (Eq. 4.2). Continuous bijective order-preserving maps on Hermitian N×N matrices that fix zero are congruences M ↦ X†MX or X†MᵀX with X invertible (Lemma 4.4, citing results on order automorphisms); without the zero condition a Hermitian translation Y is added. Linearity of the observable structure follows.

## Key results

Theorem 3.6 gives O(3) from a qubit root and reconstructs the fact that many systems carry spin representations of different spin. Theorem 4.12 gives ℝ⁺ × O⁺(3,1) in the extended scenario, with implementable part ℝ⁺ × SO⁺(3,1), and the transformations act as isometries among different finite-dimensional Hilbert spaces. The formalism reproduces the behavior of relativistic Stern–Gerlach devices in a WKB approximation (abstract and Section 4.6, the latter not read here). The authors note that they do not know whether a consistency condition of Lemma 4.2 type would single out the qubit over higher-dimensional roots.

## Relevance to this research

This is the closest published counterpart of the Lorentz construction of the PIFB2 manuscript (`manuscripts/pifb2/19_section.tex`, Theorem `thm:lor-hermitian-cover`; [[dennis-2026-pifb2-refactor-foundations]]). Both obtain ℝ>0 SO⁺(1,3) as the image of GL(2,ℂ) acting by congruence on Hermitian 2×2 matrices, and both read the group as the relation between agents' frames. They differ in their inputs. Höhn and Müller derive the Hermitian structure from quantum theory and a qubit root, and derive the group as the minimal one that observers must negotiate. The manuscript works with classical second moments M = E[zz†] of a complex rank-two message sector, which it declares as a channel hypothesis, and posits the GL(2,ℂ) frame changes. Section 19 cites the classical realizations of [[han-1997-stokes-minkowski]], [[verstraete-2001-local-filtering]] and [[simon-2006-hamilton-lorentz]] but not this paper.

> [!note] Editorial: classical counterpart
> In a linear Gaussian setting the Blackwell order of experiments about a complex two-component parameter is the Loewner order of their Fisher matrices (see [[Statistical experiment comparison and deficiency]]), so the order-automorphism step of Lemma 4.4 applies to agents who agree only on which experiments are more informative, with the uninformative experiment as the zero. Agents who also share a trace normalization are related by congruences with A†A = I, acting as SO(3), the analog of Theorem 3.6. The translations Y that Eq. (4.2) removes correspond to adjoining an independent experiment, which moves the Fisher matrix into its future cone. This correspondence is the maintainer's reading and is not in the paper. Like the paper, it concerns frames on the internal state space and supplies no causal cone on events or propagation law.

See [[Lorentzian signature from information]], [[Quantum reference frames]], [[Emergent spacetime and holography]] and [[Participatory realism and quantum foundations]].

## Cross-links

- Concepts: [[Lorentzian signature from information]], [[Quantum reference frames]], [[Statistical experiment comparison and deficiency]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[han-1997-stokes-minkowski]], [[simon-2006-hamilton-lorentz]], [[verstraete-2001-local-filtering]], [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@article{hoehn2016operational,
  title = {An operational approach to spacetime symmetries: {L}orentz transformations from quantum communication},
  author = {H{\"o}hn, Philipp A. and M{\"u}ller, Markus P.},
  journal = {New Journal of Physics},
  volume = {18},
  number = {6},
  pages = {063026},
  year = {2016},
  doi = {10.1088/1367-2630/18/6/063026},
  eprint = {1412.8462},
  archivePrefix = {arXiv}
}
```
