---
type: paper
title: "Double cones are intervals"
aliases:
  - "Sunder 2010 double cones are intervals"
  - "sunder2010double"
authors:
  - "Sunder, V. S."
year: 2010
arxiv: null
doi: "10.1007/978-3-0346-0347-8_20"
url: https://doi.org/10.1007/978-3-0346-0347-8_20
venue: "A Glimpse at Hilbert Space Operators: Paul R. Halmos in Memoriam (Operator Theory: Advances and Applications 207)"
tags:
  - cluster/spd-geometry
  - project/multi-agent
  - field/mathematics
  - field/physics
created: 2026-12-14
---

# Double cones are intervals

> [!info] Citation
> V. S. Sunder (2010). "Double cones are intervals." In S. Axler, P. Rosenthal and D. Sarason (eds.), *A Glimpse at Hilbert Space Operators: Paul R. Halmos in Memoriam*, Operator Theory: Advances and Applications 207, pp. 359–362. Birkhäuser (Springer Basel). [doi:10.1007/978-3-0346-0347-8_20](https://doi.org/10.1007/978-3-0346-0347-8_20). Author's version dated 28 March 2010: [imsc.res.in/~sunder/lcint.pdf](https://www.imsc.res.in/~sunder/lcint.pdf).

> [!abstract] Read depth
> Written from the full text of the author's version hosted at the Institute of Mathematical Sciences (five pages: abstract, Sections 1 to 3, references). The published chapter was not opened; its venue, page range and DOI come from the Springer record, the author's homepage and CV, and the volume's table of contents. The citation supplied for ingest gave only the year and host; the note was published, as a book chapter in the Halmos memorial volume.

## TL;DR

Sunder points out that in the $2\times2$ Hermitian matrix model of four-dimensional Minkowski space the causal double cones are exactly the open order intervals of the Loewner order: $D(X,Y)=\{Z:X<Z<Y\}$, where $A<C$ means that $C-A$ is positive definite. The proof rests on one remark, that the forward light cone at the origin maps onto the positive definite matrices. Two known facts then follow by matrix arguments: the double cones form a base for the topology, and each double cone equals its causal double complement. The author describes most of the background as "probably 'old hat'"; the contribution is the short matrix proof.

## Problem & setting

Minkowski space is $\mathbb R^4$ with $q(x)=x_0^2-x_1^2-x_2^2-x_3^2$. The real-linear isomorphism $\phi(x)=\sum_{i=0}^3x_i\sigma_i$ onto the real Hilbert space $H_2$ of $2\times2$ complex Hermitian matrices, with $\sigma_0=I$ and the Pauli matrices, satisfies $q(x)=\det X$ and $x_0=\operatorname{tr}X$, where $\operatorname{tr}$ here is the normalized trace $\tfrac12\operatorname{Tr}$; $\phi$ is unitary for the normalized Hilbert–Schmidt inner product. Light cones are $C^{\pm}(x)=\{y:\pm(y_0-x_0)>0\text{ and }q(y-x)>0\}$ and a double cone is $D(x,y)=C^+(x)\cap C^-(y)$.

## Method

Remark 2.1: $\phi(C^+(0))=P$, the positive definite matrices, because the two real eigenvalues of $X$ have mean $\operatorname{tr}X$ (normalized) and product $\det X$, so both are positive exactly when $\operatorname{tr}X>0$ and $\det X>0$. Consequently $C^+(X)=X+P$, $C^-(Y)=Y-P$ and $D(X,Y)=(X,Y)$, and relative compactness of double cones follows at once. Proposition 3.1 shows that the intervals $(Z-\epsilon I,Z+\epsilon I)$ give a base of the topology. Proposition 3.2 shows $(X,Y)^{\perp\perp}=(X,Y)$ for the causal complement $O^\perp=\{Z:\det(Z-W)<0\text{ for all }W\in O\}$, using the $2\times2$ fact that a Hermitian matrix has negative determinant exactly when its quadratic form takes both signs on unit vectors, a characterization of $(X,Y)^\perp$ by two unit vectors, and a rank-one construction $Z=W+N|v_2\rangle\langle v_2|$.

## Key results

Double cones coincide with Loewner order intervals (with the strict order, so the endpoint differences are invertible), they form a base for the topology, and they are causally complete. The paper is a short note in an expository memorial volume; the physical background is referred to Baumgaertel's lectures on operator-algebraic methods in quantum field theory.

## Relevance to this research

The PIFB2 Lorentz section (`manuscripts/pifb2/19_section.tex`) uses the same Pauli-coordinate model (`eq:lor-hermitian-coordinates`, `eq:lor-determinant`), and the proof of `thm:lor-hermitian-cover` states that $X\succ0$ is exactly the future timelike cone $x^0>|\boldsymbol x|$; Sunder's Remark 2.1 is the same fact, with an independent proof and its order-theoretic consequences. Conventions differ: Sunder's quadratic form is $q=\det$ (mostly minus) while the manuscript's is $\eta(X,X)=-\det X$ (mostly plus), and Sunder's $\operatorname{tr}$ is the normalized trace.

> [!note] Editorial: causal order as information order
> Under this identification the positive cone of Hermitian $2\times2$ matrices is the future cone and the Loewner order is the chronological order. Congruence by $\mathrm{GL}(2,\mathbb C)$, the conformal Lorentz action of `eq:lor-gl-conformal`, preserves the order, so the causal structure is frame-independent in the manuscript's sense. For the moment matrices $M=\mathbb E[zz^\dagger]$ of `eq:lor-classical-moment`, $M'-M\succ0$ places $M'$ in the chronological future of $M$. For real linear normal experiments with known covariance the Blackwell order is the Loewner order of Fisher information matrices (see [[Statistical experiment comparison and deficiency]]); for two real parameters those matrices are real symmetric $2\times2$, the slice of this model with no $\sigma_2$ component, and the Blackwell order there is the causal order of $2+1$ Minkowski space. The complex circular case with Hermitian Fisher matrices is not covered by the statistical sources found, and Sunder states nothing about statistics.

See also [[Lorentzian signature from information]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Lorentzian signature from information]], [[Symmetric spaces and the SPD cone]], [[Statistical experiment comparison and deficiency]], [[Fisher information metric]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[han-1997-stokes-minkowski]], [[simon-2006-hamilton-lorentz]]

## BibTeX

```bibtex
@incollection{sunder2010double,
  title     = {Double cones are intervals},
  author    = {Sunder, V. S.},
  booktitle = {A Glimpse at Hilbert Space Operators: Paul R. Halmos in Memoriam},
  editor    = {Axler, Sheldon and Rosenthal, Peter and Sarason, Donald},
  series    = {Operator Theory: Advances and Applications},
  volume    = {207},
  pages     = {359--362},
  publisher = {Birkh{\"a}user},
  address   = {Basel},
  year      = {2010},
  doi       = {10.1007/978-3-0346-0347-8_20}
}
```
