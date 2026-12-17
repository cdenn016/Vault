---
type: reference
title: "Transformers learn factored representations"
aliases: ["shai2026factored", "Transformers learn factored representations"]
authors: ["Adam Shai", "Loren Amdahl-Culleton", "Casper L. Christensen", "Henry R. Bigelow", "Fernando E. Rosas", "Alexander B. Boyd", "Eric A. Alt", "Kyle J. Ray", "Paul M. Riechers"]
year: 2026
venue: "Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306"
doi: ""
arxiv: "2602.02385"
url: "https://proceedings.mlr.press/v306/shai26a.html"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Transformers learn factored representations

> [!info] Citation
> Shai, A., Amdahl-Culleton, L., Christensen, C. L., Bigelow, H. R., Rosas, F. E., Boyd, A. B., Alt, E. A., Ray, K. J., Riechers, P. M. (2026). *Transformers learn factored representations*. ICML 2026, PMLR 306:109734-109764. [arXiv:2602.02385](https://arxiv.org/abs/2602.02385), [PMLR](https://proceedings.mlr.press/v306/shai26a.html)

Reading basis: arXiv API abstract and the PMLR/ICML listing (abstract only). Retrieved December 10, 2026.

The manuscripts' bib entry gives the second author as Lucas Amdahl-Culleton; the primary record gives Loren Amdahl-Culleton.

## TL;DR

Transformers trained by next-token prediction on processes with known latent structure represent conditionally independent latent factors in orthogonal subspaces of the residual stream, whose total dimension grows linearly in the number of factors rather than exponentially as a product-space representation would.

## Problem and setting

The paper states two hypotheses for how a transformer represents a world made of several latent factors: a joint representation on the product space of all factors, or a factored representation with one orthogonal subspace per factor. The factored form is lossless only when the factors are conditionally independent given the context; otherwise it trades predictive fidelity for dimensional economy. The authors derive geometric predictions for each hypothesis (number and dimension of subspaces, arrangement of context embeddings) and test them on transformers trained on synthetic processes.

## Key results

Models learn factored representations when factors are conditionally independent, and favor them early in training even when noise or hidden dependencies break conditional independence. The authors read this as an inductive bias toward factoring at the cost of fidelity, and suggest that interpretable low-dimensional structure may persist in models trained on complex data.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite this paper as representational evidence that transformers factor conditionally independent latents into approximately orthogonal residual subspaces, which they set beside the UFR versus FER distinction for evolved networks. Both describe the result as holding for pretrained transformers in the mid-to-late residual stream; the abstract establishes it for transformers trained on synthetic processes with known latent structure and offers only a suggestion about models trained on complex data, so the citing claim goes beyond what the paper shows.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[Mechanistic interpretability of attention]]; [[kumar-2025-fer]]; [[lehman-2026-ufr-forgetting]]; [[elhage-2021-transformer-circuits-framework]].

## BibTeX

```bibtex
@inproceedings{shai2026factored,
  author    = {Shai, Adam and Amdahl-Culleton, Loren and Christensen, Casper L. and Bigelow, Henry R. and Rosas, Fernando E. and Boyd, Alexander B. and Alt, Eric A. and Ray, Kyle J. and Riechers, Paul M.},
  title     = {Transformers learn factored representations},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {306},
  pages     = {109734--109764},
  year      = {2026},
  eprint    = {2602.02385},
  archivePrefix = {arXiv}
}
```
