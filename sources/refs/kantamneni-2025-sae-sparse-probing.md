---
type: reference
title: "Are Sparse Autoencoders Useful? A Case Study in Sparse Probing"
aliases: ["kantamneni2025sparseprobing"]
authors: ["Subhash Kantamneni", "Joshua Engels", "Senthooran Rajamanoharan", "Max Tegmark", "Neel Nanda"]
year: 2025
venue: "arXiv preprint 2025; Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267"
doi: ""
arxiv: "2502.16681"
url: "https://arxiv.org/abs/2502.16681"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Are Sparse Autoencoders Useful? A Case Study in Sparse Probing

> [!info] Citation
> Kantamneni, S., Engels, J., Rajamanoharan, S., Tegmark, M., Nanda, N. (2025). *Are Sparse Autoencoders Useful? A Case Study in Sparse Probing*. arXiv:2502.16681; ICML 2025. [arXiv](https://arxiv.org/abs/2502.16681)

Reading basis: arXiv abstract (arXiv API record, v1); venue from the OpenAlex record; full text not read. The manuscripts' bib entry gives an arXiv preprint; the OpenAlex record lists the ICML 2025 version.

## TL;DR

On activation probing under data scarcity, class imbalance, label noise and covariate shift, SAE latents do not consistently beat strong non-SAE baselines.

## Problem & setting

The validity of SAE interpretations is hard to test without ground-truth concepts, so the authors test usefulness on a downstream task instead: probing language model activations in four difficult regimes, where an interpretable concept basis should be a helpful inductive bias.

## Key results

SAEs occasionally win on individual datasets, but ensembles combining SAEs with baselines do not consistently beat baseline-only ensembles. Apparent SAE advantages for finding spurious correlations, detecting poor dataset quality and training multi-token probes are matched by simple non-SAE baselines. The authors call for rigorous downstream evaluation of interpretability methods against strong baselines.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with AxBench and SAEBench for weak raw probing and steering performance of SAE features. This is one of the critiques its curation and calibration pipeline for SAE concept features is meant to address before the features serve as the observation space of the Bayesian observer.

## Cross-links

[[Mechanistic interpretability of attention]]; [[karvonen-2025-saebench]]; [[heap-2025-random-transformer-autointerp]]; [[leask-2025-sae-not-canonical]]; [[engels-2024-sae-dark-matter]].

## BibTeX

```bibtex
@inproceedings{kantamneni2025sparseprobing,
  author    = {Kantamneni, Subhash and Engels, Joshua and Rajamanoharan, Senthooran and Tegmark, Max and Nanda, Neel},
  title     = {Are Sparse Autoencoders Useful? A Case Study in Sparse Probing},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  year      = {2025},
  eprint    = {2502.16681},
  archivePrefix = {arXiv}
}
```
