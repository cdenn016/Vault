---
type: paper
title: "Automating the Search for Artificial Life with Foundation Models"
aliases:
  - "Kumar et al. 2024"
  - "ASAL"
  - "Kumar 2024 ASAL"
authors:
  - "Akarsh Kumar"
  - "Chris Lu"
  - "Louis Kirsch"
  - "Yujin Tang"
  - "Kenneth O. Stanley"
  - "Phillip Isola"
  - "David Ha"
year: 2024
venue: "arXiv preprint (Sakana AI / MIT)"
arxiv: "2412.17799"
url: "https://arxiv.org/abs/2412.17799"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
  - field/biology
created: 2026-12-02
updated: 2026-12-02
---

# Automating the Search for Artificial Life with Foundation Models

> [!info] Citation
> Kumar, A., Lu, C., Kirsch, L., Tang, Y., Stanley, K. O., Isola, P., & Ha, D. (2024). *Automating the Search for Artificial Life with Foundation Models*. [arXiv:2412.17799](https://arxiv.org/abs/2412.17799). Code: `https://github.com/SakanaAI/asal`.

[Local PDF](../pdfs/kumar-2024-asal.pdf), 30 pages; retrieved December 2, 2026 (arXiv:2412.17799v2 [cs.AI], 16 May 2025). Reading basis: extracted text of the main paper (pp. 1–14) read.

## TL;DR
ASAL (Automated Search for Artificial Life) uses frozen vision-language foundation models (primarily CLIP) to automate the discovery of emergent lifelike phenomena across diverse ALife substrates (Boids, Particle Life, Game of Life, Lenia, Neural Cellular Automata). It formalizes foundation-model-guided discovery as three search algorithms—Supervised Target, Open-Endedness (historical novelty in FM space), and Illumination (nearest-neighbor diversity in FM space)—discovering previously unseen Lenia/Boids lifeforms and open-ended cellular automata while quantifying emergence in human-aligned representation spaces.

## Problem & setting
Artificial Life seeks to map "life as it could be" across parameterized simulation substrates $\mathcal{S}$ (initial state $\mathrm{Init}_\theta$, dynamics $\mathrm{Step}_\theta$, renderer $\mathrm{Render}_\theta$), but discovering interesting rules has historically relied on manual trial-and-error because hand-crafted complexity metrics (Kolmogorov complexity, sophistication, assembly theory, or substrate-only autoencoders) are either uncomputable or fail to capture human notions of interestingness. Foundation models pretrained on internet-scale natural data provide general, human-aligned visual representations without needing substrate-specific objectives.

## Method
Given a simulation rollout rendered as images and embedded via a frozen vision-language foundation model (CLIP, [[radford-2021-clip]]), ASAL defines three substrate-agnostic search objectives:
1. **Supervised Target:** Searches over simulation parameters $\theta$ so that the FM embedding trajectory aligns with a user-specified text prompt or temporal sequence of prompts (e.g., "a cell" $\to$ "two cells" $\to$ "ecosystem").
2. **Open-Endedness:** Searches for simulations whose rendered states exhibit persistently high *historical novelty* in FM representation space across timesteps—each new state remaining distant from its nearest prior state along the trajectory.
3. **Illumination:** Searches for an archive of simulations whose final rendered states maximize nearest-neighbor distance to all other archive members in FM representation space, illuminating the space of diverse emergent behaviors.

The authors note that learning an autoencoder solely from substrate images (as in [[liapis-2013-delenox]] or IMGEP) lacks data diversity and may fail to learn human-aligned features, whereas frozen FMs inherit broad natural-world semantics.

## Key results
Across five distinct substrates—Boids, Particle Life, Life-Like Cellular Automata, Lenia, and Neural Cellular Automata—ASAL discovers previously unseen self-organizing Lenia organisms, exotic Boids flocking regimes, and Life-Like cellular automata exhibiting open-endedness comparable to Conway's Game of Life. Beyond discovery, FM embeddings enable quantitative scaling and complexity analyses of previously qualitative ALife phenomena.

## Relevance to this research
ASAL is the closest contemporary benchmark to an EFE-driven automated Picbreeder: it validates using a frozen visual foundation model ([[radford-2021-clip]], or self-supervised [[oquab-2023-dinov2]]) as the perceptual space for open-ended evolutionary search. Crucially, ASAL's *Illumination* and *Open-Endedness* objectives use **non-Bayesian nearest-neighbor cosine distance** in frozen FM space. Comparing nearest-neighbor novelty against an online Bayesian observer maximizing [[Expected Free Energy]] / [[Bayesian Active Learning by Disagreement (BALD)]] (using [[Deep Ensembles]] to separate epistemic uncertainty from irreducible aleatoric/high-frequency noise) tests whether principled epistemic value avoids noisy/degenerate attractors better than raw embedding distance. See [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Methods: [[Compositional Pattern Producing Network (CPPN)]], [[Deep Ensembles]], [[Random Network Distillation (RND)]]
- Concepts: [[Expected Free Energy]], [[Bayesian Active Learning by Disagreement (BALD)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[secretan-2008-picbreeder]], [[liapis-2013-delenox]], [[nguyen-2015-innovation-engines]], [[radford-2021-clip]], [[oquab-2023-dinov2]]

## BibTeX
```bibtex
@article{kumar2024asal,
  author  = {Kumar, Akarsh and Lu, Chris and Kirsch, Louis and Tang, Yujin and Stanley, Kenneth O. and Isola, Phillip and Ha, David},
  title   = {Automating the Search for Artificial Life with Foundation Models},
  journal = {arXiv preprint arXiv:2412.17799},
  year    = {2024},
  eprint  = {2412.17799},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI}
}
```
