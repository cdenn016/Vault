---
type: concept
title: "Lorentzian signature from information"
aliases:
  - "Lorentz group from communication"
  - "Fisher spacetime proposals"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - cluster/info-geometry
  - project/multi-agent
status: draft
created: 2026-12-14
updated: 2026-12-14
---

# Lorentzian signature from information

## Definition

The signature problem asks how an information-theoretic construction can produce the indefinite signature, the dimension 3+1 and the causal cone of physical spacetime. It has three separable parts. The algebraic part asks for an object that carries $\mathrm{SO}^+(1,3)$ and an invariant quadratic form of signature $(1,3)$. The kinematic part asks why the frames of different observers or agents should be related by that group. The dynamical part asks for a propagation law whose characteristic cone is that light cone. The PIFB2 manuscript draws the same distinction at the start of its Lorentz section (`manuscripts/pifb2/19_section.tex`; [[dennis-2026-pifb2-refactor-foundations]]) and states there that the covariant Fisher pullback is positive semidefinite, so an indefinite form needs a construction of a different type.

## Positivity of the Fisher metric

Published attempts to read time or spacetime from Fisher geometry each supply the temporal sign by a separate assumption. Caticha's entropic dynamics defines duration as Fisher–Rao arc length and takes the Fisher metric as the metric of space, with a relativistic spacetime conjectured under a choice of gauge ([[caticha-2002-entropic-dynamics]], [[caticha-2005-information-geometry-space-time]]). Matsueda observes that the diagonal Fisher components are nonnegative and adopts imaginary time ([[matsueda-2013-emergent-gr-fisher]], [[matsueda-2014-emergent-spacetime-entanglement-spectrum]]). Calmet and Calmet use complex-valued probability distributions ([[calmet-2004-statistical-space-time]]). Ito's intrinsic speed along a Fokker–Planck flow, the Fisher information of time, is a nonnegative quantity ([[ito-2024-geometric-thermodynamics-fokker-planck]]), and the Euclidean formulations of special relativity exchange coordinate time and proper time to work with a Euclidean four-metric ([[gersten-2003-euclidean-special-relativity]]). The wider family is on [[Physics from Fisher information]].

## The determinant form on Hermitian 2×2 matrices

The algebraic part has a standard classical realization. Writing a Hermitian $2\times2$ matrix as $X=x^\mu\sigma_\mu$ gives $\det X=(x^0)^2-|\boldsymbol x|^2$; congruence by $\mathrm{SL}(2,\mathbb C)$ acts as $\mathrm{SO}^+(1,3)$, and the positive definite matrices form the open future cone. Coherency matrices of classical polarized light realize the construction without quantum amplitudes ([[han-1997-stokes-minkowski]]); the group-theoretic details used by the manuscript are in [[simon-2006-hamilton-lorentz]], and local filtering of qubits acts by the same congruences ([[verstraete-2001-local-filtering]]). Under this identification the Loewner intervals are the causal double cones ([[sunder-2010-double-cones-intervals]]). The Hessian metric of a Lorentzian quadratic form is the flat Lorentzian metric, and the forward cone of the determinant is a cone over hyperbolic space, here $\mathrm{SL}(2,\mathbb C)/\mathrm{SU}(2)$ ([[totaro-2004-curvature-hessian-metric]]; [[Hyperbolic geometry]]).

The determinant meets information measures in four places. The Hessian identity for Lorentzian polynomials relates $\operatorname{Hess}\log f$ to $\operatorname{Hess}f$ and the gradient of $f$ ([[branden-2020-lorentzian-polynomials]]), and for centered normal laws the affine charts of the mixture and exponential connections are the covariance and the precision ([[globke-2021-asymptotic-geodesics-normal-distributions]]). Minkowski's determinant inequality follows from the entropy power inequality specialized to Gaussians ([[dembo-1991-information-theoretic-inequalities]]). For linear normal experiments with known covariance, one experiment is more informative than another in Blackwell's sense exactly when the difference of their Fisher information matrices is positive semidefinite ([[hansen-1974-linear-normal-experiments]], [[goel-2003-experiment-always-better]]; [[Statistical experiment comparison and deficiency]]).

