---
type: reference
title: "IsoScore: Measuring the Uniformity of Embedding Space Utilization"
aliases: ["rudman2022isoscore"]
authors: ["William Rudman", "Nate Gillman", "Taylor Rayne", "Carsten Eickhoff"]
year: 2022
venue: "Findings of the Association for Computational Linguistics: ACL 2022"
doi: "10.18653/v1/2022.findings-acl.262"
arxiv: "2108.07344"
url: "https://doi.org/10.18653/v1/2022.findings-acl.262"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# IsoScore: Measuring the Uniformity of Embedding Space Utilization

> [!info] Citation
> William Rudman, Nate Gillman, Taylor Rayne, Carsten Eickhoff (2022). *IsoScore: Measuring the Uniformity of Embedding Space Utilization*. Findings of the Association for Computational Linguistics: ACL 2022. [DOI](https://doi.org/10.18653/v1/2022.findings-acl.262), [arXiv](https://arxiv.org/abs/2108.07344)

arXiv abstract page (with DOI), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

IsoScore measures how uniformly a point cloud uses the ambient vector space, that is, how evenly variance is spread across dimensions, as a replacement for average random cosine similarity and the partition score as isotropy measures.

## Problem & setting

Contextual embeddings are reported to be anisotropic, but the measures used for isotropy had not been analyzed and are, the authors argue, unsuitable.

## Key results

Using designed tests, the authors argue that IsoScore is the only available tool that accurately measures how uniformly variance is distributed across dimensions, and use it to challenge several earlier conclusions about isotropy in NLP.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) as the audit of residual-stream anisotropy: IsoScore quantifies the anisotropy that the manuscript's theorem on anisotropy identifies as a failure mode for kernel-based novelty, and it is used to check that the frozen All-but-the-Top whitening restores isotropy.

## Cross-links

[[mu-2018-all-but-the-top]]; [[roy-2007-effective-rank]]; [[Dimensionality reduction]].

## BibTeX

```bibtex
@inproceedings{rudman2022isoscore,
  author        = {Rudman, William and Gillman, Nate and Rayne, Taylor and Eickhoff, Carsten},
  title         = {IsoScore: Measuring the Uniformity of Embedding Space Utilization},
  booktitle     = {Findings of the Association for Computational Linguistics: ACL 2022},
  eprint        = {2108.07344},
  archivePrefix = {arXiv},
  year          = {2022},
  doi           = {10.18653/v1/2022.findings-acl.262}
}
```
