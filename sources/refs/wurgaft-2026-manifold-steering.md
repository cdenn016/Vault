---
type: reference
title: "Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior"
aliases: ["wurgaft2026manifold", "Manifold Steering"]
authors: ["Daniel Wurgaft", "Can Rager", "Matthew Kowal", "Vasudev Shyam", "Sheridan Feucht", "Usha Bhalla", "Tal Haklay", "Eric Bigelow", "Raphael Sarfati", "Thomas McGrath", "Owen Lewis", "Jack Merullo", "Noah Goodman", "Thomas Fel", "Atticus Geiger", "Ekdeep Singh Lubana"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2605.05115"
url: "https://arxiv.org/abs/2605.05115"
tags: [cluster/attention, project/transformer, field/cs-ml, field/mathematics]
created: 2026-12-10
updated: 2026-12-10
---
# Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior

> [!info] Citation
> Wurgaft, D., Rager, C., Kowal, M., Shyam, V., Feucht, S., Bhalla, U., et al. (2026). *Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior*. arXiv:2605.05115. [arXiv](https://arxiv.org/abs/2605.05115)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Fitting a manifold to a network's activations and another to its output distributions, the authors show that steering along the activation manifold produces behavior that follows the behavior manifold, whereas linear steering leaves it and yields unnatural outputs.

## Problem and setting

The question is whether representational geometry is functionally meaningful, that is, whether the curved structure of activations shapes behavior.

## Key results

Manifold steering traces the behavior manifold; conversely, optimizing interventions to move along the behavior manifold recovers activation paths matching the activation manifold's curvature. The bidirectional link holds for language models on reasoning tasks with cyclic and sequential geometry, in-context learning with graph geometry, and a video world model. The authors conclude that steering should seek the right geometry, not only the right direction.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite the paper among geometric analyses of steering, grouped with work on an angle-norm stability trade-off and on norm-preserving steering. The abstract argues that linear, Euclidean steering leaves the representation manifold; it does not frame its result as an angle-norm trade-off, so the paper supports the manuscripts' geometric motivation in general terms rather than that specific trade-off.

## Cross-links

[[Mechanistic interpretability of attention]]; [[turner-2023-activation-addition]]; [[sun-2026-steer2edit]]; [[shai-2026-factored-representations]].

## BibTeX

```bibtex
@article{wurgaft2026manifold,
  author  = {Wurgaft, Daniel and Rager, Can and Kowal, Matthew and Shyam, Vasudev and Feucht, Sheridan and Bhalla, Usha and Haklay, Tal and Bigelow, Eric and Sarfati, Raphael and McGrath, Thomas and Lewis, Owen and Merullo, Jack and Goodman, Noah and Fel, Thomas and Geiger, Atticus and Lubana, Ekdeep Singh},
  title   = {Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior},
  journal = {arXiv preprint arXiv:2605.05115},
  year    = {2026}
}
```
