---
type: paper
title: "DINOv2: Learning Robust Visual Features without Supervision"
aliases:
  - "Oquab et al. 2023"
  - "DINOv2"
  - "Oquab 2023 DINOv2"
authors:
  - "Maxime Oquab"
  - "Timothée Darcet"
  - "Théo Moutakanni"
  - "Huy V. Vo"
  - "Marc Szafraniec"
  - "Vasil Khalidov"
  - "Pierre Fernandez"
  - "Daniel Haziza"
  - "Francisco Massa"
  - "Alaaeldin El-Nouby"
  - "Mahmoud Assran"
  - "Nicolas Ballas"
  - "Wojciech Galuba"
  - "Russell Howes"
  - "Po-Yao Huang"
  - "Shang-Wen Li"
  - "Ishan Misra"
  - "Michael Rabbat"
  - "Vasu Sharma"
  - "Gabriel Synnaeve"
  - "Hu Xu"
  - "Hervé Jegou"
  - "Julien Mairal"
  - "Patrick Labatut"
  - "Armand Joulin"
  - "Piotr Bojanowski"
year: 2023
venue: "Transactions on Machine Learning Research (TMLR, 01/2024)"
arxiv: "2304.07193"
url: "https://arxiv.org/abs/2304.07193"
tags:
  - cluster/attention
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# DINOv2: Learning Robust Visual Features without Supervision

> [!info] Citation
> Oquab, M., Darcet, T., Moutakanni, T., Vo, H. V., Szafraniec, M., Khalidov, V., ... & Bojanowski, P. (2024). *DINOv2: Learning Robust Visual Features without Supervision*. *Transactions on Machine Learning Research (TMLR)*, 01/2024. Preprint: [arXiv:2304.07193](https://arxiv.org/abs/2304.07193).

[Local PDF](../pdfs/oquab-2023-dinov2.pdf), 32 pages; retrieved December 2, 2026 (arXiv:2304.07193v2 [cs.CV], 2 Feb 2024, TMLR 01/2024 published version). Reading basis: extracted text of the main paper (pp. 1–14) read.

## TL;DR
DINOv2 scales discriminative self-supervised visual pretraining (combining DINO image-level and iBOT patch-level self-distillation) to a 1B-parameter Vision Transformer trained on an automatically curated, deduplicated, and rebalanced corpus of 142M images (LVD-142M), then distills it into smaller ViT backbones (ViT-S/B/L). Without any text supervision or downstream fine-tuning, frozen DINOv2 features match or outperform weakly supervised vision-language models (such as OpenCLIP / [[radford-2021-clip]]) across both image-level classification/retrieval and dense pixel-level segmentation/depth benchmarks.

## Problem & setting
Text-guided vision pretraining (e.g., [[radford-2021-clip]]) learns strong semantic concepts but discards fine-grained geometric and pixel-level structure that captions fail to describe, and requires aligned image–text corpora. Prior self-supervised learning (SSL) methods either required fine-tuning (MAE) or degraded when scaled from curated ImageNet-1k to uncurated web corpora due to mode imbalance and duplicates.

## Method
DINOv2 combines three pillars:
1. **Automated data curation (LVD-142M):** Deduplicates raw web images and retrieves nearest neighbors to curated seed datasets via pretrained embeddings, rebalancing concept frequencies via clustering without manual labels to build a 142M-image corpus.
2. **Discriminative image- and patch-level SSL:** Combines DINO's cross-entropy self-distillation between global/local student–teacher views with iBOT's masked patch-token prediction (untied projection heads), Sinkhorn-Knopp teacher centering, and KoLeo regularization (a differential-entropy regularizer encouraging uniform feature spread within a batch).
3. **Scaling and distillation:** Trains a 1B-parameter ViT-g with memory/speed optimizations (~2x faster, 3x less memory via FlashAttention, FSDP, stochastic depth) and distills it into smaller ViT-S/14, ViT-B/14, and ViT-L/14 models that serve as drop-in frozen visual feature extractors.

## Key results
Across eight vision task families (ImageNet-1k linear probing, OOD robustness on ImageNet-{A,R,Sketch}, fine-grained classification, instance retrieval, semantic segmentation, monocular depth estimation, and video understanding), frozen DINOv2 features surpass prior SSL methods by wide margins and match or exceed weakly supervised OpenCLIP models—especially on dense geometric, part-correspondence, and structural tasks (Fig. 1–2).

## Relevance to this research
DINOv2 is an ideal **frozen perceptual backbone** for an EFE/BALD-driven automated Picbreeder: because DINOv2 is trained purely from visual self-supervision (image + patch distillation + KoLeo uniform-spread regularization) rather than text captions, its representation space preserves rich geometric, part-level, and structural regularities—including abstract symmetries and novel morphologies produced by [[Compositional Pattern Producing Network (CPPN)]]s that have no natural-language label—while remaining robust out of the box without fine-tuning. Pairing frozen DINOv2 embeddings with an online Bayesian observer ([[Deep Ensembles]] / [[Bayesian Active Learning by Disagreement (BALD)]]) avoids the caption bottleneck of [[radford-2021-clip]] while inheriting natural-image structural priors. See [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Concepts: [[Contrastive learning]], [[Transfer learning]], [[Transformer Architecture]]
- Methods: [[Compositional Pattern Producing Network (CPPN)]], [[Deep Ensembles]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[radford-2021-clip]], [[kumar-2024-asal]], [[nguyen-2015-innovation-engines]]

## BibTeX
```bibtex
@article{oquab2024dinov2,
  author  = {Oquab, Maxime and Darcet, Timoth{\'e}e and Moutakanni, Th{\'e}o and Vo, Huy V. and Szafraniec, Marc and Khalidov, Vasil and Fernandez, Pierre and Haziza, Daniel and Massa, Francisco and El-Nouby, Alaaeldin and Assran, Mahmoud and Ballas, Nicolas and Galuba, Wojciech and Howes, Russell and Huang, Po-Yao and Li, Shang-Wen and Misra, Ishan and Rabbat, Michael and Sharma, Vasu and Synnaeve, Gabriel and Xu, Hu and Jegou, Herv{\'e} and Mairal, Julien and Labatut, Patrick and Joulin, Armand and Bojanowski, Piotr},
  title   = {{DINOv2}: Learning Robust Visual Features without Supervision},
  journal = {Transactions on Machine Learning Research},
  year    = {2024},
  eprint  = {2304.07193},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV}
}
```
