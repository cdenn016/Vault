---
type: reference
title: "Circuit Distillation"
aliases: ["wadhwa2025circuitdistill", "Circuit Distillation"]
authors: ["Somin Wadhwa", "Silvio Amir", "Byron C. Wallace"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2509.25002"
url: "https://arxiv.org/abs/2509.25002"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Circuit Distillation

> [!info] Citation
> Wadhwa, S., Amir, S., Wallace, B. C. (2025). *Circuit Distillation*. arXiv:2509.25002. [arXiv](https://arxiv.org/abs/2509.25002)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Circuit distillation adds to standard knowledge distillation an objective that aligns the internal representations of functionally matched circuit components in teacher and student, so that the student acquires the teacher's mechanism and not only its outputs.

## Problem and setting

Standard distillation treats the teacher as a black box and matches outputs. The authors propose a method for pairing teacher and student components that perform the same function and a loss on the similarity of their representations.

## Key results

On entity tracking and theory-of-mind tasks with Llama 3 family models, circuit distillation outperforms standard distillation and transfers the target ability while updating only a small targeted subset of student parameters.

## Relevance to this research

The language-model EFE Picbreeder manuscript (`manuscripts/llm_efe_picbreeder`) places circuit distillation, with classical and FitNets-style distillation, in the quadrant of gradient-trained students imitating gradient-trained teachers (FER to FER), which on the manuscript's account transmits entanglement. Its own proposal is the untested quadrant of a frozen FER teacher used only as a perceptual environment for an evolved UFR student.

## Cross-links

[[Unified Factored Representation (UFR)]]; [[Mechanistic interpretability of attention]]; [[kumar-2025-fer]]; [[lehman-2026-ufr-forgetting]].

## BibTeX

```bibtex
@article{wadhwa2025circuitdistill,
  author  = {Wadhwa, Somin and Amir, Silvio and Wallace, Byron C.},
  title   = {Circuit Distillation},
  journal = {arXiv preprint arXiv:2509.25002},
  year    = {2025}
}
```
