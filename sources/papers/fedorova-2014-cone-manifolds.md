---
type: paper
title: "Degree of mobility for metrics of Lorentzian signature and parallel (0,2)-tensor fields on cone manifolds"
aliases:
  - "Fedorova Matveev 2014 degree of mobility and cone manifolds"
authors:
  - "Fedorova, Aleksandra"
  - "Matveev, Vladimir S."
year: 2014
arxiv: "1212.5807"
doi: "10.1112/plms/pdt054"
venue: "Proceedings of the London Mathematical Society"
url: https://doi.org/10.1112/plms/pdt054
tags:
  - cluster/gauge-theory
  - project/multi-agent
  - field/mathematics
  - field/physics
created: 2026-12-14
---

# Degree of mobility for metrics of Lorentzian signature and parallel (0,2)-tensor fields on cone manifolds

> [!info] Citation
> Aleksandra Fedorova and Vladimir S. Matveev (2014). *Degree of mobility for metrics of Lorentzian signature and parallel (0,2)-tensor fields on cone manifolds*. Proceedings of the London Mathematical Society 108(5), 1277–1312. doi:10.1112/plms/pdt054. arXiv:1212.5807.

> [!info] Record and read depth
> The metadata supplied for this note gave only the authors and the arXiv number. The Crossref record gives Proc. London Math. Soc. 108(5), 1277–1312, published online 21 October 2013 and in print in May 2014; the arXiv journal reference reads "Proceedings of the LMS 108(2014) 1277-1312". This note uses the volume year 2014. The arXiv record (v1, 23 December 2012, math.DG with cross-lists in math-ph and math.AP) writes "lorentzian" in lower case; Crossref capitalizes it. Written from the arXiv v1 text: abstract, Section 1.1 (Theorems 1 and 2), the part of Section 1 stating Theorems 5 and 6, Sections 2.1 to 2.5 (the Sinjukov equation, the extended system, Lemma 1, Lemma 2 with its proof, Remarks 1 and 2, Lemmas 3 and 4) and the opening of Section 2.6. Sections 3 to 6 were not read.

## TL;DR

The degree of mobility $D(g)$ of a pseudo-Riemannian metric is the dimension of the space of metrics that share its unparametrized geodesics. Fedorova and Matveev determine every value $D(g)$ can take on a simply connected manifold of dimension $n\geq3$ with Lorentzian or Riemannian signature and nonconstant curvature, under the assumption that some geodesically equivalent metric is not affinely equivalent: $D(g)=k(k+1)/2+\ell$ with $0\le k\le n-2$ and $1\le\ell\le\lfloor(n-k+1)/3\rfloor$ (Theorem 1), and every such value is realized by a Lorentzian metric on $\mathbb R^n$ (Theorem 2). The proof reduces the problem to parallel symmetric $(0,2)$-tensor fields on the metric cone over the manifold, and the new technical result describes those fields on cones of signature $(n-1,2)$. Along the way, Lemma 2 characterizes cones locally: a pseudo-Riemannian manifold is locally a cone exactly when it carries a positive function $v$ with $v_{,ij}=\hat g_{ij}$ and $v_{,i}v^{,i}=2v$, whose gradient is the cone vector field.

## Problem & setting

Two connections have the same unparametrized geodesics exactly when their difference is a pure trace (Levi-Civita), and for Levi-Civita connections of metrics $g,\bar g$ this becomes a linear system for $a_{ij}=e^{2\phi}\bar g^{pq}g_{pi}g_{qj}$ and $\lambda_i$,
$$a_{ij,k}=\lambda_ig_{jk}+\lambda_jg_{ik},$$
whose solution space has dimension $D(g)$ (their Eq. (10)). When $D(g)\ge3$, Theorem 7 (quoted from earlier work) extends it to a closed system with a constant $B$; after reducing $B\ne0$ to $B=-1$, solutions correspond to parallel symmetric $(0,2)$-tensors on the cone. The metric cone over $(M,g)$ is $\mathbb R_{>0}\times M$ with $\hat g=dr^2+r^2g(x)$ (their Eq. (18)), where $g$ may have any signature.

## Method

