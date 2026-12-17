---
type: reference
title: "Parameter-Efficient Transfer Learning for NLP"
aliases: ["houlsby2019adapters", "Adapter modules"]
authors: ["Neil Houlsby", "Andrei Giurgiu", "Stanislaw Jastrzebski", "Bruna Morrone", "Quentin de Laroussilhe", "Andrea Gesmundo", "Mona Attariyan", "Sylvain Gelly"]
year: 2019
venue: "Proceedings of the 36th International Conference on Machine Learning (ICML 2019), PMLR 97"
doi: ""
arxiv: "1902.00751"
url: "https://proceedings.mlr.press/v97/houlsby19a.html"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Parameter-Efficient Transfer Learning for NLP

> [!info] Citation
> Houlsby, N., Giurgiu, A., Jastrzebski, S., Morrone, B., de Laroussilhe, Q., Gesmundo, A., Attariyan, M., Gelly, S. (2019). *Parameter-Efficient Transfer Learning for NLP*. Proceedings of the 36th International Conference on Machine Learning, PMLR 97. [arXiv](https://arxiv.org/abs/1902.00751)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read.

## TL;DR

Small trainable adapter modules inserted into a frozen pretrained Transformer transfer it to many tasks with a few parameters per task and near full fine-tuning accuracy.

## Problem & setting

Fine-tuning a large pretrained model for each downstream task requires a whole new model per task. Adapter modules instead add a few trainable parameters per task while the original network stays fixed, so new tasks can be added without revisiting old ones and most parameters are shared.

## Key results

Transferring BERT to 26 text classification tasks, including GLUE, adapters reach near state-of-the-art performance. On GLUE they come within 0.4% of full fine-tuning while adding 3.6% of the parameters per task.

## Relevance to this research

The evolutionary sparse-DAG adapter-grafting manuscript cites adapters, with side-tuning and AdapterFusion, as the parallel side modules that adapt frozen transformers, the lineage to which its SAE-span graft belongs. The manuscript's graft differs by being a single shared-weight sparse nonlinear circuit confined to curated SAE directions and gated to stay dormant off-topic.

## Cross-links

[[hu-2022-lora]]; [[Transformer Architecture]]; [[Unified Factored Representation (UFR)]].

## BibTeX

```bibtex
@inproceedings{houlsby2019adapters,
  author    = {Houlsby, Neil and Giurgiu, Andrei and Jastrzebski, Stanislaw and Morrone, Bruna and de Laroussilhe, Quentin and Gesmundo, Andrea and Attariyan, Mona and Gelly, Sylvain},
  title     = {Parameter-Efficient Transfer Learning for {NLP}},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {97},
  year      = {2019}
}
```
