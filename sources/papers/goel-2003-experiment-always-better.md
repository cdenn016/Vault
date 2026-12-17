---
type: paper
title: "When is one experiment 'always better than' another?"
aliases:
  - "Goel and Ginebra 2003 always better than"
  - "goel2003when"
  - "goel-2003-experiment-comparison"
authors:
  - "Goel, Prem K."
  - "Ginebra, Josep"
year: 2003
arxiv: null
doi: "10.1046/j.1467-9884.2003.00376.x"
url: https://doi.org/10.1046/j.1467-9884.2003.00376.x
venue: "Journal of the Royal Statistical Society: Series D (The Statistician)"
tags:
  - cluster/info-geometry
  - cluster/spd-geometry
  - project/multi-agent
  - field/statistics
created: 2026-12-14
---

# When is one experiment 'always better than' another?

> [!info] Citation
> Prem K. Goel and Josep Ginebra (2003). "When is one experiment 'always better than' another?" *Journal of the Royal Statistical Society: Series D (The Statistician)* 52(4), 515–537. [doi:10.1046/j.1467-9884.2003.00376.x](https://doi.org/10.1046/j.1467-9884.2003.00376.x); JSTOR stable 4128129 (doi:10.2307/4128129). Received February 2001, final revision May 2003.

> [!abstract] Read depth
> Written from the summary (abstract) on the publisher's record and from an excerpt of the published text: Section 4.1 (the setting, Theorem 2 and the paragraphs after it, and Example 8) and the opening of Example 3. The rest of the paper was not read. Two DOIs exist for the article (Wiley and JSTOR); the Wiley DOI is used. The slug keyword was changed from the provisional "experiment-comparison" to follow the verified title; the provisional slug is kept as an alias.

## TL;DR

This is an expository survey of Blackwell sufficiency for statisticians who design experiments. Experiment $E$ is "always better than" $F$, equivalently sufficient for $F$, when the observations from $E$ do at least as well as those from $F$ for every decision problem and hence every inference problem. The authors explain the notion, collect situations in which one experiment is known to be always better than another, point out connections between results, and omit most proof technicalities, arguing that the design-of-experiments literature has not absorbed these results. Section 4.1 restates the theorem of Hansen and Torgersen (1974) for linear normal regression and draws the consequence that for known variances the sufficiency ordering is "the well-known Loewner ordering of Fisher information matrices", citing Pukelsheim (1993).

## Problem & setting

In Section 4.1, $E_A$ yields $X\sim N_{n_A}(A\beta,\sigma^2I)$ with a known $n_A\times k$ design matrix $A$ and unknown $\beta\in\mathbb R^k$, and $E_B$ yields $Y\sim N_{n_B}(B\beta,\sigma^2I)$. Comparing the experiments amounts to comparing design matrices. With $\sigma$ known the parameter space is $\mathbb R^k$ and $E_A$ is a location experiment, since $(A'A)^{-1}A'X\sim N_k(\beta,\sigma^2(A'A)^{-1})$; with $\sigma$ unknown the parameter is $(\beta,\sigma)$.

## Method

Theorem 2 (Hansen and Torgersen, 1974), in the survey's transposed convention: (a) if $\sigma$ is known, $E_A$ is sufficient for $E_B$ if and only if $A'A-B'B$ is nonnegative definite; (b) if $\sigma$ is unknown, the condition is that $A'A-B'B$ is nonnegative definite and $n_A\ge n_B+\operatorname{rank}(A'A-B'B)$. (The original paper writes the mean as $A'\beta$, so its $AA'$ is the survey's $A'A$.) A stated consequence: with known positive definite covariances $V_A,V_B$, $E_A$ is sufficient for $E_B$ if and only if $A'V_A^{-1}A-B'V_B^{-1}B$ is nonnegative definite. The survey notes Lehmann's extension to multivariate normal observations.

## Key results

Beyond the restatement, the survey draws four consequences. Sufficiency under Theorem 2 makes $E_A$ at least as good for all point, interval and testing problems about $\beta$, so case-by-case optimality proofs are unnecessary. When neither $A'A-B'B$ nor $B'B-A'A$ is nonnegative definite, some linear functions of $\beta$ are better estimated by each experiment. Optimal-design criteria for the normal linear model should be isotonic for the Loewner order, as Kiefer suggested. With $\sigma$ unknown and $n_A=n_B$ only equivalent experiments are comparable, and because the rank condition is integer-valued, small changes to the design destroy comparability. Example 8 (after Boll, 1955, and Hansen and Torgersen) works out replicated location experiments, and the discussion that follows shows that with $\sigma$ known, $n$-fold replication preserves and reflects sufficiency, while with $\sigma$ unknown sufficiency of the $n$-fold replicates does not imply sufficiency of the single experiments.

## Relevance to this research

The PIFB2 manuscript states that Fisher tensors are positive semidefinite (`eq:lor-fisher-positive` in `manuscripts/pifb2/19_section.tex`) and builds its Fisher pullback and Fisher clock from them (`manuscripts/pifb2/18_section.tex`, `17_section.tex`). This survey is a citable statement that, in one important class of experiments, the order of informativeness on those positive tensors is the Loewner order.

> [!note] Editorial: Loewner order, causal order and its limits
> On Hermitian $2\times2$ matrices the positive cone is the future cone of the manuscript's determinant form, so the Loewner order is the chronological order of Minkowski space. For two-parameter real linear normal experiments with known covariance the Fisher matrices are real symmetric $2\times2$, and Theorem 2 then says that "more informative" is the causal order of $2+1$ Minkowski space. The complex circular case, with Hermitian Fisher matrices and the $3+1$ cone, is not covered by the survey. Outside linear normal experiments with known covariance, a Loewner inequality between Fisher matrices is a local second-order statement and does not by itself give Blackwell sufficiency, so comparing two agents' Fisher pullbacks at a point in the Loewner order carries the operational meaning above only under these assumptions.

See [[Statistical experiment comparison and deficiency]], [[Lorentzian signature from information]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Statistical experiment comparison and deficiency]], [[Sufficient statistics]], [[Fisher information metric]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[blackwell-1953-experiment-comparison]]

## BibTeX

```bibtex
@article{goel2003when,
  title   = {When is one experiment `always better than' another?},
  author  = {Goel, Prem K. and Ginebra, Josep},
  journal = {Journal of the Royal Statistical Society: Series D (The Statistician)},
  volume  = {52},
  number  = {4},
  pages   = {515--537},
  year    = {2003},
  doi     = {10.1046/j.1467-9884.2003.00376.x}
}
```
