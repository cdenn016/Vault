---
type: paper
title: "Geometry and holonomy of indecomposable cones"
aliases:
  - "Alekseevsky Cortes Leistner 2023 indecomposable cones"
authors:
  - "Alekseevsky, Dmitri V."
  - "Cortés, Vicente"
  - "Leistner, Thomas"
year: 2023
arxiv: "1902.02493"
doi: "10.4171/RMI/1330"
venue: "Revista Matemática Iberoamericana"
url: https://doi.org/10.4171/RMI/1330
tags:
  - cluster/gauge-theory
  - project/multi-agent
  - field/mathematics
created: 2026-12-14
---

# Geometry and holonomy of indecomposable cones

> [!info] Citation
> Dmitri V. Alekseevsky, Vicente Cortés and Thomas Leistner (2023). *Geometry and holonomy of indecomposable cones*. Revista Matemática Iberoamericana 39(3), 1105–1141. doi:10.4171/RMI/1330. arXiv:1902.02493.

> [!info] Record and read depth
> The EMS Press issue page lists the article in Rev. Mat. Iberoam. 39 (2023), no. 3, pp. 1105–1141 (issue published 20 June 2023); the article appeared online in February 2022, and the arXiv journal reference reads "Rev. Mat. Iberoam. (2022)". The volume, issue and pages supplied for this note agree with the issue page. The arXiv v1 abstract (February 2019) describes parallel null $k$-planes for $k=1$ and $k=2$, while the published abstract describes the case $k=1$ only; v2 (September 2021) was not read. Written from the published and v1 abstracts and the arXiv v1 text of Section 1 (Theorems 1.1 to 1.5), Section 2.1 (Eqs. (2.1) to (2.4), Propositions 2.1 and 2.2 with the proof of 2.2) and the opening of Section 2.2. In v1, Proposition 2.2 is introduced without citations; whether later versions attribute it to earlier work was not checked. Sections 3 to 7 were not read.

## TL;DR

The paper studies time-like metric cones $\widehat M=\mathbb R^{>0}\times M$ with $\widehat g=-dr^2+r^2g$ over a semi-Riemannian base $(M,g)$, in the case where the cone is indecomposable, meaning that its holonomy leaves no nondegenerate subspace invariant, so that it admits no local semi-Riemannian product decomposition. Irreducible cone holonomies are read off Berger's list (Theorem 1.1). In the remaining indecomposable case the cone carries a parallel totally null distribution; for a parallel null line the cone is locally a warped product $2dudv+u^2g_0$ over a base of the form $ds^2+e^{2s}g_0$ (Theorem 1.2), and for a Lorentzian $g_0$ the holonomy is $\mathfrak{hol}(g_0)\ltimes\mathbb R^{1,n-1}$ unless a parallel null plane appears (Theorem 1.3), computed from cocycles of indecomposable subalgebras of $\mathfrak{so}(1,n-1)$. The preliminaries contain the local characterization used here: a semi-Riemannian manifold carrying a time-like vector field $\xi$ with $\widehat\nabla\xi=\mathrm{Id}$ for its Levi-Civita connection is locally a time-like cone (Proposition 2.2).

## Problem & setting

Bär's correspondence between Killing spinors on a base and parallel spinors on its cone, together with Gallot's theorem that the cone over a complete Riemannian manifold is flat or irreducible, makes cone holonomy a tool for overdetermined equations on the base. Imaginary Killing spinors on a Riemannian manifold correspond to parallel spinors on the time-like cone (their Eq. (1.1)), and time-like cones over Lorentzian spacetimes arise in the analysis of supersymmetric solutions. In indefinite signature the holonomy representation need not be completely reducible, so irreducibility is replaced by indecomposability. An earlier paper by the same authors generalized Gallot's theorem; this one treats the indecomposable case.

## Method

For the time-like cone (2.1) with Euler field $\xi=r\partial_r$, the Levi-Civita connection of $\widehat g$ reduces to that of $g$ through
$$\widehat\nabla\xi=\mathrm{Id},\qquad\widehat\nabla_XY=\nabla_XY+g(X,Y)\xi,$$
for $X,Y$ tangent to $M$, with $\xi\lrcorner\widehat R=0$ and $\widehat R(X,Y)Z=R(X,Y)Z+g(Y,Z)X-g(X,Z)Y$. Proposition 2.1 follows: the cone is flat exactly when $(M,g)$ has constant curvature $-1$, an Einstein cone is Ricci-flat, and an Einstein base with $\mathrm{Ric}=(1-n)g$ gives a Ricci-flat cone.

