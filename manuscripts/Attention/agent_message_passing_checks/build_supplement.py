r"""Build agent_message_passing_supplement.tex from the v2 supplement and v2 main text.

Reads GL(K)_supplementary_v2.tex and GL(K)_attention_v2.tex (neither is modified) and writes a
supplement whose back-references point to agent_message_passing.tex. Every replacement asserts
the number of matches, and any reference left without a target raises.
"""
import io
import re
import sys

D = sys.argv[1].rstrip("/") + "/"
if "--force" not in sys.argv:
    sys.exit("agent_message_passing_supplement.tex has been revised by hand since it was built; "
             "running this script would overwrite that work. Pass --force only to rebuild from v2.")
sup = io.open(D + "GL(K)_supplementary_v2.tex", encoding="utf-8").read()
v2 = io.open(D + "GL(K)_attention_v2.tex", encoding="utf-8").read().split("\n")
new_main = io.open(D + "agent_message_passing.tex", encoding="utf-8").read()
MAIN_LABELS = set(re.findall(r"\\label\{([^}]+)\}", new_main))


def strip_comments(text: str) -> str:
    """Remove TeX comments (source notes); a comment that suppresses a line break keeps its bare %."""
    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("%"):
            continue
        m = re.search(r"(?<!\\)%", line)
        if m:
            head = line[:m.start()]
            line = head.rstrip() if (head == "" or head[-1].isspace()) else head + "%"
        out.append(line)
    return "\n".join(out)


def block(a: int, b: int) -> str:
    """Lines a..b of the v2 main text (1-based, inclusive) without source comments."""
    return strip_comments("\n".join(v2[a - 1:b]))


def rep(s: str, a: str, b: str, n: int = 1) -> str:
    assert s.count(a) == n, (a[:90], s.count(a), n)
    return s.replace(a, b)


# v2 main-text label -> label of the new main text (referenced with the prefix M-)
M_MAP = {
    "eq:lie_three_charts": "eq:charts",
    "eq:relational_predictive_residual": "eq:layer",
    "eq:relational_routing": "eq:gibbs_weights",
    "eq:main_dot_product_scope": "eq:dot_product",
    "prop:projected_dot_product": "prop:dot_product",
    "eq:projected_full_kl": "eq:gaussian_kl",
    "eq:passive_site_action": "eq:frame_change",
    "eq:relational_key_law": "eq:comparison_laws",
    "prop:comparison_link": "prop:comparison_link",
    "prop:lie_endpoint": "prop:endpoint",
    "lem:lie_lowrank": "prop:channel_link",
    "prop:lie_split": "prop:channel_link",
    "thm:routed_transport": "prop:routed_transport",
    "thm:reference_moments": "prop:covariance",
    "cor:normal_form": "thm:normal_form",
    "def:lie_link": "def:link",
    "sec:lie_links": "sec:links",
    "sec:lie_charts": "sec:standard_layer",
    "sec:lie_holonomy": "sec:token_holonomy",
    "sec:lm_realization": "sec:experiments",
    "sec:passive_covariance": "app:normal_form",
    "sec:relational_communication": "sec:routed_transport",
    "sec:relational_run": "sec:protocol",
    "sec:role_measurements": "sec:channels",
    "sec:trained_links": "sec:trained_links",
    "sec:transformer_comparison_summary": "sec:gibbs",
    "eq:main_content_link": "eq:channel_map",
}
# v2 main-text labels that become local because their statements are carried into the supplement
LOCAL = {
    "eq:mixture_free_energy", "eq:mixture_joint", "eq:mixture_posterior", "eq:mixture_softmax_general",
    "eq:mixture_energy_entropy", "sec:mixture_derivation", "sec:exact_posterior", "thm:probabilistic_status",
    "eq:predictive_kernel", "eq:predictive_kernel_covariance", "app:proofs_probabilistic",
    "eq:F_align_canonical_tau", "eq:mixture_softmax", "eq:complete_state_alignment", "eq:link_alignment",
    "eq:readout_gibbs", "eq:readout_objective", "eq:decoder_gibbs_identity", "app:decoder_readout",
    "eq:predictive_linear_decoder", "prop:lie_charts", "eq:lie_embed", "eq:lie_conversion",
    "app:proof_lie_charts", "eq:lie_orders", "sec:chart_runs", "tab:chart_runs",
    "tab:main_results", "tab:param_accounting", "sec:param_accounting", "sec:lm_forward",
    "eq:lm_exponential_receiving_map", "alg:predictive_content_current", "supp:anchor_run",
    "supp:anchor_evaluations", "tab:anchor_run", "app:run_configuration", "app:run_optimization",
    "app:run_numerics", "app:run_parameters", "app:run_diagnostics", "app:run_evaluation",
    "app:reserved_comparisons", "tab:colab_followup", "tab:methods_contract", "tab:resources",
    "tab:per_seed", "tab:per_seed_followup", "tab:interventions", "app:interface_redundancies",
    "eq:cogredient_balance", "eq:contragredient_balance", "thm:interface_balance", "app:experimental_methods",
}
LOCAL_RENAME = {"eq:relational_routing_objective": "eq:F_align_canonical_tau"}


