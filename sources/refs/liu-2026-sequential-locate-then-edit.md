---
type: reference
title: "Rethinking Sequential Locate-Then-Edit: Optimality and Stability"
aliases: ["liu2026rethinking"]
authors: ["Bingqing Liu", "Wei Liu", "Zhiying Deng", "Jun Wang", "Yuhua Li", "Ruixuan Li"]
year: 2026
venue: "NeurIPS 2026 (accepted, per the arXiv comment); arXiv preprint"
doi: ""
arxiv: "2611.33692"
url: "https://arxiv.org/abs/2611.33692"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Rethinking Sequential Locate-Then-Edit: Optimality and Stability

> [!info] Citation
> Bingqing Liu, Wei Liu, Zhiying Deng, Jun Wang, Yuhua Li, Ruixuan Li (2026). *Rethinking Sequential Locate-Then-Edit: Optimality and Stability*. NeurIPS 2026 (accepted, per the arXiv comment); arXiv preprint. [arXiv](https://arxiv.org/abs/2611.33692)

arXiv abstract page (abstract and author comment), retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Sequential locate-then-edit knowledge editing degrades after a few hundred edits, while batch editing does not. The paper constructs a batch-equivalent sequential editor and analyzes why existing sequential editors collapse, attributing it to unbounded growth of the accumulated weight perturbation.

## Problem & setting

Locate-then-edit methods (ROME and MEMIT lineage) update feed-forward weights to insert facts. In the sequential setting edits arrive one at a time and the model is updated incrementally; the abstract states that existing sequential methods suffer catastrophic forgetting and model collapse after a few hundred edits, whereas batch editing that jointly optimizes all edits reaches the optimum of the editing objective and supports far more edits.

## Key results

The authors propose a sequential procedure that is equivalent to batch editing, closing the gap between the two paradigms. Their convergence analysis of the accumulated weight perturbation finds linear or logarithmic growth for current sequential methods and time-invariant growth for the batch-equivalent method, which they present as a theoretical stability guarantee for massive-scale sequential editing.

## Relevance to this research

Cited in the continual-editing plasticity manuscript (p4_plasticity_frontier), alongside other recent evaluations, for the claim that null-space and regularized locate-then-edit editors still show residual degradation over long edit sequences. The paper supports that claim for existing sequential editors, and it also proposes a batch-equivalent remedy whose perturbation growth is time-invariant, which a reader comparing against gated SAE adapters should keep in view. The manuscript's own approach avoids base-weight mutation altogether, so this paper marks the weight-editing alternative it is positioned against.

## Cross-links

[[meng-2022-rome]]; [[meng-2023-memit]]; [[mitchell-2022-mend]].

## BibTeX

```bibtex
@article{liu2026rethinking,
  author        = {Liu, Bingqing and Liu, Wei and Deng, Zhiying and Wang, Jun and Li, Yuhua and Li, Ruixuan},
  title         = {Rethinking Sequential Locate-Then-Edit: Optimality and Stability},
  journal       = {arXiv preprint arXiv:2611.33692},
  note          = {Accepted at NeurIPS 2026},
  year          = {2026}
}
```
