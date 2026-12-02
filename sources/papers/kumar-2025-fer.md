---
type: paper
title: "Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis"
aliases:
  - "Kumar et al. 2025"
  - "Kumar 2025 FER"
  - "Fractured Entangled Representation Hypothesis"
authors:
  - "Akarsh Kumar"
  - "Jeff Clune"
  - "Joel Lehman"
  - "Kenneth O. Stanley"
year: 2025
venue: "arXiv preprint (MIT / UBC / Vector Institute / University of Oxford / Lila Sciences)"
arxiv: "2505.11581"
url: "https://arxiv.org/abs/2505.11581"
tags:
  - cluster/vfe
  - cluster/methodology
  - project/transformer
  - field/cs-ml
  - field/biology
created: 2026-12-02
updated: 2026-12-02
---

# Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis

> [!info] Citation
> Kumar, A., Clune, J., Lehman, J., & Stanley, K. O. (2025). *Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis*. [arXiv:2505.11581](https://arxiv.org/abs/2505.11581) (v2: 23 Oct 2026). Code and weight-sweep database: `https://github.com/akarshkumar0101/fer`.

[Local PDF](../pdfs/kumar-2025-fer.pdf), 43 pages; retrieved December 2, 2026 (arXiv:2505.11581v2 [cs.CV], 23 Oct 2026). Reading basis: extracted text of the main paper (pp. 1–22) and Appendices A–F (pp. 29–43) read.

## TL;DR
Challenges *representational optimism*—the assumption that scaling data and compute under objective-driven SGD automatically yields clean internal representations. Comparing open-endedly evolved Picbreeder CPPNs against conventional SGD-trained CPPNs that produce the **exact same target image** (skull, butterfly, apple) reveals a stark internal divergence: Picbreeder CPPNs learn **Unified Factored Representations (UFR)** whose hidden neurons reuse global regularities (e.g., $y$-axis symmetry) and whose single-weight sweeps yield coherent, modular semantic edits (opening the skull's mouth, winking an eye, swinging the apple's stem), whereas conventional SGD learns **Fractured Entangled Representations (FER)**—disorganized, redundant patchworks where weight perturbations destroy symmetry and entangle unrelated features.

## Problem & setting
High benchmark performance does not distinguish between an adequate representation that memorizes an input–output mapping and an ideal representation that captures domain regularities. Because a [[Compositional Pattern Producing Network (CPPN)]] maps $(x, y, d, b) \mapsto (h, s, v)$ over a 2D grid, both its full output behavior and every hidden neuron's full activation map can be visualized directly as 2D images—serving as an inspectable micro-metaphor for large models trained to fit broad input–output domains.

## Method
1. **Oracle UFR networks:** Three iconic NEAT-evolved CPPNs from Picbreeder ([[secretan-2008-picbreeder]])—**Skull**, **Butterfly**, and **Apple**—using heterogeneous activations ($\mathrm{Identity}, \sin, \cos, \tanh, \mathrm{Sigmoid}, \mathrm{Gaussian}$).
2. **Layerization (Appendix B):** Because conventional SGD fails and gets stuck in local minima on raw sparse NEAT DAGs (Fig. 12), each NEAT CPPN is losslessly ported into a computationally identical dense MLP CPPN by topological sorting and inserting identity pass-through neurons for skip connections. This creates an identical search space containing a known oracle UFR.
3. **Conventional SGD counterpart (Appendix C):** Same layerized MLP architecture, re-initialized with LeCun normal weights, trained full-batch on all $256 \times 256$ pixels with MSE loss for 100,000 iterations ($\mathrm{lr}=3\times 10^{-3}$; $3\times 10^{-4}$ for Apple). Standard ReLU-only MLPs are also tested (Appendix E).
4. **Representational probes & diagnostics:**
   - **Hidden-neuron activation map inspection** across all layers, counting genuinely novel latent feature maps (e.g., only 24 novel maps in the layerized Picbreeder Skull vs. disorganized patchwork across all 12 layers in SGD).
   - **Single-weight sweeps ($w \in [-1, +1]$):** Sweeping individual connection weights and visualizing resulting image transformations (building on Huizinga et al., 2018 / CPPN-X).
   - **Basis-agnostic controls (Appendix F):** (a) Layer-wise PCA projection of hidden activations to check whether SGD hides UFR in a rotated feature basis; (b) **Random-direction column sweeps**—sweeping a random column of a random layer's weight matrix along a random unit vector, which is invariant to any orthonormal change of basis.

## Key results
- **Identical outputs, radically different internals:** Conventional SGD matches the Picbreeder skull, butterfly, and apple to near-zero MSE, yet fails to encode $y$-axis symmetry internally until the output layer (encoding left and right sides through separate, redundant, entangled circuits). The same FER pathology appears in ReLU-only MLPs (Appendix E).
- **Weight-space disentanglement (single-weight sweeps):**
  - *Picbreeder Skull:* Single weights independently control mouth opening (weight 4371), eye winking (5009), eye width (5097), and jaw width (37), while preserving global skull-ness and symmetry.
  - *Picbreeder Butterfly:* Single weights control wing area (1949), color (3702), butterfly-to-fly morphing (17), and vertical shape (133) while preserving bilateral symmetry.
  - *Picbreeder Apple:* Background, apple body, and stem are factored into separate modules; single weights independently swing the stem angle (42178), scale apple size (4140), clean the background (34459), or remove the stem (17131).
  - *Conventional SGD:* Sweeping any weight causes chaotic, symmetry-breaking distortions or entangles body, stem, and background color.
- **Not a basis artifact:** PCA projections of SGD hidden activations remain fractured, and basis-agnostic random-direction weight sweeps still produce coherent symmetric variations in Picbreeder CPPNs vs. incoherent distortions in SGD CPPNs.
- **Mechanism — learning order & open-ended stepping stones:** In Picbreeder's phylogeny, symmetry emerged early (iterations 20–36 for the skull) and face-like structure before the skull itself (iteration 74), so later complexification inherited and reused unified circuits. Conventional SGD greedily optimized directly for the final target without discovering foundational regularities first. Notably, prior work (Woolley & Stanley, 2011) showed that objective-driven NEAT also bloats representations, implicating **objective-driven vs. open-ended search** (and learning order / complexification) rather than SGD alone.
- **Implications for LLMs:** Connects FER to shortcut learning, bag-of-heuristics circuits in Othello/arithmetic transformers, superposition/polysemanticity, and inconsistent generalization (e.g., GPT-3 counting office supplies vs. animals; GPT-4o adding an extra thumb to a human hand but failing on an ape hand).

## Relevance to this research
Directly motivates evaluating **weight-space disentanglement and internal representational quality** (not just output diversity or perceptual coverage) in automated open-ended CPPN evolution. If an EFE/BALD-driven evolutionary system genuinely replicates Picbreeder's open-ended stepping-stone dynamic—building early regularities (symmetry, spatial motifs) and complexifying incrementally—its evolved CPPNs should exhibit UFR-like properties (coherent, low-entanglement single-weight and random-direction weight sweeps, symmetry preservation under perturbation, and compact novel latent structure) compared to SGD-fitted or purely objective-driven CPPNs on the exact same rendered images. See [[Unified Factored Representation (UFR)]] and [[Epistemic exploration and open-ended visual evolution]].

## Cross-links
- Concepts: [[Unified Factored Representation (UFR)]]
- Methods: [[Compositional Pattern Producing Network (CPPN)]]
- Themes: [[Epistemic exploration and open-ended visual evolution]]
- Related sources: [[secretan-2008-picbreeder]], [[stanley-2007-cppn]], [[lehman-2026-ufr-forgetting]], [[kumar-2024-asal]]

## BibTeX
```bibtex
@article{kumar2025fer,
  author  = {Kumar, Akarsh and Clune, Jeff and Lehman, Joel and Stanley, Kenneth O.},
  title   = {Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis},
  journal = {arXiv preprint arXiv:2505.11581},
  year    = {2025},
  eprint  = {2505.11581},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV}
}
```