> [!note] Editorial: specialization to the rank-two sector
> With $f=\det$ on Hermitian $2\times2$ matrices, $\operatorname{Hess}\log\det$ is minus the Fisher metric $\operatorname{tr}(M^{-1}XM^{-1}Y)$ of the circular complex Gaussian $\mathcal{CN}(0,M)$, so the identity of Brändén and Huh ties the determinant form to that Fisher metric and the entropy one-form $d\log\det M$. On the same matrices $\det^{1/2}$ is the Minkowski length of a future timelike vector, so Minkowski's determinant inequality is a reverse triangle inequality, and the Blackwell order of linear Gaussian experiments is the cone order. The sources state these results for general Lorentzian polynomials, real symmetric matrices and real experiments; the specializations are the maintainer's.

## Frames: the Lorentz group from communication

Höhn and Müller derive the kinematic part operationally. Observers who have never met, and who agree only on the order between observables and on the zero observable, must translate between their descriptions by the orthochronous Lorentz group times a global scale; with bare outcome labels and a qubit root the group is $\mathrm O(3)$ ([[hohn-2016-lorentz-quantum-communication]]; [[Quantum reference frames]]). Müller and Masanes show that if systems carrying minimal direction information interact continuously and reversibly in $d$ spatial dimensions, then $d=3$ and the systems are qubits ([[muller-2013-three-dimensionality-qubit]]). Both take quantum theory as an input. The PIFB2 construction uses classical second moments of a declared complex rank-two message sector and posits the frame group, so the operational derivation is its closest published counterpart.

## Dimension: two-level degeneracies

A generic Hermitian $2\times2$ family near a degeneracy varies, after a common shift, with only three independent combinations of its parameters, because the traceless Hermitian $2\times2$ matrices span three dimensions. Froggatt and Nielsen read this as the origin of three space dimensions and of a Weyl equation at low energy, and Volovik obtains the same structure at a Fermi point of codimension three, with an emergent vierbein ([[froggatt-2002-lorentz-three-dimensions]], [[volovik-2013-topology-quantum-vacuum]]). Both arguments assume Hamiltonian dynamics and a selected two-level sector.

## Dynamics: cones and propagation

A causal cone is a property of a propagation law. The heat equation is the gradient flow of the Dirichlet energy, and the wave equation is a second-order gradient flow of the same energy ([[serra-2016-hyperbolic-cauchy-minimization]]). The heat flow is smoothing, irreversible and dissipative, with a Gaussian kernel, while the wave flow is conservative and time reversible, and the damped wave equation interpolates between them ([[zuazua-2020-time-asymptotics-heat-dissipative-wave]]). The Gaussian heat kernel is positive everywhere at every positive time, so the heat flow has no finite propagation speed.

> [!note] Editorial: propagation speed
> The last sentence is an inference from the kernel the sources display, not a statement either source makes. That the damped wave equation tends to the heat equation as the inertia vanishes is a standard fact (the Smoluchowski–Kramers limit); it is not in the two ingested sources. On the geometric side, a timelike vector field $V$ with $\nabla V=\mathrm{Id}$ for the Levi-Civita connection of a semi-Riemannian metric forces the local cone form $-dr^2+r^2g$ ([[alekseevsky-2023-indecomposable-cones]], [[fedorova-2014-cone-manifolds]]).

> [!note] Editorial: bearing on belief dynamics
> Natural-gradient belief dynamics are first-order and dissipative, so the heat-against-wave contrast is the relevant comparison when asking whether the inference dynamics can carry a light cone. The cone characterization is the relevant result when a Hermitian moment section is soldered to a base and its transport is torsion-free.

## In this work

