---
type: reference
title: "Quality-Diversity through AI Feedback"
aliases: ["bradley2024qdaif", "QDAIF"]
authors: ["Herbie Bradley", "Andrew Dai", "Hannah Teufel", "Jenny Zhang", "Koen Oostermeijer", "Marco Bellagente", "Jeff Clune", "Kenneth O. Stanley", "Grégory Schott", "Joel Lehman"]
year: 2024
venue: "International Conference on Learning Representations (ICLR 2024)"
doi: ""
arxiv: "2310.13032"
url: "https://arxiv.org/abs/2310.13032"
tags: [cluster/methodology, project/transformer, field/cs-ml]
created: 2026-12-10
updated: 2026-12-10
---
# Quality-Diversity through AI Feedback

> [!info] Citation
> Bradley, H., Dai, A., Teufel, H., Zhang, J., Oostermeijer, K., Bellagente, M., Clune, J., Stanley, K. O., Schott, G., Lehman, J. (2024). *Quality-Diversity through AI Feedback*. ICLR 2024. arXiv:2310.13032. [arXiv](https://arxiv.org/abs/2310.13032)

Reading basis: abstract (OpenAlex record of the ICLR version, linked to arXiv:2310.13032); full text not read.

## TL;DR

QDAIF runs a quality-diversity evolutionary search over text in which language models both generate variations and judge quality and diversity, extending quality-diversity search to qualitative domains such as creative writing.

## Problem & setting

Quality-diversity algorithms need measures of quality and diversity, which are hard to specify algorithmically for qualitative domains. Prompting a language model to evaluate text supplies such measures.

## Key results

On creative-writing domains QDAIF covers more of a specified search space with high-quality samples than non-QD controls, and human evaluation shows reasonable agreement with the AI evaluations.

## Relevance to this research

The LLM Latent-Space Picbreeder manuscript groups QDAIF with OMNI-EPIC as foundation-model open-endedness frameworks that rely on prompted LLM-as-judge heuristics, which it describes as prone to style bias. The manuscript replaces the judge with a calibrated Bayesian epistemic observer in frozen SAE concept space, scoring candidates by BALD-style information gain.

## Cross-links

[[Epistemic exploration and open-ended visual evolution]]; [[faldor-2025-omni-epic]]; [[earle-2026-vlm-picbreeder]]; [[kumar-2024-asal]]; [[nguyen-2015-innovation-engines]]; [[Bayesian Active Learning by Disagreement (BALD)]].
