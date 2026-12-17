---
type: theme
title: "EFE-Picbreeder literature map"
aliases:
  - "EFE-Picbreeder reference map"
tags:
  - cluster/vfe
  - cluster/attention
  - cluster/methodology
  - project/transformer
status: draft
created: 2026-12-10
updated: 2026-12-10
---

# EFE-Picbreeder literature map

This page is a reading map for the 151 reference notes added on December 10, 2026 from the bibliographies of the four EFE-Picbreeder manuscripts: the visual paper (automated Picbreeder with an epistemic selector), the language-model paper (the same selector over sparse-autoencoder features), the adapter-grafting paper, and the plasticity-frontier paper. Each note was written from the abstract of the primary record and says so; where a manuscript's bibliography entry differs from the primary record, or a manuscript cites a paper for something its abstract does not state, the note records it.

Sources that were already in the vault before this ingest (CPPN, Picbreeder, DeLeNoX, Innovation Engines, ASAL, BALD, Deep Ensembles, RND, DINOv2, CLIP, the UFR and FER papers, and the active-inference papers) are gathered in [[Epistemic exploration and open-ended visual evolution]] and [[Unified Factored Representation (UFR)]] and are not repeated here.

> [!note] Editorial: scope of the notes
> The notes are abstract-level readings. A claim in the wiki that needs more than an abstract supports should return to the source.

## Open-ended evolution, NEAT and automated Picbreeder

These sources cover topology-evolving neural networks, novelty search and quality-diversity search, the evolutionary origin of modularity and its link to forgetting, and the replacement of the human selector by foundation-model judges. The closest prior work to automated Picbreeder selection is the vision-language replication by Earle and colleagues; Innovation Engines and ASAL are already in the vault.

[[stanley-2002-neat]] [[lehman-2011-novelty-search]] [[woolley-2011-deleterious-objectives]] [[mouret-2015-map-elites]] [[clune-2013-modularity]] [[kashtan-2005-modularly-varying-goals]] [[ellefsen-2015-modularity-forgetting]] [[earle-2026-vlm-picbreeder]] [[bradley-2024-qdaif]] [[faldor-2025-omni-epic]] [[nguyen-2015-fooling-dnns]] [[ellis-2021-dreamcoder]] [[bowers-2023-stitch]] [[qiu-2026-evolution-strategies-llm-finetuning]] [[sarkar-2025-eggroll]]

## Uncertainty, active learning and diversity measures

Batch and deterministic uncertainty estimators, heteroscedastic likelihood pitfalls, Bayesian experimental design with language models, random features for kernel regression, and the diversity and spread measures (Vendi score, determinantal point processes, effective rank, KoLeo spreading) used to evaluate archives.

[[kirsch-2019-batchbald]] [[liu-2020-sngp]] [[osband-2018-randomized-prior-functions]] [[seitzer-2022-beta-nll]] [[kuhn-2023-semantic-entropy]] [[melo-2024-bal-pm]] [[choudhury-2026-bed-llm]] [[rahimi-2007-random-fourier-features]] [[friedman-2023-vendi-score]] [[kulesza-2012-determinantal-point-processes]] [[roy-2007-effective-rank]] [[sablayrolles-2019-koleo-spreading-vectors]] [[athalye-2018-expectation-over-transformation]]

## Geometry of language-model representations

Anisotropy, rogue and massive dimensions, whitening and post-processing of embeddings, the linear representation hypothesis, and how representations change across layers.

[[ethayarajh-2019-anisotropy]] [[godey-2024-anisotropy-self-attention]] [[timkey-2021-rogue-dimensions]] [[sun-2024-massive-activations]] [[mu-2018-all-but-the-top]] [[su-2021-whitening-sentence-representations]] [[rudman-2022-isoscore]] [[park-2024-linear-representation-hypothesis]] [[skean-2025-layer-by-layer]] [[lad-2024-stages-of-inference]] [[shai-2026-factored-representations]]

## Sparse autoencoders and mechanistic interpretability

Dictionary learning on residual streams, SAE architectures (JumpReLU, BatchTopK, Matryoshka, transcoders), the Gemma Scope releases, evaluations and known failure modes (absorption, dark matter, non-canonical units, adversarial fragility), and circuit-level case studies.

[[elhage-2022-toy-superposition]] [[bricken-2023-monosemanticity]] [[cunningham-2024-sae-interpretable-features]] [[templeton-2024-scaling-monosemanticity]] [[gao-2024-scaling-sparse-autoencoders]] [[rajamanoharan-2024-jumprelu-sae]] [[bussmann-2024-batchtopk]] [[bussmann-2025-matryoshka-sae]] [[dunefsky-2024-transcoders]] [[lieberum-2024-gemma-scope]] [[mcdougall-2025-gemma-scope-2]] [[karvonen-2025-saebench]] [[kantamneni-2025-sae-sparse-probing]] [[chanin-2024-feature-absorption]] [[engels-2024-sae-dark-matter]] [[muhamed-2025-specialized-sae-dark-matter]] [[leask-2025-sae-not-canonical]] [[li-2025-sae-adversarial-robustness]] [[heap-2025-random-transformer-autointerp]] [[barinpacela-2026-stop-probing]] [[peng-2026-sae-discover-unknowns]] [[nanda-2023-grokking-progress-measures]] [[zhong-2023-clock-pizza]] [[nikankin-2024-bag-of-heuristics]]

