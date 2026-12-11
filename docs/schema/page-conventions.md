---
type: schema
title: Schema: page conventions
---

Part of the vault schema; `CLAUDE.md` at the vault root routes here.

## Page conventions

Every page (source or wiki) **must** begin with YAML frontmatter:

```yaml
type: paper | reference | manuscript | run | web | concept | method | theme | project   # required
title: Human Readable Title                                     # required
aliases: [alt name, acronym]      # optional, helps [[wikilinks]] resolve
tags: [cluster/info-geometry, project/transformer, field/mathematics]   # cluster/* topic · project/* affiliation · field/* discipline (sources)
status: stub | draft | stable     # wiki pages only; maturity of synthesis
created: 2026-06-18
updated: 2026-06-18
# source pages only:
arxiv: 1234.56789                 # if applicable
authors: [Last F., Last G.]
year: 2020
```

**Naming.** Obsidian resolves `[[wikilinks]]` against the **filename** (plus `aliases`), so:
- **Wiki pages** (`concepts/`, `methods/`, `themes/`, `projects/`) are named by their human
  title — `Natural gradient.md`, `SPDNet.md`, `Precision-weighted attention.md` — so
  `[[Natural gradient]]` resolves directly. Titles must be unique.
- **Source notes** use `firstauthor-year-keyword.md` slugs (e.g.
  `amari-1998-natural-gradient.md`) and carry a readable `aliases:` entry. Wiki pages cite
  them by that slug: `[[amari-1998-natural-gradient]]`.

**Canonical notation — one name, one note.** Every entity has exactly **one canonical note**, and
every `[[link]]` must resolve to exactly one file. Two notes may **never** share a name *or* an alias
(a cross-file **identity collision** — Obsidian then resolves the link ambiguously).
- **Sources:** the canonical key is the slug `firstauthor-YYYY-keyword` — **all-lowercase, ASCII,
  hyphen-separated** (`vaswani-2017-attention`, never `vaswani2017attention` or `Vaswani2017`). Always
  cite by this slug.
- **Wiki pages:** the canonical key is the **Title** (must be unique).
- **Variants are aliases, never new notes.** If you meet or want any other spelling — camelCase, no
  hyphens, year-attached, singular/plural, British/American, or an acronym — add it to the canonical
  note's `aliases:`; do **not** create a second note. When you rename or merge, add the *old* name as
  an alias so inbound links keep resolving — **and repoint the inbound `[[links]]` to the new
  filename** (the callout below explains why alias-backing alone is not enough for the graph).
- A bare term resolves to its **most-canonical** home: prefer a `concept` page over a
  `method`/`theme`/`source`, and reserve a `… Manuscript` alias for the manuscript note.

> [!important] The graph view ignores aliases — link by **filename**.
> Obsidian's **graph view resolves links by FILENAME only; it does *not* follow `aliases:`.** A raw
> `[[alias]]` or `[[old-slug]]` link therefore appears as a **grey placeholder node**, and clicking it
> **creates an empty note in `inbox/`** (per the vault's `newFileFolderPath`). Aliases keep
> *navigation* and *search* working, but they do **not** keep the graph clean. So **write every link
> to the canonical filename**, using `[[Canonical Name|display text]]` when you want different display.
> Alias-backing a deleted slug is necessary but **not sufficient** — you must also repoint the inbound
> `[[links]]` to the canonical filename (run the lint's *GRAPH grey nodes* check).

**Inbox / shadow-stub hygiene.** Obsidian writes an *empty* note into `inbox/` when you click an
**unresolved** `[[link]]`. An empty stub whose basename equals an existing alias **shadows** that
alias (a filename beats an alias), silently turning an already-resolved link into an **empty graph
node**. So never leave 0-byte notes lying around: triage each promptly — if the target already exists,
add the clicked name as an **alias** on the canonical note and **delete the stub**; create a real note
only when there is a genuine gap.

**Link-integrity lint.** `python docs/_lint.py` reports broken wikilinks, **GRAPH grey nodes**
(alias-only link targets the graph can't resolve), **empty files (= shadow
stubs)**, basename case-collisions, and **cross-file identity (alias/basename) collisions**. All five
should read **0** before committing.

**Linking.** Liberally cross-link with `[[Page Title]]`. A wiki page should link the
concepts/methods it touches and cite the `[[source notes]]` it draws from. Prefer linking
to a concept page over re-explaining the concept inline. Orphan pages (nothing links to
them) are a lint smell.

**Sourcing.** Every non-obvious claim on a wiki page traces back to a `sources/` note via a
wikilink. Wiki pages synthesize; they do not introduce facts that no source supports. If you
assert something beyond the sources, mark it `> [!note] Editorial:` so it's auditable.

**Contradictions.** When two sources disagree, do **not** silently pick one. Record both with
a callout:
```
> [!warning] Contradiction
> [[source-a]] claims X; [[source-b]] claims ¬X. Unresolved.
```
and add a line to `log.md`.
