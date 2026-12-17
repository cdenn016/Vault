---
type: reference
title: "Mass-Editing Memory in a Transformer"
aliases: ["meng2023memit"]
authors: ["Kevin Meng", "Arnab Sen Sharma", "Alex Andonian", "Yonatan Belinkov", "David Bau"]
year: 2023
venue: "International Conference on Learning Representations (ICLR 2023)"
doi: ""
arxiv: "2210.07229"
url: "https://arxiv.org/abs/2210.07229"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Mass-Editing Memory in a Transformer

> [!info] Citation
> Kevin Meng, Arnab Sen Sharma, Alex Andonian, Yonatan Belinkov, David Bau (2023). *Mass-Editing Memory in a Transformer*. International Conference on Learning Representations (ICLR 2023). [arXiv](https://arxiv.org/abs/2210.07229)

arXiv abstract page and ICLR 2023 listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

MEMIT extends single-fact editing (ROME) to inserting many memories at once by spreading the update across a range of critical feed-forward layers.

## Problem & setting

Updating LLMs with new or corrected knowledge had been limited to editing single associations.

## Key results

The abstract reports that MEMIT scales to thousands of associations in GPT-J (6B) and GPT-NeoX (20B), orders of magnitude beyond prior editors.

## Relevance to this research

Cited with ROME in the SAE adapter grafting manuscript (ufr_adapter_grafting) and the continual-editing plasticity manuscript (p4_plasticity_frontier) as the batch locate-and-edit method whose weight updates, applied sequentially, are reported in later work to collapse gradually and then abruptly and to harm general capability. The manuscripts contrast this with adapters that never write to the base weights.

## Cross-links

[[meng-2022-rome]]; [[liu-2026-sequential-locate-then-edit]]; [[mitchell-2022-mend]].

## BibTeX

```bibtex
@inproceedings{meng2023memit,
  author        = {Meng, Kevin and Sharma, Arnab Sen and Andonian, Alex and Belinkov, Yonatan and Bau, David},
  title         = {Mass-Editing Memory in a Transformer},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {2210.07229},
  archivePrefix = {arXiv},
  year          = {2023}
}
```
