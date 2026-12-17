---
type: reference
title: "Toy Models of Superposition"
aliases: ["elhage2022superposition", "Toy Models of Superposition"]
authors: ["Nelson Elhage", "Tristan Hume", "Catherine Olsson", "Nicholas Schiefer", "Tom Henighan", "Shauna Kravec", "Zac Hatfield-Dodds", "Robert Lasenby", "Dawn Drain", "Carol Chen", "Roger Grosse", "Sam McCandlish", "Jared Kaplan", "Dario Amodei", "Martin Wattenberg", "Christopher Olah"]
year: 2022
venue: "arXiv preprint; also Transformer Circuits Thread"
doi: ""
arxiv: "2209.10652"
url: "https://arxiv.org/abs/2209.10652"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Toy Models of Superposition

> [!info] Citation
> Elhage, N., Hume, T., Olsson, C., et al. (2022). *Toy Models of Superposition*. arXiv:2209.10652. [arXiv](https://arxiv.org/abs/2209.10652)

Reading basis: arXiv abstract (arXiv API record); full text not read.

## TL;DR

Small toy networks store more sparse features than they have dimensions by placing them in superposition, which explains polysemantic neurons. The transition into superposition is a phase change, and the resulting feature arrangements relate to uniform polytopes.

## Problem & setting

Neurons often respond to many unrelated concepts, which makes interpretation hard. The paper builds a toy model in which this polysemanticity can be understood completely.

## Key results

Polysemanticity arises when models store additional sparse features in superposition. The authors show a phase change in whether features are superposed, a connection to the geometry of uniform polytopes, and evidence of a link to adversarial examples, and they discuss implications for mechanistic interpretability.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it, in its introduction and related work, for the claim that gradient-trained transformers pack features into polysemantic superposition. This is the concrete form of the fractured, entangled internal representation that the manuscript contrasts with the factored representations grown by open-ended neuroevolution.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Unified Factored Representation (UFR)]]; [[kumar-2025-fer]]; [[elhage-2021-transformer-circuits-framework]]; [[bricken-2023-monosemanticity]].