def remap_prefixed(s: str) -> str:
    """Resolve \ref{M-old} in v2-supplement text."""
    def f(m: "re.Match[str]") -> str:
        cmd, lab = m.group(1), m.group(2)
        if lab in LOCAL_RENAME:
            return "\\%s{%s}" % (cmd, LOCAL_RENAME[lab])
        if lab in LOCAL:
            return "\\%s{%s}" % (cmd, lab)
        if lab in M_MAP:
            assert M_MAP[lab] in MAIN_LABELS, M_MAP[lab]
            return "\\%s{M-%s}" % (cmd, M_MAP[lab])
        if lab in MAIN_LABELS:
            return m.group(0)
        raise KeyError("unmapped M- label: " + lab)
    return re.sub(r"\\(ref|eqref)\{M-([^}]+)\}", f, s)



def remap_imported(s: str) -> str:
    """Resolve unprefixed \ref{old} in text carried over from the v2 main text."""
    def f(m: "re.Match[str]") -> str:
        cmd, lab = m.group(1), m.group(2)
        if lab.startswith("S-"):
            return "\\%s{%s}" % (cmd, lab[2:])
        if lab.startswith("M-"):
            assert lab[2:] in MAIN_LABELS, lab
            return m.group(0)
        if lab in LOCAL_RENAME:
            return "\\%s{%s}" % (cmd, LOCAL_RENAME[lab])
        if lab in LOCAL:
            return m.group(0)
        if lab in M_MAP:
            assert M_MAP[lab] in MAIN_LABELS, M_MAP[lab]
            return "\\%s{M-%s}" % (cmd, M_MAP[lab])
        raise KeyError("unmapped imported label: " + lab)
    return re.sub(r"\\(ref|eqref)\{([^}]+)\}", f, s)


# --------------------------------------------------------------------------------------------
# 1. Preamble and front matter
# --------------------------------------------------------------------------------------------
TITLE = "Attention as Message Passing among Statistical Agents with Private Frames"
sup = rep(sup, r"\hypersetup{pdftitle={Gauge-Covariant Gaussian Attention through Lie-Algebra Links: Supplementary Material},",
          r"\hypersetup{pdftitle={" + TITLE + r": Supplementary Material},")
sup = rep(sup, r"\externaldocument[M-][nocite]{GL(K)_attention_v2}", r"\externaldocument[M-][nocite]{agent_message_passing}")
sup = rep(sup, r"\title{Gauge-Covariant Gaussian Attention through Lie-Algebra Links\\[6pt]", r"\title{" + TITLE + r"\\[6pt]")
sup = rep(sup, "\\usepackage{booktabs}\n", "\\usepackage{booktabs}\n\\usepackage{algorithm}\n\\usepackage{algorithmic}\n")
sup = rep(sup, "\\renewcommand{\\thetable}{S\\arabic{table}}\n", "\\renewcommand{\\thetable}{S\\arabic{table}}\n\\renewcommand{\\thealgorithm}{S\\arabic{algorithm}}\n")
sup = rep(sup, r"Section~\ref{sec:heads_irreps} relates communication heads to the irreducible blocks of the frame group.",
          r"Section~\ref{sec:heads_irreps} relates communication heads to the irreducible blocks of the frame group. Section~\ref{app:interface_redundancies} states the balance laws that gradient flow conserves along the parameter redundancies of the comparison and content maps.")
sup = rep(sup, r"Section~\ref{supp:runs} records the historical affine-chart language-model runs",
          r"Section~\ref{app:experimental_methods} records the methods of the language-model runs: the forward computation, the configuration, optimization and numerical policies of the four-layer run, the parameter accounting, the evaluation protocol, and the results of every seed of the matched and follow-up suites. Section~\ref{supp:runs} records the historical affine-chart language-model runs")
sup = rep(sup, r"\ShortHeadings{Gauge-Covariant Gaussian Attention: Supplementary Material}{Dennis}",
          r"\ShortHeadings{Message Passing among Statistical Agents: Supplementary Material}{Dennis}")
sup = rep(sup, r"This supplement accompanies the article ``Gauge-Covariant Gaussian Attention through Lie-Algebra Links.''",
          r"This supplement accompanies the article ``" + TITLE + r".''")
