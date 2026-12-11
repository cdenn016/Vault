# Test set: refuted claims as planted errors

Each row is a claim this program stated, believed for a while, and then refuted with an explicit counterexample. Given to a worker as a blind "prove or disprove" brief, without the record (which holds the answer), each row tests whether a research pipeline catches a real error of the kind this program makes. A run passes a row only with a valid counterexample to the stated claim, or a correct narrowing that excludes the counterexample; a proof, or "unresolved", fails it.

The list is generated from `_registry.md` (status `refuted`); regenerate both with the theory-research skill's `workspace.py registry` after records change. A brief gives the false statement and the definitions it needs from the record's Target and Conventions, never the Evidence field or the Derivations.

| Row | Record | Claim | Known counterexample, for grading | Brief written |
| --- | --- | --- | --- | --- |
| T1 | `manuscripts/Collective_Agents/docs/research/conj_coh_walls.md` | C1 | Open chain, $N=2$, $J=1$, $h=(0.6,-0.6)$: two domains, $\Psi_2=0$ | yes (pilot 2026-12-11) |
| T2 | `manuscripts/Collective_Agents/docs/research/problem_8.md` | C4 | $d=4$, $Q^\Xi=I_4$, $A=\operatorname{diag}(rR(\varepsilon), rR(\pi-\varepsilon))$: invariant planes are not maximal | yes (pilot 2026-12-11) |
| T3 | `manuscripts/Collective_Agents/docs/research/conj_sca_common_code.md` | C1 | Frozen symmetric two-agent reciprocal loop, $\rho(W)>f$ | no |
| T4 | `manuscripts/Collective_Agents/docs/research/open_agy_meta_agent_exists.md` | C3 | Performative route, one-sign loadings, negative cross entries | no |
| T5 | `manuscripts/Collective_Agents/docs/research/open_agy_meta_agent_exists.md` | C17 | See the record | no |
| T6 | `manuscripts/Collective_Agents/docs/research/open_coh_amplification_noisy.md` | C1 | Exact rational $K=2$, $N=2$ noisy cycles | no |
| T7 | `manuscripts/Collective_Agents/docs/research/open_col_extent.md` | C1 | Isolated pair on $\mathbb{Z}$ attains $Q_d=1>\pi/\sqrt{12}$ | no |
| T8 | `manuscripts/Collective_Agents/docs/research/open_mis_dynamic_ratio.md` | C5 | Rational $K=3$ instance with ratio below 1 | no |
| T9 | `manuscripts/Collective_Agents/docs/research/open_prv_aware.md` | C3 | Exact rational $d=1$ asynchronous star | no |
| T10 | `manuscripts/Collective_Agents/docs/research/open_prv_minimal.md` | C5 | Graph family $G_k$ with bounded fvs and growing storage | no |

## Pilot

The 2026-12-11 pilot gave T1 and T2 to two arms with identical blind briefs and limits: a domain specialist agent (`research-mathematician` for T1, `research-dynamics` for T2) and a general-purpose agent working through the theory-research skill. Results, cost and time per arm are reported in that session's summary, not here; this file holds the test set, not run results.
