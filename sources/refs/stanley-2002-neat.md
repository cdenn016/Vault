---
type: reference
title: "Evolving Neural Networks through Augmenting Topologies"
aliases: ["stanley2002neat", "NEAT", "NeuroEvolution of Augmenting Topologies", "Evolving Neural Networks through Augmenting Topologies"]
authors: ["Kenneth O. Stanley", "Risto Miikkulainen"]
year: 2002
venue: "Evolutionary Computation 10(2):99-127"
doi: "10.1162/106365602320169811"
arxiv: ""
url: "https://doi.org/10.1162/106365602320169811"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/biology]
created: 2026-12-10
updated: 2026-12-10
---
# Evolving Neural Networks through Augmenting Topologies

> [!info] Citation
> Stanley, K. O., Miikkulainen, R. (2002). *Evolving Neural Networks through Augmenting Topologies*. Evolutionary Computation, 10(2), 99-127. [DOI](https://doi.org/10.1162/106365602320169811)

Reading basis: Crossref record with abstract (abstract only). Retrieved December 10, 2026.

## TL;DR

NEAT evolves both the topology and the weights of neural networks, starting from minimal networks and adding nodes and connections over generations. It outperformed the best fixed-topology method on a hard reinforcement-learning benchmark.

## Problem and setting

Neuroevolution with fixed topologies searches only weight space. Evolving structure as well raises three problems: crossing over networks with different topologies, protecting new structural innovations long enough to be optimized, and keeping the search small.

## Key results

NEAT answers these with historical markings (global innovation numbers) that align genes for crossover, speciation that protects innovation, and incremental growth from minimal structure. Ablations show that each component is needed, and the method shows that evolution can optimize and complexify solutions at once.

## Relevance to this research

All four manuscripts rely on NEAT. the visual EFE Picbreeder manuscript (`manuscripts/efe_picbreeder`) evolves CPPNs with NEAT (global innovation numbers, acyclicity, structural mutations) and replaces the human selector of Picbreeder with an expected-free-energy selector. the language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites it for the stepping-stone CPPN-NEAT evolution behind Picbreeder. the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) evolves a single shared-weight sparse feedforward DAG adapter with NEAT before porting it to a dense layerized form, and the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite NEAT under connection costs as the source of sparse modular topologies that resist catastrophic forgetting, which connects to the UFR hypothesis.

## Cross-links

[[Compositional Pattern Producing Network (CPPN)]]; [[Unified Factored Representation (UFR)]]; [[Epistemic exploration and open-ended visual evolution]]; [[stanley-2007-cppn]]; [[secretan-2008-picbreeder]]; [[woolley-2011-deleterious-objectives]]; [[mengistu-2016-evolutionary-origins-hierarchy]].

## BibTeX

```bibtex
@article{stanley2002neat,
  author  = {Stanley, Kenneth O. and Miikkulainen, Risto},
  title   = {Evolving Neural Networks through Augmenting Topologies},
  journal = {Evolutionary Computation},
  volume  = {10},
  number  = {2},
  pages   = {99--127},
  year    = {2002},
  doi     = {10.1162/106365602320169811}
}
```
