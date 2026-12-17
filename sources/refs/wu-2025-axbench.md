---
type: reference
title: "AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders"
aliases: ["wu2025axbench", "AxBench"]
authors: ["Zhengxuan Wu", "Aryaman Arora", "Atticus Geiger", "Zheng Wang", "Jing Huang", "Dan Jurafsky", "Christopher D. Manning", "Christopher Potts"]
year: 2025
venue: "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)"
doi: ""
arxiv: "2501.17148"
url: "https://arxiv.org/abs/2501.17148"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders

> [!info] Citation
> Wu, Z., Arora, A., Geiger, A., Wang, Z., Huang, J., Jurafsky, D., Manning, C. D., Potts, C. (2025). *AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders*. ICML 2025. [arXiv:2501.17148](https://arxiv.org/abs/2501.17148)

Reading basis: arXiv abstract page (abstract only); the ICML venue is taken from the bib entry. Retrieved December 10, 2026.

## TL;DR

AxBench is a large benchmark for steering and concept detection. On Gemma-2 2B and 9B, prompting is best for steering, then fine-tuning; difference-in-means is best for concept detection; sparse autoencoders are competitive on neither.

## Problem and setting

Representation-based control methods (sparse autoencoders, linear artificial tomography, steering vectors, probes, representation finetuning) had not been compared directly with prompting and fine-tuning.

## Key results

Beyond the ranking above, the authors introduce ReFT-r1, a weakly supervised rank-1 representation method competitive on both tasks, and release SAE-scale feature dictionaries for ReFT-r1 and DiffMean.

## Relevance to this research

All three language-model manuscripts cite AxBench for the weakness of raw SAE features as steering levers. the language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) lists it among audits that found weak raw probing and steering with SAEs, which motivates its curation and calibration of SAE features. the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites it for the finding that unsupervised static SAE clamping trails supervised representation finetuning and mean-difference baselines, and for the input-versus-output mismatch that leads it to screen SAE latents for causal output effects. the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites it with SAEBench for the same critique.

## Cross-links

[[Mechanistic interpretability of attention]]; [[templeton-2024-scaling-monosemanticity]]; [[wu-2024-reft]]; [[tan-2024-steering-vector-reliability]]; [[xie-2025-sae-steering-comparison]].

## BibTeX

```bibtex
@inproceedings{wu2025axbench,
  author    = {Wu, Zhengxuan and Arora, Aryaman and Geiger, Atticus and Wang, Zheng and Huang, Jing and Jurafsky, Dan and Manning, Christopher D. and Potts, Christopher},
  title     = {{AxBench}: Steering {LLMs}? Even Simple Baselines Outperform Sparse Autoencoders},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  eprint    = {2501.17148},
  archivePrefix = {arXiv}
}
```
