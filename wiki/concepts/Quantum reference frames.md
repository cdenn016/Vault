---
type: concept
title: "Quantum reference frames"
aliases:
  - "QRF"
  - "QRFs"
  - "Quantum reference frame"
  - "Frame covariance"
  - "Reference Frames"
  - "referenceframes"
  - "Reference frames"
tags:
  - cluster/gauge-theory
  - cluster/participatory
  - project/multi-agent
status: draft
created: 2026-06-19
updated: 2026-12-14
---

# Quantum reference frames

## Definition

A *quantum reference frame* (QRF) is a physical reference frame — an orientation, a phase, a position, a clock — that is promoted from an idealized external scaffold to a *dynamical quantum system* in its own right, with its own degrees of freedom, superpositions, and entanglement. Standard quantum mechanics tacitly attaches measurements to a classical rigid rod and clock that carry no quantum state; the QRF program drops that idealization and asks how physical descriptions transform when one changes from one quantum frame to another that may itself be delocalized relative to the first. The central result of [[giacomini-2019-qrf-covariance]] is that the laws of physics can be made *covariant* under such quantum changes of perspective: an explicit unitary "QRF transformation" maps states and observables from particle A's frame to particle B's, generalizing the classical Galilean change of origin, and the Schrödinger dynamics retain their form under it. Properties once thought absolute become frame-relative — a state that is a sharp product state in one QRF can appear entangled and indefinite in another. The operational substrate was laid out earlier by [[bartlett-2007-reference-frames|bartlett-rudolph-spekkens-2007-reference-frames]], who separate *speakable* information (communicable bit strings) from *unspeakable* information (a direction, a phase) that is meaningful only relative to a shared physical frame, with the missing-frame symmetry group $G$ controlling what survives comparison. [[vanrietvelde-2020-qrf-perspective-neutral|vanrietvelde-2020-change-of-perspective]] then recast the whole construction in gauge-theoretic language: a redundant *perspective-neutral* (gauge-invariant) total description exists, and each observer's view is one gauge slice of it, so switching frames is gauge-fixing followed by re-fixing. The deepest version of the stance, [[rovelli-1996-relational-qm]], denies any observer-independent state at all — quantities are defined only relative to a reference system, and there is no view from nowhere.

## Details

The four sources form a ladder of increasing structure. Rovelli supplies the ontological floor (no absolute states; all quantities relational), Bartlett–Rudolph–Spekkens the operational accounting (frames as physical tokens that degrade with use; the missing-frame symmetry group fixes the invariant/relative split), Giacomini et al. the concrete covariant transformation operator, and Vanrietvelde et al. the explicit identification *frame change = gauge transformation* within constrained-Hamiltonian / principal-bundle formalism. The finding that entanglement and superposition are frame-relative fits the relational reading also shared with [[QBism]], where states are agent-relative probability assignments rather than ontic facts.

### Deriving the frame group instead of assuming it

The QRF literature usually fixes the classical symmetry group first and asks how quantum frames carry it. [[hohn-2016-lorentz-quantum-communication]] reverses the order. Two observers who have never met exchange a classical request and a physical system, and the relation between their frames is defined as the smallest group of translations between physically distinguished encodings. With a qubit whose observables are universally measurable on other systems the group is $\mathrm O(3)$; when outcomes are physical magnitudes, so that measurement devices must preserve the order between observables and the zero observable, it becomes the orthochronous Lorentz group times a global scale. This is the operational counterpart of the frame group posited for the Hermitian two-component sector of the PIFB2 manuscript; see [[Lorentzian signature from information]].

## Sources

- [[giacomini-2019-qrf-covariance]] — promotes the reference frame to a quantum system; explicit covariant QRF transformation operator; entanglement/superposition shown frame-relative.
- [[bartlett-2007-reference-frames|bartlett-rudolph-spekkens-2007-reference-frames]] — operational theory of QRFs; speakable vs. unspeakable information; missing frame ⇔ superselection rule; frames as physical, degradable systems.
- [[vanrietvelde-2020-qrf-perspective-neutral|vanrietvelde-2020-change-of-perspective]] — perspective-neutral (gauge-invariant) description; frame change = gauge-fixing then re-fixing; QRF physics as Dirac quantization of a gauge theory.
- [[rovelli-1996-relational-qm]] — relational stance: no observer-independent state; quantities defined only relative to a reference system; "no view from nowhere."
- [[hohn-2016-lorentz-quantum-communication]] — the frame group derived as the minimal translating group between observers communicating with quantum systems: $\mathrm O(3)$ from a qubit root, $\mathbb R^+\times\mathrm O^+(3,1)$ when outcomes are physical magnitudes.

## See also

- [[Gauge transformation]]
- [[Participatory realism (it from bit)]]
- [[QBism]]
- [[Parallel transport]]
- [[Holonomy]]
- [[Lorentzian signature from information]]

## Fields's operational and semantic reference frames

Fields and collaborators use reference frames to characterize the stable distinctions that let an observer identify a system and read changing pointer values. In the minimal-physicalist setting, finite boundary communication is interpreted through those reference procedures; the Chu-space and Channel-Theory papers give a related language of classifications and compatible semantic maps. This use overlaps with physical reference-frame theory but should not erase the distinction between a unitary quantum perspective transformation, a classification map, and a classical GL(K) gauge transformation. [[fields-2021-minimal-physicalism-as-a-scale-free-substrate-for-cognition-and-consciousness]], [[fields-2019-sharing-nonfungible-information-requires-shared-nonfungible-information]], [[fields-2019-chu-spaces-i-category-theory]], [[fields-2019-chu-spaces-ii-object-identification]]

> [!note] Editorial: Scope of frame comparisons
> Neither gauge covariance nor frame alignment alone removes disagreement between different probability laws. [[Chris Fields and physics as communication]] maps the papers and their assumptions.
