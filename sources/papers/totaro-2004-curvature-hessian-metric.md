---
type: paper
title: "The curvature of a Hessian metric"
aliases:
  - "Totaro 2004 curvature of a Hessian metric"
  - "totaro2004curvature"
authors:
  - "Totaro, Burt"
year: 2004
arxiv: "math/0401381"
doi: "10.1142/S0129167X04002338"
url: https://doi.org/10.1142/S0129167X04002338
venue: "International Journal of Mathematics"
tags:
  - cluster/spd-geometry
  - cluster/info-geometry
  - project/multi-agent
  - field/mathematics
created: 2026-12-14
---

# The curvature of a Hessian metric

> [!info] Citation
> Burt Totaro (2004). "The curvature of a Hessian metric." *International Journal of Mathematics* 15(4), 369–391. [doi:10.1142/S0129167X04002338](https://doi.org/10.1142/S0129167X04002338). Preprint arXiv:math/0401381 (math.DG, math.AG), v1 January 2004, v2 February 2004.

> [!abstract] Read depth
> Written from the journal abstract and, in the arXiv v2 text, the introduction, Section 1 (conventions), all of Section 2 (curvature of Hessian metrics, Lemma 2.1, Corollaries 2.2 and 2.3, Lemma 2.4 and the Example on symmetric cones) and the statement of Theorem 3.1. Sections 4 to 9 (the quartic and cubic examples, Theorems 8.1 and 9.1) are known from the introduction only. The journal was not named in the citation supplied for ingest; it was verified as International Journal of Mathematics 15(4) from the World Scientific record, the author's publication list and MathSciNet MR2069684.

## TL;DR

Totaro studies the pseudo-Riemannian Hessian metric $g=-\frac{1}{d(d-1)}\partial^2f$ of a homogeneous polynomial $f$ of degree $d\ge2$ on a cone where $f>0$, and its restriction to the hypersurface $M=\{f=1\}$, which is Wilson's "Hodge metric" on Kähler moduli and, up to a constant, the centroaffine metric of $M$. The metric on the whole cone is a warped product over $M$ (Lemma 2.1), so the Hessian metric is flat exactly when $M$ has constant curvature $-d^2/4$ (Corollary 2.3). Using this, the paper answers questions of Wilson: there are forms (a quartic on $\mathbb R^3$, a cubic on $\mathbb R^4$) for which $M$ has a positively curved 2-plane at every point, a sum of binary forms gives constant curvature $-d^2/4$, and ternary forms of degree at most four with that constant curvature lie in the closure of the forms $\alpha(x,y)+\beta(z)$, with Dubrovin's Maschke sextic as a known exception in degree six. The constant-curvature problem is tied to the WDVV equations and to the Clebsch covariant of classical invariant theory.

## Problem & setting

A Hessian metric is $g_{ij}=\partial^2f/\partial x_i\partial x_j$ on a domain in $\mathbb R^n$. Totaro works with the normalization $-\frac{1}{d(d-1)}\partial^2f$ to match Wilson, on a cone $U$ on which a degree-$d$ form $f$ is positive. The motivating question is Wilson's conjecture that the Kähler moduli space has nonpositive sectional curvature, which would constrain which forms can occur as intersection forms; the Hodge index theorem alone allows Lorentzian Hessians.

## Method

The curvature of a Hessian metric involves only third derivatives, $\Gamma_{ijk}=f_{ijk}/2$ and $R_{ijkl}=-\tfrac14\sum g^{pq}(f_{jlp}f_{ikq}-f_{ilp}f_{jkq})$. Lemma 2.1 uses Euler's identity to show that $\varphi(t,x)=t^{2/d}x$ is an isometry from the warped product $(4/d^2)\bigl((-1)\mathbb R_{>0}\times_t(d^2/4)M\bigr)$ onto $U$: the radial direction is orthogonal to the level sets, has squared length $-f$, and the metric scales homogeneously. Corollary 2.2 then gives $K_U(cP)=c^{-d}(K_M(P)+d^2/4)$ by O'Neill's warped-product formula. Lemma 2.4, credited to Loftin (Theorem 1 there), treats the logarithmic potential: if $M$ carries the restriction of $-\partial^2f$, then $\alpha(t,x)=e^{t/\sqrt d}x$ is an isometry from the Riemannian product $\mathbb R\times M$ onto $U$ with the Hessian metric $-\partial^2\log f$.

## Key results

The Example after Lemma 2.4 records the symmetric cones. For a Lorentzian quadratic form $x_1^2-x_2^2-\dots-x_n^2$ on $\{f>0,x_1>0\}$, $M$ is hyperbolic space of dimension $n-1$. For the determinant on positive definite real symmetric, complex Hermitian or quaternionic Hermitian $n\times n$ matrices, and on $3\times3$ octonionic Hermitian matrices, $M$ is the Riemannian symmetric space $\mathrm{SL}(n,\mathbb R)/\mathrm{SO}(n)$, $\mathrm{SL}(n,\mathbb C)/\mathrm{SU}(n)$, $\mathrm{SL}(n,\mathbb H)/\mathrm{Sp}(n)$ or $E_6/F_4$. Theorem 3.1 expresses the sectional curvature for a ternary form of any degree $d>2$ through its Hessian determinant and Clebsch covariant. The constant-curvature classification results (Theorems 8.1 and 9.1) and the positive-curvature examples (Lemmas 4.1 and 5.1) were not read beyond the introduction.

## Relevance to this research

The PIFB2 Lorentz section (`manuscripts/pifb2/19_section.tex`) builds Lorentz geometry from the determinant of Hermitian $2\times2$ matrices, with $\det X=(x^0)^2-|\boldsymbol x|^2$ in Pauli coordinates (`eq:lor-determinant`), the form $\eta(X,X)=-\det X$ (`eq:lor-polarization`) and the $\mathrm{SL}(2,\mathbb C)$ and $\mathrm{GL}(2,\mathbb C)$ actions of `thm:lor-hermitian-cover`. Totaro's Section 2 gives the global geometry of exactly this cone and, through Lemma 2.4, of the Fisher metric on it.

> [!note] Editorial: the determinant cone as a cone over hyperbolic space
> For $f=\det$ on $\mathcal H(\mathbb C^2)$ we have $d=2$, and Totaro's metric $-\tfrac12\partial^2\det$ equals the manuscript's $\eta$ with the same sign, since $\operatorname{Hess}\det=-2\eta$. In Pauli coordinates $\det$ is a Lorentzian quadratic form in four variables, so the first case of Totaro's Example applies, and the second case with $n=2$ names the same space, $\mathrm{SL}(2,\mathbb C)/\mathrm{SU}(2)$, hyperbolic 3-space. Lemma 2.1 with $d=2$ has unit scale factors: writing $X=\tau x$ with $\tau=(\det X)^{1/2}$ and $\det x=1$,
> $$\eta=-d\tau^2+\tau^2g_M,$$
> where $g_M$ is $\eta$ restricted to the unit hyperboloid. Since $\eta$ has constant coefficients it is flat, and Corollary 2.3 then gives $g_M$ constant curvature $-1$. The forward cone of the determinant form is therefore the cone over hyperbolic 3-space, the hyperboloid model of the future cone of Minkowski space, with the radial direction timelike in the manuscript's mostly-plus convention.

> [!note] Editorial: the Fisher metric on the same cone
> On positive definite $M$, $-\partial^2\log\det$ is $\operatorname{tr}(M^{-1}XM^{-1}Y)$, the Fisher metric $g$ of the circular complex Gaussian $\mathcal{CN}(0,M)$; the source does not name it. Lemma 2.4 with $d=2$ makes $g$ the Riemannian product of a line with the same unit hyperboloid carrying $-\partial^2\det=2\eta$. Our own computation in the variables above, with $h=\log\det X=2\log\tau$, gives $g=\tfrac12dh^2+2g_M$, and hence $\eta=\tfrac12\det(X)(g-dh\otimes dh)$, the identity obtained from Proposition 2.33 of Brändén and Huh. Both forms are assembled from one hyperbolic factor: the Fisher metric is a product (positive, as `eq:lor-fisher-positive` requires), the determinant form a cone with a timelike radius, and the signature difference sits entirely in how the radial direction $\log\det$ is attached.

See [[Lorentzian signature from information]] for how this enters the program, and [[dennis-2026-pifb2-refactor-foundations]] for the manuscript snapshot.

## Cross-links

- Concepts: [[Hyperbolic geometry]], [[Symmetric spaces and the SPD cone]], [[Fisher information metric]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[han-1997-stokes-minkowski]], [[simon-2006-hamilton-lorentz]]

## BibTeX

```bibtex
@article{totaro2004curvature,
  title         = {The curvature of a {H}essian metric},
  author        = {Totaro, Burt},
  journal       = {International Journal of Mathematics},
  volume        = {15},
  number        = {4},
  pages         = {369--391},
  year          = {2004},
  doi           = {10.1142/S0129167X04002338},
  eprint        = {math/0401381},
  archivePrefix = {arXiv}
}
```
