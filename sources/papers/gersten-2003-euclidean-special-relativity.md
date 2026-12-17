---
type: paper
title: "Euclidean Special Relativity"
aliases:
  - "Gersten 2003 Euclidean special relativity"
authors:
  - "Gersten, Alexander"
year: 2003
doi: "10.1023/A:1025631125442"
url: https://doi.org/10.1023/A:1025631125442
venue: "Foundations of Physics"
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - project/multi-agent
  - field/physics
created: 2026-12-14
---

# Euclidean Special Relativity

> [!info] Citation
> Alexander Gersten (2003). *Euclidean Special Relativity*. Foundations of Physics 33(8), 1237–1251 (August 2003). [DOI](https://doi.org/10.1023/A:1025631125442). Department of Physics, Ben-Gurion University of the Negev. No arXiv version appeared in the records consulted.

## Read depth and record check

Written from the abstract and the bibliographic record only (Crossref; the Springer article page as returned by a search engine; the NASA ADS record, bibcode 2003FoPh...33.1237G, with keywords special relativity, Euclidean 4-space-time, mixed space, Lorentz transformation; the Ben-Gurion University repository). The body of the paper was not read, so no equation or section is cited. The verified metadata match the requested citation (Found. Phys. 33 (2003) 1237). The reference list shown on the Springer page includes two papers by Hans Montanus in Physics Essays, "Special Relativity in an Absolute Euclidean Space-Time" (1991) and "Electrodynamics in an Absolute Euclidean Space-Time" (1997); neither was opened.

## TL;DR

According to its abstract, the paper introduces four new coordinates, related to the usual spacetime coordinates, for which the Euclidean four-dimensional length squared equals the Minkowski interval squared; in these coordinates the Lorentz transformation becomes an $\mathrm{SO}(4)$ rotation, and new invariants are derived. A second approach builds a "mixed space" by interchanging the roles of time and proper time in inertial frames; there too the Lorentz transformation is a four-dimensional rotation in a Euclidean space, which the author offers as a source of new applications. The paper is a kinematic reformulation of special relativity and contains, as far as the abstract shows, no statistical or information-theoretic content.

## Problem & setting

Special relativity in inertial frames, reformulated so that the Lorentz group acts by Euclidean rotations. The assumptions beyond special relativity are not known at this read depth.

## Method

Not read beyond the abstract: a change of coordinates for the first approach, and an exchange of time and proper time for the second.

## Key results

Per the abstract: Lorentz transformations realized as $\mathrm{SO}(4)$ rotations in new coordinates, new scalar invariants, and a mixed space in which the Lorentz transformation is a Euclidean four-rotation.

## Relevance to this research

Gersten's paper is not a Fisher construction; it is a reference point for Euclidean treatments of proper time. In his mixed space the temporal sign is traded away by an exchange of time and proper time, which turns the Lorentzian interval into a Euclidean length. The PIFB2 manuscript ([[dennis-2026-pifb2-refactor-foundations]]) meets the same question from the statistical side: Section 17 (`manuscripts/pifb2/17_section.tex`) defines the information clock as a positive Fisher length along a path (`eq:fisher_clock`) and declines to identify it with physical proper time, and Section 19 starts from the positivity of the covariant Fisher pullback (`eq:lor-fisher-positive`) and, as a separate conditional route, obtains a Lorentzian conformal class from an independently specified time coordinate, a positive spatial tensor and an isotropic signal bound $h_{ab}dx^adx^b\leq c_{\mathrm{sig}}^2dt^2$ (`sec:causal_cone_route`).

> [!note] Editorial:
> Rearranging the Minkowski interval as $c^2dt^2=c^2d\tau^2+|d\mathbf x|^2$ makes coordinate time the Euclidean hypotenuse of proper time and spatial displacement. A positive statistical arc length split into a spatial part and a residual has that algebraic shape, so the Euclidean-relativity papers supply a form against which such a split can be compared, not a mechanism for a temporal sign. Whether Gersten's mixed space is this rearrangement was not checked against the body of the paper. See [[Lorentzian signature from information]].

## Cross-links

- Concepts: [[Lorentzian signature from information]], [[Physics from Fisher information]]
- Themes: [[Emergent spacetime and holography]], [[Participatory realism and quantum foundations]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]]

## BibTeX

```bibtex
@article{gersten2003euclideanspecialrelativity,
  author = {Gersten, Alexander},
  title = {Euclidean Special Relativity},
  journal = {Foundations of Physics},
  volume = {33},
  number = {8},
  pages = {1237--1251},
  year = {2003},
  doi = {10.1023/A:1025631125442},
  url = {https://doi.org/10.1023/A:1025631125442}
}
```
