---
type: reference
title: "Evaluating the Ripple Effects of Knowledge Editing in Language Models"
aliases: ["cohen2024rippleedits", "RippleEdits"]
authors: ["Roi Cohen", "Eden Biran", "Ori Yoran", "Amir Globerson", "Mor Geva"]
year: 2024
venue: "Transactions of the Association for Computational Linguistics"
doi: "10.1162/tacl_a_00644"
arxiv: ""
url: "https://doi.org/10.1162/tacl_a_00644"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Evaluating the Ripple Effects of Knowledge Editing in Language Models

> [!info] Citation
> Cohen, R., Biran, E., Yoran, O., Globerson, A., Geva, M. (2024). *Evaluating the Ripple Effects of Knowledge Editing in Language Models*. Transactions of the Association for Computational Linguistics. [DOI](https://doi.org/10.1162/tacl_a_00644)

Reading basis: abstract (OpenAlex record of the TACL version); full text not read.

## TL;DR

Injecting one fact into a language model logically implies changes to related facts. RippleEdits is a benchmark of about 5K factual edits that tests whether editing methods propagate these ripple effects.

## Problem & setting

Knowledge-editing evaluations usually check that the edited fact is produced and that unrelated subjects are unaffected. They do not check the logical consequences of the edit for related facts.

## Key results

The authors define evaluation criteria for the implications of an edit, build RippleEdits, and find that prominent editing methods fail to make consistent changes to the model's knowledge. A simple in-context editing baseline scores best on the benchmark.

## Relevance to this research

The plasticity-collateral frontier manuscript cites it with MQuAKE to establish that factual edits propagate unevenly across logical consequences, part of the case that localized parameter edits do not yield coherent knowledge updates.

## Cross-links

[[fang-2025-alphaedit]]; [[deng-2025-unke]]; [[chen-2024-recipe]]; [[Compositional generalization]].
