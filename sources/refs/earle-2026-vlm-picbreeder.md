---
type: reference
title: "In Search of the Ingredients of Open-Endedness: Replicating Picbreeder with Large Vision-Language Models"
aliases: ["earle2026vlmpicbreeder", "VLM-Picbreeder"]
authors: ["Sam Earle", "Kai Arulkumaran", "Andrew Dai", "Akarsh Kumar", "Julian Togelius", "Sebastian Risi"]
year: 2026
venue: "Proceedings of the Genetic and Evolutionary Computation Conference (GECCO '26)"
doi: "10.1145/3795095.3805186"
arxiv: "2605.23908"
url: "https://arxiv.org/abs/2605.23908"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# In Search of the Ingredients of Open-Endedness: Replicating Picbreeder with Large Vision-Language Models

> [!info] Citation
> Earle, S., Arulkumaran, K., Dai, A., Kumar, A., Togelius, J., Risi, S. (2026). *In Search of the Ingredients of Open-Endedness: Replicating Picbreeder with Large Vision-Language Models*. GECCO 2026. arXiv:2605.23908. [DOI](https://doi.org/10.1145/3795095.3805186), [arXiv](https://arxiv.org/abs/2605.23908)

Reading basis: arXiv abstract page (v2; journal reference GECCO 2026) and the OpenAlex record, which supplies the article DOI; full text not read.

## TL;DR

Picbreeder is rebuilt with frontier vision-language models in place of human users. The VLM-driven system produces clearly different outputs from the historical human archive, and the authors test exploratory noise, behavioral diversity among agents and memory of past actions as candidate missing ingredients.

## Problem & setting

The paper asks whether artificial agents can carry out open-ended, unguided discovery of the kind seen in human creative and scientific work, using Picbreeder, the canonical example of human-driven open-ended search by interactive evolution of small networks, as the test bed.

## Key results

Outputs differ qualitatively from the human baseline, as measured by phylogenetic complexity and by visual and semantic salience and novelty. The authors study the effects of adding exploratory noise to selection, diversity of agent behavior, and narrative momentum through memory.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it as the closest neighbor of the EFE Picbreeder line: a Picbreeder in which prompted judges replace humans, which the manuscript characterizes as collapsing into self-reinforcing selection without ad hoc memory truncation. The manuscript's observer ablation includes an LLM-as-judge regime replicating this setting, against which it sets an exact Bayesian BALD observer.

## Cross-links

[[secretan-2008-picbreeder]]; [[Epistemic exploration and open-ended visual evolution]]; [[Compositional Pattern Producing Network (CPPN)]]; [[bradley-2024-qdaif]]; [[faldor-2025-omni-epic]]; [[kumar-2024-asal]].
