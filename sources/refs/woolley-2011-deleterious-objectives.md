---
type: reference
title: "On the Deleterious Effects of A Priori Objectives on Evolution and Representation"
aliases: ["woolley2011deleterious", "On the Deleterious Effects of A Priori Objectives on Evolution and Representation"]
authors: ["Brian G. Woolley", "Kenneth O. Stanley"]
year: 2011
venue: "Proceedings of the 13th Annual Conference on Genetic and Evolutionary Computation (GECCO '11), pp. 957-964"
doi: "10.1145/2001576.2001707"
arxiv: ""
url: "https://doi.org/10.1145/2001576.2001707"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/biology]
created: 2026-12-10
updated: 2026-12-10
---
# On the Deleterious Effects of A Priori Objectives on Evolution and Representation

> [!info] Citation
> Woolley, B. G., Stanley, K. O. (2011). *On the Deleterious Effects of A Priori Objectives on Evolution and Representation*. GECCO '11, 957-964. ACM. [DOI](https://doi.org/10.1145/2001576.2001707)

Reading basis: Crossref metadata and the opening of the abstract as excerpted by a search engine (partial abstract only); the full text was not read. Retrieved December 10, 2026.

## TL;DR

Images that Picbreeder users evolved without any goal could not be re-evolved by the same CPPN-NEAT algorithm when the images were set as explicit objectives, which the authors take as evidence that fixed a priori objectives can prevent evolution from reaching notable results.

## Problem and setting

Evolutionary algorithms are usually judged by how reliably they reach objectives chosen in advance. The authors ask whether the notable products of open-ended evolution would have been reachable had they been objectives from the start, and test this by trying to re-evolve images already discovered on Picbreeder, a community in which users interactively evolve pictures by selecting appealing ones.

## Key results

Target images that users found in a few dozen generations without stated goals were not rediscovered when made explicit fitness targets.

## Relevance to this research

The visual EFE Picbreeder manuscript (`manuscripts/efe_picbreeder`) and the language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cite this paper for the stepping-stone argument behind Picbreeder: recognizable forms arise through exploration and fail under direct objective search. the visual EFE Picbreeder manuscript (`manuscripts/efe_picbreeder`) also uses it to justify a broad objectness utility in place of a single deceptive target, so that the pragmatic term of the expected free energy does not reintroduce a fixed objective. The result underlies the manuscripts' choice of an epistemic selector over objective-driven evolution.

## Cross-links

[[Epistemic exploration and open-ended visual evolution]]; [[Expected Free Energy]]; [[Compositional Pattern Producing Network (CPPN)]]; [[Unified Factored Representation (UFR)]]; [[secretan-2008-picbreeder]]; [[stanley-2007-cppn]]; [[stanley-2002-neat]]; [[kumar-2025-fer]]; [[nguyen-2015-innovation-engines]].

## BibTeX

```bibtex
@inproceedings{woolley2011deleterious,
  author    = {Woolley, Brian G. and Stanley, Kenneth O.},
  title     = {On the Deleterious Effects of A Priori Objectives on Evolution and Representation},
  booktitle = {Proceedings of the 13th Annual Conference on Genetic and Evolutionary Computation (GECCO '11)},
  pages     = {957--964},
  publisher = {ACM},
  year      = {2011},
  doi       = {10.1145/2001576.2001707}
}
```
