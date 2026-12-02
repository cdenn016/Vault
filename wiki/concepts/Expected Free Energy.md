---
type: concept
title: "Expected Free Energy"
aliases:
  - EFE
  - "Expected free energy"
  - "Expected free-energy functional"
  - "G(pi)"
tags:
  - cluster/vfe
  - cluster/multi-agent
  - project/multi-agent
  - project/transformer
status: draft
created: 2026-06-21
updated: 2026-12-02
---

# Expected Free Energy

**Expected free energy** (EFE), written $G(\pi)$, is a policy-selection functional defined over
predicted future outcomes, hidden states, and preferences. Whereas [[Variational free energy]]
(VFE) scores a recognition law against outcomes already observed, EFE scores a candidate
**policy** $\pi$ under a specified predictive generative model. In common [[Active inference]]
formulations, EFE admits epistemic and pragmatic terms that favor both information gain and
preferred outcomes. This construction is not simply ordinary VFE evaluated at a future time: its
exploratory term depends on how future predictions, preferences, and approximate posteriors enter
the objective
([[friston-2017-active-inference-process-theory]], [[friston-2016-active-inference-learning]],
[[smith-2022-active-inference-tutorial]], [[millidge-2021-whence-expected-free-energy]]).

## Definition

Active inference is formulated on a generative model — typically a partially observable Markov
decision process (POMDP) — over outcomes $o$, hidden states $s$, and policies $\pi$, with a
likelihood $p(o\mid s)$, policy-conditioned transitions $p(s_\tau \mid s_{\tau-1}, \pi)$, and a
vector of **prior preferences** $p(o\mid C)$ encoding which outcomes the agent treats as
*a priori* probable, i.e. desirable ([[smith-2022-active-inference-tutorial]]). Variational free
energy for past/present outcomes is the expected log-ratio of approximate posterior to generative
model,

$$
F = \mathbb{E}_{q(s)}\!\left[\ln q(s) - \ln p(o, s)\right],
$$

an upper bound on surprisal $-\ln p(o)$ whose unconstrained minimum is the true posterior
$p(s\mid o)$; a restricted family reaches its best available KL projection instead
([[smith-2022-active-inference-tutorial]]; see [[Variational free energy]]). Because
future outcomes are not yet known, they are random variables under the agent's predictions
$q(o_\tau \mid \pi)$. One commonly used EFE convention for policy $\pi$ at future time $\tau$ is

$$
G(\pi) = \mathbb{E}_{q(o_\tau, s_\tau \mid \pi)}\!\left[\ln q(s_\tau \mid \pi) - \ln p(o_\tau, s_\tau \mid \pi)\right],
$$

where a preference-biased generative law places $p(o\mid C)$ in the future model. That substitution
is a modeling choice, not a consequence of time-indexing present VFE alone
([[friston-2017-active-inference-process-theory]],
[[millidge-2021-whence-expected-free-energy]]).

## The epistemic + pragmatic decomposition

Under conventional factorization and posterior-identification assumptions, $G(\pi)$ admits two
familiar rearrangements. Their equivalence is conditional on those definitions and approximations,
not an assumption-free identity shared by every quantity called EFE.

**Epistemic + pragmatic value.** Grouping terms so that the preference distribution $p(o\mid C)$ is
isolated gives

$$
G(\pi) \;=\; \underbrace{-\,\mathbb{E}_{q(o\mid\pi)}\big[\ln p(o\mid C)\big]}_{\text{pragmatic (extrinsic) value}}
\;-\; \underbrace{\mathbb{E}_{q}\big[\,D_{\mathrm{KL}}[\,q(s\mid o,\pi)\,\|\,q(s\mid\pi)\,]\,\big]}_{\text{epistemic (intrinsic) value}}.
$$

The **pragmatic** (extrinsic, goal-directed) term rewards policies whose expected outcomes match the
agent's preferences $C$ — this is the active-inference analogue of utility or reward. The
**epistemic** (intrinsic, exploratory) term is the *expected information gain* about hidden states:
the KL divergence between the posterior over states *after* a predicted observation and the posterior
*before* it, i.e. the **Bayesian surprise** an outcome is expected to deliver. Equivalently this
epistemic term is the mutual information $I[s;o\mid\pi]$ between states and outcomes under the policy
([[friston-2016-active-inference-learning]], [[friston-2017-active-inference-process-theory]]).
Because $G$ is *minimized*, policies that maximize both the agreement with preferences and the
expected information gain are favored, so curiosity (epistemic foraging) emerges automatically from
the same objective — no separate intrinsic-reward signal is added
([[friston-2017-active-inference-process-theory]]).

