---
type: paper
title: "Lorentzian polynomials"
aliases:
  - "Brändén and Huh 2020 Lorentzian polynomials"
  - "branden2020lorentzian"
authors:
  - "Brändén, Petter"
  - "Huh, June"
year: 2020
arxiv: "1902.03719"
doi: "10.4007/annals.2020.192.3.4"
url: https://doi.org/10.4007/annals.2020.192.3.4
venue: "Annals of Mathematics"
tags:
  - cluster/spd-geometry
  - project/multi-agent
  - field/mathematics
created: 2026-12-14
---

# Lorentzian polynomials

> [!info] Citation
> Petter Brändén and June Huh (2020). "Lorentzian polynomials." *Annals of Mathematics* 192(3), 821–891. [doi:10.4007/annals.2020.192.3.4](https://doi.org/10.4007/annals.2020.192.3.4). Preprint arXiv:1902.03719 (math.CO, math.AG, math.PR), first submitted February 2019, eight arXiv versions through July 2024.

> [!abstract] Read depth
> Written from the abstract, the opening of the introduction, and Proposition 2.33 with its full proof, read in the arXiv v3 text; the journal version places Proposition 2.33 on pp. 847–848. The statements of Theorem 2.30 and Corollaries 2.31 and 2.32 were read alongside it. Parts of Section 3 passed through the reader but are not summarized here, and the applications (matroids, M-matrices, the random cluster model) were not read beyond the abstract. Metadata verified against the Annals of Mathematics landing page, the DOI record and MathSciNet MR4172622; no discrepancy with the citation supplied for ingest.

## TL;DR

Brändén and Huh introduce Lorentzian polynomials, a class of homogeneous polynomials with nonnegative coefficients defined by the requirement that every iterated partial derivative down to degree two is a quadratic form with at most one positive eigenvalue, together with an M-convexity condition on the support. The class contains the homogeneous stable polynomials and the volume polynomials of convex bodies and projective varieties. The central analytic statement is that the Hessian of a nonzero Lorentzian polynomial has exactly one positive eigenvalue at every point of the positive orthant, which the authors read as an analog of the Hodge–Riemann relations. They show that for homogeneous polynomials the Lorentzian, strongly log-concave and completely log-concave conditions coincide, characterize matroids and M-convex sets through the Lorentzian property, and apply the theory to Mason's conjecture and to negative dependence in the random cluster model. For this vault the relevant piece is the elementary Proposition 2.33, which converts "one positive Hessian eigenvalue" into concavity of $\log f$ and of $f^{1/d}$ through an exact rank-one identity.

## Problem & setting

Let $\mathrm H^d_n$ be the real homogeneous polynomials of degree $d$ in $n$ variables. The open set $\mathring{\mathrm L}^2_n$ consists of quadratic forms with positive coefficients and Lorentzian signature $(+,-,\dots,-)$; for $d>2$ a polynomial is strictly Lorentzian when all its first partial derivatives are strictly Lorentzian, and Lorentzian polynomials are limits of these. The closed counterpart $\mathrm L^d_n$ requires nonnegative coefficients, M-convex support in the sense of discrete convex analysis, and quadratic derivatives with at most one positive eigenvalue. The introduction states that $\mathrm L^d_n$ is exactly the set of Lorentzian polynomials (Theorem 2.25).

## Method

Proposition 2.33 concerns any homogeneous $f$ of degree $d\ge2$ in $n\ge2$ variables and any point $w\in\mathbb R^n$ with $f(w)>0$; it needs no sign condition on coefficients. It states that the following are equivalent: the Hessian of $f^{1/d}$ is negative semidefinite at $w$; the Hessian of $\log f$ is negative semidefinite at $w$; the Hessian of $f$ has exactly one positive eigenvalue at $w$. With $\mathscr H_1,\mathscr H_2,\mathscr H_3$ the Hessians of $f^{1/d}$, $\log f$ and $f$, the proof rests on the identities
$$
d f^{-1/d}\mathscr H_1=\mathscr H_2+\tfrac1d f^{-2}(\operatorname{grad}f)(\operatorname{grad}f)^{T},
\qquad
\mathscr H_2=f^{-1}\mathscr H_3-f^{-2}(\operatorname{grad}f)(\operatorname{grad}f)^{T}.
$$
Weyl's interlacing inequalities for rank-one positive updates give the forward implications, and Euler's identity $w^{T}\mathscr H_3w=d(d-1)f(w)>0$ guarantees at least one positive eigenvalue of $\mathscr H_3$. The reverse implication perturbs $f$ to $f-\epsilon\sum_iw_i^d$, uses interlacing again together with $\mathscr H_{1,\epsilon}w=0$ from Euler's formula, and lets $\epsilon\to0$. The authors note that the equivalence of the second and third conditions appears in earlier work they cite as [AOVI]; that reference was not opened.

## Key results

As read: Theorem 2.30 (Lorentzian, strongly log-concave and completely log-concave coincide for homogeneous polynomials), Corollary 2.31 (supports of strongly log-concave homogeneous polynomials are M-convex) and Corollary 2.32 (products of strongly log-concave homogeneous polynomials are strongly log-concave). The abstract further reports that the homogenized multivariate Tutte polynomial of a matroid is Lorentzian for $0<q\le1$, which yields the strongest form of Mason's conjecture, and that the multivariate characteristic polynomial of an M-matrix is Lorentzian. All of these are proved results of a peer-reviewed paper; only Proposition 2.33 was checked line by line for this note.

## Relevance to this research

The Lorentz section of the PIFB2 manuscript (`manuscripts/pifb2/19_section.tex`) equips the Hermitian $2\times2$ matrices with the determinant form $\eta(X,Y)=\tfrac12[\operatorname{tr}(XY)-\operatorname{tr}X\operatorname{tr}Y]$, $\eta(X,X)=-\det X$ (`eq:lor-polarization`), proves the $\mathrm{SL}(2,\mathbb C)$ double cover of $\mathrm{SO}^+(1,3)$ in `thm:lor-hermitian-cover`, and opens by stating that the covariant Fisher pullback is positive semidefinite (`eq:lor-fisher-positive`), so that an indefinite form needs a construction of a different type. Proposition 2.33 supplies an exact identity relating the indefinite Hessian of $\det$ to the negative definite Hessian of $\log\det$, which is where the Fisher metric of a Gaussian enters.

> [!note] Editorial: Proposition 2.33 applied to the determinant
> Take $f=\det$ on $\mathcal H(\mathbb C^2)\cong\mathbb R^4$, a real quadratic form ($d=2$) that is positive on the positive definite cone, and evaluate the second identity at $M\succ0$. Then $\mathscr H_3=\operatorname{Hess}\det=-2\eta$, while $\operatorname{Hess}\log\det$ at $M$ is $(X,Y)\mapsto-\operatorname{tr}(M^{-1}XM^{-1}Y)=-g_M(X,Y)$, where $g$ is the Fisher metric of the circular complex Gaussian $\mathcal{CN}(0,M)$. Writing $h=\log\det M$, so that $\operatorname{grad}\det=\det(M)dh$ with $dh(X)=\operatorname{tr}(M^{-1}X)$, the identity becomes
> $$\eta=\tfrac12\det(M)\bigl(g-dh\otimes dh\bigr).$$
> The determinant form is therefore the Fisher metric with one direction subtracted and rescaled by $\tfrac12\det M$. The subtracted direction is $dh$, and $h$ is, up to an additive constant, the differential entropy $\log\det(\pi eM)$ of $\mathcal{CN}(0,M)$. The source states nothing about Fisher metrics, Gaussians, entropy or the constant $\tfrac12$; the substitution and the check at $M=I$ ($\tfrac12[\operatorname{tr}X^2-(\operatorname{tr}X)^2]$ on both sides) are ours. This is consistent with `eq:lor-fisher-positive`: $g$ stays positive definite, and the Lorentzian sign comes from the subtraction, a different construction. The first condition of the proposition, concavity of $\det^{1/2}$ on the positive cone, combined with homogeneity of degree one gives $\det(X+Y)^{1/2}\ge\det X^{1/2}+\det Y^{1/2}$, Minkowski's determinant inequality for $2\times2$ matrices, which in the Pauli coordinates of `eq:lor-determinant` is the reverse triangle inequality for future timelike vectors.

The wider program context is on [[Lorentzian signature from information]] and in the manuscript note [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Lorentzian signature from information]], [[Fisher information metric]], [[Symmetric spaces and the SPD cone]], [[Entropy]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[han-1997-stokes-minkowski]], [[simon-2006-hamilton-lorentz]]

## BibTeX

```bibtex
@article{branden2020lorentzian,
  title         = {Lorentzian polynomials},
  author        = {Br{\"a}nd{\'e}n, Petter and Huh, June},
  journal       = {Annals of Mathematics},
  volume        = {192},
  number        = {3},
  pages         = {821--891},
  year          = {2020},
  doi           = {10.4007/annals.2020.192.3.4},
  eprint        = {1902.03719},
  archivePrefix = {arXiv}
}
```
