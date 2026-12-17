---
type: paper
title: "Diffusion maps"
aliases:
  - "Coifman Lafon 2006 diffusion maps"
authors:
  - "Coifman, Ronald R."
  - "Lafon, Stéphane"
year: 2006
doi: "10.1016/j.acha.2006.04.006"
venue: "Applied and Computational Harmonic Analysis"
url: https://doi.org/10.1016/j.acha.2006.04.006
tags:
  - cluster/info-geometry
  - cluster/attention
  - project/transformer
  - project/multi-agent
  - field/mathematics
  - field/cs-ml
created: 2026-12-14
---

# Diffusion maps

> [!info] Citation
> Ronald R. Coifman and Stéphane Lafon (2006). *Diffusion maps*. Applied and Computational Harmonic Analysis 21(1), 5–30. doi:10.1016/j.acha.2006.04.006.

> [!info] Record and read depth
> Metadata verified against the Crossref record (volume 21, issue 1, pages 5–30, July 2006) and the header of the published article (received 29 October 2004, revised 19 March 2006, accepted 2 April 2006, available online 19 June 2006). The issue number and page range were added to the metadata supplied for this note; nothing else differed. Written from the abstract and from Section 3 of the published text (the construction of the anisotropic family, Theorem 2, and the cases $\alpha=0$, $\tfrac12$ and $1$ with Proposition 3), read in a hosted copy of the article. The proofs in Appendix B and the sections on diffusion distances, finite samples and applications were not read.

## TL;DR

Coifman and Lafon use eigenfunctions of Markov matrices built from a kernel on a data set as coordinates, the diffusion maps, and define diffusion distances by iterating the Markov matrix, which gives a family of geometries indexed by scale. Section 3 introduces a one-parameter family of anisotropic diffusions obtained as small-scale limits of a graph-Laplacian random walk on a renormalized kernel. The parameter $\alpha$ fixes how much the density of the sampled points influences the limit: $\alpha=0$ is the classical normalized graph Laplacian and carries the density, $\alpha=\tfrac12$ gives a Fokker–Planck diffusion, and $\alpha=1$ recovers the Laplace–Beltrami operator of the underlying submanifold and its Neumann heat kernel independently of how the points are distributed.

## Problem & setting

The data are points on a compact smooth submanifold $\mathcal M\subset\mathbb R^n$ with density $q$, and the starting kernel is rotation invariant in the ambient distance, $k_\epsilon(x,y)=h(\|x-y\|^2/\epsilon)$. A normalized graph Laplacian built directly from such a kernel mixes the geometry of $\mathcal M$ with the statistics of the sample. The paper separates the two. The Laplace–Beltrami operator $\Delta$ is taken positive semidefinite, and in Section 3 the data set is the whole manifold.

## Method

The construction of Section 3.1 fixes $\alpha\in\mathbb R$, forms $q_\epsilon(x)=\int k_\epsilon(x,y)q(y)dy$, renormalizes the kernel to $k_\epsilon^{(\alpha)}(x,y)=k_\epsilon(x,y)/(q_\epsilon^\alpha(x)q_\epsilon^\alpha(y))$, and then applies the graph-Laplacian normalization $p_{\epsilon,\alpha}(x,y)=k_\epsilon^{(\alpha)}(x,y)/d_\epsilon^{(\alpha)}(x)$ with $d_\epsilon^{(\alpha)}(x)=\int k_\epsilon^{(\alpha)}(x,y)q(y)dy$. The Markov operator is $P_{\epsilon,\alpha}f(x)=\int p_{\epsilon,\alpha}(x,y)f(y)q(y)dy$ and its generator is $L_{\epsilon,\alpha}=(I-P_{\epsilon,\alpha})/\epsilon$.

## Key results

Theorem 2 identifies the limit of $L_{\epsilon,\alpha}$ on the span of finitely many Neumann eigenfunctions: after the substitution $\phi=fq^{1-\alpha}$ it is a symmetric Schrödinger operator, the Laplace–Beltrami operator plus a potential built from $q^{1-\alpha}$. At $\alpha=0$ the potential term is present unless the density is uniform, which the authors note is consistent with Belkin's result for uniform sampling and fails in general. At $\alpha=\tfrac12$ and $q=e^{-U}$ the operator is conjugate to the forward Fokker–Planck equation of the Langevin dynamics $\dot x=-\nabla U(x)+\sqrt2\dot w$. Proposition 3 states that at $\alpha=1$
$$\lim_{\epsilon\to0}L_{\epsilon,1}=\Delta,\qquad\lim_{\epsilon\to0}P_{\epsilon,1}^{t/\epsilon}=e^{-t\Delta}\text{ on }L^2(\mathcal M),$$
so the Markov chain converges to Brownian motion on $\mathcal M$ and the construction approximates the Neumann heat kernel whatever the density of the points.

## Relevance to this research

The attention rows derived in the PIFB2 manuscript, $\pi_{ij}e^{-D_{ij}/\tau_i}/\sum_k\pi_{ik}e^{-D_{ik}/\tau_i}$, normalize each receiver's row by its sum and apply no density renormalization (`manuscripts/pifb2/05_section.tex`, subsection "Attention as source inference"). In the Coifman–Lafon family that is the $\alpha=0$ construction. Section 18 of the manuscript defines the covariant Fisher pullback of an agent's section to the base (`manuscripts/pifb2/18_section.tex`), and Section 20 separates the joint Fisher tensor of a collective law from weighted sums of marginal tensors with attention weights (`manuscripts/pifb2/20_section.tex`; [[dennis-2026-pifb2-refactor-foundations]]). The diffusion-maps theorem adds a third collective datum to that list: the operator that an averaging scheme converges to depends on how the averaged points are distributed, unless the scheme divides that distribution out.

> [!note] Editorial: which operator softmax averaging approximates
> Row-normalized averaging over agents with weights $\exp(-D/\tau)$, $D$ a Kullback–Leibler divergence, has as leading-order generator a second-order operator whose principal part is the Laplace–Beltrami operator of the Fisher metric pulled back to the base, which is how a softmax-attention update can read the Fisher pullback in a continuum limit. Coifman and Lafon assume a kernel isotropic in the ambient Euclidean distance; the replacement of that distance by the Fisher distance uses the divergence–distance relation of Lafferty and Lebanon (2005) and the local-kernel theory of Berry and Sauer (2016). Because plain softmax is the $\alpha=0$ normalization, its limit also carries a drift or potential set by the density of agents' laws; the density-free Laplace–Beltrami operator needs the $\alpha=1$ renormalization, which the manuscript's attention does not contain. When the comparison between neighbors transports laws through a nontrivial connection, the relevant vector-valued generalization is the connection Laplacian of vector diffusion maps ([[singer-2012-vector-diffusion-maps]]; [[Graph synchronization and connection Laplacians]]).

## Cross-links

- Concepts: [[Graph Laplacian]], [[Graph synchronization and connection Laplacians]], [[Fisher information metric]], [[Softmax]], [[Attention Mechanism]], [[Lorentzian signature from information]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[singer-2012-vector-diffusion-maps]]

## BibTeX

```bibtex
@article{coifman2006diffusion,
  author  = {Coifman, Ronald R. and Lafon, St{\'e}phane},
  title   = {Diffusion maps},
  journal = {Applied and Computational Harmonic Analysis},
  volume  = {21},
  number  = {1},
  pages   = {5--30},
  year    = {2006},
  doi     = {10.1016/j.acha.2006.04.006}
}
```
