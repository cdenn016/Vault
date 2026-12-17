---
type: reference
title: "Towards Monosemanticity: Decomposing Language Models With Dictionary Learning"
aliases: ["bricken2023monosemanticity", "Towards Monosemanticity"]
authors: ["Trenton Bricken", "Adly Templeton", "Joshua Batson", "Brian Chen", "Adam Jermyn", "Tom Conerly", "Nicholas L. Turner", "Cem Anil", "Carson Denison", "Amanda Askell", "Robert Lasenby", "Yifan Wu", "Shauna Kravec", "Nicholas Schiefer", "Tim Maxwell", "Nicholas Joseph", "Alex Tamkin", "Karina Nguyen", "Brayden McLean", "Josiah E. Burke", "Tristan Hume", "Shan Carter", "Tom Henighan", "Chris Olah"]
year: 2023
venue: "Transformer Circuits Thread"
doi: ""
arxiv: ""
url: "https://transformer-circuits.pub/2023/monosemantic-features/index.html"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Towards Monosemanticity: Decomposing Language Models With Dictionary Learning

> [!info] Citation
> Bricken, T., Templeton, A., Batson, J., Chen, B., Jermyn, A., et al. (2023). *Towards Monosemanticity: Decomposing Language Models With Dictionary Learning*. Transformer Circuits Thread, published October 4, 2023. [Link](https://transformer-circuits.pub/2023/monosemantic-features/index.html)

Reading basis: the publication page on transformer-circuits.pub (byline and the Summary of Results section); the full article was not read. The manuscripts' bib entry includes Zac Hatfield-Dodds among the authors; the byline on the primary page does not list him.

## TL;DR

A sparse autoencoder trained on the MLP activations of a one-layer transformer decomposes them into features that are far more monosemantic than individual neurons, and these features can be used to steer generation.

## Problem & setting

Neurons in language models are polysemantic, which the authors attribute to superposition. They apply dictionary learning, in the form of a sparse autoencoder with large expansion factors, to the 512-neuron MLP layer of a small one-layer transformer to find a better unit of analysis.

## Key results

Four lines of evidence (detailed case studies, human rating of a random sample, automated interpretability of activations, and automated interpretability of logit weights) indicate that most learned features are interpretable. Some features are invisible in the neuron basis, pinning a feature steers generation (for example toward base64 or Arabic script), and features are largely universal across separately trained models.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript cites it, with the SAE papers that followed, for the claim that sparse autoencoders decompress superposed residual streams into largely monosemantic dictionaries. That claim is what licenses treating SAE latents as the external concept coordinates in which the Picbreeder-style search is scored.

## Cross-links

[[Mechanistic interpretability of attention]]; [[Transformer interpretability and scaling]]; [[elhage-2021-transformer-circuits-framework]]; [[elhage-2022-toy-superposition]]; [[cunningham-2024-sae-interpretable-features]].
