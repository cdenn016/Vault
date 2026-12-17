---
type: reference
title: "The Vendi Score: A Diversity Evaluation Metric for Machine Learning"
aliases: ["friedman2023vendi", "Vendi Score"]
authors: ["Dan Friedman", "Adji Bousso Dieng"]
year: 2023
venue: "Transactions on Machine Learning Research"
doi: ""
arxiv: "2210.02410"
url: "https://arxiv.org/abs/2210.02410"
tags: [cluster/info-geometry, project/transformer, field/cs-ml, field/statistics]
created: 2026-12-10
updated: 2026-12-10
---
# The Vendi Score: A Diversity Evaluation Metric for Machine Learning

> [!info] Citation
> Friedman, D., Dieng, A. B. (2023). *The Vendi Score: A Diversity Evaluation Metric for Machine Learning*. Transactions on Machine Learning Research. [arXiv](https://arxiv.org/abs/2210.02410), [OpenReview](https://openreview.net/forum?id=g97OHbQyk1)

Reading basis: arXiv abstract (arXiv API record, v2); venue from the OpenAlex record; full text not read.

## TL;DR

The Vendi Score measures the diversity of a sample as the exponential of the Shannon entropy of the eigenvalues of a normalized similarity matrix, so it needs only a user-chosen similarity function and no reference distribution.

## Problem & setting

Diversity metrics in machine learning tend to be domain-specific and often require a reference dataset or labels. The authors connect and extend ideas from ecology and quantum statistical mechanics to define a general metric: a user-defined similarity function applied to the sample induces a similarity matrix, and the score is the exponential of the Shannon entropy of that matrix's eigenvalues.

## Key results

The score addresses shortcomings of the standard diversity metric in molecular generative modeling, confirms known diversity results for image generators and text decoding algorithms, and detects mode collapse in GANs, including GANs that cover all labeled modes yet are less diverse than the data. It is also used to diagnose benchmark datasets for diversity.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript lists the Vendi Score, with effective rank, KoLeo entropy and semantic entropy, among the measures it uses to monitor exploration of a frozen language model's concept space.

## Cross-links

[[Entropy]]; [[Epistemic exploration and open-ended visual evolution]]; [[kuhn-2023-semantic-entropy]]; [[kulesza-2012-determinantal-point-processes]].

## BibTeX

```bibtex
@article{friedman2023vendi,
  author  = {Friedman, Dan and Dieng, Adji Bousso},
  title   = {The {Vendi Score}: A Diversity Evaluation Metric for Machine Learning},
  journal = {Transactions on Machine Learning Research},
  year    = {2023},
  url     = {https://openreview.net/forum?id=g97OHbQyk1}
}
```
