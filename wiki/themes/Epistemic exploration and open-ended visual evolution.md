---
type: theme
title: "Epistemic exploration and open-ended visual evolution"
aliases:
  - "Automated Picbreeder literature"
  - "Open-ended visual evolution"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
status: draft
created: 2026-12-02
updated: 2026-12-10
---

# Epistemic exploration and open-ended visual evolution

This theme synthesizes the literature connecting **indirect evolutionary image encodings** (CPPN-NEAT and Picbreeder), **pretrained visual foundation models** (CLIP and DINOv2), and **principled epistemic exploration** (Expected Free Energy, BALD, Deep Ensembles, and RND) toward automating open-ended visual discovery.

## 1. The generative substrate: CPPNs and collaborative stepping stones
[[stanley-2007-cppn]] introduced [[Compositional Pattern Producing Network (CPPN)|CPPNs]] as a functional abstraction of biological development: composing heterogeneous coordinate activations (Gaussian, sine, sigmoid, linear) over spatial coordinates $(x, y, r)$ induces symmetry, repetition, and geometric regularity without iterative cellular dynamics. Deployed online in **Picbreeder** ([[secretan-2008-picbreeder]]), collaborative human branching over CPPN-NEAT genomes demonstrated a foundational insight of open-endedness: complex, recognizable visual artifacts emerge via serendipitous stepping stones that rarely resemble the final outcome, making fixed-objective optimization deceptive.

## 2. Automating the human evaluator: from autoencoders to foundation models
Replacing the human selector in Picbreeder requires a representation in which novelty corresponds to *interesting* structural variation rather than raw pixel static:
- **DeLeNoX** ([[liapis-2013-delenox]]) alternates constrained novelty search (FINS over CPPN-NEAT spaceships) with a denoising autoencoder trained on the evolving archive, dynamically redefining the novelty metric in line with Schmidhuber's compression-progress theory. However, autoencoders trained solely on substrate outputs lack broad natural-world priors ([[kumar-2024-asal]]).
- **Innovation Engines** ([[nguyen-2015-innovation-engines]]) pair CPPN-NEAT / MAP-Elites with a **frozen pretrained DNN** (ImageNet classifier) to define semantic niches, automating diverse recognizable image generation—but are limited by closed-set supervised labels and static confidence maximization.
- **ASAL** ([[kumar-2024-asal]]) generalizes this paradigm to arbitrary Artificial Life substrates using a frozen vision-language foundation model (**CLIP**, [[radford-2021-clip]]) with three search modes: *Supervised Target* (prompt alignment), *Open-Endedness* (historical nearest-neighbor novelty in FM space), and *Illumination* (archive nearest-neighbor diversity in FM space).
- **DINOv2** ([[oquab-2023-dinov2]]) complements CLIP by learning frozen visual features purely via self-supervised image- and patch-level distillation on 142M curated images, preserving dense geometric and part-level regularities without the caption bottleneck of text-supervised models.

## 3. From geometric distance to epistemic information gain
Nearest-neighbor distance in a frozen embedding space (as in [[kumar-2024-asal]]) treats all unexplored directions identically and has no explicit model of irreducible noise or learning progress. Four converging lines of work supply a principled probabilistic alternative:
- **Expected Free Energy (EFE)** ([[Expected Free Energy]], [[friston-2015-active-inference-epistemic-value]], [[friston-2016-active-inference-learning]], [[schwartenbeck-2019-curiosity-exploration]]) unifies pragmatic goal-seeking with two distinct epistemic drives: *hidden-state exploration* (salience / active inference) and *model-parameter exploration* (novelty / active learning, $I[A; o \mid \pi]$).
- **BALD** ([[Bayesian Active Learning by Disagreement (BALD)]], [[houlsby-2011-bald]]) shows that parameter information gain $I[\theta; y \mid x, \mathcal{D}]$ equals marginal predictive entropy minus expected conditional (aleatoric) entropy, $H[y \mid x, \mathcal{D}] - \mathbb{E}_{\theta}[H[y \mid x, \theta]]$, isolating reducible epistemic disagreement in low-dimensional output space.
- **Deep Ensembles** ([[Deep Ensembles]], [[lakshminarayanan-2017-deep-ensembles]]) operationalize this decomposition at scale via $M$ independently initialized networks trained under heteroscedastic Gaussian NLL, decomposing total predictive variance into mean predicted variance (aleatoric) plus variance of predicted means (epistemic).
- **Random Network Distillation (RND)** ([[Random Network Distillation (RND)]], [[burda-2018-rnd]]) provides a fast deterministic baseline that avoids stochastic-dynamics ("noisy-TV") traps by distilling a fixed random target network, though without an explicit probabilistic posterior or pragmatic preference integration.

