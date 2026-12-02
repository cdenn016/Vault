---
type: paper
title: "Picbreeder: Evolving Pictures Collaboratively Online"
aliases:
  - "Secretan et al. 2008"
  - "Secretan et al. 2011"
  - "Secretan 2008 Picbreeder"
authors:
  - "Jimmy Secretan"
  - "Nicholas Beato"
  - "David B. D'Ambrosio"
  - "Adelein Rodriguez"
  - "Adam Campbell"
  - "Kenneth O. Stanley"
year: 2008
venue: "Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '08), pp. 1759-1768; expanded in Evolutionary Computation, 19(3), 373-403 (2011)"
doi: "10.1145/1357054.1357328"
url: "https://doi.org/10.1145/1357054.1357328"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
  - field/psychology
created: 2026-12-02
updated: 2026-12-02
---

# Picbreeder: Evolving Pictures Collaboratively Online

> [!info] Citation
> Secretan, J., Beato, N., D'Ambrosio, D. B., Rodriguez, A., Campbell, A., & Stanley, K. O. (2008). *Picbreeder: Evolving pictures collaboratively online*. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '08)* (pp. 1759–1768). ACM. https://doi.org/10.1145/1357054.1357328
>
> Companion journal study: Secretan, J., Beato, N., D'Ambrosio, D. B., Rodriguez, A., Campbell, A., Folsom-Kovarik, J. T., & Stanley, K. O. (2011). *Picbreeder: A Case Study in Collaborative Evolutionary Exploration of Design Space*. *Evolutionary Computation*, 19(3), 373–403. https://doi.org/10.1162/EVCO_a_00030

> [!note] Access & reading basis
> No legal open-access PDF was available for either the ACM CHI 2008 paper or the MIT Press 2011 journal expansion (OpenAlex `is_oa: false`). This note is compiled from the OpenAlex bibliographic records and full abstracts of both papers.

## TL;DR
Picbreeder is an online Collaborative Interactive Evolution (CIE) platform where Internet users evolve 2D images represented by CPPN-NEAT genomes and—crucially—can branch from and continue evolving images published by other users. By combining incremental structural complexification (NEAT) with open-ended, human-guided branching across a shared phylogeny, Picbreeder demonstrated that recognizable, complex visual artifacts emerge through serendipitous stepping stones that rarely resemble the final target.

## Problem & setting
Interactive Evolutionary Computation (IEC) is suited to domains where fitness is subjective or hard to formalize, but single-user IEC suffers from user fatigue and shallow lineages. Secretan et al. ask whether collaborative branching across an online community, paired with an indirect encoding capable of unbounded complexification, can sustain open-ended discovery of complex visual designs without requiring artistic skill from participants.

## Method
Each image in Picbreeder is encoded as a [[Compositional Pattern Producing Network (CPPN)]] evolved via NeuroEvolution of Augmenting Topologies (NEAT). A user is presented with a grid of candidate phenotypes, selects one or more appealing images as parents to breed the next generation, and may publish any evolved image to the shared repository. Other users can subsequently branch from any published genome, creating a distributed phylogenetic tree of increasingly complex CPPN topologies.

## Key results
Across the online deployment (analyzed further in the 2011 *Evolutionary Computation* case study), collaborative branching produced diverse, recognizable visual concepts (faces, cars, skulls, butterflies, spaceships) whose lineages routinely pivoted across unrelated visual motifs—showing that stepping stones toward complex artifacts are typically discovered through open-ended exploration rather than objective-driven search toward a fixed target. The 2011 study also documents the platform's challenges and shortcomings to guide future CIE systems.

## Relevance to this research
Picbreeder is the empirical benchmark and conceptual motivation for automating open-ended visual evolution: in Picbreeder, humans supply the implicit "interestingness" / epistemic-selection filter that keeps CPPN-NEAT moving through meaningful stepping stones rather than trivial noise or collapsed attractors. Replacing human selection with an online Bayesian observer over frozen visual foundation-model features ([[oquab-2023-dinov2]], [[radford-2021-clip]]) driven by [[Expected Free Energy]] / [[Bayesian Active Learning by Disagreement (BALD)]] directly targets the automation of Picbreeder's open-ended search dynamic. See [[Epistemic exploration and open-ended visual evolution]] and [[kumar-2024-asal]].

## Cross-links
- Methods: [[Compositional Pattern Producing Network (CPPN)]]
- Concepts: [[Expected Free Energy]], [[Bayesian Active Learning by Disagreement (BALD)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[stanley-2007-cppn]], [[liapis-2013-delenox]], [[nguyen-2015-innovation-engines]], [[kumar-2024-asal]]

## BibTeX
```bibtex
@inproceedings{secretan2008picbreeder,
  author    = {Secretan, Jimmy and Beato, Nicholas and D'Ambrosio, David B. and Rodriguez, Adelein and Campbell, Adam and Stanley, Kenneth O.},
  title     = {Picbreeder: Evolving Pictures Collaboratively Online},
  booktitle = {Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '08)},
  pages     = {1759--1768},
  year      = {2008},
  publisher = {ACM},
  doi       = {10.1145/1357054.1357328}
}

@article{secretan2011picbreeder,
  author  = {Secretan, Jimmy and Beato, Nicholas and D'Ambrosio, David B. and Rodriguez, Adelein and Campbell, Adam and Folsom-Kovarik, Jeremiah T. and Stanley, Kenneth O.},
  title   = {Picbreeder: A Case Study in Collaborative Evolutionary Exploration of Design Space},
  journal = {Evolutionary Computation},
  volume  = {19},
  number  = {3},
  pages   = {373--403},
  year    = {2011},
  doi     = {10.1162/EVCO_a_00030}
}
```
