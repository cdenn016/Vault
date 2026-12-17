---
type: reference
title: "Neural Modularity Helps Organisms Evolve to Learn New Skills without Forgetting Old Skills"
aliases: ["ellefsen2015forgetting"]
authors: ["Kai Olav Ellefsen", "Jean-Baptiste Mouret", "Jeff Clune"]
year: 2015
venue: "PLOS Computational Biology, 11(4), e1004128"
doi: "10.1371/journal.pcbi.1004128"
arxiv: ""
url: "https://doi.org/10.1371/journal.pcbi.1004128"
tags: [cluster/methodology, project/transformer, field/biology, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Neural Modularity Helps Organisms Evolve to Learn New Skills without Forgetting Old Skills

> [!info] Citation
> Ellefsen, K. O., Mouret, J.-B., Clune, J. (2015). *Neural Modularity Helps Organisms Evolve to Learn New Skills without Forgetting Old Skills*. PLOS Computational Biology, 11(4), e1004128. [DOI](https://doi.org/10.1371/journal.pcbi.1004128)

Reading basis: Crossref record (DOI, volume, issue) and the OpenAlex abstract; full text not read.

## TL;DR

Evolving neural networks under a connection-cost pressure produces modular, neuromodulated networks that learn new skills with less catastrophic forgetting of old ones.

## Problem & setting

Catastrophic forgetting arises because learning a new task changes connections that encode earlier skills. Modularity should reduce interference by separating functions into modules whose learning can be switched on or off, with a reward-processing module separate from sensory modules.

## Key results

Learning takes place through neuromodulation that lets the network change learning rates per connection. Evolving with a connection cost yields more modular networks, and modularity reduces catastrophic forgetting, as the abstract frames the test.

## Relevance to this research

The three LLM manuscripts cite it with the connection-cost modularity paper as the evolutionary account of forgetting-resistant sub-circuits that underlies the UFR-versus-FER distinction. The LLM Latent-Space Picbreeder manuscript reads its own modularity-accuracy trade-off in terms of this work.

## Cross-links

[[clune-2013-modularity]]; [[Unified Factored Representation (UFR)]]; [[lehman-2026-ufr-forgetting]]; [[kumar-2025-fer]]; [[Gating Mechanisms]].
