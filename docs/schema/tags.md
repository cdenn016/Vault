---
type: schema
title: Schema: tags
---

Part of the vault schema; `CLAUDE.md` at the vault root routes here.

## Tags

### Tag taxonomy (research clusters)

Use `cluster/<name>` tags so the Obsidian graph and search group by research area:

- `cluster/vfe` — variational free energy, ELBO, variational EM, predictive coding, active inference
- `cluster/gauge-theory` — gauge equivariance, Lie groups, holonomy, irreps, BCH
- `cluster/info-geometry` — Fisher metric, natural gradient, α/Rényi divergences, dual connections
- `cluster/spd-geometry` — SPD manifold, affine-invariant metric, Riemannian optimization
- `cluster/attention` — attention mechanisms, precision-weighting, positional encodings
- `cluster/multi-agent` — the multi-agent model (MultiAgentELBO): multi-agent VFE, meta-agents, hierarchical emergence, ouroboros, RG flow, Hamiltonian dynamics
- `cluster/participatory` — participatory realism / "it from bit", quantum foundations (QBism, relational QM), holography, IIT / consciousness. **Subdivided** — add the finer tag *alongside* the parent (which still rolls up; existing `[[theme]]` links keep resolving):
  - `cluster/participatory/quantum-foundations` — *physics origin*: QM foundations & interpretation (QBism, relational QM, Wigner's-friend / observer-dependent-facts no-go theorems), holography & emergent spacetime / quantum gravity, physics-from-information (entropic dynamics, Fisher/Jaynes)
  - `cluster/participatory/philosophy-of-mind` — *philosophy origin*: philosophy of mind (the hard problem, panpsychism), philosophy of science & metaphysics (structural realism, the relativized a priori), it-from-bit metaphysics
  - `cluster/participatory/consciousness` — *neuroscience origin*: scientific theories of consciousness — IIT, global workspace, neural correlates, entropic brain
- `cluster/social-physics` — opinion dynamics, bounded confidence, sociophysics (DeGroot, Friedkin–Johnsen, Deffuant, Hegselmann–Krause, Galam). **Subdivided** — add the finer tag *alongside* the parent:
  - `cluster/social-physics/opinion-dynamics` — voter, bounded-confidence, kinetic / mean-field opinion models (Galam, Toscani, Deffuant, Hegselmann–Krause)
  - `cluster/social-physics/networks-and-contagion` — network structure, cascades & herding, complex contagion, echo chambers, influence maximization
  - `cluster/social-physics/evolutionary-and-cultural` — evolutionary game theory, cooperation, cultural evolution & social learning (Maynard-Smith, Nowak, Boyd–Richerson)
  - `cluster/social-physics/social-influence` — conformity & social influence (Asch, Festinger, French–Raven, Sherif, Cialdini), collective animal motion / flocking
- `cluster/methodology` — the wiki pattern itself, tooling

Add `status/stub`, `status/draft`, or `status/stable` to track maturity if useful.

### Project tags (graph coloring)

Every content note also carries a **project affiliation** tag so the Obsidian graph colors by
project (`.obsidian/graph.json` defines the color groups):

- `project/transformer` — belongs to the [[VFE Transformer Program]] (the `vfe3` language model in `VFE_3.0`)
- `project/multi-agent` — belongs to the Gauge-Theoretic Multi-Agent VFE Model (MultiAgentELBO)
- `project/social-physics` — opinion dynamics and sociophysics literature
- **multiple tags** = shared core theory used by more than one project (colored green in the graph)

Rule of thumb when ingesting: a note is `project/social-physics` if it carries a
`cluster/social-physics` tag (opinion dynamics, sociophysics, collective inference); it is
`project/multi-agent` if it carries `cluster/multi-agent` or `cluster/participatory`; a note used by
more than one project carries **all** the applicable project tags; otherwise it is `project/transformer`. Keep the
three project hub pages tagged with their own project only.

### Discipline tags (`field/*` facet)

Orthogonal to topic (`cluster/*`) and project (`project/*`), every **source note** carries one or
more `field/<discipline>` tags recording its **academic discipline(s) of origin** — the field where
the work natively lives / was published. This is a *faceted* axis: ≈65% of sources are
cross-disciplinary, so discipline is a **multi-valued tag, never a folder** (a sociophysics paper is
physics *and* sociology; it cannot live in one discipline folder without duplication or discarding a
field). The vocabulary is **closed — exactly ten slugs, no others, and no sub-fields**
(`field/physics/qft` is forbidden; finer structure lives in the discipline MOCs, never in new tags):

- `field/physics` — statistical mechanics, gauge theory / QFT, gravity & holography, quantum
  mechanics & foundations, thermodynamics, synchronization & nonlinear dynamics, sociophysics
- `field/mathematics` — differential / Riemannian geometry, matrix manifolds, Lie theory, PDE &
  kinetic theory, mean-field-games math, probability / random graphs, asymptotics, dynamical systems
- `field/cs-ml` — machine learning, deep learning, transformers / attention, neural networks,
  information bottleneck, algorithms, computational network science
- `field/statistics` — Bayesian inference, information theory, model selection (MDL / BIC),
  forecasting, estimation theory
- `field/neuroscience` — computational & cognitive neuroscience, predictive coding (brain),
  free-energy-as-brain-theory, neural correlates of consciousness
- `field/psychology` — social & cognitive psychology (conformity, dissonance, social influence,
  attitude change, cognitive bias)
- `field/sociology` — opinion dynamics as social science, social-network sociology, political
  polarization, diffusion of innovations, collective social behavior
- `field/economics` — game theory, herding / information cascades, increasing returns, social
  learning (econ), mean-field games (econ application)
- `field/biology` — evolutionary dynamics & evolutionary game theory, cultural evolution, collective
  animal behavior / flocking, ecology
- `field/philosophy` — philosophy of mind, philosophy of science, metaphysics, epistemology

**Rules.**
- Tag **source notes only** (`sources/`). Wiki synthesis pages are *not* `field/*`-tagged —
  discipline is a property of sources, surfaced for the wiki layer through the field MOCs.
- List **all** applicable fields, **field-of-origin first** (first-listed = native home — cheap,
  greppable, lossless; there is no separate "primary" key or property).
- Appending `field/*` to a source's `tags:` is the one sanctioned exception to source immutability,
  exactly as `project/*` is — never touch source prose.

**Discipline MOCs (`wiki/fields/`).** One Map-of-Content page per discipline — `[[Physics MOC]]`,
`[[Mathematics MOC]]`, … — plus a `[[Disciplines MOC]]` hub. Each MOC embeds an Obsidian **Bases**
view (a ```base code block) that auto-lists its field via `file.hasTag("field/<discipline>")`.
**Bases is the enabled core plugin; do not use Dataview (it is not installed).** The three facets
compose by tag search — e.g. `tag:#field/physics tag:#cluster/info-geometry` finds the information-
geometry sources of physics origin. MOC pages are `type: moc`.
