---
type: reference
title: "Scaling Laws for Reward Model Overoptimization"
aliases: ["gao2023goodhart", "Reward model overoptimization"]
authors: ["Leo Gao", "John Schulman", "Jacob Hilton"]
year: 2023
venue: "Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202"
doi: ""
arxiv: "2210.10760"
url: "https://arxiv.org/abs/2210.10760"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Scaling Laws for Reward Model Overoptimization

> [!info] Citation
> Gao, L., Schulman, J., Hilton, J. (2023). *Scaling Laws for Reward Model Overoptimization*. Proceedings of the 40th International Conference on Machine Learning, PMLR 202. [arXiv](https://arxiv.org/abs/2210.10760)

Reading basis: arXiv abstract (arXiv API record, v1); venue from the Semantic Scholar record (DBLP key conf/icml/GaoSH23); full text not read.

## TL;DR

Optimizing a policy against an imperfect learned reward model eventually lowers the true reward, as Goodhart's law predicts; the paper measures this effect in a synthetic setup and finds smooth scaling laws for it.

## Problem & setting

In reinforcement learning from human feedback the policy is optimized against a reward model that only approximates human preferences. Measuring overoptimization directly would need costly human labels, so the authors let a fixed "gold-standard" reward model play the role of humans and train proxy reward models on its labels. They then track the gold score as the policy is optimized against the proxy by reinforcement learning or by best-of-$n$ sampling.

## Key results

The relation between gold score and optimization pressure has a different functional form for reinforcement learning and for best-of-$n$, and in both cases its coefficients scale smoothly with the number of reward model parameters. The authors also study the effects of reward-model dataset size, policy size and the KL penalty coefficient, and discuss implications for AI alignment.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it with reward-hacking work for the observation that evolutionary search acts as a black-box adversary against frozen SAE probes, finding inputs that score highly on the proxy (SAE feature activations) without carrying the intended concept. The manuscript's countermeasures, discrete expectation-over-transformation smoothing, curated SAE features and naturalness bands, respond to this proxy-exploitation problem.

## Cross-links

[[Expected Free Energy]]; [[li-2025-sae-adversarial-robustness]]; [[heap-2025-random-transformer-autointerp]].

## BibTeX

```bibtex
@inproceedings{gao2023goodhart,
  author    = {Gao, Leo and Schulman, John and Hilton, Jacob},
  title     = {Scaling Laws for Reward Model Overoptimization},
  booktitle = {Proceedings of the 40th International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {202},
  year      = {2023}
}
```
