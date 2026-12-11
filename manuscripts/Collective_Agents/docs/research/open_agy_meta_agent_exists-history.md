# History and derivations for open_agy_meta_agent_exists

This file holds material moved verbatim out of `open_agy_meta_agent_exists.md` on 2026-12-11 to keep the record within its size budget.

## Failed route R11 (full original text of its `Reopen if` field, moved from `## Failed routes`, `### R11: Pure-collider pair`)

- Reopen if: the author rules that an inapplicable partner randomization imposes no requirement, that $\Omega_{\mathrm{int}}$ is only reported (O2(m)), and that the fixed within-firm couplings are not a declared interaction graph (O2(c)). The first ruling is already written in `def:agy-nulls` (`05_agency.tex:333`): a null whose intervention leaves the model unchanged "imposes no requirement", while `def:agy-meta-agent` names $N_{\mathrm{pr}}$ apart from "every applicable null". Under all three readings the round-3 investigator computed the grade $(2.29,0.02,0.01,\text{inapplicable},0.50)$ with a ±1% box (`open_agy_meta_agent_exists-checks/round3_performative-strict/check7_out.txt`, `open_agy_meta_agent_exists-checks/round3_performative-strict/check9b_out.txt`): $r(\text{pair})=2.574$ against the mean-coupling baseline 2.049, $N_{\mathrm{eff}}$ and $N_{\mathrm{hab}}$ at $r=1$, $d_M=0$, index 0.515 under rule D2, every other null inapplicable. The investigator called it a definitional loophole, since the two members never interact; the attack disputed only the $N_{\mathrm{pr}}$ reading and did not recompute it.

## Older log lines (moved verbatim from `## Log`; the record keeps the five most recent)

- 2026-11-21: opened from the user's request to research and investigate the meta-agent existence problem, after `ex:met-two-firms` was found non-diffusive. Next action: parallel construction (epistemic, performative), obstruction theory and literature, then a clause-compliance attack on each construction.
- 2026-11-21: round 1 done (six agents; raw reports in `open_agy_meta_agent_exists-reports.md`). C1 proved; C2 computed in an episode-clock model after the attack's single-$\gamma$ repair; C3 refuted as stated and replaced by C3a to C3c; C4 to C10 added. Existence is computed only under declarations that leave the time-invariant framework (C2) or depend on how $N_{\mathrm{eff}}$ is typed (C9). Next action: O1, the epistemic construction in the time-invariant framework.
- 2026-11-21: round 2 done (constructor and an independent-code attack; reports appended to `open_agy_meta_agent_exists-reports.md`, scripts in `open_agy_meta_agent_exists-checks/round2_*`). C11 computed in the time-invariant framework under five named readings; C12 proved (chain rule, coordinator check with negative control). Under the strictest readings the problem stays open (O5). Next action: the author's reading decisions O2(a), O2(e), O2(f); then O5 or a fresh-context check (O3).
- 2026-11-22: round 3 done (eight investigators, each followed by an independent-code attack, and a synthesizer; reports appended to `open_agy_meta_agent_exists-reports.md`, synthesis in `open_agy_meta_agent_exists-round3-synthesis.md`, scripts in `open_agy_meta_agent_exists-checks/round3_*`). C13 to C19 added; C3a, C3b, C3c, C4, C5 and C12 repaired and raised to fresh-context review; O5 and O6 discharged. Existence is computed by C15 under every combination of O2(a), O2(e), O2(f) and either clause (c) baseline, conditional on O2(g), O2(h), O2(i), O2(m), O2(n). On rereading the manuscript, the lead agent finds (h) and (i) supported by the text (with `ext2_rfm.tex:139` contradicting `def:agy-group-model` on (i)), (m) settled as report-only by `def:agy-meta-agent`, and (g) undecided; the pure-collider pair of R11 passes the literal text only if its fixed couplings are not declared as an interaction graph. Next action: the author's ruling on O2(g) and on whether to require member interaction; then O13 and O7 to O9.

