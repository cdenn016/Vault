---
type: reference
title: "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying about Prompt Formatting"
aliases: ["sclar2024prompt"]
authors: ["Melanie Sclar", "Yejin Choi", "Yulia Tsvetkov", "Alane Suhr"]
year: 2024
venue: "International Conference on Learning Representations (ICLR 2024)"
doi: ""
arxiv: "2310.11324"
url: "https://arxiv.org/abs/2310.11324"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying about Prompt Formatting

> [!info] Citation
> Melanie Sclar, Yejin Choi, Yulia Tsvetkov, Alane Suhr (2024). *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying about Prompt Formatting*. International Conference on Learning Representations (ICLR 2024). [arXiv](https://arxiv.org/abs/2310.11324)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Open LLMs are highly sensitive to meaning-preserving changes in prompt formatting in few-shot settings, so evaluations should report performance across a range of plausible formats instead of a single one.

## Problem & setting

Prompt design choices strongly influence LLM behavior, and the paper isolates prompt formatting (separators, casing, spacing and similar) as a class of meaning-preserving choices.

## Key results

The abstract reports accuracy differences of up to 76 points across formats for LLaMA-2-13B, and finds that the sensitivity persists with larger models, more few-shot examples, or instruction tuning; the authors recommend reporting a range across formats.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) for prompt fragility as a threat to the fitness signal: if readouts depend on incidental formatting, the selector can be gamed. The manuscript counters this by averaging over random prompt wrappers, a discrete expectation over transformations.

## Cross-links

[[robey-2023-smoothllm]]; [[schwinn-2024-soft-prompt-threats]].

## BibTeX

```bibtex
@inproceedings{sclar2024prompt,
  author        = {Sclar, Melanie and Choi, Yejin and Tsvetkov, Yulia and Suhr, Alane},
  title         = {Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying about Prompt Formatting},
  booktitle     = {International Conference on Learning Representations (ICLR)},
  eprint        = {2310.11324},
  archivePrefix = {arXiv},
  year          = {2024}
}
```
