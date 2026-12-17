---
type: reference
title: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
aliases: ["zheng2023llmjudge", "LLM-as-a-Judge", "MT-Bench", "Chatbot Arena", "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"]
authors: ["Lianmin Zheng", "Wei-Lin Chiang", "Ying Sheng", "Siyuan Zhuang", "Zhanghao Wu", "Yonghao Zhuang", "Zi Lin", "Zhuohan Li", "Dacheng Li", "Eric P. Xing", "Hao Zhang", "Joseph E. Gonzalez", "Ion Stoica"]
year: 2023
venue: "Advances in Neural Information Processing Systems (NeurIPS 2023) Datasets and Benchmarks Track"
doi: ""
arxiv: "2306.05685"
url: "https://arxiv.org/abs/2306.05685"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

> [!info] Citation
> Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., Stoica, I. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. NeurIPS 2023 Datasets and Benchmarks. [arXiv:2306.05685](https://arxiv.org/abs/2306.05685)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Strong LLMs used as judges of open-ended chat responses agree with human preferences about as often as humans agree with each other, but they show position, verbosity and self-enhancement biases and limited reasoning.

## Problem and setting

Chat assistants are poorly evaluated by existing benchmarks that do not measure human preference. The paper studies LLM judges and introduces MT-Bench (multi-turn questions) and Chatbot Arena (crowdsourced pairwise battles) to measure agreement with people.

## Key results

GPT-4 as judge agrees with controlled and crowdsourced human preferences at over 80 percent, matching inter-human agreement. Mitigations are proposed for some biases, and the questions, expert votes and preference conversations are released.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) cites the paper for the biases of prompted LLM judges, which it attributes to foundation-model open-endedness systems such as QDAIF and OMNI-EPIC that use LLM-as-judge heuristics. The point supports the manuscript's choice of a calibrated epistemic (BALD) selector in place of a prompted judge.

## Cross-links

[[Bayesian Active Learning by Disagreement (BALD)]]; [[Epistemic exploration and open-ended visual evolution]]; [[kumar-2024-asal]].

## BibTeX

```bibtex
@inproceedings{zheng2023llmjudge,
  author    = {Zheng, Lianmin and Chiang, Wei-Lin and Sheng, Ying and Zhuang, Siyuan and Wu, Zhanghao and Zhuang, Yonghao and Lin, Zi and Li, Zhuohan and Li, Dacheng and Xing, Eric P. and Zhang, Hao and Gonzalez, Joseph E. and Stoica, Ion},
  title     = {Judging {LLM}-as-a-Judge with {MT-Bench} and Chatbot Arena},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track},
  year      = {2023},
  eprint    = {2306.05685},
  archivePrefix = {arXiv}
}
```
