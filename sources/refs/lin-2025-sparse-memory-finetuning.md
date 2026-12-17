---
type: reference
title: "Continual Learning via Sparse Memory Finetuning"
aliases: ["lin2025smf", "Sparse Memory Finetuning", "SMF"]
authors: ["Jessy Lin", "Luke Zettlemoyer", "Gargi Ghosh", "Wen-tau Yih", "Aram Markosyan", "Vincent-Pierre Berges", "Barlas Oğuz"]
year: 2025
venue: "arXiv preprint"
doi: ""
arxiv: "2510.15103"
url: "https://arxiv.org/abs/2510.15103"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Continual Learning via Sparse Memory Finetuning

> [!info] Citation
> Lin, J., Zettlemoyer, L., Ghosh, G., Yih, W., Markosyan, A., Berges, V.-P., Oğuz, B. (2025). *Continual Learning via Sparse Memory Finetuning*. arXiv:2510.15103. [arXiv](https://arxiv.org/abs/2510.15103)

Reading basis: arXiv abstract (arXiv API record, v1); full text not read.

## TL;DR

Updating only the memory-layer slots that a new piece of knowledge activates much more than pretraining data does lets a language model learn new facts with far less forgetting than full finetuning or LoRA.

## Problem & setting

Catastrophic forgetting is a main obstacle to continual learning in deployed language models, and the authors attribute it to trainable parameters being shared across all tasks. They test whether sparse updates avoid it, using memory-layer models (Berges et al., 2024), which are sparsely updated by design.

## Key results

On two question-answering tasks, sparse memory finetuning learns new knowledge with much less forgetting. In the abstract's comparison, NaturalQuestions F1 drops by 89% after full finetuning on new facts and by 71% with LoRA, against 11% for sparse memory finetuning at the same level of new knowledge acquisition.

## Relevance to this research

Both LLM adapter manuscripts cite it as an activation-routed sparse update method that greatly reduces continual forgetting. The adapter-grafting manuscript notes its requirement of pretraining custom memory layers, whereas its own graft attaches to an unmodified frozen model through pretrained SAE directions. The plasticity-collateral frontier manuscript lists it among activation-space continual methods.

## Cross-links

[[hu-2022-lora]]; [[Unified Factored Representation (UFR)]]; [[lehman-2026-ufr-forgetting]]; [[dohare-2024-loss-of-plasticity]].

## BibTeX

```bibtex
@article{lin2025smf,
  author  = {Lin, Jessy and Zettlemoyer, Luke and Ghosh, Gargi and Yih, Wen-tau and Markosyan, Aram and Berges, Vincent-Pierre and O{\u{g}}uz, Barlas},
  title   = {Continual Learning via Sparse Memory Finetuning},
  journal = {arXiv preprint arXiv:2510.15103},
  year    = {2025}
}
```
