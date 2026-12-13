---
type: concept
title: "Latent communication between language models"
aliases:
  - "Activation communication"
  - "Latent-space communication"
  - "Model stitching"
tags:
  - cluster/multi-agent
  - cluster/gauge-theory
  - cluster/attention
  - project/multi-agent
  - project/transformer
status: draft
created: 2026-12-13
updated: 2026-12-13
---

# Latent communication between language models

## Definition

Latent communication is the exchange of internal vectors, such as embeddings or residual-stream activations, between neural models in place of text. A message written in the sender's coordinates is usable by the receiver only if the two coordinate systems agree or a map between them is supplied. The sources below differ in what they transmit and in how they obtain that map.

## What is transmitted

[[pham-2024-cipher-debate-embeddings]] transmits the probability-weighted average of token embeddings, a summary of the sender's distribution over the vocabulary, and requires a shared vocabulary. [[ramesh-2025-communicating-activations]] transmits a last-token activation from an intermediate layer and grafts it into the receiver's forward pass by sum, mean or replacement. Both compare against text debate in the form of [[Multi-agent debate]] and report gains.

## How the coordinate systems are related

Four mechanisms appear.

A shared parametrization needs no map. Models in one family were found to exchange activations directly ([[ramesh-2025-communicating-activations]]), and the transfer of traits through unrelated data in [[cloud-2025-subliminal-learning]] occurs for a shared base model and is weak or absent otherwise.

A fitted pairwise map relates two models. [[ramesh-2025-communicating-activations]] fits one linear map per ordered pair by mean-squared error on general text, and [[chen-2025-model-stitching-linear-features]] fits affine maps in both directions with a penalty that makes them approximate inverses, and uses them to carry sparse autoencoders, probes and steering vectors across model sizes.

Anchors give invariant coordinates. [[moschella-2022-relative-representations]] represents each sample by its cosine similarities to shared anchor samples, which removes dependence on rotations, reflections and rescalings of the latent space.

A hub relates every model to one shared space. [[jha-2025-universal-geometry-embeddings]] trains an adapter per model into and out of a universal latent, without paired data.

## Relation to the gauge-theoretic agent model

In [[GL(K) gauge-equivariant attention]] every agent has a frame identifying its private coordinates with a shared reference space, a sender reads its state out through its own frame, and a receiver writes the message in through its own. The four mechanisms correspond to cases of that construction: a shared frame, a link fitted on one edge, frame-invariant observables, and a frame per agent into a common reference. Data that both models read, whether general text or parallel anchors, play the part of grounded pairs.

> [!note] Editorial: These correspondences are interpretive. The cited papers fit maps empirically and do not use Gaussian beliefs, relative-entropy routing or a receiver that weights a message by its precision. None of them tests a hub of linear frames for activation messages, and none models evidence held by both agents; [[Decentralized Bayesian inference]] explains why that bookkeeping matters when several agents share a prior.

Translations composed around a cycle of agents need not return the identity. [[Graph synchronization and connection Laplacians]] and [[Cellular sheaves and sheaf Laplacians]] give the general theory of that inconsistency; a hub removes it by construction.

## Sources

- [[ramesh-2025-communicating-activations]]: activation grafting between agents, with a per-pair linear map when spaces differ.
- [[pham-2024-cipher-debate-embeddings]]: debate through expected token embeddings under a shared vocabulary.
- [[chen-2025-model-stitching-linear-features]]: affine stitches between residual streams and transfer of linear features.
- [[moschella-2022-relative-representations]]: anchor-relative coordinates invariant to latent isometries and rescalings.
- [[jha-2025-universal-geometry-embeddings]]: unsupervised embedding translation through a universal latent.
- [[cloud-2025-subliminal-learning]]: trait transmission through unrelated data, dependent on a shared base model.
- [[das-2019-tarmac]]: attention-based targeted messaging among reinforcement-learning agents, in which a message is used as sent.

## See also

- [[Multi-agent debate]]
- [[GL(K) gauge-equivariant attention]]
- [[Federated inference]]
- [[Communication-constrained inference]]
- [[Unified Factored Representation (UFR)]]
- [[Collective agents literature map]]
