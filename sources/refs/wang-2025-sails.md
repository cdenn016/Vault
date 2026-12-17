---
type: reference
title: "Interpretable Safety Alignment via SAE-Constructed Low-Rank Subspace Adaptation"
aliases: ["wang2025sails", "SAILS"]
authors: ["Dianyun Wang", "Qingsen Ma", "Yuhu Shang", "Zhifeng Lu", "Zhenbo Xu", "Lechen Ning", "Huijia Wu", "Zhaofeng He"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2512.23260"
url: "https://arxiv.org/abs/2512.23260"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Interpretable Safety Alignment via SAE-Constructed Low-Rank Subspace Adaptation

> [!info] Citation
> Wang, D., Ma, Q., Shang, Y., Lu, Z., Xu, Z., Ning, L., Wu, H., He, Z. (2025). *Interpretable Safety Alignment via SAE-Constructed Low-Rank Subspace Adaptation*. arXiv:2512.23260. [arXiv](https://arxiv.org/abs/2512.23260)

Reading basis: arXiv abstract page (abstract only). Retrieved December 10, 2026.

## TL;DR

SAILS builds an interpretable safety subspace from sparse-autoencoder decoder directions and uses it to initialize LoRA adapters for safety alignment, on the argument that polysemantic entanglement is why plain LoRA underperforms full fine-tuning at safety.

## Problem and setting

Safety behavior is thought to live in low-rank structure, yet LoRA trails full fine-tuning and RLHF on safety. The authors attribute this to semantic entanglement of safety directions with unrelated concepts.

## Key results

Under monosemanticity assumptions the authors prove that SAE-based identification of the subspace can make recovery error arbitrarily small, while direct identification has an irreducible error floor. Empirically they report safety rates on Gemma-2-9B above full fine-tuning and comparable to RLHF-based models while updating a small fraction of parameters.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) and the plasticity-frontier manuscript (`manuscripts/p4_plasticity_frontier`) cite SAILS as the closest prior use of an SAE-derived subspace to constrain an adapter. The manuscripts distinguish their approach as input-gated, nonlinear and additive in activation space, whereas SAILS is a static LoRA weight update initialized in the SAE subspace.

## Cross-links

[[templeton-2024-scaling-monosemanticity]]; [[wang-2025-sspu]]; [[shuttleworth-2024-lora-intruder-dimensions]].

## BibTeX

```bibtex
@article{wang2025sails,
  author  = {Wang, Dianyun and Ma, Qingsen and Shang, Yuhu and Lu, Zhifeng and Xu, Zhenbo and Ning, Lechen and Wu, Huijia and He, Zhaofeng},
  title   = {Interpretable Safety Alignment via {SAE}-Constructed Low-Rank Subspace Adaptation},
  journal = {arXiv preprint arXiv:2512.23260},
  year    = {2025}
}
```