## Activation steering and representation interventions

Steering vectors, contrastive activation addition, representation engineering, inference-time intervention, SAE-based steering and its comparison with simple baselines, conditional and input-dependent steering, and representation finetuning.

[[turner-2023-activation-addition]] [[panickssery-2024-contrastive-activation-addition]] [[zou-2023-representation-engineering]] [[li-2023-inference-time-intervention]] [[tan-2024-steering-vector-reliability]] [[chalnev-2024-sae-targeted-steering]] [[mayne-2024-sae-steering-vectors]] [[arad-2025-sae-output-features]] [[xie-2025-sae-steering-comparison]] [[wu-2025-axbench]] [[morise-2026-information-theoretic-sae-steering]] [[scalena-2024-dynamic-activation-composition]] [[lee-2025-conditional-activation-steering]] [[harkness-2026-input-dependent-steering]] [[vogels-2025-in-distribution-steering]] [[dang-2026-selective-steering]] [[aparin-2026-angle-norm-steering]] [[wurgaft-2026-manifold-steering]] [[abdullaev-2026-chars-steering]] [[sun-2025-hypersteer]] [[li-2025-fairsteer]] [[zhao-2025-adasteer]] [[sun-2026-steer2edit]] [[flovik-2025-salve]] [[wu-2024-reft]] [[sun-2025-transformer-squared]]

## Knowledge editing

Locate-then-edit and memory-based editors, lifelong editing, null-space constraints, and the evaluations that expose ripple effects, multi-hop failures and collapse under many edits.

[[meng-2022-rome]] [[meng-2023-memit]] [[mitchell-2022-mend]] [[mitchell-2022-serac]] [[huang-2023-transformer-patcher]] [[hartvigsen-2023-grace]] [[wang-2024-wise]] [[yu-2024-melo]] [[chen-2024-recipe]] [[fang-2025-alphaedit]] [[suresh-2026-alphaedit-reproducibility]] [[liu-2026-alphaedit-plus]] [[liu-2026-sequential-locate-then-edit]] [[gu-2026-ultraedit]] [[wang-2025-microedit]] [[che-2026-bispace]] [[deng-2025-unke]] [[jiang-2025-anyedit]] [[gupta-2025-encore]] [[gupta-2024-editing-forgetting]] [[gu-2024-model-editing-harms]] [[yang-2024-butterfly-effect-editing]] [[cohen-2024-rippleedits]] [[zhong-2023-mquake]]

## Parameter-efficient adaptation and continual learning

Adapters, LoRA and its continual-learning variants (orthogonal subspaces, interference-free, decoupled and merged LoRA), loss of plasticity, optimizer effects on forgetting, sparse memory finetuning, SAE-guided adaptation and unlearning, gradient routing, and distillation.

[[houlsby-2019-adapters]] [[pfeiffer-2021-adapterfusion]] [[zhang-2020-side-tuning]] [[hu-2022-lora]] [[biderman-2024-lora-forgets-less]] [[shuttleworth-2024-lora-intruder-dimensions]] [[wang-2023-o-lora]] [[liang-2024-inflora]] [[wu-2025-sd-lora]] [[yang-2025-n-lora]] [[chen-2026-janus-lora]] [[liu-2026-code-lora]] [[qiao-2026-merge-before-forget]] [[dinh-2026-graft-lora-reuse]] [[luo-2026-core-representation-finetuning-continual]] [[kirkpatrick-2017-elastic-weight-consolidation]] [[dohare-2024-loss-of-plasticity]] [[ashley-2021-adam-forgetting]] [[lin-2025-sparse-memory-finetuning]] [[zhang-2026-sae-fd]] [[wang-2025-sails]] [[wang-2025-sspu]] [[farrell-2024-sae-unlearning]] [[ward-2026-graft-gradient-routing]] [[sah-2026-cpu-inside-llm]] [[hinton-2015-knowledge-distillation]] [[romero-2015-fitnets]] [[wadhwa-2025-circuit-distillation]] [[luo-2026-reasoning-circuit-distillation]]

## Judges, reward hacking and adversarial inputs

Language-model judges, reward overoptimization and reward hacking, effects of RLHF on diversity, prompt-format sensitivity, and adversarial attacks through prompts, soft prompts and activations.

[[zheng-2023-llm-as-a-judge]] [[gao-2023-reward-model-overoptimization]] [[skalse-2022-reward-hacking]] [[kirk-2024-rlhf-generalisation-diversity]] [[sclar-2024-prompt-formatting-sensitivity]] [[zou-2023-gcg]] [[robey-2023-smoothllm]] [[schwinn-2024-soft-prompt-threats]] [[fort-2023-activation-attack-scaling]]
