---
type: paper
title: "What a collective can hold in common: a gauge framework for private representations"
aliases:
  - "Salahshour 2026"
  - "What a collective can hold in common"
authors: [Salahshour M.]
year: 2026
arxiv: 2609.23066
url: https://arxiv.org/abs/2609.23066
tags:
  - cluster/gauge-theory
  - cluster/social-physics/social-influence
  - cluster/multi-agent
  - project/multi-agent
  - project/social-physics
  - field/physics
  - field/biology
  - field/mathematics
created: 2026-12-15
---

# What a collective can hold in common: a gauge framework for private representations

> [!info] Citation
> Mohammad Salahshour (2026). *What a collective can hold in common: a gauge framework for private representations*. arXiv:2609.23066 [physics.soc-ph, physics.bio-ph], v1 submitted 2026-09-19.

Read from the abstract and Sections I to V of v1 (through Theorem 3 and Propositions 8 and 9). Sections VI to X and the Supplemental Material were not read; statements about them below are marked.

## TL;DR

Models of collective behavior usually write every individual's heading, belief or meaning in one experimenter-defined frame. The paper instead gives each individual a private representation space and connects neighbors by pairwise translations (dictionaries) $U_{ij}$, with private relabeling acting as a lattice gauge transformation. For reciprocal unitary translations it reads the known kernel relation of the connection Laplacian as a statement about collectives: the compatible collective patterns are exactly the features left fixed by every loop holonomy. Shared-frame models are the globally flat sector.

## Problem and setting

A finite connected simple graph of $N$ individuals with $E$ edges. Individual $i$ holds a deterministic state $a_i\in V_i\cong\mathbb{C}^d$ (or $\mathbb{R}^d$), with $d$ equal for all individuals. Translations take values in a finite or compact group $G$ through unitary representations $\rho_r$ indexed by encoded feature sectors $r\in\mathcal{R}$ (angular orders $e^{im\theta}$ on $S^1$, centered categorical contrasts under permutations, spherical-harmonic sectors on $S^2$). Translations are assumed unitary and reciprocal, $U_{ji}=U_{ij}^{-1}=U_{ij}^\dagger$ (Eq. 1), and are specified inputs; how they are learned is left open. Interaction weights are fixed, symmetric and positive.

## Method

Private relabeling acts by
$$a_i\mapsto h_ia_i,\qquad U_{ij}\mapsto h_iU_{ij}h_j^{-1}$$
(Eq. 2), and the loop holonomy $H_C$ (ordered product around a closed walk, Eq. 3) transforms by conjugation at the base point (Proposition 1). Dyads under reciprocity carry no round-trip holonomy (Proposition 2), a spanning tree can be gauged to the identity leaving $b_1=E-N+1$ fundamental-loop holonomies (Proposition 3), and $H_C\neq I$ cannot be removed by relabeling (Proposition 4). Flatness is equivalent to node-factorized translations $U_{ij}=h_ih_j^{-1}$.

The connection Laplacian in sector $r$ is
$$(L^r_Ua)_i=\sum_jw_{ij}\bigl(a_i-\rho_r(U_{ij})a_j\bigr),$$
Hermitian and positive semidefinite under reciprocity (Eq. 5). The linear relaxation $\dot a=-\kappa L_Ua$ is used for persistence results.

## Key results

- **Theorem 1 (flat fraction).** For translations drawn independently and uniformly from a finite group $G$, $\Pr[\text{flat}]=|G|^{-b_1}$; the paper calls this a uniform reference probability, not a prediction for learned dictionaries.
- **Theorem 2.** For reciprocal unitary translations with symmetric positive weights, $\ker L^r_U\cong\bigcap_C\operatorname{Fix}(\rho_r(H_C))$, with the slogan "a collective can hold in common exactly what all of its loops leave unchanged". The paper states that this is an established relation and cites [[singer-2012-vector-diffusion-maps]], [[gao-2021-synchronization-geometry]] and [[hansen-ghrist-2021-discourse-sheaves]] for it; its contribution is the reading as a count of shared represented features and the sector-resolved consequences. The sharing projector is the Haar average over the closure of the holonomy group.
- **Propositions 5 to 7.** Non-flat connections can still share features (a $z$-axis survives an $R_z(\pi)$ loop); two loops can jointly erase every shareable vector of a sector though each alone spares one; for sign dictionaries even angular sectors see the ordinary graph Laplacian and odd sectors the signed Laplacian, tying the framework to structural balance.
- **Theorem 3 (functional flatness).** Full sharing in every encoded sector holds iff the holonomy group lies in the blind subgroup $K_\mathcal{R}=\bigcap_r\ker\rho_r$; for angular orders $M$ the blind subgroup is $\mathbb{Z}_{\gcd M}$ (Proposition 8), and for permutations the shared contrast dimension is the number of orbits minus one (Proposition 9). Linear coarse-graining that intertwines the representations can only enlarge the blind subgroup.
- **Later sections (from the abstract, not read).** Exact cycle spectra and persistence under the linear relaxation; a minimum mean-squared-error bound for an isotropic Gaussian source relayed along unrecorded routes with isotropic Gaussian readout noise, whose long-route limit at fixed SNR is fixed by the jointly preserved feature fraction.

## Scope stated by the paper

Remark 1: if reciprocity or unitarity fails, compatible states are the kernel of the directed difference operator $(D_Ua)_e=a_{t(e)}-U_ea_{s(e)}$, as in sheaf theory, and the spectral results are not claimed. Equal dimension $d$ for all individuals is called an idealization, deferred to its Section X. Dictionaries are fixed in time and not learned.

## Relevance to this research

This is the closest third-party paper to the private-frame framing of the gauge-VFE program, and it appeared after the author's public Zenodo records of December 2025 to March 2026 (see [[Public priority record]]). The two differ in substance. Here states are deterministic vectors, the group is compact and translations are unitary and reciprocal, weights are exogenous and symmetric, and the dynamics is a linear heat flow. In the gauge-VFE program the fibers are Gaussian beliefs with SPD covariances, the structure group is noncompact $\mathrm{GL}(K)$, links can be directed, low-rank or non-invertible, coupling weights are KL-softmax routing derived from a free energy, and the link field is a learned or inferred variable. Everything this paper excludes in Remark 1 (nonreciprocal and nonunitary maps, unequal dimensions, learned dictionaries) is where the program works, and the [[Graph synchronization and connection Laplacians|compact-versus-noncompact warning]] on that page applies directly. Its blind-subgroup criterion is the compact analog of the unipotent blind spot of class functions on $\mathrm{GL}(K)$ recorded on [[Holonomy]].

## Cross-links

- Concepts: [[Holonomy]], [[Graph synchronization and connection Laplacians]], [[Cellular sheaves and sheaf Laplacians]], [[Lattice gauge theory]], [[Gauge transformation]]
- Themes: [[Statistical physics of social systems and collective behavior]]
- Related sources: [[singer-2012-vector-diffusion-maps]], [[gao-2021-synchronization-geometry]], [[hansen-ghrist-2021-discourse-sheaves]], [[bandeira-2013-connection-cheeger]]

## BibTeX

```bibtex
@misc{salahshour2026collective,
  author        = {Salahshour, Mohammad},
  title         = {What a collective can hold in common: a gauge framework for private representations},
  year          = {2026},
  eprint        = {2609.23066},
  archivePrefix = {arXiv},
  primaryClass  = {physics.soc-ph}
}
```
