---
type: paper
title: "Learning Transferable Visual Models From Natural Language Supervision"
aliases:
  - "Radford et al. 2021"
  - "CLIP"
  - "Radford 2021 CLIP"
authors:
  - "Alec Radford"
  - "Jong Wook Kim"
  - "Chris Hallacy"
  - "Aditya Ramesh"
  - "Gabriel Goh"
  - "Sandhini Agarwal"
  - "Girish Sastry"
  - "Amanda Askell"
  - "Pamela Mishkin"
  - "Jack Clark"
  - "Gretchen Krueger"
  - "Ilya Sutskever"
year: 2021
venue: "Proceedings of the 38th International Conference on Machine Learning (ICML 2021, PMLR 139)"
arxiv: "2103.00020"
url: "https://arxiv.org/abs/2103.00020"
tags:
  - cluster/attention
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# Learning Transferable Visual Models From Natural Language Supervision

> [!info] Citation
> Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., & Sutskever, I. (2021). *Learning Transferable Visual Models From Natural Language Supervision*. In *Proceedings of the 38th International Conference on Machine Learning (ICML 2021)* (PMLR 139, pp. 8748–8763). [arXiv:2103.00020](https://arxiv.org/abs/2103.00020). Code: `https://github.com/OpenAI/CLIP`.

[Local PDF](../pdfs/radford-2021-clip.pdf), 48 pages; retrieved December 2, 2026 (arXiv:2103.00020v1 [cs.CV], 26 Feb 2021). Reading basis: extracted text of the main paper (pp. 1–14) read.

## TL;DR
CLIP (Contrastive Language–Image Pre-training) trains an image encoder and a text encoder jointly on 400 million internet (image, text) pairs to predict which caption matches which image in a batch via a symmetric contrastive loss. The resulting shared multimodal embedding space enables zero-shot transfer to over 30 computer vision benchmarks—matching a fully supervised ResNet-50 on ImageNet zero-shot—and provides a general human-aligned semantic space for image evaluation and retrieval.

## Problem & setting
Conventional computer vision models trained on fixed crowd-labeled taxonomies (e.g., 1,000 ImageNet classes) cannot reference novel visual concepts without additional labeled training data and exhibit brittle out-of-distribution generalization. Inspired by web-scale pretraining in NLP ([[radford-2018-gpt1]], [[radford2019-gpt2]]), CLIP leverages raw natural language captions as a broad, open-vocabulary supervisory signal.

## Method
Given a minibatch of $N$ paired images and texts, an image encoder (ResNet or Vision Transformer) and a text Transformer project both modalities into a shared $L_2$-normalized embedding space. CLIP optimizes a symmetric InfoNCE [[Contrastive learning]] loss (temperature-scaled cross-entropy over the $N \times N$ cosine similarity matrix) maximizing cosine similarity for the $N$ true pairs and minimizing it for the $N^2 - N$ mismatched pairs. At test time, any downstream classification or scoring task is instantiated zero-shot by embedding natural-language prompts (e.g., `"A photo of a {object}."`) and computing cosine similarity against image embeddings.

## Key results
Evaluated across 30+ vision datasets (OCR, action recognition, geo-localization, fine-grained classification), zero-shot CLIP matches a supervised ResNet-50 on ImageNet (76.2% top-1 for ViT-L/14@336px) without seeing any ImageNet training labels, and dramatically improves effective robustness under natural distribution shifts (ImageNet-V2, ImageNet-R, ImageNet-Sketch, ObjectNet).

## Relevance to this research
CLIP serves as the vision-language perceptual backbone in [[kumar-2024-asal]] (ASAL), enabling both prompt-guided pragmatic search (*Supervised Target*) and open-vocabulary semantic novelty (*Open-Endedness* and *Illumination*). In an EFE-driven automated Picbreeder, CLIP offers two complementary roles: (1) defining a semantic embedding space for an online Bayesian observer (complementing the denser geometric/part-level features of [[oquab-2023-dinov2]]), and (2) optionally supplying a natural-language **pragmatic preference prior** $p(o \mid C)$ in [[Expected Free Energy]] when combining goal-directed guidance with epistemic exploration. See [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Concepts: [[Contrastive learning]], [[Zero-Shot Learning]], [[Transfer learning]], [[Transformer Architecture]], [[Expected Free Energy]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[oquab-2023-dinov2]], [[kumar-2024-asal]], [[nguyen-2015-innovation-engines]], [[radford-2018-gpt1]], [[radford2019-gpt2]]

## BibTeX
```bibtex
@inproceedings{radford2021clip,
  author    = {Radford, Alec and Kim, Jong Wook and Hallacy, Chris and Ramesh, Aditya and Goh, Gabriel and Agarwal, Sandhini and Sastry, Girish and Askell, Amanda and Mishkin, Pamela and Clark, Jack and Krueger, Gretchen and Sutskever, Ilya},
  title     = {Learning Transferable Visual Models From Natural Language Supervision},
  booktitle = {Proceedings of the 38th International Conference on Machine Learning (ICML 2021)},
  series    = {PMLR},
  volume    = {139},
  pages     = {8748--8763},
  year      = {2021},
  eprint    = {2103.00020},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV}
}
```