## Evidence of C1 (moved 2026-12-11)

- Evidence: Sherman-Morrison, derived independently by three contexts (obstruction theory Theorem C1, performative route Lemma E via the commutant of the permutation representation, literature D1); coordinator check $r=3.000000000000$ at $\alpha=1,\beta=0.5,n=4$ with negative control $\beta=-0.1$ non-diffusive; `open_agy_meta_agent_exists-checks/obstruction-theory/c1_factor.py`. The sign part is classical: positive one-factor models have complete M-matrix precisions (Wermuth and Marchetti 2014, Lemma 1).

## Evidence of C2 (moved 2026-12-11)

- Evidence: construction run (`open_agy_meta_agent_exists-reports.md`, section construct-epistemic) and an independent attack with its own code (section attack: construct-epistemic, attack 6): $r(A)=32.329$; mechanism baseline 7.653, mean-coupling baseline 27.853; other regions at most 2.774; $N_{\mathrm{hab}}$ 4.352, annealed $N_{\mathrm{pr}}$ 4.308, $p=1/(n_{\mathrm{null}}+1)$; $\alpha_{\mathrm I}=0.0151$ (variance read from the blanket path), 0.0130 (constant variance); agency index at least 0.9999995; Markov defect zero (degenerate, world renewed); $N_{\mathrm{ex}}$ inapplicable because receivers already fuse raw data exactly; deletion and freezing nulls diagonal. Holds on a ±5% box at 59/81 (mean coupling) and 70/81 (mechanism) points and on an open neighborhood of the center by continuity. Scripts: `open_agy_meta_agent_exists-checks/epistemic_niche/run_main.py`, `open_agy_meta_agent_exists-checks/epistemic_niche/main_out.txt`, `open_agy_meta_agent_exists-checks/epistemic_niche/nulls_out.txt`, `open_agy_meta_agent_exists-checks/epistemic_niche/robust_out.txt`; the attack's `open_agy_meta_agent_exists-checks/falsify_epistemic/fx.py`, `open_agy_meta_agent_exists-checks/falsify_epistemic/check_F_out.txt` (single-$\gamma$ repair) and the other `check_*` files in that folder.

## Evidence of C3 (moved 2026-12-11)

- Evidence: counterexample E2 (performative route, recomputed by the attack): loadings of one sign, no channel, overshooting acts $\varphi=(-0.30,0.74)$, all cross entries $-0.956$, $\Pi^c$ diffusive; 13 of 2531 random draws with nonnegative dynamics have an acting cross pair with $\Pi^c_{ij}\le0$ (obstruction theory). The corrected forms are C3a to C3c. Scripts: `open_agy_meta_agent_exists-checks/performative/check3_sign_rule.py`, `open_agy_meta_agent_exists-checks/performative/check3_out.txt`, `open_agy_meta_agent_exists-checks/obstruction-theory/collider_conj_output.txt`.

## Evidence of C3a (moved 2026-12-11)

- Evidence: obstruction theory, Theorem C3 with Lemmas C3-a (path precision gains $B^\top Q_w^{-1}B$) and C3-b (one-time identity $\Pi^c=\Pi_0+B^\top Q_w^{-1}B+I_{\mathrm{other}}$, $I_{\mathrm{other}}\succeq0$); spectral integral matches the steady-state smoother to $2\times10^{-14}$; reproduces `ex:agy-collider` (1.391e-3 nats); proof check `open_agy_meta_agent_exists-checks/round3_proofcheck-o3/c3a_collider_out.txt`.

## Evidence of C3b (moved 2026-12-11)

- Evidence: performative route, Proposition S and its corollary; 11 computed instances; the attack re-derived the sign argument; proof check `open_agy_meta_agent_exists-checks/round3_proofcheck-o3/c3b_noise_formula_out.txt`.

## Evidence of C3c (moved 2026-12-11)

