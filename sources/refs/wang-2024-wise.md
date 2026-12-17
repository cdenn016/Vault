---
type: reference
title: "WISE: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models"
aliases: ["wang2024wise", "WISE"]
authors: ["Peng Wang", "Zexi Li", "Ningyu Zhang", "Ziwen Xu", "Yunzhi Yao", "Yong Jiang", "Pengjun Xie", "Fei Huang", "Huajun Chen"]
year: 2024
venue: "Advances in Neural Information Processing Systems (NeurIPS 2024)"
doi: ""
arxiv: "2405.14768"
url: "https://arxiv.org/abs/2405.14768"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# WISE: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models

> [!info] Citation
> Wang, P., Li, Z., Zhang, N., Xu, Z., Yao, Y., Jiang, Y., Xie, P., Huang, F., Chen, H. (2024). *WISE: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models*. NeurIPS 2024. [arXiv:2405.14768](https://arxiv.org/abs/2405.14768)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

WISE edits a language model through a dual parametric memory: a main memory holding pretrained knowledge and a side memory holding only edits, with a router choosing between them per query and knowledge sharding placing edit sets in distinct subspaces that are then merged.

## Problem and setting

Lifelong editing must keep reliability, generalization and locality over many sequential edits. Editing long-term memory (weights) conflicts with prior knowledge and earlier edits, and editing working memory (retrieved activations) often fails to generalize.

## Key results

The authors report that WISE outperforms earlier editors on question answering, hallucination and out-of-distribution settings across GPT, LLaMA and Mistral models, and claim it overcomes the three-way trade-off.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites WISE among memory-based and trigger-gated editors that avoid mutating base weights by routing matched prompts to an auxiliary side-FFN memory, the family closest to its own gated adapters. the adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites it, with AlphaEdit, as an editor that still decays over long edit horizons.

## Cross-links

[[yu-2024-melo]]; [[wang-2025-microedit]]; [[suresh-2026-alphaedit-reproducibility]]; [[zhong-2023-mquake]].

## BibTeX

```bibtex
@inproceedings{wang2024wise,
  author    = {Wang, Peng and Li, Zexi and Zhang, Ningyu and Xu, Ziwen and Yao, Yunzhi and Jiang, Yong and Xie, Pengjun and Huang, Fei and Chen, Huajun},
  title     = {{WISE}: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2024},
  eprint    = {2405.14768},
  archivePrefix = {arXiv}
}
```
