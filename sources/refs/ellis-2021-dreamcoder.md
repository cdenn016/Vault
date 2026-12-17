---
type: reference
title: "DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning"
aliases: ["ellis2021dreamcoder", "DreamCoder"]
authors: ["Kevin Ellis", "Catherine Wong", "Maxwell Nye", "Mathias Sablé-Meyer", "Lucas Morales", "Luke Hewitt", "Luc Cary", "Armando Solar-Lezama", "Joshua B. Tenenbaum"]
year: 2021
venue: "Proceedings of the 42nd ACM SIGPLAN International Conference on Programming Language Design and Implementation (PLDI 2021)"
doi: "10.1145/3453483.3454080"
arxiv: ""
url: "https://doi.org/10.1145/3453483.3454080"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning

> [!info] Citation
> Ellis, K., Wong, C., Nye, M., Sablé-Meyer, M., Morales, L., Hewitt, L., Cary, L., Solar-Lezama, A., Tenenbaum, J. B. (2021). *DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning*. PLDI 2021. [DOI](https://doi.org/10.1145/3453483.3454080)

Reading basis: abstract (OpenAlex record of the PLDI version, with DOI); full text not read.

## TL;DR

DreamCoder learns, from a corpus of synthesis problems, both a library of reusable program components and a neural search policy, which bootstrap each other through a wake-sleep form of approximate Bayesian learning.

## Problem & setting

Inductive program synthesis from few examples needs a good domain-specific language and a good search strategy. DreamCoder learns both from the problems it solves.

## Key results

A refactoring algorithm based on E-graph matching finds common sub-components across synthesized programs and builds a progressively deeper library of abstractions. On eight domains, including planning, inverse graphics and equation discovery, joint learning of library and search policy solves more problems, faster.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript draws on DreamCoder, with Stitch, for library-learning abstraction in its executable program-DAG companion, where macro extraction from evolved programs tests whether evolution discovers reusable sub-structure.

## Cross-links

[[bowers-2023-stitch]]; [[Amortized inference]]; [[Compositional generalization]]; [[Unified Factored Representation (UFR)]].
