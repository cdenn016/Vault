---
type: concept
title: "Physics from Fisher information"
aliases:
  - "Extreme Physical Information"
  - "EPI"
  - "Fisher-information physics"
  - "Entropic dynamics"
  - "Physics from information geometry"
tags:
  - cluster/info-geometry
  - cluster/participatory
  - project/multi-agent
status: stable
created: 2026-06-19
updated: 2026-12-14
---

# Physics from Fisher information

## Definition

**Physics from Fisher information** names a family of research programs that attempt to *derive* (or at least strongly constrain) the equations of physics by extremizing or constraining an information measure — most often the Fisher information of a probability distribution, sometimes the Shannon/Gibbs entropy. The unifying claim is inferential rather than mechanical: the form of a physical law is read off from a variational principle on a statistical manifold, with the [[Fisher information metric]] supplying the relevant geometry. Four strands are canonical. Frieden's **Extreme Physical Information (EPI)** posits a universal principle $K = I - J \to \text{extremum}$, where $I$ is the Fisher information in the measured data and $J$ the "bound" information of the source; extremizing $K$ is claimed to reproduce the Schrödinger, Klein–Gordon, and Dirac equations and Maxwell's equations alike ([[frieden-1998-physics-fisher]]). Reginatto showed more narrowly that the time-dependent Schrödinger equation follows (via the Madelung hydrodynamic substitution) from minimizing Fisher information subject to the relevant constraints, with $\hbar^2$ entering as the Lagrange multiplier weighting the Fisher term ([[reginatto-1998-fisher-quantum]]). Caticha's **entropic dynamics** derives quantum and gravitational structure from entropic inference plus a metric/symplectic structure on the space of distributions ([[caticha-bartolomeo-reginatto-2015-entropic-dynamics]], [[caticha-2019-entropic-dynamics-qm|caticha-2019-entropic-dynamics]], [[johnson-2011-entropic-dynamics-measurement|johnson-caticha-2011-measurement-problem]]). All of these descend from Jaynes's foundational move of treating statistical mechanics as **MaxEnt inference** rather than mechanics ([[jaynes-1957-information-statistical-mechanics]]).

## Details

The strands differ in how much they claim. Jaynes ([[jaynes-1957-information-statistical-mechanics]]) is the weakest and most secure: equilibrium statistical mechanics *is* MaxEnt inference under macroscopic constraints, no new physics asserted. Reginatto ([[reginatto-1998-fisher-quantum]]) is a clean, limited derivation — minimum Fisher information plus an energy constraint gives Schrödinger, which is genuinely suggestive but does not fix the dynamics uniquely. Caticha's entropic dynamics ([[caticha-bartolomeo-reginatto-2015-entropic-dynamics]], [[caticha-2019-entropic-dynamics-qm|caticha-2019-entropic-dynamics]]) is a sustained framework in which short-step entropic updating, a Fisher metric, and a symplectic structure together reconstruct the Schrödinger equation, and the measurement problem is recast as ordinary Bayesian updating of the agent's state of knowledge ([[johnson-2011-entropic-dynamics-measurement|johnson-caticha-2011-measurement-problem]]) — a reading congenial to the participatory/QBist sympathies of the surrounding cluster. Frieden's EPI ([[frieden-1998-physics-fisher]]) is the most ambitious and the most contested: critics charge that the choice of $J$ is reverse-engineered to the desired equation, so the "derivation" smuggles in its target. A complementary geometric thread is Crooks's **thermodynamic length** ([[crooks-2007-thermodynamic-length]]), where dissipation in a finite-time process is bounded by a Fisher-Rao path length on the manifold of thermodynamic states — an explicit instance of Fisher distance carrying physical (entropic) cost.

### Time and spacetime from Fisher geometry

A separate strand reads time or spacetime itself off Fisher geometry, and each proposal meets the same obstacle: the Fisher tensor is positive semidefinite, so a temporal sign has to be added. Caticha's early entropic dynamics defines duration as Fisher–Rao arc length, "intrinsic time is quantified change" ([[caticha-2002-entropic-dynamics]]), and his information geometry of space takes the Fisher metric as the metric of space, with a relativistic spacetime conjectured under a choice of gauge ([[caticha-2005-information-geometry-space-time]]). Matsueda builds emergent geometries from the Fisher metric and adopts imaginary time because the diagonal Fisher components are nonnegative ([[matsueda-2013-emergent-gr-fisher]], [[matsueda-2014-emergent-spacetime-entanglement-spectrum]]). Calmet and Calmet use complex-valued distributions ([[calmet-2004-statistical-space-time]]). Ito's intrinsic speed is the square root of the Fisher information of time along a Fokker–Planck flow ([[ito-2024-geometric-thermodynamics-fokker-planck]]), and Euclidean formulations of special relativity exchange time and proper time ([[gersten-2003-euclidean-special-relativity]]). The comparison with indefinite constructions, including the determinant form on Hermitian $2\times2$ matrices, is on [[Lorentzian signature from information]].

## Sources

- [[frieden-1998-physics-fisher]] — Extreme Physical Information; the universalist claim.
- [[reginatto-1998-fisher-quantum]] — Schrödinger equation from minimum Fisher information under an energy constraint.
- [[caticha-bartolomeo-reginatto-2015-entropic-dynamics]] — entropic dynamics reconstructing quantum theory from inference plus geometry.
- [[caticha-2019-entropic-dynamics-qm|caticha-2019-entropic-dynamics]] — entropic-dynamics review.
- [[johnson-2011-entropic-dynamics-measurement|johnson-caticha-2011-measurement-problem]] — the quantum measurement problem as Bayesian/entropic updating.
- [[jaynes-1957-information-statistical-mechanics]] — statistical mechanics as MaxEnt inference, the root of the whole lineage.
- [[crooks-2007-thermodynamic-length]] — Fisher-Rao thermodynamic length bounding dissipation; Fisher distance as physical cost.
- [[caticha-2002-entropic-dynamics]] — duration defined as Fisher–Rao arc length.
- [[caticha-2005-information-geometry-space-time]] — the Fisher metric as the metric of space; spacetime conjectured under a gauge choice.
- [[matsueda-2013-emergent-gr-fisher]], [[matsueda-2014-emergent-spacetime-entanglement-spectrum]] — emergent geometry from the Fisher metric with imaginary time.
- [[calmet-2004-statistical-space-time]] — a statistical spacetime metric from complex-valued distributions.
- [[ito-2024-geometric-thermodynamics-fokker-planck]] — Fisher information of time and intrinsic speed along Fokker–Planck flows.
- [[gersten-2003-euclidean-special-relativity]] — Euclidean special relativity with time and proper time exchanged.
- [[nelson-1967-brownian-motion]] — stochastic mechanics: the Schrödinger equation derived from a conservative diffusion, with osmotic velocity $u=\nu\,\nabla\ln\rho$ a Fisher-information gradient; the historical headwater of the entropic-dynamics lineage.

## See also

- [[Fisher information metric]]
- [[Natural gradient]]
- [[Participatory realism (it from bit)]]
- [[Lorentzian signature from information]]
