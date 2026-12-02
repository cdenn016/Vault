---
type: paper
title: "Transforming Exploratory Creativity with DeLeNoX"
aliases:
  - "Liapis et al. 2013"
  - "Liapis 2013 DeLeNoX"
  - "DeLeNoX"
authors:
  - "Antonios Liapis"
  - "Héctor P. Martínez"
  - "Julian Togelius"
  - "Georgios N. Yannakakis"
year: 2013
venue: "Proceedings of the Fourth International Conference on Computational Creativity (ICCC 2013), pp. 56-63"
arxiv: "2103.11715"
url: "https://arxiv.org/abs/2103.11715"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# Transforming Exploratory Creativity with DeLeNoX

> [!info] Citation
> Liapis, A., Martínez, H. P., Togelius, J., & Yannakakis, G. N. (2013). *Transforming Exploratory Creativity with DeLeNoX*. In *Proceedings of the Fourth International Conference on Computational Creativity (ICCC 2013)* (pp. 56–63). Preprint: [arXiv:2103.11715](https://arxiv.org/abs/2103.11715).

[Local PDF](../pdfs/liapis-2013-delenox.pdf), 9 pages; retrieved December 2, 2026 (arXiv:2103.11715v1 [cs.AI], 22 Mar 2021). Reading basis: extracted text of the full preprint read.

## TL;DR
DeLeNoX (Deep Learning Novelty Explorer) automates computational creativity by alternating between *exploration* phases—using Feasible-Infeasible Novelty Search (FINS) over CPPN-NEAT phenotypes—and *transformation* phases, in which a denoising autoencoder compresses the discovered artifacts into a low-dimensional latent code that redefines the distance metric for the next exploration phase. This couples evolutionary search with an adapting representation of interestingness, operationalizing Boden's exploratory-to-transformational creativity and Schmidhuber's compression-progress drive.

## Problem & setting
Novelty Search abandons fixed objectives to explore diverse phenotypes, but every evolutionary search remains biased by its representation, variation operators, feasibility constraints, and fixed behavioral distance metric. In constrained procedural content generation (here, 2D arcade spaceship sprites encoded by [[Compositional Pattern Producing Network (CPPN)]]s evolved with NEAT), a static distance metric over-explores regions favored by the current CPPN complexity and leaves valid regions of design space undiscovered.

## Method
DeLeNoX alternates two coupled loops (Fig. 1):
1. **Exploration phase (Feasible-Infeasible Novelty Search):** A two-population evolutionary algorithm maintains a feasible population (satisfying domain believability constraints for 2D spaceships) optimized for novelty—distance to $k$-nearest neighbors in the archive—and an infeasible population driven toward constraint satisfaction.
2. **Transformation phase (Denoising Autoencoder):** A denoising autoencoder is trained on the archive of feasible spaceships discovered so far to learn a compact, low-dimensional nonlinear representation of their variations. The trained encoder's latent space then replaces the previous distance function for the subsequent exploration phase, shifting search pressure along dimensions tailored to the current population's complexity.

The paper situates this alternation between Boden's exploratory vs. transformational creativity (adjusting search bias without breaking hard domain constraints) and Schmidhuber's theory of creativity as the drive for *compression progress* (preferring patterns that are neither trivially compressible nor incompressible noise, but where the internal model can still improve its compression).

## Key results
Applied to 2D arcade spaceship generation with CPPN-NEAT, alternating FINS with autoencoder-redefined distance metrics discovers a substantially broader visual variety of feasible spaceships than fixed-metric novelty search, adapting to the increasing structural complexity of evolved CPPNs across cycles.

## Relevance to this research
DeLeNoX is the direct conceptual ancestor of observer-coupled evolutionary discovery: it pairs a CPPN-NEAT generator with a learned neural representation that continually updates what counts as novel. Whereas DeLeNoX trains a small denoising autoencoder from scratch on the evolving archive (which can suffer from narrow, substrate-only features as noted by [[kumar-2024-asal]]) and uses deterministic nearest-neighbor distance, an EFE/BALD-driven Picbreeder replaces the from-scratch autoencoder with a frozen pretrained visual foundation model ([[oquab-2023-dinov2]] / [[radford-2021-clip]]) plus an online Bayesian observer ([[houlsby-2011-bald]], [[lakshminarayanan-2017-deep-ensembles]]) whose epistemic uncertainty dynamically shifts as the observer learns the evolving distribution. See [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Methods: [[Compositional Pattern Producing Network (CPPN)]], [[Variational autoencoder (VAE)]]
- Concepts: [[Bayesian Active Learning by Disagreement (BALD)]], [[Expected Free Energy]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[stanley-2007-cppn]], [[secretan-2008-picbreeder]], [[nguyen-2015-innovation-engines]], [[kumar-2024-asal]]

## BibTeX
```bibtex
@inproceedings{liapis2013delenox,
  author    = {Liapis, Antonios and Mart{\'i}nez, H{\'e}ctor P. and Togelius, Julian and Yannakakis, Georgios N.},
  title     = {Transforming Exploratory Creativity with {DeLeNoX}},
  booktitle = {Proceedings of the Fourth International Conference on Computational Creativity (ICCC 2013)},
  pages     = {56--63},
  year      = {2013},
  eprint    = {2103.11715},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI}
}
```
