---
type: reference
title: "Synthesizing Robust Adversarial Examples"
aliases: ["athalye2018eot", "Expectation Over Transformation"]
authors: ["Anish Athalye", "Logan Engstrom", "Andrew Ilyas", "Kevin Kwok"]
year: 2018
venue: "Proceedings of the 35th International Conference on Machine Learning (ICML 2018), PMLR 80"
doi: ""
arxiv: "1707.07397"
url: "https://arxiv.org/abs/1707.07397"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Synthesizing Robust Adversarial Examples

> [!info] Citation
> Athalye, A., Engstrom, L., Ilyas, A., Kwok, K. (2018). *Synthesizing Robust Adversarial Examples*. ICML 2018. arXiv:1707.07397. [arXiv](https://arxiv.org/abs/1707.07397)

Reading basis: arXiv abstract (arXiv API record, comment "ICML 2018") and the OpenAlex record of the ICML version; full text not read.

## TL;DR

Expectation Over Transformation (EoT) optimizes an adversarial input for its expected effect over a chosen distribution of transformations, which yields 2D images and 3D-printed objects that stay adversarial under noise, viewpoint change and other natural transformations.

## Problem & setting

Standard adversarial examples fail in the physical world because viewpoint shifts, camera noise and other transformations destroy them. The paper asks for examples that remain adversarial over a whole distribution of transformations.

## Key results

The authors give the first algorithm for synthesizing examples adversarial over a chosen transformation distribution, produce 2D images robust to noise, distortion and affine transformation, and 3D-print the first physical adversarial objects.

## Relevance to this research

The EoT principle, scoring a candidate by its expectation (and variance) over a distribution of nuisance transformations, is reused in the Picbreeder line. The LLM Latent-Space Picbreeder manuscript generalizes EoT to discrete prompt-wrapper smoothing to counter reward hacking of frozen probes, and the evolutionary sparse-DAG adapter-grafting manuscript uses a split-prompt discrete EoT pragmatic utility alongside the epistemic BALD term. In Expected Free Energy terms the EoT variance enters as an ambiguity penalty.

## Cross-links

[[Expected Free Energy]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[Epistemic exploration and open-ended visual evolution]]; [[houlsby-2011-bald]].
