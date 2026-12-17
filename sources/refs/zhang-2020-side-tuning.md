---
type: reference
title: "Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks"
aliases: ["zhang2020sidetuning", "Side-Tuning"]
authors: ["Jeffrey O. Zhang", "Alexander Sax", "Amir Zamir", "Leonidas Guibas", "Jitendra Malik"]
year: 2020
venue: "European Conference on Computer Vision (ECCV 2020)"
doi: ""
arxiv: "1912.13503"
url: "https://arxiv.org/abs/1912.13503"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks

> [!info] Citation
> Zhang, J. O., Sax, A., Zamir, A., Guibas, L., Malik, J. (2020). *Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks*. ECCV 2020. [arXiv:1912.13503](https://arxiv.org/abs/1912.13503)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

Side-tuning adapts a pretrained network without changing its weights by training a small side network whose output is added to the frozen network's output.

## Problem and setting

Fine-tuning risks overfitting and forgetting, while frozen feature extraction can underfit. Side-tuning is proposed as a simple additive alternative.

## Key results

The method matches or beats common adaptation methods across incremental learning (iCIFAR, iTaskonomy), reinforcement and imitation learning in Habitat, question answering on SQuAD v2 and transfer on Taskonomy, and avoids catastrophic forgetting in incremental learning while being asymptotically consistent.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites side-tuning, with adapters and AdapterFusion, as a parallel side module that adapts a frozen network additively. The manuscript's grafted adapter is also strictly additive on a frozen model, which avoids the reconstruction loss of replacing residual states with SAE reconstructions.

## Cross-links

[[wu-2024-reft]]; [[wang-2025-sails]].

## BibTeX

```bibtex
@inproceedings{zhang2020sidetuning,
  author    = {Zhang, Jeffrey O. and Sax, Alexander and Zamir, Amir and Guibas, Leonidas and Malik, Jitendra},
  title     = {Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks},
  booktitle = {European Conference on Computer Vision (ECCV)},
  year      = {2020},
  eprint    = {1912.13503},
  archivePrefix = {arXiv}
}
```