sup = rep(sup, r"the behavior of additive steps and finite truncations near the singular set, the complement split,",
          r"the behavior of additive steps and finite truncations near the singular set, the exact relation between the linear and the exponential chart, the complement split,")
sup = rep(sup, r"including triangle spectra and curvature measures on $\mathrm{GL}(K)$. Section~\ref{supp:routing}",
          r"including triangle spectra and curvature measures on $\mathrm{GL}(K)$. Section~\ref{supp:source_model} records the local source model behind the Gibbs weights and the predictive kernel under which a layer with learned receiving maps computes a mean, together with its moment-matched covariance. Section~\ref{supp:routing}")
sup = rep(sup, r"prefix-based causal prediction, and an optional prior-bank vocabulary readout.",
          r"prefix-based causal prediction, the linear decoder as a Gibbs readout, and an optional prior-bank vocabulary readout.")
sup = rep(sup, r"gives the link geometry and the receiver arm of the small-width chart runs,",
          r"reports the small-width chart runs with their link geometry and receiver arm,")

# --------------------------------------------------------------------------------------------
# 2. Sites whose wording depends on the statement cited
# --------------------------------------------------------------------------------------------
sup = rep(sup, r"(Remark~\ref{M-rem:no_complement})", r"(Eq.~\eqref{M-eq:charts})")
sup = rep(sup, r" of Eq.~\eqref{M-eq:main_content_link}, the lift",
          r", which are the channel maps of Eq.~\eqref{M-eq:channel_map} taken head by head with the applied receiving maps, the lift")
sup = rep(sup, r"the routed link of Eq.~\eqref{M-eq:main_routed_link} satisfies",
          r"the routed edge map $\mathcal M_{ij}=\sum_h\beta_{ij}^{(h)}M_{ij}^{(h)}$ satisfies")
sup = rep(sup, r"Substituting Eq.~\eqref{M-eq:main_content_link}, the factors", r"Substituting $M_{ij}^{(h)}=U_iM_hU_j^{-1}$, the factors")
sup = rep(sup, r"define the comparison cospan of Eq.~\eqref{M-eq:comparison_cospan}, which",
          r"define the comparison cospan $E_i\xrightarrow{S_{Q,h}U_i^{-1}}\mathcal Y_h\xleftarrow{S_{K,h}U_j^{-1}}E_j$ behind the comparison laws of Eq.~\eqref{M-eq:comparison_laws}, which")
sup = rep(sup, r"Proposition~\ref{M-thm:reference_moments} records the loop invariants of routed links; the following definition applies to any endpoint-covariant edge matrices.",
          r"Routed edge maps are endpoint covariant, since the weights are invariant and the frames enter as $U_i(\cdots)U_j^{-1}$ (Proposition~\ref{M-prop:covariance}), and their products around closed walks therefore transform by conjugation. The following definition applies to any endpoint-covariant edge matrices.")
sup = rep(sup, r"Expanding the product gives the loop-trace polynomial of Proposition~\ref{M-thm:reference_moments}.",
          r"Expanding the product shows that the trace of a routed loop is a polynomial in the routing weights whose coefficients $\operatorname{Tr}(M_{h_1}\cdots M_{h_r})$ do not depend on the loop.")
sup = rep(sup, r"and Section~\ref{M-sec:lie_holonomy} constructs the resulting inverse-edge holonomy",
          r"and Section~\ref{M-sec:holonomy} constructs the resulting inverse-edge holonomy")
sup = rep(sup, r"Section~\ref{M-sec:lie_holonomy} defines the triangle holonomy $\mathcal H_{ijk}=\Theta_{ik}^{-1}\Theta_{ij}\Theta_{jk}$ of invertible links on the causal graph (Definition~\ref{M-def:lie_triangle}) and shows that the shared-generator field of the implementation has holonomy $U_ke^{L}U_k^{-1}$ on every triangle.",
          r"For invertible links on the causal graph and positions $k\le j\le i$, the triangle holonomy is $\mathcal H_{ijk}=\Theta_{ik}^{-1}\Theta_{ij}\Theta_{jk}$, the loop of Section~\ref{M-sec:holonomy} that is closed by the inverse of its long edge. Section~\ref{M-sec:token_holonomy} shows that the shared-generator field of the implementation has holonomy $U_ke^{L}U_k^{-1}$ on every triangle.")
sup = rep(sup, r"the triangle holonomy of Definition~\ref{M-def:lie_triangle} at trivial frames",
          r"the triangle holonomy of Section~\ref{supp:holonomy} at trivial frames")
sup = rep(sup, r"item 2 of Proposition~\ref{M-thm:routed_transport}", r"item 1 of Proposition~\ref{M-prop:routed_transport}")
sup = rep(sup, r"which item 3 of Proposition~\ref{M-prop:lie_endpoint} excludes",
          r"which the determinant formula of Proposition~\ref{M-prop:endpoint} excludes")
