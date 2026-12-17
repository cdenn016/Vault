---
type: reference
title: "Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation"
aliases: ["kuhn2023semantic", "Semantic entropy"]
authors: ["Lorenz Kuhn", "Yarin Gal", "Sebastian Farquhar"]
year: 2023
venue: "International Conference on Learning Representations (ICLR 2023)"
doi: ""
arxiv: "2302.09664"
url: "https://arxiv.org/abs/2302.09664"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation

> [!info] Citation
> Kuhn, L., Gal, Y., Farquhar, S. (2023). *Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation*. International Conference on Learning Representations. [arXiv](https://arxiv.org/abs/2302.09664)

Reading basis: arXiv abstract (arXiv API record, v3, comment "International Conference on Learning Representations 2023 (Spotlight)"); full text not read.

## TL;DR

Semantic entropy measures a language model's uncertainty over meanings rather than over token sequences, by accounting for the fact that different sentences can mean the same thing.

## Problem & setting

Uncertainty estimation for free-form generation is hard because of semantic equivalence: many strings express one answer, so entropy over strings overstates uncertainty. The proposed semantic entropy incorporates the linguistic invariances created by shared meanings. It is unsupervised, uses a single model, and needs no changes to off-the-shelf models.

## Key results

In ablation studies, semantic entropy predicts model accuracy on question-answering datasets better than comparable baselines.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript lists semantic entropy, with effective rank, the Vendi Score and KoLeo entropy, among the measures it uses to monitor exploration over generated text, where surface variation without new meaning should not count as diversity.

## Cross-links

[[Entropy]]; [[friedman-2023-vendi-score]]; [[Epistemic exploration and open-ended visual evolution]].

## BibTeX

```bibtex
@inproceedings{kuhn2023semantic,
  author    = {Kuhn, Lorenz and Gal, Yarin and Farquhar, Sebastian},
  title     = {Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation},
  booktitle = {International Conference on Learning Representations},
  year      = {2023}
}
```