- Evidence: obstruction theory, Theorem C3-pair; 300 draws rank one to $3\times10^{-14}$; proof check `open_agy_meta_agent_exists-checks/round3_proofcheck-o3/c3c_listener_one_group_out.txt`.

## Evidence of C4 (moved 2026-12-11)

- Evidence: obstruction theory, Lemma Z (Neumann series and Schur complements); 300 diffusive draws without violation, random positive covariances violate the third property in 276/300; proof check `open_agy_meta_agent_exists-checks/round3_proofcheck-o3/c4_lemma_z_out.txt` (300 Z-matrices with a negative row sum, no violation).

## Evidence of C5 (moved 2026-12-11)

- Evidence: obstruction theory, Theorem F and Corollary F-share; counterexamples CE1 to CE4 with $G\ge0$; proof check `open_agy_meta_agent_exists-checks/round3_proofcheck-o3/c5_factor_out.txt`.

## Evidence of C6 (moved 2026-12-11)

- Evidence: obstruction theory, Propositions S, S-char, S-dyn; a one-firm lazy-ring analogue gives $\Pi^c_{13}=138.6$ against a kernel term of 150.8.

## Evidence of C7 (moved 2026-12-11)

- Evidence: performative route, Proposition P; windowed conditioning matches to $2.7\times10^{-15}$ (`open_agy_meta_agent_exists-checks/performative/check1_out.txt`); the attack re-derived steps 1-5 and recomputed $r(A)=24.49892604$ with its own code (`open_agy_meta_agent_exists-checks/attack-performative/a1_reconstruct_and_nex.py`).

## Evidence of C8 (moved 2026-12-11)

- Evidence: performative route, Proposition N; the attack re-derived the inequalities by hand.

## Evidence of C9 (moved 2026-12-11)

- Evidence: performative route and its attack: $N_{\mathrm{ex}}$ is applicable (members ignore the message content of the acts) and survived with $r_{\mathrm{ex}}=6756.48$; agency 0.966 with $\gamma_C\in[0,\infty)$, 0.039 with the declared $\gamma_C\in[0,6]$; annealed $N_{\mathrm{hab}}$ 4.37 and $N_{\mathrm{pr}}$ 3.67 below the baseline 5.075; with the literal one-round latency of `def:fw-system` the window is $(3.054,6.169]$ with both nulls below its lower edge (attack A8, numerical). Fails at $g\ge0.10$. Scripts: `open_agy_meta_agent_exists-checks/performative/check5_out.txt`, `open_agy_meta_agent_exists-checks/performative/check8_out.txt`, `open_agy_meta_agent_exists-checks/performative/check12_out.txt`, `open_agy_meta_agent_exists-checks/performative/check13_out.txt`; attack `open_agy_meta_agent_exists-checks/attack-performative/a4_out.txt`, `open_agy_meta_agent_exists-checks/attack-performative/a6_out.txt`, `open_agy_meta_agent_exists-checks/attack-performative/a8_out.txt`.

## Evidence of C10 (moved 2026-12-11)

- Evidence: obstruction theory, Part 4; all 247 regions enumerated for I1.

## Evidence of C11 (moved 2026-12-11)

- Evidence: constructor: $r(A)=4.4319\pm0.0075$ (real-time protocol) and $4.3912\pm0.0044$ ((P4) protocol); mechanism baseline $2.9417\pm0.0072$; other regions at most 1.924; $N_{\mathrm{hab}}$ 1.741, $N_{\mathrm{pr}}$ 1.886, $N_{\mathrm{lp}}$ 1.050, $N_{\mathrm{fr}}$ diagonal; $N_{\mathrm{ex}}$ inapplicable; agency $1-10^{-10}$ at the symmetric decision state under (P4), departure from habits 0.124 nats, not a product law; Markov defect of the scalar average at most $1.38\times10^{-2}$ on the worst explored path and $10^{-4}$ in the stationary state; inference 0.0810 (best constant encoding). Full grade on a ±1% box at 17/17 points, differ clause on a ±5% box at 17/17. Scripts: `open_agy_meta_agent_exists-checks/round2_epistemic_persistent/run_main.py`, `open_agy_meta_agent_exists-checks/round2_epistemic_persistent/main_out.txt`, `open_agy_meta_agent_exists-checks/round2_epistemic_persistent/nulls_out.txt`, `open_agy_meta_agent_exists-checks/round2_epistemic_persistent/agency_out.txt`, `open_agy_meta_agent_exists-checks/round2_epistemic_persistent/box_hw0.01_summary.txt`; attack `open_agy_meta_agent_exists-checks/round2_attack_persistent/run2_out.txt`, `open_agy_meta_agent_exists-checks/round2_attack_persistent/run3_out.txt`, `open_agy_meta_agent_exists-checks/round2_attack_persistent/run9_out.txt`.