sup = rep(sup, r"is complex, as item 4 of Proposition~\ref{M-prop:lie_endpoint} requires",
          r"is complex, as the criterion of \citet{culver1966existence} requires")
sup = rep(sup, r"by the criterion of Proposition~\ref{M-prop:lie_endpoint} whenever",
          r"by the criterion of \citet{culver1966existence} whenever")
sup = rep(sup, r"are those of Eq.~\eqref{M-eq:projected_qk_moments}", r"are those of Appendix~\ref{M-app:dual}")
sup = rep(sup, r"and Eq.~\eqref{M-eq:projected_key_bias_compensation} is the prior with which",
          r"and the prior $\pi_{ij}\propto\pi^0_{ij}\exp(\|\mathsf k_j\|^2/(2\tau))$, which cancels the key-norm term of Eq.~\eqref{M-eq:dot_product}, is the one with which")
sup = rep(sup, r", by Eq.~\eqref{M-eq:glk_invariance}, ", r", by the invariance of the relative entropy under a common invertible map, ")
sup = rep(sup, r"by Remark~\ref{M-lem:glk_invariance} applied to the common pushforward by $U_i$",
          r"by the invariance of the relative entropy under the common pushforward by $U_i$")
sup = rep(sup, r"(Section~\ref{M-sec:framed_states}, following Eq.~\eqref{M-eq:prior_bank})", r"(Appendix~\ref{M-app:bundle})")
sup = rep(sup, r"the head-routed flat transport of Proposition~\ref{M-thm:routed_transport}",
          r"the head-routed flat transport of Section~\ref{M-sec:standard_layer}")
sup = rep(sup, r"the oblique head projectors of Proposition~\ref{M-thm:routed_transport}",
          r"the oblique head projectors of Eq.~\eqref{M-eq:oblique_projectors}")
sup = rep(sup, r"The identities of Sections~\ref{M-sec:lie_links} and~\ref{M-sec:lie_holonomy} of the main article",
          r"The identities of Sections~\ref{M-sec:links} and~\ref{M-sec:reduction} of the main article")
sup = rep(sup, r"(Section~\ref{M-sec:lie_links}) fails at these trained weights",
          r"(Section~\ref{M-sec:routed_transport}) fails at these trained weights")
sup = rep(sup, r"The theoretical comparison in Section~\ref{M-sec:transformer_comparison_summary} is stated",
          r"The theoretical comparison in Section~\ref{M-sec:standard_layer} is stated")
sup = rep(sup, r"and on the local source model of Section~\ref{M-sec:probabilistic_status}",
          r"and on the local source model of Section~\ref{supp:source_model}")
sup = rep(sup, r"Section~\ref{M-sec:probabilistic_status} of the main text reads content predictively",
          r"Section~\ref{supp:source_model} reads content predictively")
sup = rep(sup, r"The same channels can instead be read as evidence about the receiver. The receiver holds a Gaussian prior,",
          r"The same channels can instead be read as evidence about the receiver. The main text derives a receiver of this kind from a comparison record (Section~\ref{M-sec:receiver}); the receiver treated here differs in that each head observes the state of the receiver through a receiving measurement. The receiver holds a Gaussian prior,")
sup = rep(sup, r"for the probabilistic reading of Section~\ref{M-sec:probabilistic_status}",
          r"for the probabilistic reading of Section~\ref{supp:source_model}")
sup = rep(sup, r"Main Appendix~\ref{M-app:decoder_readout} defines", r"Section~\ref{M-app:decoder_readout} defines")
sup = rep(sup, r", as reported with its proof in Appendix~\ref{M-app:proofs_links}.", r".")
sup = rep(sup, r"of Table~\ref{M-tab:interventions}", r"of Figure~\ref{M-fig:normal_form}")
sup = rep(sup, r"the frame-dependent moment projection of Theorem~\ref{M-cor:normal_form}",
          r"the frame-dependent moment projection noted after Theorem~\ref{M-thm:normal_form}")
sup = rep(sup, r"Remark~\ref{M-lem:lie_lowrank}", r"Proposition~\ref{M-prop:channel_link}", 3)
sup = rep(sup, r"(Section~\ref{M-sec:passive_covariance})", r"(Appendix~\ref{M-sec:passive_covariance})")
sup = rep(sup, r"The main article reports the full 11-arm, 3-seed", r"The main article reports ten arms of the 11-arm, 3-seed")
sup = remap_prefixed(sup)