Lemma 1 (folklore) gives the Christoffel symbols of the cone in cone coordinates: $\widehat\Gamma^i_{j0}=\delta^i_j/r$, $\widehat\Gamma^0_{jk}=-rg_{jk}$, $\widehat\Gamma^i_{jk}=\Gamma^i_{jk}$, and the remaining ones vanish. Lemma 2 states that $(\widehat M,\hat g)$ is locally isometric to a cone if and only if every point has a neighborhood carrying a positive function $v$ with
$$v_{,ij}=\hat g_{ij},\qquad v_{,i}v_{,}{}^{i}=2v,$$
commas denoting Levi-Civita covariant derivatives. For the direct implication $v=\tfrac12r^2$. For the converse, $r=\sqrt{2v}$ has unit gradient, the integral curves of that gradient through a level set give coordinates $(r,x)$, and the identity $\partial_r\hat g_{ij}=(2/r)(\hat g_{ij}-r_{,i}r_{,j})$ integrates to $\hat g_{ij}=r^2g_{ij}(x)$ on the level-set directions. Remark 1 adds that a negative solution $v$ makes $-\hat g$ locally a cone. Remark 2 shows that the first equation implies the second after adding a constant to $v$, and that a one-form $v_i$ with $v_{i,j}=g_{ij}$ is closed, hence locally a gradient. The gradient of $v$ is called the cone vector field (Section 2.5). Lemma 3 shows that a surface admitting such a one-form is flat, and Lemma 4 that the cone vector field is nowhere proportional to a nonzero parallel field at points of nonzero curvature.

## Key results

Theorems 1 and 2 settle the possible degrees of mobility for simply connected Lorentzian manifolds of nonconstant curvature; the Riemannian version was known. Theorems 5 and 6 describe and count the parallel symmetric $(0,2)$-tensor fields on cones of signature $(0,n+1)$, $(1,n)$ and $(n-1,2)$, the last case being new and requiring the cone assumption. For this vault the result used is Lemma 2 with Remarks 1 and 2: in any signature, a vector field $V$ with $\nabla V=\mathrm{Id}$ for the Levi-Civita connection is locally the gradient of a potential $v$, and $V$ space-like or time-like makes the metric, up to an overall sign, locally a cone.

## Relevance to this research

Section 19 of the PIFB2 manuscript requires a soldering form $e:T\mathcal C\to\mathcal H(W)$ to turn the determinant form $\eta$ on Hermitian $2\times2$ matrices into a Lorentzian tensor $\gamma=\eta(e,e)$ on the base, and its exact example is the open cone $c^0>|\boldsymbol c|$ with $M(c)=c^\mu\sigma_\mu$ and $e=dM$ (`manuscripts/pifb2/19_section.tex`, subsection "From an internal cone to a tensor on the base"; [[dennis-2026-pifb2-refactor-foundations]]). The manuscript also states that the determinant construction gives no causal update by itself, and that a soldering established pointwise must still be established globally.

> [!note] Editorial: the cone potential of the determinant
> A time-like vector field $V$ with $\nabla V=\mathrm{Id}$ for a metric, torsion-free connection forces the local cone form $-dr^2+r^2g$, which bears on soldering a Hermitian moment section to a base. In the manuscript's exact example the potential of Lemma 2 is $v=\tfrac12\gamma(c,c)=-\tfrac12\det M$: it satisfies $v_{,\mu\nu}=\gamma_{\mu\nu}$ and $v_{,\mu}v^{,\mu}=2v$, and it is negative on the forward cone, so by Remark 1 the metric $-\gamma$ is locally a cone and $\gamma=-dr^2+r^2h$ with $r^2=\det M$. The determinant that defines the Lorentz form is therefore, up to the factor $-\tfrac12$, the cone potential of its own flat metric. Remark 2 is where torsion-freeness enters. For a metric connection with torsion $T$ and $\nabla V=\mathrm{Id}$, one has $dV^\flat(X,Y)=\gamma(V,T(X,Y))$, so $V^\flat$ need not be closed and Lemma 2 does not apply; a soldering whose transport has torsion is outside these sources.

## Cross-links

- Concepts: [[Holonomy]], [[Parallel transport]], [[Hyperbolic geometry]], [[Lorentzian signature from information]], [[Emergent spacetime and holography]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[han-1997-stokes-minkowski]]

## BibTeX

```bibtex
@article{fedorova2014degree,
  author        = {Fedorova, Aleksandra and Matveev, Vladimir S.},
  title         = {Degree of mobility for metrics of {L}orentzian signature and parallel (0,2)-tensor fields on cone manifolds},
  journal       = {Proceedings of the London Mathematical Society},
  volume        = {108},
  number        = {5},
  pages         = {1277--1312},
  year          = {2014},
  doi           = {10.1112/plms/pdt054},
  eprint        = {1212.5807},
  archivePrefix = {arXiv}
}
```
