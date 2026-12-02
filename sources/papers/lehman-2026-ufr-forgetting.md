---
type: paper
title: "Unified Factored Representations Resist Catastrophic Forgetting"
aliases:
  - "Lehman & Stanley 2026"
  - "Lehman 2026 UFR Forgetting"
  - "Representational Forgetting Hypothesis"
authors:
  - "Joel Lehman"
  - "Kenneth O. Stanley"
year: 2026
venue: "arXiv preprint"
arxiv: "2611.11020"
url: "https://arxiv.org/abs/2611.11020"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
created: 2026-12-02
updated: 2026-12-02
---

# Unified Factored Representations Resist Catastrophic Forgetting

> [!info] Citation
> Lehman, J., & Stanley, K. O. (2026). *Unified Factored Representations Resist Catastrophic Forgetting*. [arXiv:2611.11020](https://arxiv.org/abs/2611.11020) (v1: 7 Nov 2026).

[Local PDF](../pdfs/lehman-2026-ufr-forgetting.pdf), 35 pages; retrieved December 2, 2026 (arXiv:2611.11020v1 [cs.LG], 7 Nov 2026). Reading basis: extracted text of the main paper and Appendices A–B read.

## TL;DR
Proposes the **Representational Forgetting Hypothesis (RFH)**: catastrophic forgetting is largely a downstream symptom of **Fractured Entangled Representations (FER)** rather than an inescapable flaw of gradient descent or neural architectures. Under cyclic fine-tuning on masked sub-regions of the input domain, networks with **Unified Factored Representations (UFR)**—both hand-constructed 1D ReLU networks and Picbreeder-evolved CPPNs—forget substantially less on held-out regions than identically trained SGD counterparts, with zero continual-learning regularizers.

## Problem & setting
Continual learning methods typically add extrinsic mechanisms (weight regularization, replay, architectural isolation) to combat catastrophic forgetting. Building on [[kumar-2025-fer]], Lehman & Stanley ask whether representational structure alone determines forgetting: if features are globally entangled (FER), gradient updates on a subset of the input domain disrupt unrelated regions; if features are unified and factored (UFR), gradient updates aligned with the network's factoring produce coordinated, non-destructive shifts across the entire domain.

## Method
- **Cyclic fine-tuning protocol:** Networks are repeatedly fine-tuned on a sequence of interpolated targets between an initial function $t_1$ and a systematic variation $t_2$ (and back) while training *only* on a masked subset of the input domain; forgetting is measured on the held-out complement via **held-out pixel/output MSE** and **semantic CLIP distance** to the original image.
- **Two domains:**
  1. *1D symmetric regression (Abs, 2-Level Abs, 3-Level Abs):* 4-layer width-20 ReLU MLPs trained on $x \ge 0$ and evaluated on held-out $x < 0$ across 20 cycles (240 target steps), comparing analytical UFR weights, vanilla SGD, symmetry-regularized SGD, and pair-matching **Representation Distillation (Rep. Distill)** from the UFR teacher.
  2. *Picbreeder image regression (Skull, Butterfly, Apple):* 30–120 cycles of fine-tuning on UFR-compatible variations (Skull mouth opening, Butterfly-to-fly, Butterfly color, Apple stem angle, plus external image-editor-constructed Skull nose/mouth edits) and an intentionally UFR-incompatible control (Skull X), comparing Picbreeder UFR CPPNs, SGD-trained CPPNs, and Rep. Distill.
- **Mechanistic ablations:** Adding free capacity (`UFR+1`, `UFR+5`, `UFR+10` near-zero-initialized GELU units per layer) to test whether excess capacity invites new FER circuits during fine-tuning.

## Key results
- Across all UFR-compatible Picbreeder tasks (both weight-sweep targets and externally constructed image-editor targets) and all 1D regression tasks, UFR networks exhibit substantially lower held-out MSE and lower CLIP drift than SGD networks, maintaining global coherence across 30–120 cycles.
- On the UFR-incompatible control (`Skull (X)`), all treatments—including UFR—forget heavily, confirming that resistance requires compatibility between the update and the network's factored axes.
- Adding free capacity (`UFR+1` to `UFR+10`) causes forgetting to increase monotonically in every Picbreeder task, as fine-tuning recruits the spare capacity into local FER shortcuts.
- Distilling UFR latent geometry (`Rep. Distill`) or enforcing symmetry loss into fresh SGD networks significantly reduces forgetting, isolating representation quality as the causal driver.

## Relevance to this research
Provides two directly operational **quantitative metrics** for distinguishing UFR from FER in evolved CPPNs beyond qualitative visual inspection of weight sweeps: (1) **masked cyclic fine-tuning forgetting** (held-out region MSE and CLIP semantic distance to the original image after fine-tuning on a local region), and (2) **latent symmetry / pair-matching structure** across hidden layers. Connects directly to [[Unified Factored Representation (UFR)]] and [[kumar-2025-fer]].

## Cross-links
- Concepts: [[Unified Factored Representation (UFR)]]
- Methods: [[Compositional Pattern Producing Network (CPPN)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[kumar-2025-fer]], [[secretan-2008-picbreeder]], [[stanley-2007-cppn]], [[radford-2021-clip]]

## BibTeX
```bibtex
@article{lehman2026ufr,
  author  = {Lehman, Joel and Stanley, Kenneth O.},
  title   = {Unified Factored Representations Resist Catastrophic Forgetting},
  journal = {arXiv preprint arXiv:2611.11020},
  year    = {2026},
  eprint  = {2611.11020},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}
```
