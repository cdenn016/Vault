---
type: reference
title: "Layer by Layer: Uncovering Hidden Representations in Language Models"
aliases: ["skean2025layer", "Layer by Layer: Uncovering Hidden Representations in Language Models"]
authors: ["Oscar Skean", "Md Rifat Arefin", "Dan Zhao", "Niket Patel", "Jalal Naghiyev", "Yann LeCun", "Ravid Shwartz-Ziv"]
year: 2025
venue: "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)"
doi: ""
arxiv: "2502.02013"
url: "https://arxiv.org/abs/2502.02013"
tags: [cluster/attention, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# Layer by Layer: Uncovering Hidden Representations in Language Models

> [!info] Citation
> Skean, O., Arefin, M. R., Zhao, D., Patel, N., Naghiyev, J., LeCun, Y., Shwartz-Ziv, R. (2025). *Layer by Layer: Uncovering Hidden Representations in Language Models*. ICML 2025. [arXiv:2502.02013](https://arxiv.org/abs/2502.02013)

Reading basis: arXiv API abstract of the ICML camera-ready version (abstract only). Retrieved December 10, 2026.

## TL;DR

Intermediate layers of language models often give better features for downstream tasks than the final layer. The paper proposes a unified family of representation-quality metrics, based on information theory, geometry and invariance to input perturbations, that explains this through a per-layer balance between compression and signal preservation.

## Problem and setting

Practice usually reads features from the final layers, on the assumption that early layers hold only low-level cues. The authors measure representation quality layer by layer across architectures (transformers and state-space models) and domains (language and vision).

## Key results

On 32 text-embedding tasks, intermediate layers consistently provide stronger features than the last layer, and the proposed metrics account for why mid-depth embeddings can outperform final-layer ones.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper, with the linear representation hypothesis and SAE scaling work, for the claim that the mid-to-late residual stream of a frozen language model carries a rich, approximately linear concept geometry, and uses it to justify reading sparse-autoencoder features from a mid-to-late depth window. This is the empirical basis for the manuscript's Principle of Representational Asymmetry, in which the frozen model serves as an external perceptual space for a separately evolved student.

## Cross-links

[[Transformer interpretability and scaling]]; [[Unified Factored Representation (UFR)]]; [[templeton-2024-scaling-monosemanticity]].

## BibTeX

```bibtex
@inproceedings{skean2025layer,
  author    = {Skean, Oscar and Arefin, Md Rifat and Zhao, Dan and Patel, Niket and Naghiyev, Jalal and LeCun, Yann and Shwartz-Ziv, Ravid},
  title     = {Layer by Layer: Uncovering Hidden Representations in Language Models},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year      = {2025},
  eprint    = {2502.02013},
  archivePrefix = {arXiv}
}
```
