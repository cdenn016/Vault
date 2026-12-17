---
type: reference
title: "Overcoming catastrophic forgetting in neural networks"
aliases: ["kirkpatrick2017ewc", "Elastic weight consolidation", "EWC"]
authors: ["James Kirkpatrick", "Razvan Pascanu", "Neil Rabinowitz", "Joel Veness", "Guillaume Desjardins", "Andrei A. Rusu", "Kieran Milan", "John Quan", "Tiago Ramalho", "Agnieszka Grabska-Barwinska", "Demis Hassabis", "Claudia Clopath", "Dharshan Kumaran", "Raia Hadsell"]
year: 2017
venue: "Proceedings of the National Academy of Sciences 114(13), 3521-3526"
doi: "10.1073/pnas.1611835114"
arxiv: "1612.00796"
url: "https://doi.org/10.1073/pnas.1611835114"
tags: [cluster/methodology, project/transformer, field/cs-ml, field/neuroscience]
created: 2026-12-10
updated: 2026-12-10
---
# Overcoming catastrophic forgetting in neural networks

> [!info] Citation
> Kirkpatrick, J., Pascanu, R., Rabinowitz, N., Veness, J., Desjardins, G., Rusu, A. A., Milan, K., Quan, J., Ramalho, T., Grabska-Barwinska, A., Hassabis, D., Clopath, C., Kumaran, D., Hadsell, R. (2017). *Overcoming catastrophic forgetting in neural networks*. Proceedings of the National Academy of Sciences, 114(13), 3521-3526. [DOI](https://doi.org/10.1073/pnas.1611835114), [arXiv](https://arxiv.org/abs/1612.00796)

Reading basis: the PNAS significance statement (Crossref record); full text not read.

## TL;DR

Elastic weight consolidation (EWC) lets a network learn tasks in sequence by slowing learning on the weights that were important for earlier tasks, an approach the authors relate to synaptic consolidation in the brain.

## Problem & setting

Deep networks trained on one task and then another tend to lose the first, which prevents sequential multitask learning. The paper proposes protecting the weights important for previous tasks while new tasks are learned.

## Key results

The significance statement reports that the method trains models sequentially and gives state-of-the-art results on several reinforcement learning problems experienced one after another.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript names EWC as the regularization-based alternative to its structural route: evolved modularity, and unified factored representations, are offered as a way to reduce catastrophic forgetting through architecture rather than through a penalty on changes to important weights.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[kashtan-2005-modularly-varying-goals]]; [[lehman-2026-ufr-forgetting]].

## BibTeX

```bibtex
@article{kirkpatrick2017ewc,
  author  = {Kirkpatrick, James and Pascanu, Razvan and Rabinowitz, Neil and Veness, Joel and Desjardins, Guillaume and Rusu, Andrei A. and Milan, Kieran and Quan, John and Ramalho, Tiago and Grabska-Barwinska, Agnieszka and Hassabis, Demis and Clopath, Claudia and Kumaran, Dharshan and Hadsell, Raia},
  title   = {Overcoming Catastrophic Forgetting in Neural Networks},
  journal = {Proceedings of the National Academy of Sciences},
  volume  = {114},
  number  = {13},
  pages   = {3521--3526},
  year    = {2017},
  doi     = {10.1073/pnas.1611835114}
}
```