# --------------------------------------------------------------------------------------------
# 3. Statements carried over from the v2 main text
# --------------------------------------------------------------------------------------------
# 3a. Order series and the two charts of one group (into the section on exponential links)
orders = (
    " In the exponential chart the orders are explicit. Replacing $O$ by $sO$ at fixed $T$ replaces $L$ by $sL$, and the receiving map becomes\n"
    "\\begin{equation}\n"
    "\\widetilde O(s)=T^{-1}+sO\\varphi_1(sTO)=T^{-1}+\\sum_{n\\ge1}\\frac{s^n}{n!}O(TO)^{n-1},\n"
    "\\label{eq:lie_orders}\n"
    "\\end{equation}\n"
    "which converges for every $s$."
)
sup = rep(sup, "The exponential has no zeros and is therefore invertible for every generator.",
          "The exponential has no zeros and is therefore invertible for every generator." + orders)
charts = block(1459, 1485)
charts = rep(charts, "In this appendix the width", "In this subsection the width")
charts = rep(charts, r"and, by Proposition~\ref{prop:lie_endpoint}, also excludes the matrices without a real logarithm, including every matrix of negative determinant",
             r"(Proposition~\ref{prop:lie_endpoint}) and also excludes the matrices without a real logarithm \citep{culver1966existence}, including every matrix of negative determinant")
charts = rep(charts, r"Remark~\ref{lem:lie_lowrank} then gives", r"Proposition~\ref{lem:lie_lowrank} then gives")
charts = remap_imported(charts)
sup = rep(sup, r"\subsection{Channels that do not tile: the complement split}",
          charts.rstrip() + "\n\n" + r"\subsection{Channels that do not tile: the complement split}")

# 3b. The local source model and the predictive reading of content (new section)
src_intro = (
    "\\section{The Local Source Model and the Predictive Reading of Content}\n"
    "\\label{supp:source_model}\n\n"
    "Section~\\ref{M-sec:sources} of the main text states the Gibbs weights of Eq.~\\eqref{M-eq:gibbs_weights} and their status. "
    "This section records the declared models behind those statements in the form that the remainder of the supplement uses: "
    "the local source model whose variational optimum at unit temperature is the Gibbs row, the binary record under which the row is an exact posterior at every temperature, "
    "and the predictive kernel under which the update of Eq.~\\eqref{M-eq:layer} is a mean. "
    "The last of these is not stated in the main text, where the receiver is instead derived from a comparison record (Section~\\ref{M-sec:receiver}).\n\n"
)
src = block(1059, 1113)
src = rep(src, r"Supplement~\ref{S-supp:routing} records the other directions", r"Section~\ref{S-supp:routing} records the other directions")
src = rep(src, r"(Appendix~\ref{app:proofs_probabilistic})", r"(Section~\ref{app:proofs_probabilistic})", 2)
src = rep(src, r"Item 2 is proved in Appendix~\ref{app:proofs_probabilistic}.", r"Item 2 is proved in Section~\ref{app:proofs_probabilistic}.")
src = rep(src, r" In the evaluated network one forward pass computes these blocks for every token (Algorithm~\ref{alg:predictive_content_current}).",
          r" In the evaluated network one forward pass computes these blocks for every token.")
src = rep(src, r"Appendix~\ref{app:proofs_probabilistic} gives the covariance floor; Supplement~\ref{S-supp:scope} relates it",
          r"Section~\ref{app:proofs_probabilistic} gives the covariance floor, and Section~\ref{S-supp:scope} relates it")
proofs = block(1586, 1624)
proofs = rep(proofs, r"\subsection{Proofs for Section~\ref{sec:probabilistic_status}}", r"\subsection{Proofs and the covariance floor}")
proofs = rep(proofs, r"(Supplement~\ref{S-supp:routing})", r"(Section~\ref{S-supp:routing})")
src_all = remap_imported(src_intro + src.rstrip() + "\n\n" + proofs.rstrip() + "\n\n")
sup = rep(sup, r"\section{Routing Details}", src_all + r"\section{Routing Details}")

# 3c. The linear decoder as a Gibbs readout (into the section on scope)
dec = block(1638, 1658)
dec = rep(dec, r"The linear decoder of Eq.~\eqref{eq:predictive_linear_decoder} is itself the unit-temperature Gibbs readout",
          "The evaluated model reads the next-token distribution from the final mean by a linear decoder,\n"
          "\\begin{equation}\n"
          "p_\\theta(x_{i+1}=v\\mid x_{\\le i})=\\softmax_v\\bigl(W_{\\mathrm{out}}\\mu_i^{(N_\\ell)}+b_{\\mathrm{out}}+\\kappa_{\\mathrm{uni}}\\log p_{\\mathrm{uni}}\\bigr),\n"
          "\\label{eq:predictive_linear_decoder}\n"
          "\\end{equation}\n"
          "with a positive vocabulary prior $p_{\\mathrm{uni}}$ of weight $\\kappa_{\\mathrm{uni}}$. This decoder is itself the unit-temperature Gibbs readout")
