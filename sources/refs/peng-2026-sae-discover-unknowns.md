---
type: reference
title: "Position: Use Sparse Autoencoders to Discover Unknowns"
aliases: ["peng2025saeunknowns"]
authors: ["Kenny Peng", "Rajiv Movva", "Jon Kleinberg", "Emma Pierson", "Nikhil Garg"]
year: 2026
venue: "Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306 (position paper)"
doi: ""
arxiv: "2506.23845"
url: "https://proceedings.mlr.press/v306/peng26p.html"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Position: Use Sparse Autoencoders to Discover Unknowns

> [!info] Citation
> Kenny Peng, Rajiv Movva, Jon Kleinberg, Emma Pierson, Nikhil Garg (2026). *Position: Use Sparse Autoencoders to Discover Unknowns*. Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306 (position paper). [arXiv](https://arxiv.org/abs/2506.23845), [Primary record](https://proceedings.mlr.press/v306/peng26p.html)

arXiv abstract page and ICML 2026 / PMLR listings, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

SAEs may be weak tools for acting on known concepts (probing and steering, where simple baselines often win) but are well suited to discovering unknown concepts; this distinction reconciles the negative and positive results on SAEs.

## Problem & setting

A series of negative results, including large-scale evaluations in which SAEs did not beat simple baselines on probing and steering, raised skepticism about SAEs.

## Key results

The position separates known-concept tasks from unknown-concept discovery and outlines SAE use cases in ML interpretability, explainability, fairness, auditing and safety, and in the social and health sciences. An earlier arXiv version was titled Use Sparse Autoencoders to Discover Unknown Concepts, Not to Act on Known Concepts.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) for the claim that mid-to-late residual-stream concept geometry is suited to discovery, which matches the manuscript's use of SAE features as a basis for goal-free epistemic exploration instead of as handles for pre-specified concepts. The manuscripts' bib entry gives the venue as ICML 2025 (42nd); the primary record is ICML 2026 (43rd), PMLR volume 306.

## Cross-links

[[rajamanoharan-2024-jumprelu-sae]]; [[mcdougall-2025-gemma-scope-2]]; [[Epistemic exploration and open-ended visual evolution]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@inproceedings{peng2025saeunknowns,
  author        = {Peng, Kenny and Movva, Rajiv and Kleinberg, Jon and Pierson, Emma and Garg, Nikhil},
  title         = {Position: Use Sparse Autoencoders to Discover Unknowns},
  booktitle     = {Proceedings of the 43rd International Conference on Machine Learning (ICML)},
  series        = {PMLR},
  volume        = {306},
  eprint        = {2506.23845},
  archivePrefix = {arXiv},
  year          = {2026}
}
```