**Risk + ambiguity.** Regrouping the *same* quantity around the predicted-outcome distribution
$q(o\mid\pi)$ instead gives the form most often quoted in implementations
([[smith-2022-active-inference-tutorial]], [[friston-2017-active-inference-process-theory]]):

$$
G(\pi) \;=\; \underbrace{D_{\mathrm{KL}}\!\left[\,q(o\mid\pi)\,\big\|\,p(o\mid C)\,\right]}_{\text{risk}}
\;+\; \underbrace{\mathbb{E}_{q(s\mid\pi)}\!\left[\,H[\,p(o\mid s)\,]\,\right]}_{\text{ambiguity}}.
$$

**Risk** is the KL divergence between the outcomes a policy is *predicted* to produce and the
outcomes the agent *prefers*: it penalizes policies likely to land the agent in dispreferred
states. **Ambiguity** is the expected entropy of the likelihood $p(o\mid s)$ — the residual outcome
uncertainty that remains even when the hidden state is known — and minimizing it drives the agent
toward states where observations are maximally informative about (i.e. maximally diagnostic of) the
hidden cause. Within this convention, the two decompositions are algebraically equivalent: risk corresponds to the negated
pragmatic value plus a predictive-entropy term, and ambiguity is the complement that, together with
risk, reconstructs the epistemic/pragmatic split ([[smith-2022-active-inference-tutorial]]). Which
form one writes is a matter of which grouping is most convenient — risk/ambiguity is natural for
the discrete POMDP code, epistemic/pragmatic for the conceptual explore–exploit reading. Across
derivations, equality can additionally use an approximation such as
$q(s\mid o,\pi)\approx p(s\mid o,\pi)$; changing the predictive or preference model changes the
objective and its decomposition.

## Derivational scope and counterevidence

[[millidge-2021-whence-expected-free-energy]] shows that a natural candidate obtained by extending
present VFE to uncertain future observations can discourage rather than encourage exploration. The
authors therefore argue that EFE is not simply "free energy in the future" and propose the free
energy of the expected future (FEEF), a divergence between predicted and desired future laws.

> [!warning] Contested derivational route
> The standard EFE decompositions remain valid within their stated active-inference construction.
> The disputed point is stronger: whether EFE follows uniquely or automatically from present-time
> VFE minimization. [[millidge-2021-whence-expected-free-energy]] argues that it does not. This source
> is counterevidence to an automatic derivation, not a universal refutation of EFE as a policy
> objective.

## Communication policies

[[albarracin-2022-epistemic-communities]] supplies an active-inference example in which agents choose both an expression and a neighbor to observe on a fixed admissible graph. [[frank-goodman-2012-pragmatic-reasoning]] is a pragmatic precursor for speaker choices made through a listener model. The preprint [[gwon-2026-evidence-intervention]] embeds an attributed speaker policy in the listener's utterance likelihood, retaining its normalizer and separating interpretation, parameter learning, and prospective policy selection.

[[ruiz-serra-2025-factorised-active-inference]] permits different preferences and finds that ensemble EFE need not decrease in its simulated games. Individual policy objectives therefore need their own relationship to any proposed group objective. [[Active inference communication and collective boundaries]] maps these constructions to communication architecture and boundary formation without identifying a routing score, a policy EFE, and a collective potential by their shared softmax form.

## Policy selection: $\pi = \mathrm{softmax}(-G)$

Active inference treats action as inference: the agent infers a posterior over policies whose
log-probability is *proportional to the negative expected free energy*. The prior over policies is
itself a [[Softmax]] of $-G$,

$$
p(\pi) = \sigma\!\big(-\gamma\, G(\pi)\big),
\qquad
\sigma(x)_i = \frac{e^{x_i}}{\sum_j e^{x_j}},
$$

where $\gamma$ is a **policy precision** (an inverse temperature) controlling how sharply the agent
commits to the best policy; in the neural process theory $\gamma$ is identified with phasic
dopamine and is itself updated from a Gamma hyperprior
([[friston-2017-active-inference-process-theory]]). After outcomes are observed, the full posterior
over policies additionally subtracts the *variational* free energy accrued so far, giving the
update used in the SPM/POMDP implementations
([[smith-2022-active-inference-tutorial]], [[friston-2017-active-inference-process-theory]]):

$$
\pi = \sigma\!\big(\ln \mathbf{E} - F(\pi) - \gamma\, G(\pi)\big),
$$

