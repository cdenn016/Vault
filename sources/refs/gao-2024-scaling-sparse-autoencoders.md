---
type: reference
title: "Scaling and evaluating sparse autoencoders"
aliases: ["gao2024scaling", "Top-k sparse autoencoders"]
authors: ["Leo Gao", "Tom Dupré la Tour", "Henk Tillman", "Gabriel Goh", "Rajan Troll", "Alec Radford", "Ilya Sutskever", "Jan Leike", "Jeffrey Wu"]
year: 2024
venue: "arXiv preprint 2024; International Conference on Learning Representations (ICLR 2025)"
doi: ""
arxiv: "2406.04093"
url: "https://arxiv.org/abs/2406.04093"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Scaling and evaluating sparse autoencoders

> [!info] Citation
> Gao, L., Dupré la Tour, T., Tillman, H., Goh, G., Troll, R., Radford, A., Sutskever, I., Leike, J., Wu, J. (2024). *Scaling and evaluating sparse autoencoders*. arXiv:2406.04093; published at ICLR 2025. [arXiv](https://arxiv.org/abs/2406.04093)

Reading basis: arXiv abstract (arXiv API record, v1); venue from the OpenAlex record; full text not read. The manuscripts' bib entry gives an arXiv preprint; the OpenAlex record lists the ICLR 2025 conference version.

## TL;DR

Top-$k$ sparse autoencoders control sparsity directly, which simplifies tuning, improves the reconstruction-sparsity frontier, and yields clean scaling laws in autoencoder size and sparsity.

## Problem & setting

Sparse autoencoders (SAEs) extract interpretable features from a language model by reconstructing its activations through a sparse bottleneck. Recovering many concepts requires very large SAEs, and studying their scaling is hard because reconstruction and sparsity must be balanced and dead latents appear. The paper uses $k$-sparse autoencoders (Makhzani and Frey) to fix the number of active latents.

## Key results

With modifications that leave few dead latents even at the largest scales, the authors find clean scaling laws in SAE size and sparsity. They introduce feature-quality metrics based on recovering hypothesized features, the explainability of activation patterns and the sparsity of downstream effects, all of which generally improve with size. They train a 16-million-latent SAE on GPT-4 activations over 40 billion tokens and release code and SAEs for open models.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it among the SAE formulations (top-$k$, JumpReLU, Matryoshka) that decompose residual streams into sparse, approximately monosemantic dictionaries. Those dictionaries supply the concept subspaces to which the manuscript's gated adapters confine their residual writes.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Neural scaling laws]]; [[lieberum-2024-gemma-scope]]; [[bussmann-2024-batchtopk]]; [[bussmann-2025-matryoshka-sae]]; [[engels-2024-sae-dark-matter]].

## BibTeX

```bibtex
@inproceedings{gao2024scaling,
  author    = {Gao, Leo and Dupr{\'e} la Tour, Tom and Tillman, Henk and Goh, Gabriel and Troll, Rajan and Radford, Alec and Sutskever, Ilya and Leike, Jan and Wu, Jeffrey},
  title     = {Scaling and Evaluating Sparse Autoencoders},
  booktitle = {International Conference on Learning Representations},
  year      = {2025},
  eprint    = {2406.04093},
  archivePrefix = {arXiv}
}
```
