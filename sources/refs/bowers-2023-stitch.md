---
type: reference
title: "Top-Down Synthesis for Library Learning"
aliases: ["bowers2023stitch", "Stitch"]
authors: ["Matthew Bowers", "Theo X. Olausson", "Lionel Wong", "Gabriel Grand", "Joshua B. Tenenbaum", "Kevin Ellis", "Armando Solar-Lezama"]
year: 2023
venue: "Proceedings of the ACM on Programming Languages 7 (POPL), Article 41, 1182-1213"
doi: "10.1145/3571234"
arxiv: "2211.16605"
url: "https://doi.org/10.1145/3571234"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Top-Down Synthesis for Library Learning

> [!info] Citation
> Bowers, M., Olausson, T. X., Wong, L., Grand, G., Tenenbaum, J. B., Ellis, K., Solar-Lezama, A. (2023). *Top-Down Synthesis for Library Learning*. Proc. ACM Program. Lang. 7 (POPL), Article 41, 1182-1213. [DOI](https://doi.org/10.1145/3571234), [arXiv](https://arxiv.org/abs/2211.16605)

Reading basis: arXiv abstract page (journal reference and DOI) and the OpenAlex abstract; full text not read. The manuscripts' bib entry gives the third author as Catherine Wong; the arXiv and ACM records list Lionel Wong.

## TL;DR

Stitch learns libraries of reusable abstractions from a corpus of programs by top-down synthesis that starts from DSL primitives and prunes with syntactic pattern matching, running orders of magnitude faster than the deductive library learning of DreamCoder.

## Problem & setting

Library learning extracts functions that capture structure shared across a corpus of programs in a domain-specific language. Deductive approaches such as DreamCoder's refactoring are slow and memory-hungry and do not scale to large corpora.

## Key results

Corpus-guided top-down synthesis builds abstractions directly from primitives, using pattern matching on intermediate abstractions to prune toward abstractions that capture the most shared structure. Against DreamCoder's library learning, Stitch is three to four orders of magnitude faster and uses two orders of magnitude less memory with comparable or better compressivity, scales to hundreds of complex programs, and still gives useful results when stopped early.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript uses Stitch compression in its executable AST-DAG companion, which evolves typed arithmetic and cellular program graphs inside a frozen LLM concept space, to extract reusable macros from evolved programs. Library compression is there a proxy for whether evolution discovers reusable, factored sub-structure.

## Cross-links

[[ellis-2021-dreamcoder]]; [[Unified Factored Representation (UFR)]]; [[Compositional generalization]]; [[MDL and BIC model selection]].
