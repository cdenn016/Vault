---
type: reference
title: "Distilling the Knowledge in a Neural Network"
aliases: ["hinton2015distilling", "Knowledge distillation (Hinton 2015)"]
authors: ["Geoffrey Hinton", "Oriol Vinyals", "Jeff Dean"]
year: 2015
venue: "arXiv preprint (NIPS 2014 Deep Learning Workshop)"
doi: ""
arxiv: "1503.02531"
url: "https://arxiv.org/abs/1503.02531"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Distilling the Knowledge in a Neural Network

> [!info] Citation
> Hinton, G., Vinyals, O., Dean, J. (2015). *Distilling the Knowledge in a Neural Network*. arXiv:1503.02531, NIPS 2014 Deep Learning Workshop. [arXiv](https://arxiv.org/abs/1503.02531)

Reading basis: arXiv abstract (arXiv API record, v1); full text not read.

## TL;DR

The knowledge in a cumbersome model or ensemble can be compressed into a single small model by training the small model on the large model's softened output distribution.

## Problem & setting

Ensembles improve accuracy but are expensive to deploy. Building on model compression by Caruana and collaborators, the paper develops a different compression technique, distillation, in which a student network is trained to match the teacher's predictions.

## Key results

The abstract reports results on MNIST and an improved acoustic model for a heavily used commercial speech system obtained by distilling an ensemble into one model. It also introduces ensembles made of one or more full models plus many specialist models that learn to separate fine-grained classes the full models confuse; unlike a mixture of experts, these specialists can be trained rapidly and in parallel.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites knowledge distillation as the classical case of a dense gradient-trained student imitating a dense gradient-trained teacher. In its positioning table this is the FER-to-FER quadrant, in which the entanglement of the teacher's fractured representation is transmitted directly to the student. The manuscript contrasts it with the bootstrap quadrant it studies, in which a frozen language model with an SAE dictionary acts only as an external observer and the student is grown by evolution toward a unified factored representation.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[kumar-2025-fer]]; [[lehman-2026-ufr-forgetting]]; [[Deep Ensembles]].

## BibTeX

```bibtex
@article{hinton2015distilling,
  author  = {Hinton, Geoffrey and Vinyals, Oriol and Dean, Jeff},
  title   = {Distilling the Knowledge in a Neural Network},
  journal = {arXiv preprint arXiv:1503.02531},
  year    = {2015}
}
```
