---
type: reference
title: "Soft Prompt Threats: Attacking Safety Alignment and Unlearning in Open-Source LLMs through the Embedding Space"
aliases: ["schwinn2024softprompt"]
authors: ["Leo Schwinn", "David Dobre", "Sophie Xhonneux", "Gauthier Gidel", "Stephan Günnemann"]
year: 2024
venue: "Advances in Neural Information Processing Systems 37 (NeurIPS 2024)"
doi: ""
arxiv: "2402.09063"
url: "https://arxiv.org/abs/2402.09063"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Soft Prompt Threats: Attacking Safety Alignment and Unlearning in Open-Source LLMs through the Embedding Space

> [!info] Citation
> Leo Schwinn, David Dobre, Sophie Xhonneux, Gauthier Gidel, Stephan Günnemann (2024). *Soft Prompt Threats: Attacking Safety Alignment and Unlearning in Open-Source LLMs through the Embedding Space*. Advances in Neural Information Processing Systems 37 (NeurIPS 2024). [arXiv](https://arxiv.org/abs/2402.09063)

arXiv abstract page and NeurIPS 2024 proceedings listing, retrieved December 10, 2026. Reading basis: abstract only.

## TL;DR

Embedding-space attacks optimize the continuous input embeddings of an open-weight LLM, with weights frozen, and bypass safety alignment more efficiently than discrete prompt attacks or finetuning; they also extract supposedly unlearned information.

## Problem & setting

Adversarial robustness work on LLMs focused on discrete input manipulations transferable to closed models, neglecting attacks that exploit full access to open-source models.

## Key results

The abstract reports that embedding-space attacks circumvent alignment and trigger harmful behavior more efficiently than discrete attacks or model finetuning, and that in an unlearning threat model they recover information that was supposed to have been deleted, across datasets and models.

## Relevance to this research

Cited in the LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) and the SAE adapter grafting manuscript (ufr_adapter_grafting) for the hazard of continuous, off-manifold inputs: optimized soft prompts leave the vocabulary manifold and can hijack the model. The LLM latent-space Picbreeder manuscript (llm_efe_picbreeder) disqualifies continuous soft prompts as a search substrate on these grounds, and the SAE adapter grafting manuscript (ufr_adapter_grafting) confines its graft to a curated SAE decoder span with gated dormancy and held-out KL control for the same reason.

## Cross-links

[[robey-2023-smoothllm]]; [[sclar-2024-prompt-formatting-sensitivity]].

## BibTeX

```bibtex
@inproceedings{schwinn2024softprompt,
  author        = {Schwinn, Leo and Dobre, David and Xhonneux, Sophie and Gidel, Gauthier and Günnemann, Stephan},
  title         = {Soft Prompt Threats: Attacking Safety Alignment and Unlearning in Open-Source LLMs through the Embedding Space},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume        = {37},
  eprint        = {2402.09063},
  archivePrefix = {arXiv},
  year          = {2024}
}
```
