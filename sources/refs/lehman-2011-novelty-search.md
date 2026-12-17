---
type: reference
title: "Abandoning Objectives: Evolution Through the Search for Novelty Alone"
aliases: ["lehman2011novelty", "Novelty search"]
authors: ["Joel Lehman", "Kenneth O. Stanley"]
year: 2011
venue: "Evolutionary Computation 19(2), 189-223"
doi: "10.1162/EVCO_a_00025"
arxiv: ""
url: "https://doi.org/10.1162/EVCO_a_00025"
tags: [cluster/methodology, project/transformer, field/cs-ml, field/biology]
created: 2026-12-10
updated: 2026-12-10
---
# Abandoning Objectives: Evolution Through the Search for Novelty Alone

> [!info] Citation
> Lehman, J., Stanley, K. O. (2011). *Abandoning Objectives: Evolution Through the Search for Novelty Alone*. Evolutionary Computation, 19(2), 189-223. [DOI](https://doi.org/10.1162/EVCO_a_00025)

Reading basis: abstract (Crossref record); full text not read.

## TL;DR

Novelty search replaces the fitness objective of an evolutionary algorithm with a reward for behavioral novelty alone, and on deceptive problems it can find the objective faster than search that pursues the objective.

## Problem & setting

In evolutionary computation the fitness function acts as an objective, and deception can lead objective-driven search into dead ends. Instead of mitigating deception within the objective-based paradigm, the paper proposes ignoring the objective and searching only for behaviors that differ from those seen before. Because many genotypes collapse onto the same behavior and there are only so many simple behaviors, the search is feasible and drifts toward increasing complexity. The approach also offers a view of open-ended evolution detached from artificial-life worlds.

## Key results

In maze navigation and biped walking, novelty search significantly outperforms objective-based search. The authors draw the lesson that some problems are best solved by methods that ignore the objective, and that the objective-based paradigm has inherent limits.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites novelty search, with MAP-Elites and Innovation Engines, as a line of open-ended search inspired by Picbreeder's finding that stepping-stone evolution of CPPN-NEAT reaches forms that direct objectives miss. Its own selector replaces a static novelty distance with an expected-free-energy score whose epistemic term is a Bayesian information gain, so novelty search is the baseline notion of exploration that the manuscript refines.

## Cross-links

[[Epistemic exploration and open-ended visual evolution]]; [[Compositional Pattern Producing Network (CPPN)]]; [[Expected Free Energy]]; [[secretan-2008-picbreeder]]; [[stanley-2007-cppn]]; [[nguyen-2015-innovation-engines]]; [[kumar-2024-asal]]; [[liapis-2013-delenox]].

## BibTeX

```bibtex
@article{lehman2011novelty,
  author  = {Lehman, Joel and Stanley, Kenneth O.},
  title   = {Abandoning Objectives: Evolution Through the Search for Novelty Alone},
  journal = {Evolutionary Computation},
  volume  = {19},
  number  = {2},
  pages   = {189--223},
  year    = {2011},
  doi     = {10.1162/EVCO_a_00025}
}
```
