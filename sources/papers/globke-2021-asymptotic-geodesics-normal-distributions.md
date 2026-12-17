---
type: paper
title: "Information geometry and asymptotic geodesics on the space of normal distributions"
aliases:
  - "Globke and Quiroga-Barranco 2021 normal distributions"
  - "globke2021information"
  - "globke-2021-geometry-normal-distributions"
authors:
  - "Globke, Wolfgang"
  - "Quiroga-Barranco, Raúl"
year: 2021
arxiv: "1904.12921"
doi: "10.1007/s41884-021-00049-3"
url: https://doi.org/10.1007/s41884-021-00049-3
venue: "Information Geometry"
tags:
  - cluster/info-geometry
  - cluster/spd-geometry
  - project/multi-agent
  - field/mathematics
  - field/statistics
created: 2026-12-14
---

# Information geometry and asymptotic geodesics on the space of normal distributions

> [!info] Citation
> Wolfgang Globke and Raúl Quiroga-Barranco (2021). "Information geometry and asymptotic geodesics on the space of normal distributions." *Information Geometry* 4(1), 131–153 (published online 25 June 2021). [doi:10.1007/s41884-021-00049-3](https://doi.org/10.1007/s41884-021-00049-3). Preprint arXiv:1904.12921 (cs.IT, math.DG, math.IT), April 2019.

> [!abstract] Read depth
> Written from the abstract, Sections 1 and 2 (Fisher metric and dual connections, exponential families with Theorems 2.1 and 2.2, normal distributions with their affine coordinates and potentials), and Section 3 from Eq. (3.1) through Proposition 3.5, in the text served at the DOI record. Section 4 and the proofs of Theorems A and B are known from the introduction only. Volume, issue and pages were verified from the University of Vienna repository record and the second author's publication list. The slug keyword was changed from the provisional "geometry-normal-distributions" to match the verified title; the provisional slug is kept as an alias.

## TL;DR

The family $\mathcal N$ of $n$-variate normal laws is the manifold $\mathrm{Pos}(n,\mathbb R)\times\mathbb R^n$ of covariance and mean. With the Fisher metric it is a Riemannian homogeneous space, diffeomorphic but not isometric to the symmetric space $\mathrm{Pos}_1(n+1,\mathbb R)=\mathrm{SL}(n+1,\mathbb R)/\mathrm{SO}(n+1)$, whose Killing metric Lovrić, Min-Oo and Ruh proposed as an easier substitute. The authors survey the Fisher geometry (Theorem A: $\mathcal N$ is a bundle over $\mathrm{Pos}(n,\mathbb R)$ with fiber $\mathbb R^n$ and two pointwise orthogonal foliations) and compare the two metrics. On the leaves of fixed mean the Levi-Civita connections of the Fisher and Killing metrics are affinely equivalent, so their unparametrized geodesics coincide, and Killing geodesics orthogonal to such a leaf are asymptotically Fisher geodesics (Theorem B). The conclusion is that the Killing metric approximates the Fisher metric well for long distances along these geodesic classes.

## Problem & setting

Following Amari and Nagaoka, Section 2 defines the Fisher metric $g_{ij}=-\int p\partial_i\partial_j\log p dx$ (Eq. 2.1), the exponential and mixture connections $\nabla^{(e)},\nabla^{(m)}$ dual with respect to $g$ (Eq. 2.2), and their average, the Levi-Civita connection. Theorem 2.1: on an exponential family both $\nabla^{(e)}$ and $\nabla^{(m)}$ are flat and torsion-free; the natural parameters $\theta$ are $\nabla^{(e)}$-affine, the Legendre-dual expectation parameters are $\nabla^{(m)}$-affine, and $g$ is the Hessian of the log-partition function $\psi$ (Eq. 2.4). Theorem 2.2: a submanifold is $\nabla^{(e)}$-totally geodesic exactly when it is itself an exponential family. For normal laws (Sec. 2.3) the $\nabla^{(m)}$-affine coordinates are $(\Xi,\xi)=(\Sigma+\mu\mu^{\top},\mu)$ and the $\nabla^{(e)}$-affine coordinates are $(\Theta,\theta)=(-\tfrac12\Sigma^{-1},\Sigma^{-1}\mu)$, with $\psi$ written in each chart.

## Method

Section 3.1 states, after Skovgaard, the Fisher metric in $(\Sigma,\mu)$ coordinates,
$$
g_{(\Sigma,\mu)}\bigl((X,v),(Y,w)\bigr)=v^{\top}\Sigma^{-1}w+\tfrac12\operatorname{tr}(\Sigma^{-1}X\Sigma^{-1}Y),
$$
its Levi-Civita connection (Eq. 3.2) and curvature (Eq. 3.3). Proposition 3.1 shows the fixed-mean leaves are totally geodesic; Proposition 3.2 shows the fixed-covariance leaves are parallel but not totally geodesic, so $\mathcal N$ is not a Riemannian product although the foliations are orthogonal. Lemma 3.3: the affine group acts transitively and isometrically by $(A,b)\cdot(\Sigma,\mu)=(A\Sigma A^{\top},A\mu+b)$, with the lower-triangular group semidirect $\mathbb R^n$ acting simply transitively. Proposition 3.5 identifies a fixed-mean leaf with the product of symmetric spaces $\mathbb R\times\mathrm{Pos}_1(n,\mathbb R)$, the second factor carrying $\tfrac12\operatorname{tr}(\Sigma^{-1}X\Sigma^{-1}Y)$, through a $\mathrm{GL}(n,\mathbb R)$-equivariant map built from $\log\det\Sigma$ and a unimodular rescaling of $\Sigma$.

## Key results

Theorem A (bundle structure and orthogonal foliations) and Theorem B (asymptotic agreement of Killing and Fisher geodesics orthogonal to a fixed-mean leaf) as stated in the introduction; the affine equivalence of the two Levi-Civita connections on the fixed-mean leaves. The authors present their comparison as justification for the Killing approximation on two classes of geodesics, not as an exhaustive comparison.

## Relevance to this research

The PIFB2 manuscript uses the real Gaussian Fisher metric in exactly the normalization of Eq. (3.1): its covariant pullback for a Gaussian marginal (`eq:gaussian_base_fisher` in `manuscripts/pifb2/18_section.tex`) is $(D\mu)^{\top}\Sigma^{-1}D\mu+\tfrac12\operatorname{tr}(\Sigma^{-1}D\Sigma\Sigma^{-1}D\Sigma)$, Eq. (3.1) with covariant derivatives in place of coordinate differentials. The Lorentz section (`19_section.tex`) works instead with circular complex moments $M=\mathbb E[zz^\dagger]$ (`eq:lor-classical-moment`), whose Fisher metric $\operatorname{tr}(M^{-1}XM^{-1}Y)$ carries no factor $\tfrac12$; the two normalizations should not be mixed when constants such as the $\tfrac12$ in `eq:lor-polarization` are compared.

> [!note] Editorial: determinant forms and the dual flat connections
> On centered laws Section 2.3 makes $\Sigma$ a $\nabla^{(m)}$-affine coordinate and $\Sigma^{-1}$ (up to the factor $-\tfrac12$) a $\nabla^{(e)}$-affine coordinate. Any constant nondegenerate bilinear form in an affine chart is parallel for that chart's flat connection. For $2\times2$ matrices the polarization of $\det$ is such a form: of signature $(1,2)$ on real symmetric matrices, and of signature $(1,3)$, the manuscript's $\eta$, on Hermitian matrices. So $\eta$ written in the mixture chart is a flat Lorentzian metric with Levi-Civita connection $\nabla^{(m)}$, and the determinant form written in the exponential chart is a flat Lorentzian metric with Levi-Civita connection $\nabla^{(e)}$. Pulled back to the mixture chart through $d(M^{-1})=-M^{-1}dMM^{-1}$, the latter is $(\det M)^{-2}\eta$ up to a constant, by `eq:lor-gl-conformal` with $A=M^{-1}$. The source treats real normal laws only and states none of this; the complex circular case and the conformal relation are ours.

See [[Lorentzian signature from information]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Exponential family]], [[Symmetric spaces and the SPD cone]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[amari-2000-methods-information-geometry]]

## BibTeX

```bibtex
@article{globke2021information,
  title         = {Information geometry and asymptotic geodesics on the space of normal distributions},
  author        = {Globke, Wolfgang and Quiroga-Barranco, Ra{\'u}l},
  journal       = {Information Geometry},
  volume        = {4},
  number        = {1},
  pages         = {131--153},
  year          = {2021},
  doi           = {10.1007/s41884-021-00049-3},
  eprint        = {1904.12921},
  archivePrefix = {arXiv}
}
```
