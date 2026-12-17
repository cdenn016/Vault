---
type: reference
title: "Determinantal Point Processes for Machine Learning"
aliases: ["kulesza2012dpp", "Determinantal point processes"]
authors: ["Alex Kulesza", "Ben Taskar"]
year: 2012
venue: "Foundations and Trends in Machine Learning 5(2-3), 123-286"
doi: "10.1561/2200000044"
arxiv: "1207.6083"
url: "https://doi.org/10.1561/2200000044"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics, field/mathematics]
created: 2026-12-10
updated: 2026-12-10
---
# Determinantal Point Processes for Machine Learning

> [!info] Citation
> Kulesza, A., Taskar, B. (2012). *Determinantal Point Processes for Machine Learning*. Foundations and Trends in Machine Learning, 5(2-3), 123-286. [DOI](https://doi.org/10.1561/2200000044), [arXiv](https://arxiv.org/abs/1207.6083)

Reading basis: abstract (Crossref record); full text not read.

## TL;DR

A tutorial monograph on determinantal point processes (DPPs), probabilistic models of repulsion that admit exact and efficient sampling, marginalization and conditioning, aimed at machine-learning applications that need diverse subsets.

## Problem & setting

DPPs originate in quantum physics and random matrix theory. Unlike Markov random fields, which become intractable under negative correlations, DPPs model repulsion between items while keeping inference tractable. The monograph introduces the intuitions, algorithms and extensions relevant to machine learning.

## Key results

The authors show applications to finding diverse sets of high-quality search results, building summaries by selecting diverse sentences, modeling nonoverlapping human poses in images or video, and building timelines of news stories.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites DPPs, with BatchBALD, as the submodular batching tools that have entered active learning with language models, and again when it selects several parents per generation without duplicating near-identical candidates. Its own mechanism is a sequence of rank-1 Woodbury downdates of the Bayesian posterior inside each generation's draw, so that a selected parent lowers the information gain of similar candidates; DPPs and BatchBALD are the reference points for that diversity requirement.

## Cross-links

[[Bayesian Active Learning by Disagreement (BALD)]]; [[Expected Free Energy]]; [[kirsch-2019-batchbald]]; [[houlsby-2011-bald]].

## BibTeX

```bibtex
@article{kulesza2012dpp,
  author  = {Kulesza, Alex and Taskar, Ben},
  title   = {Determinantal Point Processes for Machine Learning},
  journal = {Foundations and Trends in Machine Learning},
  volume  = {5},
  number  = {2--3},
  pages   = {123--286},
  year    = {2012},
  doi     = {10.1561/2200000044}
}
```
