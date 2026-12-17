---
type: paper
title: "Time Asymptotics For Heat and Dissipative Wave Equations"
aliases:
  - "zuazua-time-asymptotics-heat-dissipative-wave"
  - "Zuazua 2020 lecture notes on heat and dissipative wave equations"
authors:
  - "Zuazua, Enrique"
year: 2020
venue: "Lecture notes"
url: https://dcn.nat.fau.eu/wp-content/uploads/pv-zuazua.pdf
tags:
  - cluster/multi-agent
  - project/multi-agent
  - field/mathematics
created: 2026-12-14
---

# Time Asymptotics For Heat and Dissipative Wave Equations

> [!info] Citation
> Enrique Zuazua (2020). *Time Asymptotics For Heat and Dissipative Wave Equations*. Lecture notes, dated May 18, 2020. https://dcn.nat.fau.eu/wp-content/uploads/pv-zuazua.pdf

> [!info] Record and read depth
> The document is a set of lecture notes with no journal, course name or DOI. Its title page is dated May 18, 2020 and lists the author's affiliations at Friedrich-Alexander-Universität Erlangen-Nürnberg, Fundación Deusto (Bilbao) and Universidad Autónoma de Madrid. The same file is hosted at https://dcn.nat.fau.eu/wp-content/uploads/pv-zuazua.pdf and at https://paginaspersonales.deusto.es/enrique.zuazua/documentos_public/archivos/personal/notes/pv-zuazua.pdf. A search result lists an earlier version titled "Large Time Asymptotics For Heat and Dissipative Wave Equations", dated June 2003 at Universidad Autónoma de Madrid; that version was not opened, and the 2020 bibliography still cites items as "preprint, 2003" and "to appear". Written from the full text of the 2020 notes (Sections 1 to 3 and the references).

## TL;DR

These notes describe how solutions of the heat equation and of damped wave equations behave as time tends to infinity, and they contrast the two classes. On a bounded domain the heat equation is smoothing, time-irreversible and dissipative, with exponential decay at the rate of the first Dirichlet eigenvalue. On the whole space it has no uniform decay rate, but integrable data decay at the rate $t^{-\frac N2(1-\frac1p)}$ in $L^p$, and the solution approaches the mass of the data times the Gaussian kernel, each further moment of the data improving the rate by $t^{-1/2}$. The wave equation is conservative, lacks smoothing and is time reversible, and it decomposes into uncoupled harmonic oscillators. Adding damping makes the energy decay, with rates that depend on the size and location of the damping, from the optimal constant damper through boundary damping that extinguishes one-dimensional waves in finite time to internal damping under a geometric control condition.

## Problem & setting

The notes ask which simpler equations govern the large-time behavior of evolution equations. They treat the heat equation $u_t-\Delta u=0$ with Dirichlet data on a bounded domain $\Omega$ and on $\mathbb R^N$, parabolic equations with variable coefficients, the wave equation $u_{tt}-\Delta u=0$, and the damped wave equation $u_{tt}-\Delta u+du_t=0$ with constant, boundary, internal and pointwise damping. The tools are Fourier expansion in Dirichlet eigenfunctions, energy and multiplier methods, scaling, and decompositions of data in moments of the Dirac mass.

## Method

On $\Omega$ the heat solution is $u=\sum_k\varphi_ke^{-\lambda_kt}\phi_k$, so $\|S(t)\|=e^{-\lambda_1t}$, and the energy identity with the Poincaré inequality gives the same rate. On $\mathbb R^N$ the solution is $u=G(\cdot,t)*\varphi$ with the Gaussian kernel
$$G(x,t)=(4\pi t)^{-N/2}\exp\left(-\frac{|x|^2}{4t}\right),$$
which conserves mass, has $\|G(t)\|_{L^p}=C_pt^{-\frac N2(1-\frac1p)}$, and damps each Fourier mode at rate $|\xi|^2$. The decomposition $\varphi=(\int\varphi)\delta_0+\operatorname{div}F$ (Duoandikoetxea and Zuazua) gives the expansion $u\sim(\int\varphi)G-(\int x\varphi)\cdot\nabla G+\cdots$, and the rescaling $u_\lambda=\lambda^Nu(\lambda x,\lambda^2t)$ recovers the leading term for nonlinear problems. For the damped wave equation each Dirichlet mode obeys $u_k''+du_k'+\lambda_ku_k=0$, with characteristic roots
$$r_k=\frac{-d\pm\sqrt{d^2-4\lambda_k}}{2}.$$