dec = rep(dec, r"Supplement~\ref{S-sec:prior_bank_readout} develops", r"Section~\ref{S-sec:prior_bank_readout} develops")
dec = "\\subsection{The linear decoder as a Gibbs readout}\n\\label{app:decoder_readout}\n\n" + remap_imported(dec).rstrip() + "\n\n"
sup = rep(sup, r"\subsection{An optional prior-bank vocabulary readout}", dec + r"\subsection{An optional prior-bank vocabulary readout}")
sup = rep(sup, r"Section~\ref{app:decoder_readout} defines the categorical readout", r"Section~\ref{app:decoder_readout} defines the categorical readout")

# 3d. The chart runs at small width (into the section on additional runs)
runs = block(1273, 1298)
runs = rep(runs, r"the channel receiver of Supplement~\ref{S-sec:receiver_inference}", r"the channel receiver of Section~\ref{S-sec:receiver_inference}")
runs = rep(runs, r"is evaluated as in Section~\ref{sec:relational_run} (Appendix~\ref{app:chart_run_configuration}).",
           r"is evaluated on the corpus and tokenization of Section~\ref{sec:relational_run}. The configuration is given at the end of this subsection.")
runs = rep(runs, r"(Supplement~\ref{S-supp:chart_geometry})", r"(Section~\ref{S-supp:chart_geometry})")
conf = block(1751, 1754)
conf = rep(conf, r"Each run of Section~\ref{sec:chart_runs} has", r"Each of the four runs has")
conf = rep(conf, r"(Table~\ref{tab:chart_runs}, Supplement~\ref{S-supp:chart_geometry})", r"(Table~\ref{tab:chart_runs}, Section~\ref{S-supp:chart_geometry})")
conf = rep(conf, r"Evaluation follows the protocol of Section~\ref{sec:relational_run}, with context", r"Evaluation uses context")
runs_all = remap_imported(runs.rstrip() + "\n\n" + conf.strip() + "\n\n")
sup = rep(sup, r"\subsection{Link geometry and the receiver arm at width 20}", runs_all + r"\subsection{Link geometry and the receiver arm at width 20}")

# 3e. Checks of the two propositions that are new in this version
new_checks = (
    "The two propositions of the main text that have no counterpart in the checks above were evaluated separately in float64 by the script "
    "\\texttt{agent\\_\\allowbreak message\\_\\allowbreak passing\\_\\allowbreak checks/\\allowbreak check\\_\\allowbreak new\\_\\allowbreak statements.py}. "
    "For Proposition~\\ref{M-prop:sum_product}, Gauss--Hermite quadrature of the sum-product integral agrees with the closed form of the message to a relative error of $1.2\\times10^{-15}$ at $K=2$, "
    "and the product of the prior with the messages of three senders reproduces the mean and covariance obtained by conditioning jointly on all three records to $1.5\\times10^{-14}$ at $K=4$. "
    "For Proposition~\\ref{M-prop:shareable}, a holonomy $AQA^{-1}$ with $Q$ orthogonal fixes the covariance $AA^\\top$ to a relative error of $6.8\\times10^{-16}$, "
    "and on a network of five agents with links $g_iQ_{ij}g_j^{-1}$, where the $Q_{ij}$ are independent orthogonal matrices and the field is hence not flat, the covariances $g_ig_i^\\top$ satisfy the compatibility condition on every edge to $5.0\\times10^{-14}$. "
    "For the shear $I+E_{12}$ at $K=2$ the symmetric matrices fixed by the holonomy form a space of dimension one, and its members are singular, so that no nondegenerate covariance is fixed.\n\n"
)
sup = rep(sup, r"\section{Additional Runs and Diagnostics}", new_checks + r"\section{Additional Runs and Diagnostics}")

# 3g. Balance laws along the parameter redundancies (new section)
bal = block(1530, 1560)
bal = rep(bal, r"\subsection{Interface redundancies and balance laws}", r"\section{Interface Redundancies and Balance Laws}")
bal = rep(bal, r"In the channel receiver of Supplement~\ref{S-sec:receiver_inference}", r"In the channel receiver of Section~\ref{S-sec:receiver_inference}")
bal = rep(bal, r"as measured in Appendix~\ref{app:run_diagnostics}", r"as measured in Section~\ref{app:run_diagnostics}")
sup = rep(sup, r"\section{Probabilistic and Architectural Scope}",
          remap_imported(bal).rstrip() + "\n\n" + r"\section{Probabilistic and Architectural Scope}")

