---
type: reference
title: "Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet"
aliases: ["templeton2024scaling", "Scaling Monosemanticity"]
authors: ["Adly Templeton", "Tom Conerly", "Jonathan Marcus", "Jack Lindsey", "Trenton Bricken", "Brian Chen", "Adam Pearce", "Craig Citro", "Emmanuel Ameisen", "Andy Jones", "Hoagy Cunningham", "Nicholas L. Turner", "Callum McDougall", "Monte MacDiarmid", "Alex Tamkin", "Esin Durmus", "Tristan Hume", "Francesco Mosconi", "C. Daniel Freeman", "Theodore R. Sumers", "Edward Rees", "Joshua Batson", "Adam Jermyn", "Shan Carter", "Chris Olah", "Tom Henighan"]
year: 2024
venue: "Transformer Circuits Thread"
doi: ""
arxiv: "2605.29358"
url: "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet

> [!info] Citation
> Templeton, A., Conerly, T., Marcus, J., Lindsey, J., Bricken, T., et al. (2024). *Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet*. Transformer Circuits Thread. [Web](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html); later deposited as [arXiv:2605.29358](https://arxiv.org/abs/2605.29358) (May 2026).

Reading basis: arXiv abstract page of the 2026 deposit (abstract and author list); the Transformer Circuits page itself was too large to fetch. Retrieved December 10, 2026.

The manuscripts' bib entry lists 22 authors; the primary record lists 26, adding Alex Tamkin, Esin Durmus, Tristan Hume and Francesco Mosconi between Monte MacDiarmid and C. Daniel Freeman.

## TL;DR

Sparse autoencoders trained on the middle-layer residual stream of a production model, Claude 3 Sonnet, with up to about 34 million features, recover interpretable features that are multilingual and multimodal and that causally steer behavior when clamped.

## Problem and setting

Earlier dictionary-learning work found monosemantic features in small transformers. The question is whether the approach scales to a large deployed model. The authors choose SAE sizes and hyperparameters with scaling laws.

## Key results

Features respond to concrete instances and abstract discussion alike, generalize across languages and from text to images, and include specific entities as well as abstract notions such as sarcasm or code errors. Some features relate to safety-relevant behaviors (deception, power-seeking, sycophancy, bias), and manipulating them changes outputs causally. The authors note that the recovered feature set is incomplete and that they lack rigorous methods to verify faithfulness.

## Relevance to this research

All three language-model manuscripts rely on this paper. the language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites it for sparse autoencoders that decompress superposed residual streams into largely monosemantic dictionaries, and for the approximately linear, cross-lingual concept geometry of the mid-to-late residual stream that grounds its Principle of Representational Asymmetry. the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites it for clamping monosemantic SAE decoder features as interpretable but static steering, the baseline its gated adapter improves on, and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites it among the SAE formulations whose decoder atoms define the write subspace of its adapters.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Transformer interpretability and scaling]]; [[Unified Factored Representation (UFR)]]; [[elhage-2021-transformer-circuits-framework]]; [[wu-2025-axbench]]; [[skean-2025-layer-by-layer]].

## BibTeX

```bibtex
@article{templeton2024scaling,
  author  = {Templeton, Adly and Conerly, Tom and Marcus, Jonathan and Lindsey, Jack and Bricken, Trenton and Chen, Brian and Pearce, Adam and Citro, Craig and Ameisen, Emmanuel and Jones, Andy and Cunningham, Hoagy and Turner, Nicholas L. and McDougall, Callum and MacDiarmid, Monte and Tamkin, Alex and Durmus, Esin and Hume, Tristan and Mosconi, Francesco and Freeman, C. Daniel and Sumers, Theodore R. and Rees, Edward and Batson, Joshua and Jermyn, Adam and Carter, Shan and Olah, Chris and Henighan, Tom},
  title   = {Scaling Monosemanticity: Extracting Interpretable Features from {Claude} 3 Sonnet},
  journal = {Transformer Circuits Thread},
  year    = {2024},
  url     = {https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html}
}
```
