---
type: reference
title: "BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design"
aliases: ["choudhury2026bedllm", "BED-LLM"]
authors: ["Deepro Choudhury", "Sinead Williamson", "Adam Goliński", "Ning Miao", "Freddie Bickford Smith", "Michael Kirchhof", "Yizhe Zhang", "Tom Rainforth"]
year: 2026
venue: "International Conference on Learning Representations (ICLR 2026)"
doi: ""
arxiv: "2508.21184"
url: "https://arxiv.org/abs/2508.21184"
tags: [cluster/vfe, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design

> [!info] Citation
> Choudhury, D., Williamson, S., Goliński, A., Miao, N., Bickford Smith, F., Kirchhof, M., Zhang, Y., Rainforth, T. (2026). *BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design*. ICLR 2026. arXiv:2508.21184. [arXiv](https://arxiv.org/abs/2508.21184)

Reading basis: arXiv abstract page (v3, comment "Published at ICLR 2026") and the OpenAlex abstract; full text not read. The manuscripts' bib entry gives the first two authors as Desik Choudhury and Sam Williamson; the primary record gives Deepro Choudhury and Sinead Williamson.

## TL;DR

BED-LLM makes a language model gather information adaptively over multiple turns by choosing, at each step, the question that maximizes expected information gain about a target variable, estimated with a probabilistic model built from the LLM's own predictive distributions.

## Problem & setting

LLMs used as conversational agents ask questions heuristically. The paper casts multi-turn information gathering as sequential Bayesian experimental design.

## Key results

The expected information gain is formulated and estimated from a probabilistic model derived from the LLM's predictive distributions, and the authors discuss the key choices in constructing and updating that model. On the 20 Questions game and on active inference of user preferences, BED-LLM gives substantial gains over prompting-based question generation and other adaptive strategies.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it as an instance of expected-information-gain acquisition entering LLM active learning. Expected information gain about parameters is the epistemic term of Expected Free Energy and coincides with the BALD objective that the manuscript's observer maximizes.

## Cross-links

[[Expected Free Energy]]; [[Bayesian Active Learning by Disagreement (BALD)]]; [[houlsby-2011-bald]]; [[Mutual information]]; [[Active Inference]].