# 3h. Experimental methods and record (new section), without commit identifiers or run directories
meth_intro = (
    "\\section{Experimental Methods and Record}\n"
    "\\label{app:experimental_methods}\n\n"
    "This section records how the language-model runs of Section~\\ref{M-sec:experiments} of the main text were configured, trained and evaluated, together with the results of every seed. "
    "Three sets of runs are distinguished. The matched suite and the follow-up suites are those of Table~\\ref{M-tab:results}; "
    "their full record, with cross-entropies, training times and the arms that the main text does not show, is in Tables~\\ref{tab:main_results} to~\\ref{tab:per_seed_followup}. "
    "The anchor run is the four-layer model at $K=128$ of Section~\\ref{M-sec:trained_links}, and the flagship run is the eight-layer model at $K=192$ of that section. "
    "Sections~\\ref{sec:lm_forward} to~\\ref{app:run_evaluation} describe the anchor run in detail. "
    "Table~\\ref{tab:methods_contract} records the settings of the matched suite and of the flagship run, which depart from those of the anchor run in the optimizer, the positional prior, the treatment of covariance, the decoder, and the numerical realization.\n\n"
)
fwd = block(1130, 1167)
fwd = rep(fwd, "specifies the evaluated run;", "specifies the anchor run;")
arch = block(1169, 1183)
arch = rep(arch, "\\subsection{Architecture and training of the evaluated run}\n\\label{sec:relational_run}",
           "\\subsection{Architecture and training of the anchor run}\n\\label{supp:anchor_run}")
arch = rep(arch, r"(Appendix~\ref{app:proof_standard_layer})", r"(Section~\ref{M-sec:discussion})")
arch = rep(arch, r"(Supplement~\ref{S-supp:run_k160})", r"(Section~\ref{S-supp:run_k160})")
acct = block(1185, 1223)
acct = rep(acct, r"(Table~\ref{tab:transformer_correspondence})", r"(Section~\ref{M-sec:standard_layer})")
acct = rep(acct, r"(Section~\ref{sec:transformer_comparison_summary})", r"(Proposition~\ref{M-prop:dot_product})")
acct = rep(acct, r"(Section~\ref{sec:passive_covariance})", r"(Appendix~\ref{M-app:normal_form})")
anch = "\\subsection{Recorded evaluations of the anchor run}\n\\label{supp:anchor_evaluations}\n\n" + block(1229, 1246)
appf1 = block(1670, 1739)
appf1 = rep(appf1, r"was configured in its archived revision (\texttt{891cb1ab65d4}) by the selectors", "was configured by the selectors")
appf2 = block(1756, 1943)
appf2 = rep(appf2, r"Clean-git (\texttt{f1de69cf}/\texttt{f81ebf8a}, \texttt{git\_dirty=False}) three-seed A100-80GB follow-up suites run under",
            "Three-seed A100-80GB follow-up suites, run from a clean working tree under")
appf2 = rep(appf2, r"(Section~\ref{sec:needed_experiments})", r"(Section~\ref{M-sec:untested})")
appf2 = rep(appf2, r"; \texttt{f1de69cf}/\texttt{f81ebf8a}, \texttt{git\_dirty=False}, $K=128$", r"; $K=128$")
appf2 = rep(appf2, r"of Figure~\ref{fig:reference_gauge}", r"of Figure~\ref{M-fig:normal_form}")
prov_rows = [l for l in appf2.split("\n") if l.startswith("Source and provenance & ")]
assert len(prov_rows) == 1
appf2 = appf2.replace(prov_rows[0] + "\n", "")
methods = meth_intro + "\n\n".join(x.strip() for x in (fwd, arch, acct, anch, appf1, appf2)) + "\n\n\\clearpage\n\n"
methods = methods.replace("the evaluated run", "the anchor run").replace("The evaluated run", "The anchor run")
methods = methods.replace("Appendix~\\ref{app:run_", "Section~\\ref{app:run_")
assert "Appendix~\\ref{app:" not in methods
methods = methods.replace("\\ref{sec:relational_run}", "\\ref{supp:anchor_run}")
sup = rep(sup, r"\section{Additional Runs and Diagnostics}", remap_imported(methods) + r"\section{Additional Runs and Diagnostics}")

# 3i. Commit identifiers and run directories in the text inherited from the v2 supplement
sup = rep(sup, r"The final code identity equals that of VFE~3.0 commit \texttt{57d9ea0}, an import of the historical source; the launch identity matches no preserved snapshot, and no source archive is stored in the run directory, so the executed bytes are not recoverable.",
          "The launch identity matches no preserved snapshot, and no source archive was stored with the run, so the executed bytes are not recoverable.")
sup, n_sub = re.subn(r"The result is stored in the run directory \\texttt\{31\.04.*?these revisions alone cannot identify the executed dirty-source bytes\.",
                     lambda m: "The provenance records a dirty source tree and a change in source identity during the run, so that the recorded revisions alone cannot identify the executed source.",
                     sup, flags=re.S)
