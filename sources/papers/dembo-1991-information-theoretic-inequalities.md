---
type: paper
title: "Information theoretic inequalities"
aliases:
  - "Dembo, Cover and Thomas 1991 information theoretic inequalities"
  - "dembo1991information"
authors:
  - "Dembo, Amir"
  - "Cover, Thomas M."
  - "Thomas, Joy A."
year: 1991
arxiv: null
doi: "10.1109/18.104312"
url: https://doi.org/10.1109/18.104312
venue: "IEEE Transactions on Information Theory"
tags:
  - cluster/info-geometry
  - cluster/spd-geometry
  - project/multi-agent
  - field/statistics
  - field/mathematics
created: 2026-12-14
---

# Information theoretic inequalities

> [!info] Citation
> Amir Dembo, Thomas M. Cover and Joy A. Thomas (1991). "Information theoretic inequalities." *IEEE Transactions on Information Theory* 37(6), 1501–1518, November 1991 (invited paper). [doi:10.1109/18.104312](https://doi.org/10.1109/18.104312).

> [!abstract] Read depth
> Written from the abstract (IEEE and ACM records), and from the authors' scanned PDF of the published paper: Section I (preface), Section II-A (basic inequalities, including the Gaussian maximum-entropy Lemma 5), a pass through Sections II-B and II-C (Theorems 1 to 3 on subset entropies), and Section III up to and including Theorem 5 (Minkowski) and the remark after it. Sections III-B to V were not read. Metadata discrepancy: the DOI metadata record lists the third author as "Julie Thomas"; the paper itself names Joy A. Thomas, which is used here.

## TL;DR

The paper surveys inequalities in information theory and connects them to inequalities elsewhere in mathematics along two lines. The first treats the entropy power inequality as a convexity inequality for Rényi entropies, related to the Brunn–Minkowski inequality and to a sharpened Young inequality (Beckner, Brascamp–Lieb), with Fisher information inequalities, Stam's proof, isoperimetric versions and uncertainty principles including Heisenberg's. The second applies elementary differential-entropy inequalities to the multivariate normal to give short proofs of classical determinant inequalities (Hadamard, Ky Fan, Szász, Minkowski) and a few new ones. In the part read, the central item for this vault is Theorem 5: Minkowski's determinant inequality $|K_1+K_2|^{1/n}\ge|K_1|^{1/n}+|K_2|^{1/n}$ for nonnegative definite matrices, obtained by specializing the entropy power inequality to normal laws.

## Problem & setting

For a random vector $X\in\mathbb R^n$ with density $f$, the differential entropy is $h(X)=-\int f\ln f$, and Lemma 5 states that a zero-mean vector with covariance $K$ has $h(X)\le\tfrac12\ln\bigl((2\pi e)^n|K|\bigr)$ with equality exactly for the normal law. The entropy power is
$$
N(X)=\frac{1}{2\pi e}\exp\Bigl(\frac2nh(X)\Bigr),
$$
so $N(X)=|K|^{1/n}$ for a normal law with covariance $K$.

## Method

Theorem 4, the entropy power inequality (due to Shannon), states $N(X+Y)\ge N(X)+N(Y)$ for independent $X,Y$ with densities, with equality exactly when both are normal with proportional covariances. Taking $X,Y$ normal with covariances $K_1,K_2$ turns this into Theorem 5, which the authors say "follows immediately" from the entropy power inequality, with equality exactly when $K_1$ and $K_2$ are proportional. A remark points to Section V-A for a second information-theoretic proof avoiding the entropy power inequality. Section II-B proves Han's inequalities: the average entropy per element of a random $k$-subset of $(X_1,\dots,X_n)$ is nonincreasing in $k$ (Theorem 1), the conditional version is nondecreasing (Theorem 2), and the average mutual information between a $k$-subset and its complement increases up to $k=\lfloor n/2\rfloor$ (Theorem 3); specialized to normal laws these give the Szász-type determinant inequalities of Section V.

## Key results

The paper's results are proved theorems collected and reproved in an expository invited review; Theorems 4 and 5 are classical, while the subset inequalities and some of the determinant inequalities derived from them were new at the time according to the authors.

## Relevance to this research

The PIFB2 Lorentz section writes a Hermitian $2\times2$ matrix as $X=x^\mu\sigma_\mu$ with $\det X=(x^0)^2-|\boldsymbol x|^2$ (`eq:lor-determinant`) and defines the Lorentzian form $\eta(X,X)=-\det X$ (`eq:lor-polarization`). On the positive cone, $(\det X)^{1/2}$ is therefore the Minkowski length of a future timelike vector.

> [!note] Editorial: Minkowski's determinant inequality as a reverse triangle inequality
> With $n=2$, Theorem 5 reads $\det(K_1+K_2)^{1/2}\ge\det K_1^{1/2}+\det K_2^{1/2}$ with equality exactly for proportional matrices. For real symmetric $2\times2$ covariances, $\det$ is a quadratic form of signature $(1,2)$, so the entropy power of a bivariate normal law is a proper length in $2+1$ Minkowski space and the entropy power inequality restricted to normal laws is the reverse triangle inequality there, with equality for collinear vectors. The same statement for Hermitian $2\times2$ matrices, where $\det^{1/2}$ is the $3+1$ Minkowski length, follows by the same proof with circular complex Gaussians (entropy $\log\det(\pi eM)$), which the source does not treat. Under the congruence $M\mapsto AMA^\dagger$ of `thm:lor-hermitian-cover` the Gaussian entropy power scales by $|\det A|$ and is invariant for $\mathrm{SL}(2,\mathbb C)$. None of these identifications is stated in the source, and we did not find the reading of entropy power as a proper-time functional stated in it.

This bears on the manuscript's position (`eq:lor-fisher-positive`) that information quantities are positive and that Lorentzian structure needs an added construction: here the reverse triangle inequality appears as a property of an entropy functional on the cone of moment matrices rather than of a metric on parameter space. See [[Lorentzian signature from information]], [[Entropy]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Entropy]], [[Fisher information metric]], [[Symmetric spaces and the SPD cone]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[cover-thomas-2006-elements-information-theory]]

## BibTeX

```bibtex
@article{dembo1991information,
  title   = {Information theoretic inequalities},
  author  = {Dembo, Amir and Cover, Thomas M. and Thomas, Joy A.},
  journal = {IEEE Transactions on Information Theory},
  volume  = {37},
  number  = {6},
  pages   = {1501--1518},
  year    = {1991},
  doi     = {10.1109/18.104312}
}
```
