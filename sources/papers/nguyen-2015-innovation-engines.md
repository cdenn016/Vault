---
type: paper
title: "Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning"
aliases:
  - "Nguyen et al. 2015"
  - "Nguyen et al. 2016"
  - "Innovation Engines"
authors:
  - "Anh Mai Nguyen"
  - "Jason Yosinski"
  - "Jeff Clune"
year: 2015
venue: "Proceedings of the Genetic and Evolutionary Computation Conference (GECCO '15), pp. 959-966; expanded in Evolutionary Computation, 24(3), 545-572 (2016)"
doi: "10.1145/2739480.2754703"
url: "https://doi.org/10.1145/2739480.2754703"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning

> [!info] Citation
> Nguyen, A. M., Yosinski, J., & Clune, J. (2015). *Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning*. In *Proceedings of the 2015 Annual Conference on Genetic and Evolutionary Computation (GECCO '15)* (pp. 959–966). ACM. https://doi.org/10.1145/2739480.2754703
>
> Companion journal expansion: Nguyen, A. M., Yosinski, J., & Clune, J. (2016). *Understanding Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning*. *Evolutionary Computation*, 24(3), 545–572. https://doi.org/10.1162/evco_a_00189

> [!note] Access & reading basis
> No legal open-access PDF was available for the ACM GECCO 2015 or MIT Press 2016 papers (OpenAlex `is_oa: false`). This note is compiled from the OpenAlex bibliographic records and full published abstracts of both papers.

## TL;DR
Nguyen, Yosinski, and Clune introduce the *Innovation Engine*, which combines quality-diversity / novelty-driven evolution (CPPN-NEAT with MAP-Elites) with a pretrained Deep Neural Network (DNN) that defines *interesting* phenotypic novelty at a semantic level rather than in raw pixel space. By rewarding CPPN genomes for producing images recognized with high confidence across diverse DNN categories, the system automates open-ended generation of diverse visual concepts without human-in-the-loop selection.

## Problem & setting
Stochastic optimization algorithms frequently trap on local optima, while Novelty Search avoids deception by rewarding behavioral diversity—yet standard Novelty Search relies on a hand-crafted behavioral distance metric. In high-dimensional spaces such as natural images, pixel-space novelty merely explores random static rather than semantically meaningful objects ("hawks and heroes instead of endless pixel static").

## Method
An Innovation Engine pairs two components:
1. **A diversifying generative search** (evolving [[Compositional Pattern Producing Network (CPPN)]]s via MAP-Elites / multi-niche quality-diversity) that simultaneously searches for high-performing solutions across many behavioral niches and allows stepping-stone cross-pollination between niches.
2. **A pretrained Deep Neural Network (DNN) evaluator** trained on natural image categories (ImageNet) that replaces the hand-crafted behavioral characterization, defining abstract semantic niches and evaluating how well each evolved CPPN image matches each recognized concept.

## Key results
In the image domain, coupling CPPN evolution with a pretrained DNN automatically produces a wide diversity of recognizable, complex visual patterns across hundreds of semantic categories (e.g., churches, mosques, obelisks, animals) and outperforms single-objective evolution by exploiting stepping stones discovered in other niches—demonstrating that pretrained deep representations can partially automate the role played by human evaluators in [[secretan-2008-picbreeder]].

## Relevance to this research
Innovation Engines establish the paradigm of using a **frozen pretrained vision model** to define semantically meaningful exploration space for CPPN-NEAT evolution. Its key limitation—relying on a fixed closed-set supervised classifier (1,000 ImageNet labels) and static class-confidence maximization, which is vulnerable to fooling/adversarial textures and stops innovating once classes are filled—directly motivates upgrading both halves: (i) replacing the supervised classifier with self-supervised/multimodal foundation models ([[oquab-2023-dinov2]], [[radford-2021-clip]]) and (ii) replacing static class confidence with an online Bayesian observer maximizing epistemic information gain ([[Expected Free Energy]] / [[Bayesian Active Learning by Disagreement (BALD)]]). See [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Methods: [[Compositional Pattern Producing Network (CPPN)]]
- Concepts: [[Expected Free Energy]], [[Bayesian Active Learning by Disagreement (BALD)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[stanley-2007-cppn]], [[secretan-2008-picbreeder]], [[liapis-2013-delenox]], [[kumar-2024-asal]], [[radford-2021-clip]], [[oquab-2023-dinov2]]

## BibTeX
```bibtex
@inproceedings{nguyen2015innovation,
  author    = {Nguyen, Anh Mai and Yosinski, Jason and Clune, Jeff},
  title     = {Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning},
  booktitle = {Proceedings of the 2015 Annual Conference on Genetic and Evolutionary Computation (GECCO '15)},
  pages     = {959--966},
  year      = {2015},
  publisher = {ACM},
  doi       = {10.1145/2739480.2754703}
}

@article{nguyen2016understanding,
  author  = {Nguyen, Anh Mai and Yosinski, Jason and Clune, Jeff},
  title   = {Understanding Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning},
  journal = {Evolutionary Computation},
  volume  = {24},
  number  = {3},
  pages   = {545--572},
  year    = {2016},
  doi     = {10.1162/evco_a_00189}
}
```
