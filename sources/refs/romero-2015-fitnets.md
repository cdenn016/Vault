---
type: reference
title: "FitNets: Hints for Thin Deep Nets"
aliases: ["romero2015fitnets"]
authors: ["Adriana Romero", "Nicolas Ballas", "Samira Ebrahimi Kahou", "Antoine Chassang", "Carlo Gatta", "Yoshua Bengio"]
year: 2015
venue: "International Conference on Learning Representations (ICLR 2015)"
doi: ""
arxiv: "1412.6550"
url: "https://arxiv.org/abs/1412.6550"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# FitNets: Hints for Thin Deep Nets

> [!info] Citation
> Adriana Romero, Nicolas Ballas, Samira Ebrahimi Kahou, Antoine Chassang, Carlo Gatta, Yoshua Bengio (2015). *FitNets: Hints for Thin Deep Nets*. International Conference on Learning Representations (ICLR 2015). [arXiv](https://arxiv.org/abs/1412.6550)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Knowledge distillation is extended to students deeper and thinner than the teacher by also matching intermediate representations: a student hidden layer is trained, through an added regressor, to predict a teacher hidden layer (the hint).

## Problem & setting

Depth helps performance but makes gradient training harder, and output-only distillation does not exploit the teacher's intermediate representations.

## Key results

Hint-based training lets deeper, thinner students train successfully; the paper reports students with far fewer parameters that outperform the teacher, for example on CIFAR-10.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as classical intermediate-representation distillation, one of the methods that train a dense SGD student to imitate an SGD teacher. In the manuscript's positioning table this is the fractured-to-fractured quadrant, which transmits the teacher's entanglement to the student.

## Cross-links

[[luo-2026-reasoning-circuit-distillation]]; [[kumar-2025-fer]]; [[lehman-2026-ufr-forgetting]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{romero2015fitnets,
  author        = {Romero, Adriana and Ballas, Nicolas and Kahou, Samira Ebrahimi and Chassang, Antoine and Gatta, Carlo and Bengio, Yoshua},
  title         = {FitNets: Hints for Thin Deep Nets},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {1412.6550},
  archivePrefix = {arXiv},
  year          = {2015}
}
```