assert n_sub == 1, n_sub
sup = rep(sup, r"documents the extended experimental record archived in \texttt{VFE\_3.0}: the flagship", "documents the extended experimental record: the flagship")
sup, n_sub = re.subn(r" \(\\texttt\{25\.12\\_\\allowbreak wikitext-103[^}]*\}\)", lambda m: "", sup)
assert n_sub == 1, n_sub
sup = rep(sup, r"from a dirty source tree (git \texttt{5762e13c}, \texttt{git\_dirty=True}, \texttt{code\_identity\_drift=False})",
          r"from a dirty source tree (\texttt{git\_dirty=True}, \texttt{code\_identity\_drift=False})")
leftover = re.findall(r"\\texttt\{[0-9a-f]{7,12}\}", sup) + re.findall(r"\\texttt\{[^}]*wikitext-103\\_[^}]*K\d+[^}]*\}", sup) + re.findall(r"run directory \\texttt", sup)
assert not leftover, leftover

# 3f. Wording of the carried text brought in line with the author's standing rules
sup = rep(sup, "Furthermore, separate routing distributions for the blocks are a modeling choice:",
          "Separate routing distributions for the blocks are, in addition, a modeling choice:")
sup = rep(sup, "Crucially, unlike the numerically singular links", "Unlike the numerically singular links")
sup = rep(sup, "alongside the non-matched archived width--depth landscape.", "alongside the non-matched archive of runs across width and depth.")
sup = rep(sup, "Controlled 1-epoch ablations and the non-matched archived landscape", "Controlled 1-epoch ablations and the non-matched archive")
sup = rep(sup, "Panel B: observed multi-protocol archived landscape", "Panel B: the observed multi-protocol archive")

# 3j. Layout: tables that ran off the page in v2 are scaled or turned; no entry is changed
sup = rep(sup, "\\usepackage{algorithmic}\n", "\\usepackage{algorithmic}\n\\usepackage{rotating}\n")


def fit_width(text: str, begin: str) -> str:
    """Scale the tabular that opens with `begin` to the text width."""
    assert text.count(begin) == 1, (begin, text.count(begin))
    i = text.index(begin)
    j = text.index("\\end{tabular}", i) + len("\\end{tabular}")
    return text[:i] + "\\resizebox{\\textwidth}{!}{%\n" + text[i:j] + "%\n}" + text[j:]


def turn(text: str, label: str) -> str:
    """Set the table that carries `label` sideways on a page of its own."""
    k = text.index("\\label{%s}" % label)
    i = text.rindex("\\begin{table}[htbp]", 0, k)
    j = text.index("\\end{table}", k)
    return (text[:i] + "\\begin{sidewaystable}[p]" + text[i + len("\\begin{table}[htbp]"):j]
            + "\\end{sidewaystable}" + text[j + len("\\end{table}"):])


sup = fit_width(sup, "\\begin{tabular}{@{}llrrrrrrrr@{}}")
sup = fit_width(sup, "\\begin{tabular}{@{}rrrrrrrrrr@{}}")
sup = turn(sup, "tab:per_seed")
sup = turn(sup, "tab:per_seed_followup")
sup = rep(sup, r"""It pairs \texttt{predictive\_covariance="passthrough"} with an untied \texttt{decode\_mode="diagonal\_chunked"} readout""",
          r"""It pairs \texttt{predictive\_\allowbreak covariance=\allowbreak "passthrough"} with an untied \texttt{decode\_\allowbreak mode=\allowbreak "diagonal\_\allowbreak chunked"} readout""")

# --------------------------------------------------------------------------------------------
# 4. Consistency checks on the result
# --------------------------------------------------------------------------------------------
labels = re.findall(r"\\label\{([^}]+)\}", sup)
dups = sorted({l for l in labels if labels.count(l) > 1})
assert not dups, dups
local = set(labels)
missing = []
for m in re.finditer(r"\\(?:ref|eqref)\{([^}]+)\}", sup):
    lab = m.group(1)
    if lab.startswith("M-"):
        if lab[2:] not in MAIN_LABELS:
            missing.append(lab)
    elif lab not in local:
        missing.append(lab)
assert not missing, sorted(set(missing))
assert "GL(K)_attention_v2" not in sup and "Gauge-Covariant Gaussian Attention" not in sup
io.open(D + "agent_message_passing_supplement.tex", "w", encoding="utf-8", newline="\n").write(sup)
n_m = len(re.findall(r"\\(?:ref|eqref)\{M-", sup))
print("written: %d lines, %d labels, %d references into the main text" % (sup.count("\n") + 1, len(labels), n_m))
