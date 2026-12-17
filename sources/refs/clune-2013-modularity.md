---
type: reference
title: "The evolutionary origins of modularity"
aliases: ["clune2013modularity"]
authors: ["Jeff Clune", "Jean-Baptiste Mouret", "Hod Lipson"]
year: 2013
venue: "Proceedings of the Royal Society B: Biological Sciences, 280(1755), 20122863"
doi: "10.1098/rspb.2012.2863"
arxiv: ""
url: "https://doi.org/10.1098/rspb.2012.2863"
tags: [cluster/methodology, project/transformer, field/biology, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# The evolutionary origins of modularity

> [!info] Citation
> Clune, J., Mouret, J.-B., Lipson, H. (2013). *The evolutionary origins of modularity*. Proceedings of the Royal Society B, 280(1755), 20122863. [DOI](https://doi.org/10.1098/rspb.2012.2863)

Reading basis: Crossref record (DOI, volume, issue) and the OpenAlex abstract; full text not read.

## TL;DR

Direct selection to reduce the cost of connections between network nodes, combined with selection for performance, causes modular networks to evolve, and those networks are also more evolvable.

## Problem & setting

Biological networks are modular, and modularity aids evolvability, but there was no consensus on why modularity evolved. Most hypotheses invoke indirect selection for evolvability.

## Key results

In computational evolution experiments, selecting for performance and against connection cost yields networks that are significantly more modular and more evolvable than networks selected for performance alone.

## Relevance to this research

All three LLM manuscripts cite it for the claim that neuroevolution under connection costs produces modular sub-circuits that resist forgetting, the mechanism behind their interest in Unified Factored Representations. The LLM Latent-Space Picbreeder manuscript also combines connection-cost sparsity pressure with its BALD observer when evolving modular concept routers, and reads its modularity-accuracy trade-off as the Pareto frontier this paper describes.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[ellefsen-2015-modularity-forgetting]]; [[lehman-2026-ufr-forgetting]]; [[kumar-2025-fer]]; [[Community detection and modularity]]; [[stanley-2007-cppn]].