## Evidence of C12 (moved 2026-12-11)

- Evidence: every model of the class factorizes as $\mathbb P_g=E^a\otimes\mathbb P^s_g$, so by the chain rule $\KL(\mathbb P\Vert\mathbb P_g)\ge\KL_a$ while $\KL(\mathbb P\Vert E)=\KL_a+\KL_{s\mid a}$. Coordinator check over 300 random laws: no violation, maximum of index minus bound $-4.8\times10^{-7}$; negative control with attention tilts allowed exceeds the bound in 24/300. In I*, uniform attention habits give $\KL_a=16.63$ nats against $\KL_{s\mid a}\approx0.14$, index 0.008; habits concentrated enough for index 0.9 make $N_{\mathrm{hab}}$ select niche A (`open_agy_meta_agent_exists-checks/round2_attack_persistent/run7_out.txt`).

## Evidence of C13 (moved 2026-12-11)

- Evidence: $r(A)=8.4207\pm0.0031$; mechanism medium 6.006, mean coupling 7.361; other regions at most 2.30; $N_{\mathrm{hab}}$ 2.383; annealed $N_{\mathrm{pr}}$ 2.844 with test maximum 3.230 over 999 draws, $p=0.001$; $N_{\mathrm{lp}}$ and $N_{\mathrm{fr}}$ diagonal (proved); inference 0.0594; exact Markov defect at most 0.0162 on every pattern searched; index 0.0748 (full), 0.9979 (sensors). Files: `open_agy_meta_agent_exists-checks/round3_strict-construction/lib3.py`, `open_agy_meta_agent_exists-checks/round3_strict-construction/d1_frozen_out.txt`, `open_agy_meta_agent_exists-checks/round3_strict-construction/d6_frozen_out.txt`; attack `open_agy_meta_agent_exists-checks/round3_attack-strict-construction/a5_out.txt`, `open_agy_meta_agent_exists-checks/round3_attack-strict-construction/a6_out.txt`.

## Evidence of C14 (moved 2026-12-11)

- Evidence: $r(A)=4.345220$, mechanism medium 2.493156, mean coupling 3.230; $N_{\mathrm{hab}}$ 1.346, $N_{\mathrm{pr}}$ 1.761, $p=0.001$; Markov defect $4.4\times10^{-5}$; inference 0.0187; $\KL_a=2\ln4$, $\KL_{s\mid a}=16\ln2$; ±5% box 17/17. Files: `open_agy_meta_agent_exists-checks/round3_agency-frontier/d1_contrast_out.txt`, `open_agy_meta_agent_exists-checks/round3_agency-frontier/d1_npr_test_out.txt`, `open_agy_meta_agent_exists-checks/round3_agency-frontier/d1_agency_out.txt`; attack `open_agy_meta_agent_exists-checks/round3_attack-agency-frontier/a4_out.txt`, `open_agy_meta_agent_exists-checks/round3_attack-agency-frontier/a5_out.txt`.

## Evidence of C15 (moved 2026-12-11)

