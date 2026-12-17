---
type: reference
title: "AdaSteer: Your Aligned LLM is Inherently an Adaptive Jailbreak Defender"
aliases: ["zhao2025adasteer", "AdaSteer"]
authors: ["Weixiang Zhao", "Jiahe Guo", "Yulin Hu", "Yang Deng", "An Zhang", "Xingyu Sui", "Xinyang Han", "Yanyan Zhao", "Bing Qin", "Tat-Seng Chua", "Ting Liu"]
year: 2025
venue: "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)"
doi: ""
arxiv: "2504.09466"
url: "https://arxiv.org/abs/2504.09466"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# AdaSteer: Your Aligned LLM is Inherently an Adaptive Jailbreak Defender

> [!info] Citation
> Zhao, W., Guo, J., Hu, Y., Deng, Y., Zhang, A., Sui, X., Han, X., Zhao, Y., Qin, B., Chua, T.-S., Liu, T. (2025). *AdaSteer: Your Aligned LLM is Inherently an Adaptive Jailbreak Defender*. EMNLP 2025. [arXiv:2504.09466](https://arxiv.org/abs/2504.09466)

Reading basis: arXiv abstract page (abstract only); the EMNLP venue is taken from the bib entry. Retrieved December 10, 2026.

## TL;DR

AdaSteer defends aligned LLMs against jailbreaks by steering input representations along a refusal direction and a harmfulness direction, with per-input coefficients set by logistic regression rather than a fixed steering strength.

## Problem and setting

Training-free activation steering with fixed strength gives weak jailbreak defense and over-refuses benign prompts.

## Key results

Two observed patterns, one relating jailbreak inputs that oppose the refusal direction to the steering strength they need and one separating harmful from benign inputs, motivate the adaptive coefficients. On LLaMA-3.1, Gemma-2 and Qwen2.5 AdaSteer outperforms baseline defenses against several jailbreaks with little effect on benign tasks.

## Relevance to this research

The adapter-grafting manuscript (`manuscripts/ufr_adapter_grafting`) cites AdaSteer as a conditional steering method with logistic safety gates, one of the input-dependent interventions that reduce off-topic drift. The manuscript's adapter is also gated by input, but through an evolved nonlinear circuit confined to an SAE span.

## Cross-links

[[Mechanistic interpretability of attention]]; [[sun-2025-hypersteer]]; [[tan-2024-steering-vector-reliability]]; [[zou-2023-gcg]].

## BibTeX

```bibtex
@inproceedings{zhao2025adasteer,
  author    = {Zhao, Weixiang and Guo, Jiahe and Hu, Yulin and Deng, Yang and Zhang, An and Sui, Xingyu and Han, Xinyang and Zhao, Yanyan and Qin, Bing and Chua, Tat-Seng and Liu, Ting},
  title     = {{AdaSteer}: Your Aligned {LLM} is Inherently an Adaptive Jailbreak Defender},
  booktitle = {Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year      = {2025},
  eprint    = {2504.09466},
  archivePrefix = {arXiv}
}
```
