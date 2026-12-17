---
type: reference
title: "SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability"
aliases: ["karvonen2025saebench", "SAEBench"]
authors: ["Adam Karvonen", "Can Rager", "Johnny Lin", "Curt Tigges", "Joseph Bloom", "David Chanin", "Yeu-Tong Lau", "Eoin Farrell", "Callum McDougall", "Kola Ayonrinde", "Demian Till", "Matthew Wearden", "Arthur Conmy", "Samuel Marks", "Neel Nanda"]
year: 2025
venue: "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)"
doi: ""
arxiv: "2503.09532"
url: "https://arxiv.org/abs/2503.09532"
tags: [cluster/attention, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability

> [!info] Citation
> Karvonen, A., Rager, C., Lin, J., Tigges, C., Bloom, J., Chanin, D., Lau, Y.-T., Farrell, E., McDougall, C., Ayonrinde, K., Till, D., Wearden, M., Conmy, A., Marks, S., Nanda, N. (2025). *SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability*. Proceedings of the 42nd International Conference on Machine Learning. [arXiv](https://arxiv.org/abs/2503.09532)

Reading basis: arXiv abstract (arXiv API record, v4, comment "Accepted to ICML 2025 main conference"); full text not read.

## TL;DR

SAEBench evaluates sparse autoencoders on eight metrics spanning interpretability, feature disentanglement and practical tasks such as unlearning, and finds that gains on unsupervised proxy metrics do not reliably translate into practical performance.

## Problem & setting

SAE progress is usually measured with proxy metrics of unclear practical relevance. The authors build a standardized evaluation suite and release over 200 SAEs across eight recent architectures and training algorithms.

## Key results

Proxy-metric gains do not reliably predict practical performance. Matryoshka SAEs slightly underperform on existing proxy metrics but substantially outperform other architectures on feature disentanglement, and the advantage grows with scale. An interactive interface on Neuronpedia visualizes relations among the metrics.

## Relevance to this research

Two manuscripts cite it. The LLM Latent-Space Picbreeder manuscript lists it with AxBench and sparse probing among audits showing weak raw probing and steering by SAE features. The plasticity-collateral frontier manuscript cites it with AxBench as a systematic benchmark showing that naive SAE clamping often trails supervised representation finetuning and mean-difference steering. Its finding about Matryoshka SAEs and disentanglement bears on both manuscripts' use of nested Matryoshka dictionaries alongside JumpReLU ones.

## Cross-links

[[Mechanistic interpretability of attention]]; [[bussmann-2025-matryoshka-sae]]; [[kantamneni-2025-sae-sparse-probing]]; [[lieberum-2024-gemma-scope]]; [[chanin-2024-feature-absorption]].

## BibTeX

```bibtex
@inproceedings{karvonen2025saebench,
  author    = {Karvonen, Adam and Rager, Can and Lin, Johnny and Tigges, Curt and Bloom, Joseph and Chanin, David and Lau, Yeu-Tong and Farrell, Eoin and McDougall, Callum and Ayonrinde, Kola and Till, Demian and Wearden, Matthew and Conmy, Arthur and Marks, Samuel and Nanda, Neel},
  title     = {{SAEBench}: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  year      = {2025}
}
```