The manuscript proves the algebraic part exactly under its channel hypothesis and lists what the identification with physical spacetime still requires: selection of the representation and readout, rank and descent conditions, calibration of time and force, and causal dynamics (`19_section.tex`; [[dennis-2026-pifb2-refactor-foundations]]). The sources on this page add three things. The frame group has an operational derivation in quantum theory, three space dimensions follow from generic two-level degeneracies under Hamiltonian dynamics, and every located Fisher-spacetime proposal adds the temporal sign as a separate assumption.

## Sources

- [[hohn-2016-lorentz-quantum-communication]] — Lorentz group times scale as the minimal translating group between observers communicating with quantum systems.
- [[muller-2013-three-dimensionality-qubit]] — three spatial dimensions and the qubit from direction-carrying systems with continuous reversible interaction.
- [[froggatt-2002-lorentz-three-dimensions]] — Weyl equation and three space dimensions from a generic two-level degeneracy.
- [[volovik-2013-topology-quantum-vacuum]] — Fermi points of codimension three, emergent vierbein and Weyl fermions.
- [[sunder-2010-double-cones-intervals]] — positive Hermitian matrices as the future cone; Loewner intervals as double cones.
- [[totaro-2004-curvature-hessian-metric]] — Hessian metrics of homogeneous forms; the determinant cone over hyperbolic space.
- [[branden-2020-lorentzian-polynomials]] — Hessian identity relating $\log f$ and $f$ for Lorentzian polynomials.
- [[globke-2021-asymptotic-geodesics-normal-distributions]] — affine charts of the mixture and exponential connections on normal laws.
- [[dembo-1991-information-theoretic-inequalities]] — Minkowski's determinant inequality from the entropy power inequality.
- [[hansen-1974-linear-normal-experiments]] — Blackwell comparison of linear normal experiments by the Loewner order.
- [[goel-2003-experiment-always-better]] — the same criterion with known covariances, as the Loewner order of Fisher matrices.
- [[caticha-2002-entropic-dynamics]] — duration as Fisher–Rao arc length.
- [[caticha-2005-information-geometry-space-time]] — the Fisher metric as the metric of space.
- [[matsueda-2013-emergent-gr-fisher]] — emergent geometry from the Fisher metric with a Euclidean time axis.
- [[matsueda-2014-emergent-spacetime-entanglement-spectrum]] — imaginary time forced by nonnegative Fisher components.
- [[calmet-2004-statistical-space-time]] — a statistical spacetime metric from complex-valued distributions.
- [[ito-2024-geometric-thermodynamics-fokker-planck]] — Fisher information of time and intrinsic speed along Fokker–Planck flows.
- [[gersten-2003-euclidean-special-relativity]] — special relativity with time and proper time exchanged, Euclidean four-metric.
- [[serra-2016-hyperbolic-cauchy-minimization]] — the wave equation as a second-order flow of the energy whose gradient flow is the heat equation.
- [[zuazua-2020-time-asymptotics-heat-dissipative-wave]] — heat against dissipative wave: smoothing, irreversibility, the Gaussian kernel and the damped-wave modes.
- [[alekseevsky-2023-indecomposable-cones]] — a timelike field with $\nabla\xi=\mathrm{Id}$ characterizes cones locally.
- [[fedorova-2014-cone-manifolds]] — the same characterization in any signature through a potential $v$ with $v_{,ij}=g_{ij}$.
- [[han-1997-stokes-minkowski]], [[simon-2006-hamilton-lorentz]], [[verstraete-2001-local-filtering]] — classical and filtering realizations of the determinant construction, cited by the manuscript.

## See also

- [[Emergent spacetime and holography]]
- [[Physics from Fisher information]]
- [[Fisher information metric]]
- [[Quantum reference frames]]
- [[Informational reconstruction of quantum theory]]
- [[Statistical experiment comparison and deficiency]]
- [[Symmetric spaces and the SPD cone]]
- [[Hyperbolic geometry]]
- [[Participatory realism and quantum foundations]]
