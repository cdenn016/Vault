---
type: paper
title: "A minimization approach to hyperbolic Cauchy problems"
aliases:
  - "Serra Tilli 2016 minimization approach to hyperbolic Cauchy problems"
authors:
  - "Serra, Enrico"
  - "Tilli, Paolo"
year: 2016
arxiv: "1310.6899"
doi: "10.4171/JEMS/637"
venue: "Journal of the European Mathematical Society"
url: https://doi.org/10.4171/JEMS/637
tags:
  - cluster/multi-agent
  - project/multi-agent
  - field/mathematics
created: 2026-12-14
---

# A minimization approach to hyperbolic Cauchy problems

> [!info] Citation
> Enrico Serra and Paolo Tilli (2016). *A minimization approach to hyperbolic Cauchy problems*. Journal of the European Mathematical Society 18(9), 2019–2044. doi:10.4171/JEMS/637. arXiv:1310.6899.

> [!info] Record and read depth
> The metadata supplied for this note gave the journal, year and DOI only. The Crossref record and the EMS Press article page give the title above, volume 18, issue 9, pages 2019–2044, published 25 July 2016 (submitted 28 October 2013, accepted 18 March 2014); the arXiv preprint is 1310.6899 (v1, 25 October 2013, math.AP). Written from the abstract, the opening of the published introduction (their Eqs. (1.1) and (1.2)), and the full introduction of arXiv v1, whose equations are numbered (1) to (7) where the published version uses (1.1) to (1.7). The main results of Section 2, their proofs and the examples of Section 7 were not read.

## TL;DR

Developing an idea of De Giorgi, Serra and Tilli give a purely variational approach to the Cauchy problem for a wide class of defocusing hyperbolic equations of the form $w''=-\nabla\mathcal W(w)$, where $\nabla\mathcal W$ is the Gâteaux derivative of a nonnegative functional on a function space. Solutions are obtained as limits, as $\varepsilon\to0$, of minimizers of a functional over space-time in which the initial data act as boundary conditions; dissipative equations are covered by adding a functional of the velocity. The introduction frames the structure as a comparison with the heat equation: for the Dirichlet integral, $w''=\Delta w$ is the wave equation, in the same way that the heat equation $u'=\Delta u$ is the gradient flow of that integral, so the hyperbolic equation can be read as a "second order gradient flow" of $\mathcal W$.

## Problem & setting

The Cauchy problem is
$$w''(t,x)=-\nabla\mathcal W(w(t,\cdot))(x),\qquad w(0,x)=w_0(x),\quad w'(0,x)=w_1(x),$$
on $\mathbb R^+\times\mathbb R^n$, with $\mathcal W:W\to[0,\infty)$ defined on a Banach space of functions, typically a Sobolev space. For $\mathcal W(u)=\tfrac12\int|\nabla u|^2dx$ on $H^1(\mathbb R^n)$, $-\nabla\mathcal W(u)=\Delta u$. De Giorgi had conjectured the minimization route for the nonlinear wave equation $w''=\Delta w-w|w|^{p-2}$, where an affirmative answer was given in earlier work cited by the authors.

## Method

For fixed $\varepsilon>0$ one minimizes
$$F_\varepsilon(w)=\frac{\varepsilon^2}{2}\int_0^\infty\int_{\mathbb R^n}e^{-t/\varepsilon}|w''(t,x)|^2dxdt+\int_0^\infty e^{-t/\varepsilon}\mathcal W(w(t,\cdot))dt$$
over space-time functions satisfying the initial conditions. Its Euler–Lagrange equation is the fourth-order equation
$$\varepsilon^2w_\varepsilon''''-2\varepsilon w_\varepsilon'''+w_\varepsilon''+\nabla\mathcal W(w_\varepsilon)=0,$$
which formally reduces to the hyperbolic equation as $\varepsilon\to0$. With a dissipative term, $w''=-\nabla\mathcal W(w)-\nabla\mathcal H(w')$ for a quadratic form $\mathcal H$, one adds $\varepsilon\mathcal H(w')$ inside the time integral; with both functionals equal to the Dirichlet integral this is the strongly damped wave equation $w''=\Delta w+\Delta w'$. The authors stress that the singularly perturbed structure of the fourth-order equation is never used: the estimates come from minimality alone.

## Key results

According to the introduction, under mild assumptions on $\mathcal W$ the minimizers satisfy a priori estimates, a limit exists up to subsequences and attains the initial data, and the limit solves the equation when $\mathcal W$ is quadratic in its highest-order derivatives; highly nonlinear cases need further compactness obtained case by case. The limits satisfy the energy inequality $\mathcal E(t)\le\mathcal E(0)$, and in the dissipative case $\mathcal E(t)+2\int_0^t\mathcal H(w')dt\le\mathcal E(0)$. The abstract lists nonlocal equations and equations with the fractional Laplacian among the examples.

## Relevance to this research

Section 19 of the PIFB2 manuscript closes by stating what physical spacetime would still require (`manuscripts/pifb2/19_section.tex`, subsection "What remains to obtain physical spacetime"; [[dennis-2026-pifb2-refactor-foundations]]). It observes that exponentially small influence outside an effective graph cone is not zero influence outside a physical null cone, that a gradient-flow history is a history of beliefs whose velocity selects a line in a positive Fisher tangent space without supplying a negative norm, and that the next task is a collective base readout whose evolution has the derived null cone as its characteristic cone. Serra and Tilli place the heat and wave equations side by side as first-order and second-order flows of one energy, which is the comparison that decides whether a belief dynamics driven by an energy gradient can have such a characteristic cone.

> [!note] Editorial: gradient flows, second-order flows and the cone
> The heat equation is the gradient flow of the Dirichlet energy and propagates with infinite speed; the wave equation, the second-order flow of the same energy, has a light cone. A natural-gradient belief dynamics $\dot\theta=-G^{-1}\nabla F$ ([[Natural gradient]]) is first order in time, and when $G$ acts pointwise and the Hessian of $F$ at a minimizer is a second-order elliptic operator on the base, its linearization is parabolic like the heat equation. Replacing the Euclidean gradient by the Fisher natural gradient changes the metric of the flow, not its order in time, so it does not by itself produce a cone; a hyperbolic principal part such as an inertial term is needed. De Giorgi's route shows that minimization can still select hyperbolic dynamics, but the minimized object is a functional of whole space-time histories with a penalty on second time derivatives, not an instantaneous free energy descended in time.

## Cross-links

- Concepts: [[Natural gradient]], [[Fisher information metric]], [[Lorentzian signature from information]], [[Emergent spacetime and holography]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[amari-1998-natural-gradient]]

## BibTeX

```bibtex
@article{serra2016minimization,
  author        = {Serra, Enrico and Tilli, Paolo},
  title         = {A minimization approach to hyperbolic {C}auchy problems},
  journal       = {Journal of the European Mathematical Society},
  volume        = {18},
  number        = {9},
  pages         = {2019--2044},
  year          = {2016},
  doi           = {10.4171/JEMS/637},
  eprint        = {1310.6899},
  archivePrefix = {arXiv}
}
```
