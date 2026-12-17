---
type: reference
title: "Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images"
aliases: ["nguyen2015fooling"]
authors: ["Anh Nguyen", "Jason Yosinski", "Jeff Clune"]
year: 2015
venue: "Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2015)"
doi: "10.1109/CVPR.2015.7298640"
arxiv: "1412.1897"
url: "https://doi.org/10.1109/CVPR.2015.7298640"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images

> [!info] Citation
> Anh Nguyen, Jason Yosinski, Jeff Clune (2015). *Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images*. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2015). [DOI](https://doi.org/10.1109/CVPR.2015.7298640), [arXiv](https://arxiv.org/abs/1412.1897)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Evolutionary algorithms and gradient ascent readily produce images that are unrecognizable to humans but that state-of-the-art convolutional classifiers label as specific objects with near-certain confidence.

## Problem & setting

Classifiers approach human accuracy, which raises the question of how their perception still differs from human vision; small imperceptible perturbations were known to flip labels, and this paper studies the converse.

## Key results

Using networks trained on ImageNet and MNIST, the authors use evolutionary algorithms and gradient ascent to produce fooling images that receive confidence near 99.99% for target classes (for example, white-noise static labeled as a lion).

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) for the observation that static classifiers admit fooling artifacts: optimizing directly against a fixed, frozen judge finds inputs that exploit the judge instead of instances of the concept. The manuscript uses this to argue against static-classifier or fixed-judge objectives in automated open-ended evolution, which its online Bayesian observer with an epistemic objective is meant to avoid.

## Cross-links

[[nguyen-2015-innovation-engines]]; [[stanley-2007-cppn]]; [[secretan-2008-picbreeder]]; [[Compositional Pattern Producing Network (CPPN)]]; [[Epistemic exploration and open-ended visual evolution]].

## BibTeX

```bibtex
@inproceedings{nguyen2015fooling,
  author        = {Nguyen, Anh and Yosinski, Jason and Clune, Jeff},
  title         = {Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images},
  booktitle     = {Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)},
  eprint        = {1412.1897},
  archivePrefix = {arXiv},
  year          = {2015},
  doi           = {10.1109/CVPR.2015.7298640}
}
```
