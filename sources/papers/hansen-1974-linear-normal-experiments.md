---
type: paper
title: "Comparison of Linear Normal Experiments"
aliases:
  - "Hansen and Torgersen 1974 linear normal experiments"
  - "hansen1974comparison"
authors:
  - "Hansen, Ole Havard"
  - "Torgersen, Erik N."
year: 1974
arxiv: null
doi: "10.1214/aos/1176342672"
url: https://doi.org/10.1214/aos/1176342672
venue: "The Annals of Statistics"
tags:
  - cluster/info-geometry
  - cluster/spd-geometry
  - project/multi-agent
  - field/statistics
created: 2026-12-14
---

# Comparison of Linear Normal Experiments

> [!info] Citation
> Ole Havard Hansen and Erik N. Torgersen (1974). "Comparison of Linear Normal Experiments." *The Annals of Statistics* 2(2), 367–373, March 1974. [doi:10.1214/aos/1176342672](https://doi.org/10.1214/aos/1176342672).

> [!abstract] Read depth
> Written from the abstract only, as given on the Project Euclid landing page; the body is behind a subscription and was not read. Keywords recorded by a Project Euclid mirror: informational inequality, invariant kernels, normal models (MSC 62B15, 62K99). Metadata: Project Euclid gives issue 2 (March 1974); the mathdoc mirror lists "no. 1", which disagrees with the publisher record. Not to be confused with the vault's 2018 Hansen note on cellular sheaves, a different author and subject.

## TL;DR

For the linear normal model with independent observations $X_1,\dots,X_n$, common variance $\sigma^2>0$ and mean $\mathbb E(X_1,\dots,X_n)'=A'\beta$, where $A'$ is a known $n\times k$ matrix and $\beta\in\mathbb R^k$ is unknown, write $\mathscr E_A$ for the experiment of observing $X$. Hansen and Torgersen characterize the Blackwell comparison of two such experiments with design matrices $A$ ($n_A$ observations) and $B$ ($n_B$ observations). If $\sigma^2$ is known, $\mathscr E_A$ is more informative than $\mathscr E_B$ if and only if $AA'-BB'$ is nonnegative definite. If $\sigma^2$ is completely unknown, the condition is that $AA'-BB'$ is nonnegative definite and $n_A\ge n_B+\operatorname{rank}(AA'-BB')$. The two cases are handled simultaneously.

## Problem & setting

The abstract uses "more informative" without defining it. In the comparison-of-experiments literature to which the paper belongs, and in the later survey by Goel and Ginebra (2003) that restates this result as sufficiency, it means comparison in the sense of Blackwell: one experiment is at least as good as the other for every decision problem, equivalently the other is obtained from it by a parameter-independent randomization. The setting is the classical linear regression design problem, where $A$ is the design.

## Method

Not read. The abstract and the indexing keywords (informational inequality, invariant kernels) indicate the approach but do not state it.

## Key results

The two criteria above. The known-variance criterion is a matrix inequality alone; the unknown-variance criterion adds an integer sample-size condition, so it is not determined by $AA'$ and $BB'$.

## Relevance to this research

The PIFB2 Lorentz section (`manuscripts/pifb2/19_section.tex`) identifies the positive definite Hermitian $2\times2$ matrices with the future timelike cone in the proof of `thm:lor-hermitian-cover`, and states at the outset that Fisher information tensors are positive semidefinite (`eq:lor-fisher-positive`). This paper supplies an operational meaning for the order relation on such positive matrices in one setting.

> [!note] Editorial: the Blackwell order as a Loewner order
> With $\sigma^2$ known, the Fisher information of $\mathscr E_A$ for $\beta$ is $AA'/\sigma^2$, a standard computation the abstract does not state. The criterion then says that the Blackwell order of these experiments is the Loewner order of their Fisher information matrices. With two real parameters ($k=2$) the Fisher matrices are real symmetric $2\times2$, on which $\det$ is a form of signature $(1,2)$, so the Blackwell order becomes the causal order of $2+1$ Minkowski space and "more informative" means "in the causal future". The complex circular analog, with Hermitian Fisher matrices and the full $3+1$ cone of the manuscript, is not in the abstract and was not found in the sources consulted. With $\sigma^2$ unknown the extra rank condition breaks this correspondence. The Fisher metric in any one experiment stays positive; the Lorentzian structure lives on the cone of Fisher matrices and its order, not on a parameter space.

See [[Statistical experiment comparison and deficiency]], [[Lorentzian signature from information]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Statistical experiment comparison and deficiency]], [[Fisher information metric]], [[Sufficient statistics]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[blackwell-1953-experiment-comparison]]

## BibTeX

```bibtex
@article{hansen1974comparison,
  title   = {Comparison of Linear Normal Experiments},
  author  = {Hansen, Ole Havard and Torgersen, Erik N.},
  journal = {The Annals of Statistics},
  volume  = {2},
  number  = {2},
  pages   = {367--373},
  year    = {1974},
  doi     = {10.1214/aos/1176342672}
}
```