where $\mathbf{E}$ is a fixed prior over policies (the agent's "habit"). The softmax-over-negative-
EFE rule is exactly the Boltzmann/Gibbs form: low-$G$ policies dominate, and $\gamma$ tunes the
exploration temperature. This is the discrete-state ancestor of the temperature-scaled attention
weights elsewhere in this program (see *Relevance* below).

## Key results

- **One construction couples exploration and preference satisfaction.** Under the standard EFE
  model and posterior approximations, minimizing $G$ favors both pragmatic value and expected
  information gain without a separately added curiosity reward. This does not show that every
  future-VFE construction explores or that the EFE route is uniquely mandated
  ([[friston-2016-active-inference-learning]], [[friston-2017-active-inference-process-theory]],
  [[millidge-2021-whence-expected-free-energy]]).
- **Epistemic foraging emerges with no curiosity reward.** Simulated agents seek out
  information-rich observations purely because doing so lowers expected free energy; in the
  two-armed-bandit-with-hint task of [[smith-2022-active-inference-tutorial]], varying preference
  precision and policy precision $\gamma$ smoothly trades the agent between information-seeking and
  reward-seeking ([[smith-2022-active-inference-tutorial]]).
- **A process theory, not just a normative ideal.** Reading the gradient descent on $F$ and the
  softmax on $-G$ as neuronal dynamics reproduces a broad catalogue of empirical phenomena
  (repetition suppression, mismatch negativity, place-cell activity, dopaminergic transfer), with
  variational free energy serving as a Lyapunov function for the dynamics
  ([[friston-2017-active-inference-process-theory]]).
- **Related objectives operate on several timescales.** Standard active-inference schemes use VFE
  for state inference, EFE for policy selection, and parameter-learning updates on slower
  timescales. These are coupled free-energy constructions, not literally one unchanged scalar
  objective evaluated on three parameter blocks
  ([[friston-2016-active-inference-learning]], [[smith-2022-active-inference-tutorial]],
  [[millidge-2021-whence-expected-free-energy]]).

## Relevance to this research

Expected free energy is a prospective action-selection comparator for this research program.

The softmax-over-negative-EFE policy rule $\pi = \sigma(-\gamma G)$ motivates an analogy with the
temperature-scaled attention weights in [[GL(K) gauge-equivariant attention]]. That analogy does
not derive attention from EFE: an attention divergence is not a policy objective unless a future
generative model, preferences, actions, and policy-conditioned predictions are separately defined.

Policy precision $\gamma$ is an inverse temperature on the policy score and can be compared with
the program's [[Precision weighting]]. For a declared smooth policy or belief family, the
[[Fisher information metric]] supplies one intrinsic geometry and [[Natural gradient]] supplies one
possible optimizer; the definition of EFE alone does not force that optimizer. See
[[Variational free energy and predictive coding]] and
[[Inference machinery — variational EM and filtering]] for where this template plugs into the
[[VFE Transformer Program]].

As of 2026-06-28 the EFE functional is operationalized for the transformer: a 2026-06-28 design spec pre-registers a default-off, no-grad EFE policy
scorer that reranks candidate token continuations by $G(\pi)=\mathrm{KL}[q(o\mid\pi)\|p(o\mid C)]+\mathbb{E}_{q(s\mid\pi)}H[p(o\mid s)]$
with $Q(\pi)=\mathrm{softmax}(\log E-\gamma G)$, using an explicit *peaked task preference* for $p(o\mid C)$ so the
risk term is a genuine goal rather than negative log-likelihood. The design records a sharp caveat that the
canon makes inevitable: at a one-step, sigma-free point belief the epistemic term $\mathcal{I}(o;s\mid\pi)$ is
identically zero, so the first version is a pragmatic preference-matching reranker and the epistemic/ambiguity
machinery stays inert until belief-uncertainty enters the rollout (or the $\sigma$ signal passes a pre-registered
validation gate). Nothing is implemented and no efficacy is claimed.

Structurally, the vfe3 belief E-step carries no observation/data-precision term (a
[[Variational EM|target-blind E-step]]; the canonical $-\mathbb{E}_q[\log p(o\mid x)]$ term is a gated stub with no
live caller), so the covariance is a learned prior that the [[Precision weighting|precision]] machinery never
contracts toward data, and the information-gain / ambiguity arm has no per-token epistemic signal to read. Making the EFE epistemic term live would require wiring an observation-precision term into
the E-step covariance gradient — the canonical-vs-reduced choice the manuscripts lay out.

> [!note] Editorial: The risk/ambiguity and epistemic/pragmatic decompositions, the
> softmax-over-$-G$ policy rule, and the explore–exploit and epistemic-foraging results are
> established by the cited sources. The mappings to GL(K) attention weights and the
> Fisher/natural-gradient reading are *this program's* synthesis, not claims of the cited papers.

## Related

[[Variational free energy]] · [[Active inference]] · [[Free-energy principle active inference]] ·
[[Precision weighting]] · [[Softmax]] · [[Fisher information metric]] · [[Natural gradient]] ·
[[Belief Propagation]] · [[Collective active inference]] ·
[[GL(K) gauge-equivariant attention]] · [[Bayesian mechanics]]

## Sources

[[friston-2017-active-inference-process-theory]] ·
[[friston-2016-active-inference-learning]] ·
[[smith-2022-active-inference-tutorial]] ·
[[millidge-2021-whence-expected-free-energy]], [[barp-2022-geometric-methods-sampling]], [[millidge-2021-mathematical-walkthrough-fep]], [[friston-2020-sentience-markovian-monism]], [[heins-2026-collective-sensing-bayesian-inference]]

## Derivations from path probabilities and steady-state densities, November 13, 2026

Four papers from the Bayesian mechanics literature reach expected free energy by routes other than the POMDP definition above. [[barp-2022-geometric-methods-sampling|Barp et al. 2022]] partition a process into external, observable and autonomous paths $(s,o,a)$, define a precise agent by the condition that $P(\pi\mid s)$ is a Dirac measure, and derive

$$
-\log P(a_{>t}\mid\pi_{\le t})=E_{P(s,o\mid a_{>t},\pi_{\le t})}[\log P(s\mid a_{>t},\pi_{\le t})-\log P(s,o\mid\pi_{\le t})],
$$

so that expected free energy is the negative log probability of an autonomous path, with a risk plus ambiguity form. Their footnote 10 says the cancellation behind this identity is shown only for countable path spaces, by personal communication, and the source note observes that the hypothesis excludes agents with intrinsic noise. [[millidge-2021-mathematical-walkthrough-fep|Millidge, Seth and Buckley 2021]] define $G$ as ambiguity plus risk with the steady-state density as generative model and show that it bounds the expected predictive surprisal, with equality at steady state; the further claim that $G$ is a Lyapunov function is asserted. [[friston-2020-sentience-markovian-monism|Friston, Wiese and Hobson 2020]] argue informally that systems differ by a critical time after which information length stops growing and that temporally deep systems appear to select actions by $G$. [[heins-2026-collective-sensing-bayesian-inference|Heins 2026]] (Appendix C) minimizes a one-step risk over unit headings for a collective and from its stationarity condition obtains $a^*\propto(\Sigma_{\mathrm{school}}+(\lambda/\alpha)I)^{-1}\mu_{\mathrm{school}}$, with information gain neglected.

> [!note] Editorial: bearing on the contested derivation
> The precise-agent identity starts from the probability of an autonomous path and does not pass through present-time VFE. It holds under a deterministic-agent hypothesis and a countable-path caveat, so the warning above stands.

## Parameter information gain, BALD, and open-ended exploration, December 2, 2026

[[schwartenbeck-2019-curiosity-exploration|Schwartenbeck et al. (2019)]] separate two epistemic imperatives inside expected free energy: *hidden-state exploration* (active inference / salience, resolving uncertainty over $s_\tau$) and *model-parameter exploration* (active learning / novelty, resolving uncertainty over likelihood parameters $A$ via $\mathbb{E}_{Q(o_\tau, s_\tau \mid \pi)}[D_{\mathrm{KL}}[Q(A \mid o_\tau, s_\tau, \pi) \,\|\, Q(A)]] = I[A; o_\tau \mid s_\tau, \pi]$). By the symmetry of [[Mutual information]], this parameter information gain is mathematically identical to [[Bayesian Active Learning by Disagreement (BALD)]] ([[houlsby-2011-bald]]), which evaluates $I[\theta; y \mid x, \mathcal{D}] = H[y \mid x, \mathcal{D}] - \mathbb{E}_{\theta}[H[y \mid x, \theta]]$ in output space so epistemic disagreement is isolated from irreducible aleatoric noise. In high-dimensional visual representation spaces ([[oquab-2023-dinov2]], [[radford-2021-clip]]), heteroscedastic [[Deep Ensembles]] ([[lakshminarayanan-2017-deep-ensembles]]) operationalize this epistemic–aleatoric split, contrasting with deterministic distillation bonuses such as [[Random Network Distillation (RND)]] ([[burda-2018-rnd]]); see [[Epistemic exploration and open-ended visual evolution]].
