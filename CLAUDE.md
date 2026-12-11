---
type: schema
title: LLM-Wiki Schema & Operating Manual
aliases: [LLM-Wiki Schema, Schema, Wiki Schema]
updated: 2026-10-25
---

# LLM-Wiki Schema

This Obsidian vault is an LLM-maintained research wiki on the pattern of
[Karpathy's "LLM Wiki" gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):
knowledge compounds instead of being re-derived. The human curates sources and asks questions; the
LLM summarizes, cross-references, reconciles contradictions, and keeps the index current. Read this
file at the start of any vault work; it holds the rules every task needs and routes to the rest of the
schema, which is read only for the task it covers.

| Read | Before |
| --- | --- |
| `docs/schema/page-conventions.md` | Creating, editing, renaming, merging, or linking any page: frontmatter, naming, canonical notation, graph and inbox hygiene, sourcing, contradictions. |
| `docs/schema/tags.md` | Tagging a page: research clusters, project tags, discipline tags. |
| `docs/schema/operations.md` | An ingest, query, or lint, and any `log.md` entry. |

## Three-layer architecture

| Layer | Location | Mutability | Owner |
|-------|----------|------------|-------|
| **Raw sources** | `sources/` | **Immutable** — never edit, only append new files | Human curates |
| **Manuscripts** | `manuscripts/` | **Editable** — freshest LaTeX WIPs (`.tex`/`.bib`) and the only home of theory source; see the manuscripts note under Guidance | Human + LLM edit |
| **The wiki** | `wiki/` | LLM-owned synthesis; freely rewritten | LLM maintains |
| **The schema** | `CLAUDE.md` (this file) and `docs/schema/` | Rarely changed | Human + LLM agree |

Plus two navigation files at the vault root: **`index.md`** (catalog) and **`log.md`** (ledger).

### Directory layout

```
/  (vault root)
├── CLAUDE.md            ← this schema / operating manual
├── index.md            ← catalog of every wiki page, grouped by type
├── log.md              ← append-only chronological ledger of operations
├── manuscripts/        ← EDITABLE freshest LaTeX WIPs (.tex/.bib); canonical home of all theory
├── sources/            ← IMMUTABLE raw source notes (the source of truth)
│   ├── papers/         ←   one note per paper (arXiv etc.), with bibtex
│   ├── refs/           ←   curated references cited by the manuscripts (type: reference)
│   ├── manuscripts/    ←   NOTES about our manuscripts (type: manuscript) — the .tex lives in top-level manuscripts/
│   ├── runs/           ←   one note per experiment run, only on explicit request (rule 0)
│   └── web/            ←   gists, blog posts, docs
├── wiki/               ← LLM-owned synthesis (rewrite freely)
│   ├── concepts/       ←   one idea per page (e.g. "Natural gradient")
│   ├── methods/        ←   named methods / models / architectures (e.g. "SPDNet")
│   ├── themes/         ←   cross-paper synthesis essays (one per research cluster)
│   ├── fields/         ←   per-discipline Maps of Content (field/* MOCs; Bases-driven)
│   ├── dashboards/     ←   Bases dashboards (Sources Dashboard, Wiki Status Board)
│   └── projects/       ←   YOUR research: program overview + per-experiment pages
└── templates/          ← page templates for each type
```

## Operations

These are the three core workflows. Each one **ends by appending to `log.md`** and, if pages
were added/removed, **updating `index.md`**. The procedures are in `docs/schema/operations.md`. Rule 0 governs all of them:

### 0. Experimental results and repositories: only on explicit request (2026-10-25)

Two kinds of material enter the vault only when the user explicitly asks for that specific item to be
ingested:

- **Experimental results** of the author's own work: training runs, ablations, sweeps, seed studies,
  benchmarks, checkpoint or probe measurements, and the perplexities, losses, timings and other
  metrics they produce, whether they come from run directories, session analyses, review reports or a
  manuscript's results section.
- **Code repositories**: local checkout paths, GitHub repository links, commits, branches and pull
  requests, including the vault's own remote and the author's retired or archived repositories.

A general request ("ingest this", "update the wiki", "record the findings", "ingest the manuscript")
does not authorize either. When such a request covers a source that contains results or repository
references, ingest its theory and leave the numbers, run identifiers and repository references out. An
offer to ingest is allowed; writing waits for the explicit request. The restriction binds delegated
agents, workflows and scheduled tasks. When the user does request a result or a repository reference,
record only what was named and note in `log.md` that it was user-requested. Results reported by
third-party papers, and the code links those papers publish, are ordinary source content and are not
affected.

## Guidance for the maintaining LLM

- **You own `wiki/`; you may rewrite any wiki page wholesale.** You may NEVER edit `sources/`.
- **Manuscripts.** The top-level `manuscripts/` folder is editable and holds the freshest `.tex`/`.bib` WIPs. They are working copies, not an authority over the author's intent. The MultiAgentELBO theory lives at `manuscripts/MultiAgentELBO_Theory/`, governed by its `SPEC.md`; that repository no longer carries `Theory/`. `sources/manuscripts/` holds only the immutable notes about the manuscripts.
- Keep summaries current; that bookkeeping is the whole point — the human won't do it.
- Write for a future reader who has not read the papers: define terms, link generously.
- Prefer fewer, well-connected, canonical pages over many thin duplicates.
- When unsure whether a claim is supported, attribute it to a source or mark it editorial.
- Scale effort to the page: a stub is fine for a peripheral concept; core pages earn depth.
