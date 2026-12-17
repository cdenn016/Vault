---
type: reference
title: "Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers"
aliases: ["heap2025random", "Sparse Autoencoders Can Interpret Randomly Initialized Transformers"]
authors: ["Thomas Heap", "Tim Lawson", "Lucy Farnik", "Laurence Aitchison"]
year: 2025
venue: "arXiv preprint 2025; International Conference on Learning Representations (ICLR 2026)"
doi: ""
arxiv: "2501.17727"
url: "https://arxiv.org/abs/2501.17727"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers

> [!info] Citation
> Heap, T., Lawson, T., Farnik, L., Aitchison, L. (2025). *Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers*. arXiv:2501.17727; ICLR 2026 per OpenAlex. [arXiv](https://arxiv.org/abs/2501.17727)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read. The manuscripts' bib entry gives the superseded title "Sparse Autoencoders Can Interpret Randomly Initialized Transformers"; the primary record gives "Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers" and lists the ICLR 2026 version.

## TL;DR

SAEs trained on randomly initialized transformers often reach auto-interpretability scores and reconstruction metrics similar to those of SAEs trained on trained transformers, so high aggregate scores do not show that computationally relevant features were learned.

## Problem & setting

Sparse autoencoders are widely used to extract interpretable latents from transformer activations, and their quality is judged by reconstruction and automatic explanation pipelines. The authors ask whether these metrics distinguish trained transformers from randomly initialized ones, over a range of Pythia sizes and several randomization schemes.

## Key results

In many settings the random-model SAEs score similarly. The authors recommend treating common SAE metrics as useful but insufficient proxies, running randomized baselines routinely, and adding targeted measures of feature abstractness.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it among critiques of SAE features and for the shallow lexical triggers that evolutionary search can exploit in frozen SAE probes. One stage of the manuscript's seven-stage SAE curation, rejection of features concentrated on single tokens and subwords, is attributed to this concern.

## Cross-links

[[Mechanistic interpretability of attention]]; [[arad-2025-sae-output-features]]; [[chanin-2024-feature-absorption]]; [[leask-2025-sae-not-canonical]]; [[li-2025-sae-adversarial-robustness]].

## BibTeX

```bibtex
@inproceedings{heap2025random,
  author    = {Heap, Thomas and Lawson, Tim and Farnik, Lucy and Aitchison, Laurence},
  title     = {Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers},
  booktitle = {International Conference on Learning Representations},
  year      = {2026},
  eprint    = {2501.17727},
  archivePrefix = {arXiv}
}
```
