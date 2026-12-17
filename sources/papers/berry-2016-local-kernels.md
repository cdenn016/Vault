---
type: paper
title: "Local kernels and the geometric structure of data"
aliases:
  - "Berry Sauer 2016 local kernels"
authors:
  - "Berry, Tyrus"
  - "Sauer, Timothy"
year: 2016
arxiv: "1407.1426"
doi: "10.1016/j.acha.2015.03.002"
venue: "Applied and Computational Harmonic Analysis"
url: https://doi.org/10.1016/j.acha.2015.03.002
tags:
  - cluster/info-geometry
  - cluster/attention
  - project/transformer
  - project/multi-agent
  - field/mathematics
  - field/cs-ml
created: 2026-12-14
---

# Local kernels and the geometric structure of data

> [!info] Citation
> Tyrus Berry and Timothy Sauer (2016). *Local kernels and the geometric structure of data*. Applied and Computational Harmonic Analysis 40(3), 439–469. doi:10.1016/j.acha.2015.03.002. arXiv:1407.1426.

> [!info] Record and read depth
> The Crossref record gives Applied and Computational Harmonic Analysis 40(3), 439–469, issue dated May 2016. The arXiv record (math.CA; v1 5 July 2014, v3 6 January 2015) carries no journal reference. The first author's CV lists the article under 2015, while the Crossref record, the second author's publication page and Google Scholar give 2016; this note uses 2016. Written from the arXiv v3 text: abstract, Sections 1 and 2, and Section 3.1 through Theorem 3.12. Theorems 4.19 and 4.20 and the applications of Section 5 are known here only from the introduction and abstract.

## TL;DR

Berry and Sauer generalize the kernels of diffusion maps to local kernels: any nonnegative kernel that decays at least like a Gaussian at scale $\sqrt\epsilon$ about a center that may be shifted by a drift. Evaluated on data sampled from a compact manifold embedded in $\mathbb R^n$, a local kernel gives, in the limit of large data, a discrete representation of the generator of an Itô process on the manifold whose drift and diffusion are the first and second moments of the kernel on the tangent spaces. When the kernel is symmetric the generator is a Laplace–Beltrami operator for a geometry set jointly by the embedding and the kernel, and conversely every Riemannian geometry arises from a suitable local kernel. The step that makes the limit independent of the kernel's unknown normalization is division of the kernel operator by its value on the constant function, the row normalization of the diffusion-maps construction.

## Problem & setting

Diffusion maps (Coifman and Lafon) and Laplacian eigenmaps (Belkin and Niyogi) use radial kernels $h(\|x-y\|^2/\epsilon)$ with exponential decay, which can only recover the geometry that the data inherit from the ambient Euclidean space. Section 2 recalls that, for data with sampling density $q$, the diffusion-maps matrix approximates
$$\mathcal Lf=\Delta f+(2-2\alpha)\nabla f\cdot\frac{\nabla q}{q},$$
with $\alpha$ the exponent of the right normalization, so that $\alpha=1$ removes the sampling bias. The paper asks which operators, and hence which geometries, kernels of a much wider class can represent.

## Method

A local kernel (Definition 3.1) is a function with $0\le K(\epsilon,x,x+\sqrt\epsilon z)\le ce^{-\sigma\|z-\sqrt\epsilon b(x)\|^2}$ for some constants $c,\sigma>0$ and vector field $b$. Its moments (Definition 3.2) are $m(x)=\lim_{\epsilon\to0}\int K(\epsilon,x,x+\sqrt\epsilon\hat z)dz$, $\mu_i(x)=\lim_{\epsilon\to0}\epsilon^{-1/2}\int z_iK(\epsilon,x,x+\sqrt\epsilon\hat z)dz$ and $C_{ij}(x)=\lim_{\epsilon\to0}\int z_iz_jK(\epsilon,x,x+\sqrt\epsilon\hat z)dz$, with integrals over the tangent space $T_x\mathcal M$. They define the Itô process $dx=\mu dt+\sqrt{C}dW_t$ with generator
$$\mathcal Lf=\mu\cdot\nabla f+\tfrac12C_{ij}\nabla_i\nabla_jf.$$
Lemma 3.9 expands $G_\epsilon f(x)=\epsilon^{-d/2}\int_{\mathcal M}K(\epsilon,x,y)f(y)dy=m f+\epsilon(\omega f+\mathcal Lf)+\Omega\epsilon^{3/2}+O(\epsilon^2)$, where the $\epsilon^{3/2}$ term vanishes for skew-free kernels (Definition 3.10), those against which every cubic polynomial in $z$ integrates to zero in the limit, together with the kernel's derivative. The prototypical example (Example 3.7) is the unnormalized Gaussian $K=\exp(-(x-y-\epsilon b)^\top A^{-1}(x-y-\epsilon b)/2\epsilon)$ with position-dependent covariance $A(x)$ and drift $b(x)$, for which $\mu=m\mathcal Ib$ and $C=m\mathcal IA\mathcal I^\top$ with $\mathcal I$ the restriction to the tangent space.

