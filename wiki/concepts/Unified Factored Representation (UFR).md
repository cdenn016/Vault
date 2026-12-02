---
type: concept
title: "Unified Factored Representation (UFR)"
aliases:
  - UFR
  - FER
  - "Fractured Entangled Representation"
  - "Fractured Entangled Representation (FER)"
  - "Unified Factored Representation"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
status: draft
created: 2026-12-02
updated: 2026-12-02
---

# Unified Factored Representation (UFR)

## Definition
A **Unified Factored Representation (UFR)** is an internal neural-network representation that is simultaneously:
- **Unified:** each underlying domain regularity or capability (e.g., bilateral symmetry of a face, or an arithmetic procedure) is encoded once in a single unbroken circuit and reused wherever it applies; and
- **Factored:** independent conceptual or geometric dimensions of variation are separated into modular circuits that can be modified without interfering with one another ([[kumar-2025-fer]]).

Its opposite is a **Fractured Entangled Representation (FER)**, in which a unitary concept is splintered into redundant, context-specific sub-circuits (*fractured*) that cross-couple with unrelated behaviors (*entangled*)—analogous to copy-pasted spaghetti code versus modular software ([[kumar-2025-fer]]).

## Empirical signature in Picbreeder CPPNs vs. SGD
Because every hidden neuron in a [[Compositional Pattern Producing Network (CPPN)]] maps 2D spatial coordinates $(x, y, d) \mapsto \mathbb{R}$, the entire internal representation can be inspected directly as activation images ([[kumar-2025-fer]]). Comparing NEAT-evolved Picbreeder CPPNs ([[secretan-2008-picbreeder]]) against conventional SGD-trained CPPNs on the *exact same layerized MLP architecture* and *exact same target image* (skull, butterfly, apple) shows:
1. **Hidden-layer reuse vs. patchwork:** Picbreeder CPPNs establish global regularities (such as $y$-axis symmetry) early and reuse them through compact novel feature maps (e.g., 24 novel maps in the layerized Skull), whereas SGD CPPNs encode left and right halves through separate, entangled circuits until the final output layer ([[kumar-2025-fer]]).
2. **Weight-space disentanglement:** Sweeping a single connection weight ($w \in [-1, +1]$) in a Picbreeder CPPN produces coherent, symmetry-preserving semantic edits—e.g., opening the skull's mouth, winking an eye, widening the jaw, or swinging/removing the apple's stem independently of its body—whereas single-weight sweeps in SGD CPPNs yield chaotic, symmetry-breaking distortions ([[kumar-2025-fer]]).
3. **Basis-invariance:** Neither layer-wise PCA of hidden activations nor basis-agnostic **random-direction column sweeps** (sweeping a random weight-matrix column along a random unit vector) rescues SGD representations from FER, showing the gap is not a coordinate-basis artifact ([[kumar-2025-fer]]).
4. **Resistance to catastrophic forgetting:** Under masked cyclic fine-tuning on UFR-compatible variations, UFR networks retain held-out regions (lower held-out MSE and lower CLIP semantic drift) without continual-learning regularizers, whereas FER/SGD networks degrade progressively—and adding free trainable capacity to a UFR network increases forgetting monotonically by allowing fine-tuning to form new FER shortcuts ([[lehman-2026-ufr-forgetting]]).

## Mechanism: why open-ended search yields UFR
[[kumar-2025-fer]] identify **learning order / serendipitous stepping stones** and **incremental complexification** as primary drivers: in Picbreeder's phylogeny, bilateral symmetry emerged early (iterations 20–36) and face-like structure before the skull (iteration 74), so subsequent elaborations naturally reused unified circuits. Conventional SGD optimizes greedily toward the final target from random dense initialization without discovering foundational regularities first. Because objective-driven NEAT also bloats representations, the distinction hinges on **open-endedness vs. fixed-objective optimization** rather than neuroevolution vs. SGD alone ([[kumar-2025-fer]]).

## Sources
- [[kumar-2025-fer]]
- [[lehman-2026-ufr-forgetting]]
- [[secretan-2008-picbreeder]]
- [[stanley-2007-cppn]]

## See also
- [[Compositional Pattern Producing Network (CPPN)]]
- [[Epistemic exploration and open-ended visual evolution]]
