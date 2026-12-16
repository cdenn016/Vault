---
type: project
title: Public priority record
aliases:
  - Priority record
  - Zenodo priority record
tags:
  - project/transformer
  - project/multi-agent
  - cluster/gauge-theory
status: draft
created: 2026-12-15
updated: 2026-12-15
---

# Public priority record

This page records which ideas of the gauge-VFE program have a public, dated, DOI-stamped record, which version of which preprint first carries each one, and where the boundary lies against concurrent third-party work. It was assembled on December 15, 2026 after [[salahshour-2026-collective-hold-in-common]] (arXiv, September 19, 2026) appeared with a private-representation gauge framework for collectives. Only published records count here; unpublished manuscripts in `manuscripts/` and the explainer-video narration carry no public date.

> [!important] Dates
> Every Zenodo version of these preprints shows `publication_date: 2025-12-01` in its metadata, because Zenodo carries that author-set field across versions. The verifiable date of a version is its creation timestamp, listed in each source note. Cite content by the first version that contains it.

## Dated claims

| Claim | First public version | Created |
| --- | --- | --- |
| Agents hold private coordinate systems; only gauge-invariant, consensus-based relational quantities are objective | [[dennis-2025-zenodo-inertia-of-belief]] v1 (10.5281/zenodo.17780842) | 2025-12-01 |
| Belief-carrying agents as bundle sections with gauge frames, transport $\Omega_{ij}=e^{\phi_i}e^{-\phi_j}$, KL-softmax coupling, consensus as small KL between transported beliefs | [[dennis-2025-zenodo-participatory-it-from-bit]] (10.5281/zenodo.17781259) | 2025-12-01 |
| Flat connection returns beliefs unchanged around loops; curvature gives holonomy and path dependence; Wilson loops named as an extension | [[dennis-2025-zenodo-participatory-it-from-bit]] | 2025-12-01 |
| KL-softmax attention derived from a mixture-of-sources free energy over Gaussian agents with gauge transport | [[dennis-2025-zenodo-attention-gauge-vfe]] v1 (10.5281/zenodo.17781229) | 2025-12-01 |
| Implemented gauge attention without MLPs or learned weight matrices | [[dennis-2025-zenodo-gauge-transformer-validation]] (10.5281/zenodo.17781196) | 2025-12-01 |
| Agent-relative mass and geometry, objectivity through inter-agent consensus | [[dennis-2025-zenodo-inertial-mass-information]] v1 (10.5281/zenodo.17781291) | 2025-12-01 |
| Vertex-local transport $g_ig_j^{-1}$ is pure gauge, every loop holonomy is $I$, the bundle is automatically flat; standard transformers occupy the flat sector; a general token-graph gauge theory needs an independent group element per edge | [[dennis-2025-zenodo-attention-gauge-vfe]] Sec. 6.3 (10.5281/zenodo.18915887) | 2026-03-08 |
| Non-trivial holonomy requires independent edge variables transforming as $\Omega_{ij}\mapsto g_i\Omega_{ij}g_j^{-1}$ | [[dennis-2025-zenodo-attention-gauge-vfe]] introduction (10.5281/zenodo.18971741) | 2026-03-12 |

## Boundary against Salahshour (2026)

The overlap with [[salahshour-2026-collective-hold-in-common]] is in framing and in the flat-sector structure. Its relabeling law $U_{ij}\mapsto h_iU_{ij}h_j^{-1}$ and its identification of shared-frame models with node-factorized, globally flat translations correspond to the March 2026 statements above, which were made for $\mathrm{GL}(K)$ with Gaussian fibers.

No public version of the program states what a collective can share when holonomy is non-trivial: every published version keeps transport vertex-local and defers curved links. The statement that compatible collective states are the joint fixed space of the loop holonomies is therefore public first in Salahshour's paper, and the underlying kernel relation is older than both ([[singer-2012-vector-diffusion-maps]], [[gao-2021-synchronization-geometry]], [[hansen-ghrist-2021-discourse-sheaves]]; see [[Graph synchronization and connection Laplacians]] and [[Cellular sheaves and sheaf Laplacians]]).

Salahshour's scope (compact groups, unitary and reciprocal translations, equal dimensions, fixed exogenous weights, specified rather than learned dictionaries, deterministic states) excludes the program's later constructions: noncompact $\mathrm{GL}(K)$ links and their unipotent blind spot ([[Holonomy]]), directed and low-rank links, KL-routed weights, learned or inferred link fields ([[dennis-2026-edge-latent-links]], [[dennis-2026-dynamic-links]], [[dennis-2026-link-curvature]]). Those exist only in unpublished manuscripts and have no public date.

> [!note] Editorial: an earlier preprint
> A May 2025 Preprints.org record, *Epistemic Gauge Theory: Emergence of U(1) Interactions from Agent Based Inference Dynamics* (doi 10.20944/preprints202505.1773.v1), was named in an external summary but has not been checked; it is not in the table until its record is read.

## See also

- [[VFE Transformer Program]]
- [[Holonomy]]
- [[GL(K) gauge-equivariant attention]]
- [[Statistical physics of social systems and collective behavior]]
