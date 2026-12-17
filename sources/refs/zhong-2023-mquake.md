---
type: reference
title: "MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions"
aliases: ["zhong2023mquake", "MQuAKE", "MeLLo"]
authors: ["Zexuan Zhong", "Zhengxuan Wu", "Christopher D. Manning", "Christopher Potts", "Danqi Chen"]
year: 2023
venue: "Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP 2023)"
doi: ""
arxiv: "2305.14795"
url: "https://arxiv.org/abs/2305.14795"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions

> [!info] Citation
> Zhong, Z., Wu, Z., Manning, C. D., Potts, C., Chen, D. (2023). *MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions*. EMNLP 2023. [arXiv:2305.14795](https://arxiv.org/abs/2305.14795)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

MQuAKE evaluates knowledge editing with multi-hop questions whose answers should change as a logical consequence of an edit. Existing editors recall the edited facts but fail on these consequences; a memory-based prompting method, MeLLo, does much better.

## Problem and setting

Evaluations of weight-editing methods checked only recall of edited facts, not whether the edits propagate to entailed answers.

## Key results

Current editors perform very poorly on multi-hop questions despite good recall. MeLLo stores edits externally and iteratively prompts the model to answer consistently with them, scaling well with stronger models such as GPT-3.5-turbo.

## Relevance to this research

The plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cites MQuAKE, with RippleEdits, for the uneven propagation of factual edits across their logical consequences, part of its survey of what weight-space knowledge editing does and does not achieve.

## Cross-links

[[yang-2024-butterfly-effect-editing]]; [[wang-2024-wise]]; [[yu-2024-melo]].

## BibTeX

```bibtex
@inproceedings{zhong2023mquake,
  author    = {Zhong, Zexuan and Wu, Zhengxuan and Manning, Christopher D. and Potts, Christopher and Chen, Danqi},
  title     = {{MQuAKE}: Assessing Knowledge Editing in Language Models via Multi-Hop Questions},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2023},
  eprint    = {2305.14795},
  archivePrefix = {arXiv}
}
```