## Key results

For the heat equation with variable coefficients, periodic coefficients lead to the homogenized operator rather than the average one, asymptotically constant diffusion recovers the Gaussian, and a suitably chosen bounded density can make the set of large-time limits contain the fundamental solutions of any prescribed sequence of limit equations. For constant damping the best decay rate is attained at $d=2\sqrt{\lambda_1}$, and larger damping decays more slowly (overdamping). For the one-dimensional wave equation with the dissipative boundary condition $u_x(1,t)+u_t(1,t)=0$, solutions vanish at $T=2$, which the notes prove by factoring $\partial_t^2-\partial_x^2=(\partial_t+\partial_x)(\partial_t-\partial_x)$ and following characteristic lines. Internal damping on a neighborhood of the boundary portion $\Gamma(x_0)$ gives exponential decay through an observability inequality proved by multipliers, and the sharp condition is that all rays of geometric optics reach the damping region. Damping on an arbitrary open set, or on a set of positive measure, still drives each solution to zero, with uniform rates failing or open in general, and pointwise damping in one dimension depends on the arithmetic of the damping point.

## Relevance to this research

Section 19 of the PIFB2 manuscript separates a Lorentz representation from causal dynamics and asks for a base readout whose evolution has the derived null cone as its characteristic cone; it adds that a gradient-flow history of beliefs supplies a velocity line in a positive Fisher tangent space and no negative norm (`manuscripts/pifb2/19_section.tex`, subsection "What remains to obtain physical spacetime"; [[dennis-2026-pifb2-refactor-foundations]]). Section 18 states the same limitation at the level of the pullback: positive Fisher geometry does not generate a negative temporal norm (`manuscripts/pifb2/18_section.tex`). These notes give the textbook contrast between the dissipative, smoothing, irreversible heat flow and the conservative, reversible wave flow, together with the mode structure of their damped interpolation.

> [!note] Editorial: dissipation, reversibility and the cone
> The heat equation is the gradient flow of the Dirichlet energy and propagates with infinite speed; the wave equation has a light cone. The notes do not state the propagation speeds in these words: the infinite speed is read here from the Gaussian kernel being positive at every point for every $t>0$, and the cone from the characteristic lines $x\pm t$ of Section 3.3. The damped-wave roots show how the two coexist: modes with $\lambda_k\le d^2/4$ are overdamped and behave like dissipation, while modes with $\lambda_k>d^2/4$ oscillate with decay rate $d/2$, so damping of lower order than the wave operator leaves the high-frequency part, which carries the characteristic cone, intact. A natural-gradient belief dynamics ([[Natural gradient]]) is first order and dissipative, on the heat side of this contrast; a causal cone would need a reversible second-order principal part, with dissipation entering only at lower order.

## Cross-links

- Concepts: [[Natural gradient]], [[Fisher information metric]], [[Lorentzian signature from information]], [[Emergent spacetime and holography]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[amari-1998-natural-gradient]]

## BibTeX

```bibtex
@misc{zuazua2020timeasymptotics,
  author       = {Zuazua, Enrique},
  title        = {Time Asymptotics For Heat and Dissipative Wave Equations},
  howpublished = {Lecture notes},
  year         = {2020},
  month        = may,
  note         = {Dated May 18, 2020},
  url          = {https://dcn.nat.fau.eu/wp-content/uploads/pv-zuazua.pdf}
}
```