## Key results

Theorem 3.12 states that
$$L_\epsilon f=\frac{(G_\epsilon1)^{-1}G_\epsilon f-f}{\epsilon}\longrightarrow\frac1m\mathcal Lf,$$
and that the same normalization applied to the adjoint kernel gives $m^{-1}$ times the Fokker–Planck operator. Since $G_\epsilon1=m+\epsilon\omega+O(\epsilon^2)$, dividing by it removes the curvature term $\omega$ and estimates the zeroth moment from the data, so the kernel need not be normalized in advance; for the prototypical kernel the factor $1/m$ cancels against the moments and the limit is $b\cdot\nabla f$ plus the second-order term in $A$. According to the introduction, Theorems 4.19 and 4.20 show that every symmetric local kernel corresponds to a Riemannian geometry and that any Riemannian geometry can be represented by an appropriate local kernel. The abstract and introduction describe applications to kernels invariant to chosen features of the data, conformally invariant embeddings, and reconstruction of a global diffeomorphism between data sets observed in different modalities; these were not read.

## Relevance to this research

The normalization of Theorem 3.12 is the row normalization of a softmax: the attention rows derived in the PIFB2 manuscript divide $\pi_{ij}e^{-D_{ij}/\tau_i}$ by its sum over candidate sources (`manuscripts/pifb2/05_section.tex`, subsection "Attention as source inference"). Section 18 of the manuscript defines the covariant Fisher pullback $G_i^\omega$ of an agent's statistical section to the base and treats it as a diagnostic that inference does not read unless a generative or updating law reads it (`manuscripts/pifb2/18_section.tex`; [[dennis-2026-pifb2-refactor-foundations]]). This paper is the theorem that turns a row-normalized kernel average into a second-order generator, which is the form in which an attention update could read that pullback.

> [!note] Editorial: the Kullback–Leibler kernel as a local kernel
> Let agents' laws $\zeta(c)$ form a smooth section over the base and weight senders by $\exp(-D(\zeta(c),\zeta(c'))/\tau)$ with $D$ a Kullback–Leibler divergence. To second order $D\approx\tfrac12(c'-c)^\top G(c)(c'-c)$ with $G$ the Fisher pullback, so the kernel is, to leading order, a prototypical local kernel with $\epsilon=\tau$ and covariance $A=G^{-1}$. Row-normalized averaging then has as leading-order generator a second-order operator whose principal part, $\tfrac12G^{\alpha\beta}\partial_\alpha\partial_\beta$, is that of the Laplace–Beltrami operator of the Fisher pullback (up to the factor fixed by the bandwidth). This is how a softmax-attention update can read the Fisher pullback in a continuum limit. Four conditions separate this from a theorem. The pullback must be nondegenerate and the section must not bring distant base points to nearby laws, or the kernel is not local. The Kullback–Leibler divergence is asymmetric at third order, so the kernel is not skew-free in general and the expansion holds only to order $\epsilon^{3/2}$, with a drift that these sources do not compute. The sampling density of the agents and the prior weights $\pi_{ij}$ enter the drift, as the $\alpha$ normalization of diffusion maps shows. The theorem concerns large samples on a compact embedded manifold, not a fixed finite population.

## Cross-links

- Concepts: [[Fisher information metric]], [[Graph Laplacian]], [[Softmax]], [[Attention Mechanism]], [[Lorentzian signature from information]]
- Related sources: [[dennis-2026-pifb2-refactor-foundations]], [[singer-2012-vector-diffusion-maps]]

## BibTeX

```bibtex
@article{berry2016local,
  author        = {Berry, Tyrus and Sauer, Timothy},
  title         = {Local kernels and the geometric structure of data},
  journal       = {Applied and Computational Harmonic Analysis},
  volume        = {40},
  number        = {3},
  pages         = {439--469},
  year          = {2016},
  doi           = {10.1016/j.acha.2015.03.002},
  eprint        = {1407.1426},
  archivePrefix = {arXiv}
}
```
