---
type: reference
title: "Distilling Model-Inherent Reasoning Circuit for Large Language Models"
aliases: ["luo2026rcd"]
authors: ["Wenshui Luo", "Jialiang Tang", "Jie Yang", "Chen Gong"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2612.03091"
url: "https://arxiv.org/abs/2612.03091"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Distilling Model-Inherent Reasoning Circuit for Large Language Models

> [!info] Citation
> Wenshui Luo, Jialiang Tang, Jie Yang, Chen Gong (2026). *Distilling Model-Inherent Reasoning Circuit for Large Language Models*. arXiv preprint. [arXiv](https://arxiv.org/abs/2612.03091)

arXiv abstract page, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Reasoning Circuit Distillation (RCD) distills an LLM teacher into a student by matching the predictive effect of each model's own reasoning circuit, identified separately in teacher and student, instead of matching outputs or aligning paired components directly.

## Problem & setting

Knowledge distillation usually aligns output distributions, which does not characterize the internal computation behind the teacher's reasoning, while directly aligning representations of paired transformer components can disrupt the student's own reasoning pattern.

## Key results

RCD identifies a critical circuit of transformer edges in each model with Edge Attribution Patching with Integrated Gradients, then aligns the two circuits' predictive effects by matching the logit changes induced by attenuating each circuit. The authors prove recovery guarantees for ground-truth circuits and show that the empirical RCD loss controls the population discrepancy in predictive effects between teacher and student circuits. On mathematical reasoning and code generation they report gains over prior distillation methods.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) among classical and circuit-level distillation methods that train a dense SGD student to imitate an SGD teacher, which the manuscript classifies as the fractured-to-fractured (FER to FER) quadrant of its positioning table. The manuscript's own target is the missing FER-to-UFR bootstrap, so RCD stands for the circuit-aware but still gradient-trained baseline. The manuscripts' bib entry gives the first two authors as Wei Luo and Jing Tang; the arXiv record gives Wenshui Luo and Jialiang Tang.

## Cross-links

[[romero-2015-fitnets]]; [[kumar-2025-fer]]; [[lehman-2026-ufr-forgetting]]; [[Unified Factored Representation (UFR)]]; [[Mechanistic interpretability of attention]].

## BibTeX

```bibtex
@article{luo2026rcd,
  author        = {Luo, Wenshui and Tang, Jialiang and Yang, Jie and Gong, Chen},
  title         = {Distilling Model-Inherent Reasoning Circuit for Large Language Models},
  journal       = {arXiv preprint arXiv:2612.03091},
  year          = {2026}
}
```