## 4. Internal representational quality: UFR vs. FER in weight space
Open-ended visual evolution does not merely discover diverse outputs; it fundamentally alters how networks represent them internally:
- **Fractured Entangled vs. Unified Factored Representations** ([[Unified Factored Representation (UFR)]], [[kumar-2025-fer]]): Comparing Picbreeder-evolved CPPNs (skull, butterfly, apple) against conventional SGD-trained CPPNs on the *exact same layerized MLP architecture* and *exact same target image* reveals that Picbreeder learns **UFR** (early symmetry reuse, compact novel feature maps, and modular single-weight sweeps that independently open the skull's mouth, wink an eye, or rotate the apple's stem), whereas SGD learns **FER** (redundant, symmetry-breaking patchwork that fails even under PCA rotation and basis-agnostic random-direction column sweeps). Because early ancestral stepping stones establish global regularities before later complexification elaborates on them, open-ended search naturally fosters UFR.
- **Resistance to catastrophic forgetting** ([[lehman-2026-ufr-forgetting]]): Under masked cyclic fine-tuning on UFR-compatible variations, Picbreeder UFR networks retain held-out image regions (lower held-out MSE and CLIP semantic drift) across 30–120 cycles without continual-learning regularizers, whereas SGD counterparts degrade progressively and adding excess free capacity to UFR networks increases forgetting monotonically.

## Synthesis: EFE-driven automated Picbreeder
> [!note] Editorial: Architectural synthesis across the cited literature
> Combining these pillars yields a clean architecture and evaluation program for automated open-ended visual evolution:
> 1. **Generator:** [[Compositional Pattern Producing Network (CPPN)]] evolved by NEAT ([[stanley-2007-cppn]], [[secretan-2008-picbreeder]]).
> 2. **Frozen perceptual space:** [[oquab-2023-dinov2]] (geometric/structural richness) and/or [[radford-2021-clip]] (open-vocabulary semantic alignment and optional text preference prior $p(o \mid C)$).
> 3. **Online Bayesian observer & EFE/BALD selector:** Heteroscedastic [[Deep Ensembles]] ([[lakshminarayanan-2017-deep-ensembles]]) trained online on evolved phenotypes, scoring candidates by [[Bayesian Active Learning by Disagreement (BALD)]] / [[Expected Free Energy]] parameter information gain ([[houlsby-2011-bald]], [[schwartenbeck-2019-curiosity-exploration]]), with [[Random Network Distillation (RND)]] ([[burda-2018-rnd]]) and nearest-neighbor FM novelty ([[kumar-2024-asal]]) as direct comparators.
> 4. **Weight-space representational diagnostics:** Evaluating evolved CPPNs against SGD-fitted counterparts on the same target images via single-weight and random-direction weight sweeps, hidden-layer regularity/symmetry inspection, and masked cyclic fine-tuning retention ([[kumar-2025-fer]], [[lehman-2026-ufr-forgetting]], [[Unified Factored Representation (UFR)]]).

## Core sources
- The references cited by the four EFE-Picbreeder manuscripts are mapped in [[EFE-Picbreeder literature map]]; the closest automated-Picbreeder prior work among them is [[earle-2026-vlm-picbreeder]], which replaces the human selector with a vision-language model.
- Evolutionary encodings, open-ended discovery & weight-space UFR: [[stanley-2007-cppn]], [[secretan-2008-picbreeder]], [[liapis-2013-delenox]], [[nguyen-2015-innovation-engines]], [[kumar-2024-asal]], [[kumar-2025-fer]], [[lehman-2026-ufr-forgetting]]
- Frozen visual foundation models: [[oquab-2023-dinov2]], [[radford-2021-clip]]
- Epistemic uncertainty & active inference: [[houlsby-2011-bald]], [[lakshminarayanan-2017-deep-ensembles]], [[burda-2018-rnd]], [[schwartenbeck-2019-curiosity-exploration]], [[friston-2015-active-inference-epistemic-value]], [[friston-2016-active-inference-learning]], [[millidge-2021-whence-expected-free-energy]]
