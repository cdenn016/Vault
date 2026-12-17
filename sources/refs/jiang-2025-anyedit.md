---
type: reference
title: "AnyEdit: Edit Any Knowledge Encoded in Language Models"
aliases: ["jiang2025anyedit", "AnyEdit"]
authors: ["Houcheng Jiang", "Junfeng Fang", "Ningyu Zhang", "Guojun Ma", "Mingyang Wan", "Xiang Wang", "Xiangnan He", "Tat-Seng Chua"]
year: 2025
venue: "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267"
doi: ""
arxiv: "2502.05628"
url: "https://arxiv.org/abs/2502.05628"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# AnyEdit: Edit Any Knowledge Encoded in Language Models

> [!info] Citation
> Jiang, H., Fang, J., Zhang, N., Ma, G., Wan, M., Wang, X., He, X., Chua, T.-S. (2025). *AnyEdit: Edit Any Knowledge Encoded in Language Models*. Proceedings of the 42nd International Conference on Machine Learning, PMLR 267. [arXiv](https://arxiv.org/abs/2502.05628)

Reading basis: arXiv abstract (arXiv API record, v3); venue from the OpenAlex record; full text not read. The manuscripts' bib entry lists Mingyang Wan before Guojun Ma; the arXiv and OpenAlex records list Guojun Ma fourth and Mingyang Wan fifth.

## TL;DR

AnyEdit edits long-form knowledge (poetry, code, derivations) by splitting it into chunks and autoregressively editing the key token of each chunk, overcoming the single-token "efficacy barrier" of earlier editors.

## Problem & setting

Existing editors modify a single token's hidden state, which limits them on long-form knowledge in diverse formats. AnyEdit decomposes the target into sequential chunks and edits iteratively; the authors ground it in the chain rule of mutual information.

## Key results

The abstract reports a 21.5% improvement over strong baselines on UnKEBench, AKEW and a new EditEverything dataset, and describes AnyEdit as a plug-and-play framework that lets existing editors update knowledge of arbitrary length and format.

## Relevance to this research

The plasticity-collateral frontier manuscript lists AnyEdit with ROME, MEMIT, UnKE and UltraEdit as locate-and-edit methods that modify feed-forward weights directly. These parametric editors are the contrast class for the manuscript's frozen-backbone gated adapters.

## Cross-links

[[gu-2026-ultraedit]]; [[deng-2025-unke]]; [[fang-2025-alphaedit]]; [[Mutual information]].

## BibTeX

```bibtex
@inproceedings{jiang2025anyedit,
  author    = {Jiang, Houcheng and Fang, Junfeng and Zhang, Ningyu and Ma, Guojun and Wan, Mingyang and Wang, Xiang and He, Xiangnan and Chua, Tat-Seng},
  title     = {{AnyEdit}: Edit Any Knowledge Encoded in Language Models},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {267},
  year      = {2025}
}
```
