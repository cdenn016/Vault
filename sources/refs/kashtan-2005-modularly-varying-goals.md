---
type: reference
title: "Spontaneous evolution of modularity and network motifs"
aliases: ["kashtan2005mvg", "Modularly varying goals"]
authors: ["Nadav Kashtan", "Uri Alon"]
year: 2005
venue: "Proceedings of the National Academy of Sciences 102(39), 13773-13778"
doi: "10.1073/pnas.0503610102"
arxiv: ""
url: "https://doi.org/10.1073/pnas.0503610102"
tags: [cluster/methodology, project/transformer, field/biology, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Spontaneous evolution of modularity and network motifs

> [!info] Citation
> Kashtan, N., Alon, U. (2005). *Spontaneous evolution of modularity and network motifs*. Proceedings of the National Academy of Sciences, 102(39), 13773-13778. [DOI](https://doi.org/10.1073/pnas.0503610102)

Reading basis: abstract (Crossref record); full text not read.

## TL;DR

Networks evolved under goals that switch among combinations of shared subgoals become modular and develop recurring network motifs; networks evolved under a fixed goal do not.

## Problem & setting

Biological networks are modular and reuse network motifs, while standard evolutionary simulations produce nonmodular networks without recognizable motifs. The paper uses standard evolutionary algorithms to evolve networks under "modularly varying goals": the environment repeatedly switches among several goals, each a different combination of the same subgoals.

## Key results

Modularly varying goals lead to the spontaneous evolution of modular network structure and network motifs, and the resulting networks adapt rapidly to each goal after a switch. The authors propose that switching among related goals in a changing environment is an evolutionary force behind structural simplicity in biological networks, and that it can be used in the evolutionary design of engineered systems.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with later work on the evolutionary origins of modularity and hierarchy for the claim that evolved modular structure reduces catastrophic forgetting structurally, as an alternative to weight-importance penalties such as elastic weight consolidation. It cites the same group again when it frames modularity as subject to a trade-off between accuracy and continual interference.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[mengistu-2016-evolutionary-origins-hierarchy]]; [[kirkpatrick-2017-elastic-weight-consolidation]]; [[lehman-2026-ufr-forgetting]].

## BibTeX

```bibtex
@article{kashtan2005mvg,
  author  = {Kashtan, Nadav and Alon, Uri},
  title   = {Spontaneous Evolution of Modularity and Network Motifs},
  journal = {Proceedings of the National Academy of Sciences},
  volume  = {102},
  number  = {39},
  pages   = {13773--13778},
  year    = {2005},
  doi     = {10.1073/pnas.0503610102}
}
```
