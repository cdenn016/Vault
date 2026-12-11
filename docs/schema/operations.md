---
type: schema
title: Schema: operations
---

Part of the vault schema; `CLAUDE.md` at the vault root routes here. Rule 0 there (experimental results and repositories only on explicit request) binds every operation below.

## Operations

### 1. Ingest — add a new source

> Trigger: "ingest <paper/url/run>", or a new file dropped in `sources/`. A run, result or repository needs the explicit request of rule 0.

1. Create the immutable source note in the right `sources/` subfolder, using the matching
   template. Capture: full citation + bibtex, the core claim/contribution, method, key
   results, and **"Relevance to this research"** (how it connects to the VFE transformer).
   **Tag it** with the finest `cluster/*` (the sub-cluster where one exists), its `project/*`
   affiliation(s), and **all** applicable `field/*` disciplines (origin first); then add the note
   to the relevant `wiki/fields/` discipline MOC.
2. Propagate into the wiki: for each concept/method the source touches, **update the existing
   wiki page** (don't create a duplicate) — add the new finding, cite `[[the source]]`. Create
   a new concept/method page only if none exists.
3. Update the relevant `themes/` synthesis page so the cross-paper picture stays current.
4. Add `[[backlinks]]` so the new material is reachable. Run a mini-lint on touched pages.
5. Append an `INGEST` line to `log.md`; update `index.md` if pages were created.

### 2. Query — answer a question, then bank the answer

> Trigger: a research question.

1. **Search the wiki first** (`wiki/`, `index.md`), not the raw sources. Follow wikilinks.
2. Synthesize an answer, citing the `[[pages]]` and underlying `[[sources]]` used.
3. If the answer required non-trivial synthesis worth keeping, **file it back**: create or
   extend a concept/theme page so the next person (or LLM) gets it for free. This is what makes
   knowledge compound.
4. Append a `QUERY` line to `log.md` noting the question and what was filed.

### 3. Lint — periodic health check

> Trigger: "lint the wiki", or every ~N ingests.

Scan for and report (and fix where safe):
- **Contradictions** — conflicting claims across pages (see callout convention).
- **Stale claims** — wiki text not supported by any current `sources/` note.
- **Orphans** — pages nothing links to; broken `[[wikilinks]]`.
- **Gaps** — concepts referenced but with no page; sources ingested but not synthesized.
- **Duplication** — two pages covering the same idea → merge into one canonical title, **repoint
  inbound `[[links]]` to the survivor's filename** (alias-backing alone leaves grey graph nodes — see
  the *graph view ignores aliases* callout in `docs/schema/page-conventions.md`), then delete the redundant note.
- **Graph grey nodes & shadow stubs** — raw `[[alias]]` / `[[old-slug]]` links the graph can't
  resolve, plus empty `inbox/` stubs. Run `python docs/_lint.py`; **GRAPH grey nodes** and **EMPTY
  files** must both read 0.
- **Index drift** — pages missing from `index.md`.

Append a `LINT` line to `log.md` summarizing findings and actions.

## log.md format

Append-only. One operation per line, newest at the bottom, parseable timestamp first:

```
2026-06-18  GENESIS  Scaffold created; wiki schema established.
2026-06-18  INGEST   sources/papers/amari-1998-natural-gradient.md → updated [[Natural gradient]], [[Information geometry and natural gradient|information geometry]]
2026-06-18  QUERY    "how does precision-weighting relate to Fisher info?" → filed [[Precision weighting|Precision-weighted attention]]
2026-06-18  LINT     3 orphans fixed, 1 contradiction flagged on [[Holonomy]]
```
