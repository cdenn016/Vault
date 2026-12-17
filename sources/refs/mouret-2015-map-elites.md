---
type: reference
title: "Illuminating Search Spaces by Mapping Elites"
aliases: ["mouret2015mapelites"]
authors: ["Jean-Baptiste Mouret", "Jeff Clune"]
year: 2015
venue: "arXiv preprint"
doi: ""
arxiv: "1504.04909"
url: "https://arxiv.org/abs/1504.04909"
tags: [cluster/methodology, project/transformer, field/cs-ml, field/biology]
created: 2026-12-10
updated: 2026-12-10
---
# Illuminating Search Spaces by Mapping Elites

> [!info] Citation
> Jean-Baptiste Mouret, Jeff Clune (2015). *Illuminating Search Spaces by Mapping Elites*. arXiv preprint. [arXiv](https://arxiv.org/abs/1504.04909)

arXiv abstract page (abstract; the author comment marks it an early draft), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

MAP-Elites (Multi-dimensional Archive of Phenotypic Elites) replaces the search for a single best solution with a map: the user picks a few dimensions of variation, the space is discretized into cells, and the algorithm keeps the highest-performing solution found in each cell.

## Problem & setting

Search algorithms traditionally return one highest-performing solution. The authors want an algorithm that shows how performance is distributed over a space of user-chosen features, so that one can see how attributes of solutions combine to affect performance.

## Key results

MAP-Elites yields many high-performing but qualitatively different solutions, and the abstract reports that, because it explores more of the space, it also tends to find a better overall solution than state-of-the-art search algorithms in the demonstrated domains.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) in the open-endedness and quality-diversity paragraph: Picbreeder's stepping-stone discoveries inspired Novelty Search, MAP-Elites and Innovation Engines. MAP-Elites is the quality-diversity baseline that needs hand-chosen behavior descriptors, which the manuscript's goal-free epistemic selector is designed to do without.

## Cross-links

[[secretan-2008-picbreeder]]; [[nguyen-2015-innovation-engines]]; [[stanley-2007-cppn]]; [[Epistemic exploration and open-ended visual evolution]].

## BibTeX

```bibtex
@article{mouret2015mapelites,
  author        = {Mouret, Jean-Baptiste and Clune, Jeff},
  title         = {Illuminating Search Spaces by Mapping Elites},
  journal       = {arXiv preprint arXiv:1504.04909},
  year          = {2015}
}
```
