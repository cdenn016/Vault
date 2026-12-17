---
type: paper
title: "Geometric thermodynamics for the Fokker–Planck equation: stochastic thermodynamic links between information geometry and optimal transport"
aliases:
  - "Ito geometric thermodynamics Fokker-Planck"
  - "ito2024geometric"
  - "ito-2023-geometric-thermodynamics-fokker-planck"
authors:
  - "Ito, Sosuke"
year: 2024
arxiv: "2209.00527"
doi: "10.1007/s41884-023-00102-3"
url: https://doi.org/10.1007/s41884-023-00102-3
venue: "Information Geometry"
tags:
  - cluster/info-geometry
  - project/multi-agent
  - field/physics
  - field/statistics
  - field/mathematics
created: 2026-12-14
---

# Geometric thermodynamics for the Fokker–Planck equation

> [!info] Citation
> Sosuke Ito (2024). "Geometric thermodynamics for the Fokker–Planck equation: stochastic thermodynamic links between information geometry and optimal transport." *Information Geometry* 7 (Suppl 1), 441–483, issue dated January 2024 (published online 9 March 2023; invited paper, special issue "Half a Century of Information Geometry"; open access, CC BY 4.0). [doi:10.1007/s41884-023-00102-3](https://doi.org/10.1007/s41884-023-00102-3). Preprint arXiv:2209.00527.

> [!abstract] Read depth
> Written from the abstract, Section 1, Sections 2.1 to 2.3 (setup, Definition 1 of the entropy production rate, Lemma 1), and the stretch from Theorem 15 to Proposition 22 (Remarks 29 to 31, Definition 9 with Remarks 32 and 33, Proposition 16, Theorem 17, Remarks 34 to 38, Definition 10, Lemma 18, Propositions 19 to 22), in the published text served at the arXiv record. The optimal-transport and trade-off sections between Lemma 1 and Theorem 15 are known from the abstract only. Metadata: the citation supplied for ingest gave the short title and the year 2023; the full title carries the subtitle above, and the publisher's citation year is 2024 (online 2023, print issue January 2024), so the filename uses 2024 and the provisional 2023 slug is kept as an alias.

## TL;DR

Ito proposes "geometric thermodynamics", a framework that organizes differential-geometric results on the entropy production rate of the overdamped Fokker–Planck equation through two geometries: information geometry on the space of probability densities and of path probability densities, and $L^2$-Wasserstein optimal transport. Within it he derives thermodynamic trade-off relations between dissipation and the fluctuation of observables, optimal protocols that minimize thermodynamic cost, and the decomposition of the entropy production rate into excess and housekeeping parts. Two links are emphasized: the gradient-flow form of the Fokker–Planck equation relates the excess entropy production rate to information geometry on densities, and the optimal-transport velocity field relates it to information geometry on path densities through generalized Pythagorean theorems. For this vault the relevant object is the Fisher information of time and its square root, the intrinsic speed, whose integral is the thermodynamic length.

## Problem & setting

The density $P_t(x)$ on $\mathbb R^d$ obeys $\partial_tP_t=-\nabla\cdot(\nu_tP_t)$ with mean local velocity $\nu_t=\mu(F_t-T\nabla\ln P_t)$, mobility $\mu$ and temperature $T$; this is the Fokker–Planck equation of an overdamped Brownian particle. The entropy production rate is $\sigma_t=(\mu T)^{-1}\int\lVert\nu_t\rVert^2P_t$ (Definition 1), it is the sum of the system and bath entropy changes, and Lemma 1 writes it as $\lim_{dt\to0}D_{\mathrm{KL}}(\mathcal P\Vert\mathcal P^\dagger)/dt$ for the forward and time-reversed path densities.

## Method

Definition 9 introduces the Fisher information of time,
$$
\frac{ds^2}{dt^2}=\int P_t(x)\bigl(\partial_t\ln P_t(x)\bigr)^2dx=4\int\bigl(\partial_t\sqrt{P_t(x)}\bigr)^2dx,
$$
and its positive square root $v_{\mathrm{info}}(t)$, the intrinsic speed. Remark 32 gives $2D_{\mathrm{KL}}(P_t\Vert P_{t+dt})/dt^2=ds^2/dt^2+O(dt)$ and, for a time-dependent parameter $\theta$, $ds^2/dt^2=g_{\theta\theta}(d\theta/dt)^2$ with $g$ the Fisher metric. Remark 33 states that $v_{\mathrm{info}}$ decreases monotonically when the force is time independent. The excess entropy production rate $\sigma^{\mathrm{ex}}$ is defined through the optimal-transport velocity $\nabla\phi_t$, and Theorem 15 writes it as $-\partial_\tau D_{\mathrm{KL}}(P_\tau\Vert P^{\mathrm{pcan}}_s)|_{s=\tau}$.

## Key results

Proposition 16: near a time-independent steady state, $v_{\mathrm{info}}^2=-\tfrac12\partial_t\sigma^{\mathrm{ex}}_t+O(\eta^3)$, relating the Fisher information of time to the decay of excess dissipation (Remark 34 restates this through the Wasserstein distance). Theorem 17: over an interval of length $\Delta\tau$,
$$
\int v_{\mathrm{info}}^2dt\ge\frac{\bigl(\int v_{\mathrm{info}}dt\bigr)^2}{\Delta\tau}\ge\frac{\mathcal D(P_\tau,P_{\tau+\Delta\tau})^2}{\Delta\tau},
$$
with $\mathcal D=2\arccos\int\sqrt{P_\tau P_{\tau+\Delta\tau}}$, twice the Bhattacharyya angle; Remark 37 explains this as the geodesic distance on a sphere of radius 2 in the coordinates $\sqrt P$, and Remark 38 identifies $\int v_{\mathrm{info}}dt$ with the thermodynamic length, minimized by $\mathcal D$. Lemma 18: the intrinsic speed bounds the speed of every time-independent observable, $v_{\mathrm{info}}\ge|\partial_t\mathbb E[r]|/\sqrt{\operatorname{Var}[r]}$, by the Cramér–Rao bound. Proposition 19 bounds the excess entropy production rate by the intrinsic speed. Propositions 20 to 22 express the total, excess and housekeeping entropy production rates as path-space Kullback–Leibler divergences and Fisher metrics, with the decomposition coming from generalized Pythagorean theorems and projections onto zero-divergence and gradient manifolds. In the sections read, it is the entropy production rate that is decomposed; the intrinsic speed itself is not split into a transport part and a remainder.

## Relevance to this research

The PIFB2 manuscript defines a Fisher clock as the Fisher arc length $\vartheta(t)=\int_0^t\sqrt{\dot\theta^aG_{ab}\dot\theta^b}ds$ (`eq:fisher_clock` in `manuscripts/pifb2/17_section.tex`), relates its rate to dissipation under natural-gradient flow, $\dot\vartheta^2=-\eta\dot{\mathcal V}$ (`eq:clock_dissipation`), notes that the clock stops at a stationary law, and cites thermodynamic length as the closest physical analog. In the Lorentz section (`19_section.tex`) it states that the Fisher pullback is positive semidefinite (`eq:lor-fisher-positive`).

> [!note] Editorial: the Fisher clock as thermodynamic length
> By Remark 32, $\dot\theta^aG_{ab}\dot\theta^b$ is Ito's Fisher information of time in the same normalization (no factor $\tfrac14$), so $\vartheta$ is the integral of the intrinsic speed, the thermodynamic length of Remark 38, for a path described in a fixed sample coordinate. The derivation of Theorem 17 uses only the normalization constraint on $\sqrt{P_t}$, so the bound $\vartheta\ge2\arccos\int\sqrt{q_0q_t}$ holds for any regular path of densities, which gives the manuscript's clock a lower bound by the Bhattacharyya angle between its endpoints. The identity in Ito's setting with the shape of `eq:clock_dissipation` (a squared speed equal to the rate of decrease of a potential) is Theorem 15 read with Remark 34: $\sigma^{\mathrm{ex}}=W_2(P_\tau,P_{\tau+dt})^2/(\mu Tdt^2)=-\partial_\tau D_{\mathrm{KL}}$ for a time-independent steady state, with the Wasserstein speed in place of the Fisher speed, because the Fokker–Planck equation is a gradient flow for the Wasserstein metric. The Fisher speed enters one derivative higher, through Proposition 16, and only near a steady state up to $O(\eta^3)$. This agrees with the manuscript's caution that its identity uses the metric and mobility actually present: it is exact for single-rate natural-gradient flow, while Ito's paper treats a physically standard dynamics in which the decrease of the potential is governed by the Wasserstein speed instead of the Fisher speed. Remark 33, monotone decay of the intrinsic speed under a time-independent force, matches the manuscript's statement that a clock stops at a stationary law. The intrinsic speed is the square root of a nonnegative quantity and supplies no indefinite sign, in line with `eq:lor-fisher-positive`.

See [[Physics from Fisher information]], [[Lorentzian signature from information]] and [[dennis-2026-pifb2-refactor-foundations]].

## Cross-links

- Concepts: [[Fisher information metric]], [[Stochastic Thermodynamics]], [[Optimal transport]], [[Entropy]], [[Natural gradient]], [[Physics from Fisher information]], [[Lorentzian signature from information]]
- Manuscript: [[dennis-2026-pifb2-refactor-foundations]]
- Related sources: [[crooks-2007-thermodynamic-length]], [[salamon-berry-1983-thermodynamic-length]], [[ito-2013-information-thermodynamics-causal]] (an earlier paper by the same author, on a different subject)

## BibTeX

```bibtex
@article{ito2024geometric,
  title         = {Geometric thermodynamics for the {F}okker--{P}lanck equation: stochastic thermodynamic links between information geometry and optimal transport},
  author        = {Ito, Sosuke},
  journal       = {Information Geometry},
  volume        = {7},
  number        = {Suppl 1},
  pages         = {441--483},
  year          = {2024},
  doi           = {10.1007/s41884-023-00102-3},
  eprint        = {2209.00527},
  archivePrefix = {arXiv}
}
```
