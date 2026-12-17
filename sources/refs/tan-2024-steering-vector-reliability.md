---
type: reference
title: "Analyzing the Generalization and Reliability of Steering Vectors"
aliases: ["tan2024reliability", "Analyzing the Generalization and Reliability of Steering Vectors"]
authors: ["Daniel Tan", "David Chanin", "Aengus Lynch", "Dimitrios Kanoulas", "Brooks Paige", "Adria Garriga-Alonso", "Robert Kirk"]
year: 2024
venue: "Advances in Neural Information Processing Systems (NeurIPS 2024)"
doi: ""
arxiv: "2407.12404"
url: "https://arxiv.org/abs/2407.12404"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Analyzing the Generalization and Reliability of Steering Vectors

> [!info] Citation
> Tan, D., Chanin, D., Lynch, A., Kanoulas, D., Paige, B., Garriga-Alonso, A., Kirk, R. (2024). *Analyzing the Generalization and Reliability of Steering Vectors*. NeurIPS 2024. [arXiv:2407.12404](https://arxiv.org/abs/2407.12404)

Reading basis: arXiv abstract page (abstract only); the NeurIPS venue is taken from the bib entry. Retrieved December 10, 2026.

The manuscripts' bib entry orders the fourth and fifth authors as Paige, Kanoulas; the primary record gives Kanoulas, Paige.

## TL;DR

Steering vectors, which shift intermediate activations at inference to change behavior, are less reliable than assumed: in distribution their effect varies widely across inputs and is sometimes driven by spurious biases, and out of distribution they can fail under modest prompt rewording.

## Problem and setting

The paper tests the in-distribution reliability and out-of-distribution generalization of contrastive steering vectors across many behavioral concepts.

## Key results

In distribution, steerability is highly variable across inputs, and for some concepts spurious biases account for much of a vector's effect. Out of distribution, vectors often generalize well but are brittle for several concepts under reasonable prompt changes. The authors conclude that steering works under the right conditions but remains hard to apply reliably at scale.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite the paper for per-prompt anti-steerability, inputs on which a steering vector moves behavior the wrong way, as one of the diagnosed reasons static steering and SAE clamping underperform. The adapters in both manuscripts are conditional and input-gated in part to address this input dependence.

## Cross-links

[[Mechanistic interpretability of attention]]; [[turner-2023-activation-addition]]; [[wu-2025-axbench]]; [[zou-2023-representation-engineering]].

## BibTeX

```bibtex
@inproceedings{tan2024reliability,
  author    = {Tan, Daniel and Chanin, David and Lynch, Aengus and Kanoulas, Dimitrios and Paige, Brooks and Garriga-Alonso, Adri{\`a} and Kirk, Robert},
  title     = {Analyzing the Generalization and Reliability of Steering Vectors},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2024},
  eprint    = {2407.12404},
  archivePrefix = {arXiv}
}
```
