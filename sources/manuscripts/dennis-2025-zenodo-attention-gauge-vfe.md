---
type: manuscript
title: "Attention and Transformers Are Gauge-Theoretic Variational Free Energy Minimization (Zenodo preprint)"
aliases:
  - "Zenodo GL(K) attention preprint"
authors: [Dennis R. C.]
year: 2025
doi: 10.5281/zenodo.18971741
url: https://zenodo.org/records/18971741
status: published preprint
tags:
  - cluster/attention
  - cluster/gauge-theory
  - cluster/vfe
  - project/transformer
  - field/cs-ml
  - field/physics
created: 2026-12-15
---

# Attention and Transformers Are Gauge-Theoretic Variational Free Energy Minimization (Zenodo preprint)

> [!info] Public record
> Robert C. Dennis, Zenodo preprint, CC-BY-4.0, concept DOI [10.5281/zenodo.17781228](https://doi.org/10.5281/zenodo.17781228). The metadata field `publication_date` reads 2025-12-01 on every version; the verifiable date of each version is its creation timestamp:
>
> | Version DOI | Created | File |
> | --- | --- | --- |
> | 10.5281/zenodo.17781229 | 2025-12-01 | `JMLR Attention RD Dennis Manuscript.pdf` |
> | 10.5281/zenodo.18624369 | 2026-02-12 | `GLk_attention_manuscript.pdf` |
> | 10.5281/zenodo.18915887 | 2026-03-08 | `GLk_attention_manuscript.pdf` |
> | 10.5281/zenodo.18915908 | 2026-03-08 | `GLk_attention_manuscript.pdf` (same size as 18915887) |
> | 10.5281/zenodo.18971741 | 2026-03-12 | `GLk_attention_manuscript.pdf` |
>
> Public dated versions of the manuscript described in [[gl-k-attention]].

Read from the abstract and a text search of each version's PDF for holonomy, flatness, cocycle and pure gauge. The empirical sections are not recorded here.

## Content relevant to priority

All versions model tokens as Gaussian agents on a statistical fiber bundle and derive $\beta_{ij}=\operatorname{softmax}(-D_{\mathrm{KL}}[q_i\|\Omega_{ij}q_j]/\tau)$ from a mixture-of-sources free energy, with vertex transport $\Omega_{ij}=\exp(\phi_i)\exp(-\phi_j)$. Standard dot-product attention is recovered after isotropic and flat-connection limits.

- **2025-12-01 (v1).** The geometric construction is said to support non-trivial holonomy of belief transport, but the implementation treats transport as local frame rotations "without considering holonomy or global topology", and path-dependent transport and non-flat connections are listed as future work.
- **2026-03-08 (Section 6.3).** Vertex transport is pure gauge, so the discrete holonomy $\Omega_{ij}\Omega_{jk}\Omega_{ki}=I$ vanishes on every closed loop for any learned frames: any transport $g_ig_j^{-1}$ satisfies the cocycle condition and the bundle is automatically flat, a theorem of the architecture. Standard transformers sit in the same flat regime. In the general discrete gauge theory on a token graph each edge would carry an independent group element and loop holonomy would be unconstrained, giving path-dependent meaning transport. A conjecture (flat bundle optimality) proposes that language has evolved toward minimal holonomy.
- **2026-03-12 (introduction added).** States that non-trivial curvature and holonomy require independent connection variables on edges transforming as $\Omega_{ij}\mapsto g_i\Omega_{ij}g_j^{-1}$, and that promoting $\Omega_{ij}$ to an independent edge variable is future work.

## Relevance to this research

Dated public statement that vertex-local frames are exactly the flat sector, that the shared-frame (standard transformer) case is pure gauge, and that curvature needs independent edge links with the lattice transformation law. These are the structural facts [[salahshour-2026-collective-hold-in-common]] uses for shared-frame models (its Eq. 2 and Proposition 3), stated here for $\mathrm{GL}(K)$ with Gaussian fibers six months earlier. The consensus-under-holonomy statement is not in any version. See [[Public priority record]].

## Cross-links

- [[gl-k-attention]], [[GL(K) gauge-equivariant attention]], [[Holonomy]], [[Public priority record]]