Proposition 2.2 is the converse. If $(\widehat M,\widehat g)$ of dimension $n+1$ admits a time-like vector field $\xi$ with $\widehat\nabla\xi=\mathrm{Id}$, then there are local coordinates in which
$$\widehat g=-dr^2+r^2g_{ij}(x^1,\ldots,x^n)dx^idx^j.$$
The proof sets $\widehat g(\xi,\xi)=-r^2$, differentiates to get $\xi^\flat=-d(r^2/2)$, so $\xi$ is a gradient field orthogonal to the level sets of $r$, and uses $\mathcal L_\xi\widehat g=2\widehat g$ (a homothety) to conclude that the level-set components scale as $r^2$.

## Key results

The structure theorems for the base (Theorems 1.2, 1.4 and 1.5 in v1) and the holonomy description for a Lorentzian base (Theorem 1.3) are the main results; only their statements were read. For this vault the result used is Proposition 2.2 with the formulas (2.2) and (2.3) and Proposition 2.1(1): a time-like field whose Levi-Civita derivative is the identity forces the local cone form, and the cone is flat exactly over a base of constant curvature $-1$.

## Relevance to this research

Section 19 of the PIFB2 manuscript obtains a Lorentzian tensor on the base only through a soldering form $e:T\mathcal C\to\mathcal H(W)$ with $\gamma(v,w)=\eta(e(v),e(w))$, where $\eta$ is the determinant form on Hermitian $2\times2$ matrices (`manuscripts/pifb2/19_section.tex`, subsection "From an internal cone to a tensor on the base"; [[dennis-2026-pifb2-refactor-foundations]]). Its exact local example takes the open cone $c^0>|\boldsymbol c|$, the second-moment section $M(c)=c^\mu\sigma_\mu$ and $e=dM$, giving $\gamma=-(dc^0)^2+\sum_a(dc^a)^2$; its nonexact example $e=dt\sigma_0+a(t)\sum_adx^a\sigma_a$ gives $\gamma=-dt^2+a(t)^2\sum_a(dx^a)^2$ with scalar curvature $R=6[\ddot a/a+(\dot a/a)^2]$. Section 18 records that a positive Fisher pullback supplies no negative temporal norm, so the Lorentzian form must come from this separate construction (`manuscripts/pifb2/18_section.tex`).

> [!note] Editorial: the cone characterization and the moment soldering
> A time-like vector field $V$ with $\nabla V=\mathrm{Id}$ for a metric, torsion-free (Levi-Civita) connection forces the local cone form $-dr^2+r^2g$, which bears on soldering a Hermitian moment section to a base. In the manuscript's exact example, the position field $V=c^\mu\partial_\mu$ satisfies $\nabla V=\mathrm{Id}$ for the flat Levi-Civita connection of $\gamma$, is time-like on the forward cone, and has $-\gamma(V,V)=(c^0)^2-|\boldsymbol c|^2=\det M$. The radial coordinate of Proposition 2.2 is therefore $r=(\det M)^{1/2}$, and its level sets are the hyperboloids of constant determinant, of curvature $-1$ as Proposition 2.1(1) requires for a flat cone ([[Hyperbolic geometry]]). In the nonexact example with $a(t)=t$ the metric $-dt^2+t^2\sum_a(dx^a)^2$ is the time-like cone over flat $\mathbb R^3$; Proposition 2.1(1) says this cone is not flat, consistent with the manuscript's $R=6/t^2$. The proposition uses the Levi-Civita connection of the metric being characterized. A soldering whose comparison connection has torsion, or does not preserve $\gamma$, is outside it, since then $\nabla V=\mathrm{Id}$ no longer makes $V^\flat$ closed.

## Cross-links

- Concepts: [[Holonomy]], [[Parallel transport]], [[Hyperbolic geometry]], [[Lorentzian signature from information]], [[Emergent spacetime and holography]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[han-1997-stokes-minkowski]]

## BibTeX

```bibtex
@article{alekseevsky2023indecomposable,
  author        = {Alekseevsky, Dmitri V. and Cort{\'e}s, Vicente and Leistner, Thomas},
  title         = {Geometry and holonomy of indecomposable cones},
  journal       = {Revista Matem{\'a}tica Iberoamericana},
  volume        = {39},
  number        = {3},
  pages         = {1105--1141},
  year          = {2023},
  doi           = {10.4171/RMI/1330},
  eprint        = {1902.02493},
  archivePrefix = {arXiv}
}
```
