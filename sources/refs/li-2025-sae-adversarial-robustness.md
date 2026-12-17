---
type: reference
title: "Evaluating Adversarial Robustness of Concept Representations in Sparse Autoencoders"
aliases: ["li2025saeillusion"]
authors: ["Aaron J. Li", "Suraj Srinivas", "Usha Bhalla", "Himabindu Lakkaraju"]
year: 2025
venue: "arXiv preprint 2025; Proceedings of EACL 2026 (long papers) per OpenAlex"
doi: ""
arxiv: "2505.16004"
url: "https://arxiv.org/abs/2505.16004"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Evaluating Adversarial Robustness of Concept Representations in Sparse Autoencoders

> [!info] Citation
> Li, A. J., Srinivas, S., Bhalla, U., Lakkaraju, H. (2025). *Evaluating Adversarial Robustness of Concept Representations in Sparse Autoencoders*. arXiv:2505.16004. [arXiv](https://arxiv.org/abs/2505.16004)

Reading basis: arXiv abstract (arXiv API record, v2); full text not read. The manuscripts' bib entry gives the first author as Alexander J. Li and the venue as an arXiv preprint; the arXiv record gives Aaron J. Li, and the OpenAlex record lists an EACL 2026 version (DOI 10.18653/v1/2026.eacl-long.279), not checked against the ACL Anthology.

## TL;DR

Tiny adversarial input perturbations can manipulate which SAE concepts fire while barely changing the base model's activations, so SAE concept labels are fragile.

## Problem & setting

SAE evaluations usually address reconstruction-sparsity trade-offs, interpretability and disentanglement, not robustness of concept representations to input perturbations. The authors argue robustness reflects the fidelity of concept labeling, formulate its quantification as input-space optimization problems, and build an evaluation framework of realistic adversarial scenarios.

## Key results

In most scenarios, tiny adversarial perturbations effectively manipulate concept-based interpretations while leaving the base model's activations largely unchanged. The authors conclude that, without further denoising or postprocessing, SAE concept representations may be ill-suited to model monitoring and oversight.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it for interpretability illusions and for the fact that evolutionary search acts as a black-box adversary against frozen SAE probes. Because the manuscript's selector rewards texts by SAE concept activations, fragile concept labels are a direct threat; its curation, calibration and discrete expectation-over-transformation smoothing are the stated countermeasures.

## Cross-links

[[Mechanistic interpretability of attention]]; [[gao-2023-reward-model-overoptimization]]; [[heap-2025-random-transformer-autointerp]]; [[arad-2025-sae-output-features]].

## BibTeX

```bibtex
@article{li2025saeillusion,
  author  = {Li, Aaron J. and Srinivas, Suraj and Bhalla, Usha and Lakkaraju, Himabindu},
  title   = {Evaluating Adversarial Robustness of Concept Representations in Sparse Autoencoders},
  journal = {arXiv preprint arXiv:2505.16004},
  year    = {2025}
}
```