- Evidence: closed form (Proposition A, re-derived by the attack) $r(A)=1-c/\sigma+n\beta'/\alpha$, $\beta'=\beta-c^2/\sigma$, giving 5.384864; the best other region, $A\cup\{S\}$, has 2.326; mean coupling 3.8167, mechanism media at most 3.9301; $N_{\mathrm{hab}}$ 1.456; $N_{\mathrm{pr}}$ 1.541 with $p=0.002$; $N_{\mathrm{lp}}$, $N_{\mathrm{rn}}$, $N_{\mathrm{fr}}$ diagonal and $N_{\mathrm{eff}}$, $N_{\mathrm{inf}}$, $N_{\mathrm{ex}}$ inapplicable (proved); inference 0.02509; Markov defect 0.025717 (noise-only stationary initial law), 0.037477 (deterministic start), 0.070909 (members' stationary law); index $1-O(10^{-13})$; all 128 corners of a ±5% $2^7$ design pass every exactly computed clause. Files: `open_agy_meta_agent_exists-checks/round3_audience/aud.py`, `open_agy_meta_agent_exists-checks/round3_audience/check1_out.txt`, `open_agy_meta_agent_exists-checks/round3_audience/check9_test_out.txt`; attack `open_agy_meta_agent_exists-checks/round3_attack-audience/a1_out.txt`.

## Evidence of C16 (moved 2026-12-11)

- Evidence: two-niche audience variant, index 0.0000 (`open_agy_meta_agent_exists-checks/round3_audience/check12_out.txt`); D1 with outsider variance at least 0.5, index 0 (`open_agy_meta_agent_exists-checks/round3_attack-agency-frontier/a4_out.txt`).

## Evidence of C17 (moved 2026-12-11)

- Evidence: `open_agy_meta_agent_exists-checks/round3_performative-strict/check9_out.txt`; attack `open_agy_meta_agent_exists-checks/round3_attack-performative-strict/a6_out.txt` (no violation in 445 diffusive draws with $n=3,4$; the $n=2$ mixed-sign control detects gains up to 16.8 times; Lemma M holds on C18). The case $n=2$ with same-sign unequal loadings lies outside the theorem (0 gains in 280 and 228 diffusive draws, conjecture).

## Evidence of C17a (moved 2026-12-11)

- Evidence: the checker's supplied steps (uniqueness of the stationary solution of the stable closed loop driven by $(\tilde y,\beta)$; D1 by Sherman-Morrison on $D^{-1}+\gamma\Lambda\mu\mu^\top$); Lemma M agrees with direct conditioning to $5.3\times10^{-15}$ (full model) and $8.9\times10^{-16}$ (null) on a finite window; dropping $\beta$ from the conditioning changes $\Sigma^c$ by 0.63; a unit-root world stabilized by acts satisfies Setting G and leaves $N_{\mathrm{eff}}$ without a stationary law; the weight formulas match finite differences to $4.5\times10^{-11}$ (D2) and $9.8\times10^{-7}$ (D1). Files: `open_agy_meta_agent_exists-checks/round4_proofcheck-c17/lemma_m_check_output.txt`, `open_agy_meta_agent_exists-checks/round4_proofcheck-c17/prop_e_check_output.txt`.

## Evidence of C17b (moved 2026-12-11)

- Evidence: under (O2') $\Cov(z_{C,t},\xi_{C,s})=I\otimes(h_0-h_1)+\one\one^\top\otimes h_1$, so the noise identity holds; random test with $n=3$, $d=2$, $\dim W=1$ over 300 draws: eigenvector error at most $5.7\times10^{-14}$, 226 draws with both precisions diffusive, largest relative excess of $\xi_{\mathrm{in}}$ over $\xi^{\mathrm{eff}}_{\mathrm{in}}$ $1.0\times10^{-11}$, no $\xi_{\mathrm{out}}$ violation. Files: `open_agy_meta_agent_exists-checks/round4_proofcheck-c17/thm_o_strengthened_random_output.txt`, `open_agy_meta_agent_exists-checks/round4_proofcheck-c17/thm_o_prop_d_examples_output.txt`.

## Evidence of C17c (moved 2026-12-11)

- Evidence: the swap invariance gives $\Cov((Sz_0)_i-(Sz_0)_j,\tilde y_s)=0$ for every $s$, hence $m_i=m_j$ and $k_i=k_j$ for every factor, and $\Sigma^c_{ij}=0-k_ik_j^\top$ by C17a.

## Evidence of C18 (moved 2026-12-11)

- Evidence: $r(\text{pair})=4.3336$, baseline 3.2224; $N_{\mathrm{eff}}=N_{\mathrm{hab}}$ 1.809; $N_{\mathrm{lp}}$, $N_{\mathrm{rn}}$, $N_{\mathrm{fr}}$ at most 1.852 under every convention computed; annealed $N_{\mathrm{pr}}$ 2.049, test maximum 2.539 over 999 draws, $p=0.001$; Markov defect at most $1.5\times10^{-4}$; inference 0.0317. Files: `open_agy_meta_agent_exists-checks/round3_performative-strict/lgx2.py`, `open_agy_meta_agent_exists-checks/round3_performative-strict/check14_out.txt`, `open_agy_meta_agent_exists-checks/round3_performative-strict/check16_out.txt`; attack `open_agy_meta_agent_exists-checks/round3_attack-performative-strict/a1_out.txt`, `open_agy_meta_agent_exists-checks/round3_attack-performative-strict/a7_out.txt`.

## Evidence of C19 (moved 2026-12-11)

- Evidence: Doeblin minorization on the finite policy component; Riccati contraction with derivative at most $(F/(1+Q'/R))^2=0.7346$; rank-one closed loop with factor at most 0.857; that $\theta^\ast$ lies inside these sets is numerical (smallest margin 77 standard errors). Files: `open_agy_meta_agent_exists-checks/round3_continuity/check_b_out.txt`, `open_agy_meta_agent_exists-checks/round3_continuity/check_c3_out.txt`.

## Evidence of C20 (moved 2026-12-11)

- Evidence: the all-source pattern reproduces $r(A)=5.384864$ and the round-3 count 54/256; negative control $R_c\times100$ gives 1.0746; conditioning on the source's sensing noise gives a diagonal member covariance. Files: `open_agy_meta_agent_exists-checks/round4_drawn-once/fixedlib.py`, `open_agy_meta_agent_exists-checks/round4_drawn-once/d1_enumerate.py`, `open_agy_meta_agent_exists-checks/round4_drawn-once/d1_out.txt`, `open_agy_meta_agent_exists-checks/round4_drawn-once/d2_partition.py`, `open_agy_meta_agent_exists-checks/round4_drawn-once/d2_out.txt`.

## Literature

| Claim | Source | Locator | Read depth | Date read | Verdict |
| --- | --- | --- | --- | --- | --- |
| Gaussian MTP2 iff the precision is an M-matrix | Karlin and Rinott, Linear Algebra Appl. 52-53 (1983), doi:10.1016/0024-3795(83)80027-5 | abstract | abstract | 2026-11-21 | supports C1, C4 (sign part) |
| MTP2 closed under conditioning and marginalization; independence model upward-stable | Fallat, Lauritzen, Sadeghi, Uhler, Wermuth, Zwiernik, Ann. Statist. (2017), doi:10.1214/16-AOS1478 | Prop. 3.4, Thm 5.3, Sec. 4.1 | full text (arXiv v2) | 2026-11-21 | structural form of C3a |
| Positive one-factor model has a complete M-matrix precision | Wermuth and Marchetti, Electron. J. Statist. 8 (2014), doi:10.1214/14-EJS884 | Lemma 1, eq. (6) | pages 1-8 | 2026-11-21 | prior art for the sign part of C1 |
| Signed MTP2 iff every cycle is balanced | Lauritzen, Uhler, Zwiernik, Ann. Statist. 47 (2019), doi:10.1214/17-AOS1668 | Thm 5.2, p. 22 | pages 1-8, 19-28 | 2026-11-21 | no sign gauge rescues `ex:met-two-firms` (D2) |
| Schur complements of M-matrices are M-matrices | Carlson and Markham, Czech. Math. J. 29 (1979) | Sec. 2, Thm 1 | full text | 2026-11-21 | supports C4 |
| Kron reduction preserves loopy Laplacians | Dörfler and Bullo, IEEE TCAS-I 60 (2013), doi:10.1109/TCSI.2012.2215780 | Lemma 2.1 (arXiv) | pages 1-6 | 2026-11-21 | prior art for `lem:col-kron` |
| Conditioning on a common child induces covariance $-ab$ | Chen and Pearl, UCLA TR R-432 (2014) | Fig. 6a discussion | partial | 2026-11-21 | static sign of C3 |
| Common effects give edges of unexpected sign | Epskamp, Waldorp, Mõttus, Borsboom, Multivariate Behav. Res. 53 (2018), doi:10.1080/00273171.2018.1454823 | note on common effects | partial | 2026-11-21 | static sign of C3 |
| Conditional mutual-information utilities form an exact potential game | Choi and Lee, IEEE Trans. Control Syst. Technol. (2015), doi:10.1109/TCST.2015.2403475 | Lemma 1 | Secs. II-A, IV-A | 2026-11-21 | prior art for the epistemic part of `thm:agy-agency`(d), not cited in the manuscript |
| Blanket existence as the criterion of collective agency | Kirchhoff, Parr, Palacios, Friston, Kiverstein, J. R. Soc. Interface 15 (2018), doi:10.1098/rsif.2017.0792 | Secs. 3-5 | full text | 2026-11-21 | prior art; weaker criterion |
| Group agency as a non-trivial agent in a causal abstraction | Jørgensen, Weichwald, Hammond, CLeaR 2026, arXiv:2605.00248 | Defs. 11-12, Prop. 16 | Secs. 1-4.2 | 2026-11-21 | closest graded, class-restricted test |
| Information choices inherit the complementarity of actions | Hellwig and Veldkamp, Rev. Econ. Stud. 76 (2009), doi:10.1111/j.1467-937X.2008.00515.x | Prop. 1 | abstract and Prop. 1 | 2026-11-21 | prior art for the remark after `prop:agy-performative-sign` |
| The index's numerator equals maximum entropy goal-directedness | MacDermott, Fox, Belardinelli, Everitt, NeurIPS 2024, arXiv:2412.04758 | Def. 3.2, Props. 3.2-3.3, Sec. 7 | pages 1-10 | 2026-11-21 | closest prior art, uncited; MEG ignores irrelevant decisions, while the normalized index dilutes (C12) |
| KL fraction explained, nondecreasing in regressors | Cameron and Windmeijer, J. Econometrics 77 (1997), doi:10.1016/S0304-4076(96)01818-0 | eq. (5), Props. 1-2 | preprint, parts | 2026-11-21 | precedent for the index's form |
| Rescaling by the attainable maximum | Nagelkerke, Biometrika 78 (1991), doi:10.1093/biomet/78.3.691 | eq. (3) | full text | 2026-11-21 | precedent for correcting C12's dilution |
| Gibbs law of asynchronous logit revision | Blume, Games Econ. Behav. 5 (1993), doi:10.1006/game.1993.1023 | Sec. 6.1, pp. 408-409 | page images | 2026-11-21 | primary locator for `05_agency.tex:208`; supports O2(f) |
| The Gibbs form is specific to the revision protocol | Alós-Ferrer and Netzer, Games Econ. Behav. 68 (2010), doi:10.1016/j.geb.2009.08.004 | Prop. 1, Thms 1-2 | working paper, parts | 2026-11-21 | other protocols give only stochastic stability |
| State-based games | Liu, Wang, Cheng, arXiv:1608.00192 | Defs. 18-20, Thm 21 | parts | 2026-11-21 | no group-posterior law under real-time deliberation |
| The group agent's blanket is its members' sensory and active states | Waade et al., Entropy 27 (2025), doi:10.3390/e27020143 | Sec. 2.3 | pages 5-10 | 2026-11-21 | supports O2(e) |
| The collective decision is the actor's action, with the critic marginalized | Jørgensen, Weichwald, Hammond, CLeaR 2026, arXiv:2605.00248 | Sec. 4.3, Prop. 17 | Sec. 4.3 | 2026-11-21 | supports O2(e) |
| The output map is the action | Biehl and Virgo, IWAI 2022, arXiv:2209.01619 | Defs. 2-3, 5 | pages 1-8 | 2026-11-21 | supports O2(e) |
| Behavior is action on the environment; conditioning on interventions | Bertschinger, Olbrich, Ay, Jost, BioSystems 91 (2008), doi:10.1016/j.biosystems.2007.05.018 | Sec. 2, eqs. (7), (9), (15) | parts | 2026-11-21 | supports O2(e); precedent for conditioning $\Omega_{\mathrm{int}}$ on the shared drive; in the bibliography but uncited |
| Attentional policies are covert actions | Sandved-Smith et al., Neurosci. Conscious. (2021), doi:10.1093/nc/niab018 | Fig. 4 | parts | 2026-11-21 | against O2(e) at the member level |
| Epistemic actions modify the world to change input | Kirsh and Maglio, Cogn. Sci. 18 (1994), doi:10.1207/s15516709cog1804_1 | pp. 513-515 | parts | 2026-11-21 | against O2(a1), interpretive |
| A null removes one mechanism | Gotelli and Graves, Null Models in Ecology (1996) | pp. 3-4 | secondary | 2026-11-21 | supports O2(a2); secondary, not read in the primary |
| Segregation over any partition among identical Bayesian listeners | Sethi and Yildiz, Econometrica 84 (2016), doi:10.3982/ECTA13320 | Prop. 2(c) | parts | 2026-11-21 | a route to partitions that $N_{\mathrm w}$ does not predict |
| Random-coefficient Riccati contraction | Bougerol, SIAM J. Control Optim. 31 (1993), doi:10.1137/0331041 | Thms 1.7, 2.4, 2.6 | pages 942-953 | 2026-11-21 | not applicable to I* (R14) |
| Iterated function systems with place-dependent probabilities | Barnsley, Demko, Elton, Geronimo, Ann. Inst. H. Poincaré Probab. Statist. 24 (1988) | Thm 2.1 | abstract and statement | 2026-11-21 | covers the fast protocol, not real time; no continuity in parameters |

## Searches

| Query | Tool | Date | Not searched |
| --- | --- | --- | --- |
| Gaussian MTP2, M-matrix precision, closure under conditioning | Exa web search, scholar read_paper | 2026-11-21 | Karlin and Rinott 1980 full text, Crabtree 1966 |
| Gaussian explaining away, collider sign | Exa web search | 2026-11-21 | Berkson 1946, Pearl 1988, Wellman and Henrion 1993 |
| collective agency, blanket of blankets, active inference 2018-2026 | Exa web search and fetch, scholar | 2026-11-21 | Heins 2026 Appendix C, Bertschinger and Pfante on informational closure |
| group agency criteria (List and Pettit, Pettit 2014) | Exa web search | 2026-11-21 | body of List and Pettit 2011 |
| mutual-information sensor potential games, wonderful-life utility | Exa web search | 2026-11-21 | Marschak and Radner team theory |
| goal-directedness measures, KL fraction explained, logit revision and Gibbs laws, group agents' blankets, attention as covert action, null-model design, Riccati contraction with random coefficients | Exa research agent (ultra, 67 leads; credits then exhausted), scholar search and read_paper | 2026-11-21 | Gotelli and Graves 1996 in the primary, Constant et al. 2018 full text, Heins 2026 Appendix C |
