---
type: theme
title: "Collective agents literature map"
aliases:
  - "Collective agents reference map"
tags:
  - cluster/multi-agent
  - cluster/vfe
  - cluster/social-physics
  - cluster/info-geometry
  - project/multi-agent
  - project/social-physics
status: draft
created: 2026-11-10
updated: 2026-12-13
---

# Collective agents literature map

This page is a reading map for 256 references on communication, coherence and collective agents. They were ingested on November 10, 2026; 109 have a local PDF and the others are recorded from their abstracts, from bibliography reading records, or from their bibliographic records alone. Each source note states its reading basis. The map groups the references by the question they answer and describes what each group of sources covers.

Related sources that were already in the vault are gathered in [[Active inference communication and collective boundaries]] and in the concept pages [[Markov Blanket]], [[Collective active inference]], [[Coarse Graining]], [[Renormalization group flow]], [[Opinion dynamics]] and [[Rational inattention]]. Those are not repeated here.

> [!note] Editorial: scope of the notes
> The source notes were written from the first pages of the local PDFs, from abstracts and from bibliography reading records. They are not page-by-page readings, and a note built on an abstract or a record says so. Claims in the wiki that need more than a note supports should return to the source.

## Communication as action, signs and shared worlds

These sources treat an utterance, a sign or a trace left in the environment as an act with consequences for other agents. They cover speech acts, the grounding of symbols, stigmergy, strategic signaling, shared intentionality and the cultural scaffolding of expectations, together with active-inference models of belief sharing and cumulative culture.

- [[lindley-1956-measure-information-provided]] (Lindley 1956): The paper introduces a measure of the information an experiment provides, derived from Shannon's work and defined relative to a prior distribution over the parameter space, and applies it to compare experiments and to design them.
- [[grasse-1959-reconstruction-nid-coordinations]] (Grassé 1959): A 1959 article in Insectes Sociaux on nest reconstruction and coordination among individuals in two termite taxa, whose title announces a theory of stigmergy as an interpretation of the behavior of building termites.
- [[austin-1962-how-do-things]] (Austin 1962): A book first published in 1962 by Clarendon Press, Oxford; the record is a library catalog entry and the text itself was not read.
- [[jeffrey-1965-logic-decision]] (Jeffrey 1965): A 1965 book by Richard C. Jeffrey published by McGraw-Hill, with a second edition from University of Chicago Press in 1983.
- [[crawford-1982-strategic-information-transmission]] (Crawford and Sobel 1982): The paper models strategic communication between a better-informed sender, who sends a possibly noisy signal, and a receiver, who then acts in a way that determines the welfare of both.
- [[harnad-1990-symbol-grounding-problem]] (Harnad 1990): A 1990 paper in Physica D on the symbol grounding problem, a problem of how symbols acquire meaning.
- [[theraulaz-1999-brief-history-stigmergy]] (Theraulaz and Bonabeau 1999): A historical account of stigmergy, a class of mechanisms mediating interactions among animals, in the context of social insects, with a discussion of two kinds: quantitative and qualitative stigmergy.
- [[tomasello-2005-understanding-sharing-intentions]] (Tomasello et al. 2005): A target article proposing that the difference between human cognition and that of other species is shared intentionality, the ability to take part in collaborative activities with shared goals and intentions.
- [[griffiths-2007-language-evolution-iterated]] (Griffiths and Kalish 2007): The paper analyzes iterated learning, in which each learner acquires a language from the previous one, for Bayesian learners that combine a prior with linguistic data.
- [[pearl-2009-causality-models-reasoning]] (Pearl 2009): A monograph, in its second edition of 2009, presenting the probabilistic, manipulative, counterfactual and structural approaches to causation as a mathematical theory with tools relating causal connections to statistical associations, according to the...
- [[heylighen-2016-stigmergy-universal-coordination]] (Heylighen 2016): An article in Cognitive Systems Research, volume 38, on stigmergy as a coordination mechanism, with the title naming definition and components as its subject.
- [[ramstead-2016-cultural-affordances-scaffolding]] (Ramstead et al. 2016): A conceptual framework for how human agents engage with cultural affordances, extending the notion of affordance to sociocultural forms of life and giving a multilevel account of how affordances are learned and transmitted.
- [[sasaki-2017-cumulative-culture-can]] (Sasaki and Biro 2017): An experiment with homing pigeons shows that groups whose members are repeatedly replaced improve their homing performance over generations, which the authors read as cumulative culture arising from collective intelligence.
- [[constant-2019-regimes-expectations-active]] (Constant et al. 2019): The paper introduces "deontic value", a construct built on active inference and Markov decision processes, to model how people acquire shared expectations about how to behave in normalized social settings, and so to formalize social conformity.
- [[veissiere-2020-thinking-through-other]] (Veissière et al. 2020): A target article that integrates shared expectations, patterned attention, cultural evolution and implicit learning in the variational free-energy framework, and proposes that humans acquire culture by inferring other agents' expectations, a process the...
- [[kastel-2023-small-steps-mankind]] (Kastel et al. 2023): The paper gives a deep active inference model of cultural transmission as bidirectional communication that induces generalized synchrony between interlocutors' beliefs, with agents also choosing whom to talk to, and simulates cumulative culture.
- [[catal-2025-belief-sharing-blessing]] (Çatal et al. 2025): The paper models communication between active-inference agents as belief sharing, in which one agent's beliefs become an observation modality for another.
- [[nomura-2026-social-reality-construction]] (Nomura and Horii 2026): The paper proposes a multi-agent simulation model, grounded in active inference and run on a structured social network, in which agents form social priors by communicating with neighbors and also create new observations that others may adopt.

## Active inference, expected free energy and Markov blankets

This group holds active-inference sources: expected free energy and its variants, deep and hierarchical generative models, the particular partition and the debate on whether sparse coupling yields a blanket, multiscale and morphogenetic applications, and renormalizing generative models. It also holds the sources on conditional independence and on the decay of conditional mutual information, which bear on the definition of an approximate blanket.

- [[pearl-1988-probabilistic-reasoning-intelligent]] (Pearl 1988): A 1988 book from Morgan Kaufmann on probabilistic reasoning in intelligent systems and networks of plausible inference, as its title establishes.
- [[kiebel-2008-hierarchy-time-scales]] (Kiebel et al. 2008): The paper proposes that cortical anatomy recapitulates a temporal hierarchy in the dynamics of environmental states, with fast sensory processing at the lowest level and slow contextual changes at the highest, and supports this with a perceptual-inference...
- [[friston-2015-active-inference-epistemic-value]] (Friston et al. 2015): A formal treatment of choice in which agents minimize the expected free energy of future outcomes, with the quality of a policy decomposed into extrinsic and epistemic value.
- [[durant-2017-long-term-stochastic]] (Durant et al. 2017): An experimental study of planarian regeneration reporting that a brief perturbation of endogenous bioelectric networks permanently rewrites the regenerated anterior-posterior pattern.
- [[friston-2017-deep-temporal-models]] (Friston et al. 2017): A review that builds active inference on deep temporal generative models, in which a state at one hierarchical level entails a sequence of transitions in the level below, and simulates behavior and electrophysiology in reading.
- [[pezzulo-2018-hierarchical-active-inference]] (Pezzulo et al. 2018): An opinion article proposing that control and motivation in the brain are complementary aspects, goal propagation and prioritization, of active inference under deep generative models.
- [[hesp-2019-multi-scale-view]] (Hesp et al. 2019): A book chapter reviewing what the free-energy principle implies for the self-organization of living systems across temporal and spatial scales, from cells to organisms and societies, with evolution cast as Bayesian model selection.
- [[kuchling-2020-morphogenesis-bayesian-inference]] (Kuchling et al. 2020): The paper applies the variational free energy principle to morphogenesis, treating cells as information-processing agents whose pattern formation is driven by maximizing model evidence, and uses simulations to reproduce experimental manipulations of...
- [[kuwahara-2020-clustering-conditional-mutual]] (Kuwahara et al. 2020): The paper proves that quantum Gibbs states of spin systems above a threshold temperature are approximate quantum Markov networks, with conditional mutual information decaying exponentially with distance for short-range interactions and as a power law for...
- [[rosas-2020-causal-blankets-algorithmic]] (Rosas et al. 2020): The paper introduces causal blankets, a data-driven way to identify perception-action loops using computational mechanics.
- [[friston-2021-parcels-particles-markov]] (Friston et al. 2021): A technical note that uses Markov blankets and the renormalization group to argue that much of the phenomenology of network neuroscience is an emergent property of a particular partition of neuronal states over progressively coarser scales.
- [[friston-2021-sophisticated-inference]] (Friston et al. 2021): The paper develops a sophisticated form of active inference that uses a recursive form of expected free energy, so that an agent holds beliefs about what it would believe after future actions.
- [[friston-2021-stochastic-chaos-markov]] (Friston et al. 2021): The paper takes the Lorenz system as a random dynamical system with a nonequilibrium steady-state density and tries to derive, rather than assume, a Markov blanket partition for it.
- [[kaufmann-2021-active-inference-model]] (Kaufmann et al. 2021): The paper builds a minimal agent-based model of active-inference agents and measures collective performance as agents gain Theory of Mind and goal alignment.
- [[ramstead-2021-multiscale-integration-beyond]] (Ramstead et al. 2021): A philosophy-of-cognition paper that uses the Markov blanket formalism of the free energy principle to argue that cognitive boundaries are nested and multiple, a compromise between internalist and externalist readings.
- [[friston-2022-very-particular-comment]] (Friston 2022): A short reply to a critique by Aguilera, Millidge, Tschantz and Buckley of the physics of the free energy principle.
- [[heins-2022-sparse-coupling-markov]] (Heins and Costa 2022): A commentary on a critique of the free energy principle that derives conditions under which sparse causal coupling does or does not give a Markov blanket in the steady-state density, for Gaussian steady states.
- [[levin-2022-technological-approach-mind]] (Levin 2022): A Perspective introducing TAME, the Technological Approach to Mind Everywhere, a framework for understanding and manipulating cognition in unconventional substrates, treating agency as a continuous rather than binary property.
- [[aguilera-2023-free-energy-principle]] (Aguilera et al. 2023): This is the authors' reply to commentaries on their earlier technical critique of one theory of Bayesian mechanics within the free energy principle.
- [[aguilera-2023-knitting-markov-blanket]] (Aguilera et al. 2023): The paper tests whether sparse connectivity yields a Markov blanket in the steady-state density of nonequilibrium systems, using a pair of coupled Lorenz systems and a nonequilibrium Ising model.
- [[friston-2023-path-integrals-particular]] (Friston et al. 2023): The paper gives a path-integral formulation of the free energy principle, with densities over paths instead of states.
- [[sang-2025-stability-mixed-state]] (Sang and Hsieh 2025): The authors propose the Markov length, the scale at which quantum conditional mutual information decays exponentially, as the mixed-state analog of the energy gap for characterizing phases and transitions.
- [[champion-2026-reframing-expected-free]] (Champion et al. 2026): The paper formalizes the problem of deriving the several known formulations of the expected free energy in active inference from one root definition, and analyzes two candidate root definitions.
- [[chou-2026-systematic-empirical-comparison]] (Chou et al. 2026): A 2026 article in the Journal of Mathematical Psychology whose title states a comparison of active-inference and reinforcement-learning models of decision-making under uncertainty.
- [[de-vries-2026-active-inference-physical]] (Vries 2026): An argument that active inference grounded in the free energy principle gives a basis for physical AI agents, realized by reactive message passing on factor graphs.
- [[nuijten-2026-what-type-inference]] (Nuijten et al. 2026): The paper shows that the variational free energy of a generative model augmented with epistemic priors equals the free energy of the predictive model plus entropy-correction terms, and that expected-free-energy planning needs these epistemic corrections...
- [[zaghw-2026-renormalising-generative-models]] (Zaghw et al. 2026): A self-contained, derivation-oriented account of renormalising generative models (RGMs) for discrete active inference, with an open verified implementation.

## Double counting, fusion and naive social learning

Estimation theory and economics reached the same problem from two sides: information that travels along several paths is counted more than once unless the receiver models the paths. The sources cover track-to-track correlation and decentralized data fusion, Gaussian belief propagation, consensus filters, persuasion bias, correlation neglect, naive herding and learning, echo chambers, and the value of public information.

- [[kalman-1960-approach-linear-filtering]] (Kalman 1960): The paper re-examines linear filtering and prediction using the Bode-Shannon representation of random processes and the state-transition method for dynamic systems.
- [[bar-shalom-1981-track-track-correlation]] (Bar-Shalom 1981): A two-page note on testing whether two tracks represent the same target, which presents a test that accounts for correlation between the two tracks' state estimates.
- [[lai-1982-least-squares-estimates]] (Lai and Wei 1982): The paper establishes strong consistency and asymptotic normality of least squares estimates when the regressors are stochastic, under weak assumptions on regressors and errors, and applies the results to interval estimation and to recursive identification...
- [[bar-shalom-1986-effect-common-process]] (Bar-Shalom and Campo 1986): A short note on how common process noise affects the fusion of state estimates of one target from two sensors that each run their own tracking subsystem.
- [[grime-1994-data-fusion-decentralized]] (Grime and Durrant-Whyte 1994): A 1994 article in Control Engineering Practice on data fusion in decentralized sensor networks, as its title and venue establish.
- [[weiss-2001-correctness-belief-propagation]] (Weiss and Freeman 2001): An analysis of loopy belief propagation when the graph's nodes are jointly Gaussian, with an analytical relation between true and loopy posteriors, sufficient conditions for convergence, and the result that converged propagation gives correct posterior...
- [[morris-2002-social-value-public]] (Morris and Shin 2002): A study of the welfare effect of public information when agents want their actions to match an underlying state and also to coordinate with one another through a strategic complementarity.
- [[demarzo-2003-persuasion-bias-social]] (DeMarzo et al. 2003): A boundedly rational model of opinion formation on a social network in which agents fail to adjust for repetition in the information they receive (persuasion bias).
- [[olfati-saber-2005-distributed-kalman-filter]] (Olfati-Saber 2005): The paper reduces distributed Kalman filtering for sensor networks to two dynamic consensus problems, on weighted measurements and on inverse-covariance matrices, and shows that a network of micro-Kalman filters then matches the central filter when the...
- [[carroll-2006-measurement-error-nonlinear]] (Carroll et al. 2006): A book on measurement error in nonlinear models.
- [[eyster-2010-naive-herding-rich]] (Eyster and Rabin 2010): A social-learning model in which people naively believe that each earlier action reflects only that person's private information, so that early signals are overweighted.
- [[galeotti-2010-law-few]] (Galeotti and Goyal 2010): The paper starts from the empirical finding that most individuals get most of their information from a small group of influencers who differ little in observable traits, and builds a model in which that pattern arises in equilibrium.
- [[golub-2010-naive-learning-social]] (Golub and Jackson 2010): The paper studies agents who receive independent noisy signals about a variable and then communicate in a network, updating by repeatedly averaging their neighbors' opinions.
- [[hendrickx-2010-distributed-anonymous-discrete]] (Hendrickx et al. 2010): The paper defines a model of deterministic computation by a network of identical, anonymous nodes with bounded memory that know only their own neighbors, and characterizes which functions of the nodes' initial values such a network can compute.
- [[bamieh-2012-coherence-large-scale]] (Bamieh et al. 2012): The paper asks whether local feedback can keep large networks coherent under stochastic disturbances, and shows that for consensus and vehicular formations on regular lattices the answer depends on the spatial dimension.
- [[mossel-2016-efficient-bayesian-learning]] (Mossel et al. 2016): A group of Bayesian agents on a connected graph each holds a Gaussian private signal of a common real-valued state, repeatedly announces its current estimate to its neighbors, and updates by Bayes' rule.
- [[madsen-2018-large-networks-rational]] (Madsen et al. 2018): An agent-based simulation study showing that echo chambers can form among agents that update their beliefs by Bayes' rule without cognitive error, and that larger networks promote rather than reduce their growth.
- [[enke-2019-correlation-neglect-belief]] (Enke and Zimmermann 2019): An experimental paper showing that many people treat correlated signals as if they were independent when updating beliefs, which makes beliefs overly sensitive to well-connected information sources.
- [[nguyen-2020-echo-chambers-epistemic]] (Nguyen 2020): The article distinguishes two social epistemic structures that discussions of post-truth and fake news tend to run together: epistemic bubbles, in which relevant voices are left out, and echo chambers, in which they are actively excluded and discredited.
- [[boudourides-2026-boundary-value-friedkin]] (Boudourides 2026): A preprint that casts Friedkin-Johnsen opinion dynamics on directed weighted networks as a discrete boundary-value problem, with fully stubborn agents as boundary nodes, and derives influence-based broadcasting and reception measures from a Green operator.
- [[murray-watters-2026-decay-impact-network]] (Murray-Watters et al. 2026): The paper derives an approximation to the total equilibrium impact of one node on another in forced linear diffusion models, showing that to first order it is a product of eigenvector centralities times a factor that falls exponentially with network...

## Spectral partitions, eigenvalue bounds and analytic tools

Comparing an internal relaxation rate with an outward one calls for spectral clustering and its guarantees, bounds on eigenvalues and on the rotation of invariant subspaces under perturbation, and the decay of the entries of inverses of banded or localized matrices. A few general analytic references are filed here as well.

- [[sheppard-1899-application-error-cases]] (Sheppard 1899): A memoir applying the theory of error to statistical data whose frequency curves are approximately normal, including the joint frequencies of correlated attributes.
- [[temple-1928-rayleigh-principle-applied]] (Temple 1928): Temple examines and extends Rayleigh's method of approximating the frequency of the gravest vibration mode of a continuous system from a trial function, and devises an upper bound on the error of the approximation.
- [[kato-1949-upper-lower-bounds]] (Kato 1949): A 1949 article by Tosio Kato in the Journal of the Physical Society of Japan on upper and lower bounds of eigenvalues.
- [[loomis-1949-inequality-related-isoperimetric]] (Loomis and Whitney 1949): A two-page 1949 note in the Bulletin of the American Mathematical Society on an inequality related to the isoperimetric inequality, as its title states.
- [[aronszajn-1950-reproducing-kernels]] (Aronszajn 1950): A 1950 article in the Transactions of the American Mathematical Society on the theory of reproducing kernels, as the title and venue establish.
- [[davis-1970-rotation-eigenvectors-perturbation]] (Davis and Kahan 1970): A study of how far the invariant subspaces of a Hermitian operator can move under a small perturbation, characterized through angles between subspaces and bounded using an eigenvalue gap.
- [[combes-1973-asymptotic-behaviour-eigenfunctions]] (Combes and Thomas 1973): A 1973 paper in Communications in Mathematical Physics on the asymptotic behavior of eigenfunctions of multiparticle Schrödinger operators, as its title states.
- [[stewart-1973-error-perturbation-bounds]] (Stewart 1973): The paper describes a technique for error bounds on characteristic subspaces in the eigenvalue problem, the generalized eigenvalue problem and the singular value decomposition, based on an iterative process for generating the subspaces.
- [[demko-1984-decay-rates-inverses]] (Demko et al. 1984): A proof, via spectral theory and classical approximation theory, that entries of the inverse of a band matrix decay exponentially, with a rate given in terms of the spectrum.
- [[jaffard-1990-proprietes-matrices-bien]] (Jaffard 1990): The paper studies two classes of infinite matrices whose entries decay exponentially or polynomially away from the diagonal, and shows that invertibility on $\ell^2$ implies the inverse has the same type of decay.
- [[lieb-2001-analysis]] (Lieb and Loss 2001): A graduate textbook in analysis in the American Mathematical Society series Graduate Studies in Mathematics, second edition.
- [[kannan-2004-clusterings-good-bad]] (Kannan et al. 2004): The paper develops a bicriteria measure of clustering quality and analyzes a popular spectral clustering algorithm, with worst-case guarantees for one variant.
- [[newman-2006-modularity-community-structure]] (Newman 2006): The paper reformulates the modularity quality function for network divisions in terms of the eigenvectors of a modularity matrix, which yields a spectral algorithm for community detection.
- [[carlsson-2010-characterization-stability-convergence]] (Carlsson and Mémoli 2010): A paper on hierarchical clustering that treats dendrograms as ultrametrics and states an existence and uniqueness theorem, according to the abstract.
- [[olver-2010-nist-handbook-mathematical]] (Olver et al. 2010): A reference handbook of mathematical functions, edited by Olver, Lozier, Boisvert and Clark, published by Cambridge University Press in 2010 with an online version.
- [[jiang-2011-statistical-ranking-combinatorial]] (Jiang et al. 2011): The paper introduces HodgeRank, a method for ranking incomplete and imbalanced data, which represents pairwise comparisons as edge flows on a graph and splits them orthogonally using combinatorial Hodge theory.
- [[kivela-2014-multilayer-networks]] (Kivelä et al. 2014): A review of multilayer networks that gives a general framework and a dictionary relating terms such as multiplex networks, interdependent networks and networks of networks, and surveys diagnostics, models and dynamical processes on such networks.
- [[oveis-gharan-2014-partitioning-expanders]] (Gharan and Trevisan 2014): The paper proves a robust version of the fact that the $k$-th smallest eigenvalue of the normalized Laplacian is positive exactly when the graph has fewer than $k$ components, and gives a simple spectral algorithm that finds the corresponding partition.

## Closure, lumpability and model reduction

When is a coarse description of a stochastic system itself Markov, and what is lost when it is not? These sources cover reversibility and the Markov chain tree theorem, state-space realization and canonical correlations, near-complete decomposability, averaging and homogenization for slow and fast variables, informational closure, dynamical independence and the definition of a macrostate, and graphical models for time series with latent variables.

- [[hotelling-1936-relations-two-sets]] (Hotelling 1936): A 1936 Biometrika article of 57 pages on relations between two sets of variates, cited for the name and origin of canonical correlations.
- [[wilks-1938-large-sample-distribution]] (Wilks 1938): A three-page 1938 paper on the large-sample distribution of the likelihood ratio for composite hypotheses.
- [[gel-fand-1959-calculation-amount-information]] (Gel'fand and Yaglom 1959): A translated article, from a Russian original of 1957, on the amount of information that one random function contains about another, as its title and venue establish.
- [[ho-1966-effective-construction-linear]] (Ho and Kalman 1966): A 1966 article in Regelungstechnik whose title concerns constructing linear state-variable models from input/output functions.
- [[akaike-1975-markovian-representation-stochastic]] (Akaike 1975): The paper analyzes the information interface between the future and the past of a discrete-time stochastic process by canonical correlation analysis, and obtains two extreme Markovian representations whose states are the canonical variables of the past...
- [[courtois-1977-decomposability-queueing-computer]] (Courtois 1977): A 1977 monograph in the ACM Monograph Series, published by Academic Press, on decomposability with applications to queueing and computer systems, as its title and series record state.
- [[kelly-1979-reversibility-stochastic-networks]] (Kelly 1979): A 1979 book on reversibility and stochastic networks, in the Wiley Series in Probability and Mathematical Statistics.
- [[haken-1983-synergetics-introduction]] (Haken 1983): A 1983 book in the Springer Series in Synergetics.
- [[anantharam-1989-proof-markov-chain]] (Anantharam and Tsoucas 1989): A 1989 note in Statistics & Probability Letters giving a proof of the Markov chain tree theorem, as its title states.
- [[scharf-1998-wiener-filters-canonical]] (Scharf and Thomas 1998): Canonical correlations decompose the Wiener filter into a whitening transform coder, a canonical filter and a coloring decoder, and the resulting canonical coordinates are the ones reduced in rank and quantized in a finite-precision version of the...
- [[dahlhaus-2000-graphical-interaction-models]] (Dahlhaus 2000): The paper extends undirected conditional-independence graphs from multivariate data to multivariate time series, with edges identified by partial spectral coherence.
- [[givon-2004-extracting-macroscopic-dynamics]] (Givon et al. 2004): A review of how coarse-grained, macroscopic behavior of a time-evolving system can be determined from its microscopic description, covering model systems where this can be done explicitly and emerging algorithms for extracting effective lower-dimensional...
- [[berglund-2006-noise-induced-phenomena]] (Berglund and Gentz 2006): A book in Springer's Probability and Its Applications series on noise-induced phenomena in slow-fast dynamical systems, treated through sample paths, as the title and series establish.
- [[bertschinger-2006-information-closure-systems]] (Bertschinger et al. 2006): A workshop-proceedings chapter on information and closure in systems theory, as the title and venue establish.
- [[eichler-2006-fitting-graphical-interaction]] (Eichler 2006): The paper proposes parametric graphical interaction models for multivariate stationary Gaussian time series, defined through inverse covariances, and shows they correspond to vector autoregressive models under conditional independence constraints given by...
- [[pavliotis-2008-multiscale-methods-averaging]] (Pavliotis and Stuart 2008): A 2008 book in the Springer series Texts in Applied Mathematics (volume 53), on averaging and homogenization in multiscale problems, as its title and series establish.
- [[chandrasekaran-2012-latent-variable-graphical]] (Chandrasekaran et al. 2012): The paper studies jointly Gaussian observed and latent variables when only the observed variables' statistics are available.
- [[barnett-2023-dynamical-independence-discovering]] (Barnett and Seth 2023): The paper defines emergence of a coarse-grained macroscopic variable as dynamical independence: the macro process follows dynamical laws of its own, quantified by a transformation-invariant information-theoretic measure of dynamical dependence.
- [[shalizi-2025-what-macrostate-subjective]] (Shalizi and Moore 2025): The paper argues that thermodynamic macrostates are both subjective and objective: they form the unique maximal partition of phase space that is consistent with the chosen observations and obeys a Markov process, and they coincide with the causal states of...
- [[rosas-2026-symmetry-hierarchical-emergence]] (Rosas 2026): For discrete-state Markov processes, equivariance of the transition kernel under a finite group makes the orbit variable informationally closed, with one closed level per subgroup, and an equivariant hidden Markov model carries exact Bayesian filters on those levels; read from the arXiv preprint.

## Potential games and stochastic approximation

These sources concern dynamics in which agents revise choices by noisy better replies. They give the theory of potential and near-potential games, logit-response and statistical-mechanics treatments of strategic interaction, the stochastic-approximation theorems that connect a recursion with noise to its mean-field map, and the design of payoff functions for members of a collective.

- [[blume-1993-statistical-mechanics-strategic]] (Blume 1993): A study of strategic interaction among players on a lattice, each interacting directly with finitely many neighbors, under stochastic strategy revision processes.
- [[monderer-1996-potential-games]] (Monderer and Shapley 1996): A 1996 article in Games and Economic Behavior on potential games, listed in zbMATH and Crossref.
- [[kushner-1997-stochastic-approximation-algorithms]] (Kushner and Yin 1997): A 1997 Springer book on stochastic approximation algorithms and their applications.
- [[benaim-1999-dynamics-stochastic-approximation]] (Benaïm 1999): A 68-page chapter in the Séminaire de Probabilités XXXIII volume (Lecture Notes in Mathematics 1709) on the dynamics of stochastic approximation algorithms, as the title and records establish.
- [[wolpert-2001-optimal-payoff-functions]] (Wolpert and Tumer 2001): A treatment of how to set the payoff utilities of the individual processes in a distributed collective so that self-interested optimization yields high value of a given world utility, within the Collective Intelligence framework.
- [[alos-ferrer-2010-logit-response-dynamics]] (Alós-Ferrer and Netzer 2010): The paper characterizes the stochastically stable states of logit-response learning dynamics in games, with an arbitrary specification of which players may revise at each step.
- [[candogan-2013-dynamics-near-potential]] (Candogan et al. 2013): The paper quantifies how far the dynamical properties of potential games carry over to games that are close to a potential game, for better and best response, logit response and fictitious play.
- [[arefizadeh-2024-characterizations-potential-ordinal]] (Arefizadeh et al. 2024): A preprint on necessary and sufficient conditions for a game to admit a potential function, extended from one-dimensional to multi-dimensional action spaces, with a construction of the potential from players' cost differences and sufficient conditions for...

## Synchronization, balance and frustration

Consistency of pairwise translations around cycles is a synchronization problem. The sources are the spectral and semidefinite approaches to angular and group synchronization, structural balance of signed graphs and its generalization to gain graphs, and the frustration of a plaquette in spin glasses.

- [[harary-1953-notion-balance-signed]] (Harary 1953): A 1953 paper in the Michigan Mathematical Journal on the notion of balance of a signed graph, as its title and venue establish.
- [[cartwright-1956-structural-balance-generalization]] (Cartwright and Harary 1956): A paper in Psychological Review whose title presents it as a generalization of Heider's theory of structural balance.
- [[toulouse-1977-frustration-effect-spin]] (Toulouse 1977): A 1977 paper on the frustration effect in spin glasses, as its title and venue establish.
- [[zaslavsky-1989-biased-graphs-bias]] (Zaslavsky 1989): A 1989 paper on biased graphs, treating bias, balance and gains, as its title and venue establish.
- [[singer-2011-angular-synchronization-eigenvectors]] (Singer 2011): The paper treats recovery of unknown angles from noisy measurements of their pairwise offsets, mod $2\pi$, and gives an eigenvector method and a semidefinite relaxation that tolerate many outlier measurements.
- [[abbe-2018-group-synchronization-grids]] (Abbe et al. 2018): The paper studies when unknown elements of a compact group, attached to the vertices of a graph, can be recovered from noisy observations of their differences along edges, with the graph taken to be a $d$-dimensional grid.

## Random fields, phase ordering and long-range order

Whether a population with quenched disorder or long-range coupling can order, and how domains coarsen when it does, is classical statistical mechanics. This group holds the Imry and Ma argument and its rigorous forms, correlation lengths of the random-field Ising model, phase-ordering kinetics, the exact solution of the planar Ising model, long-range one-dimensional models, and models of dialect and language competition that use the same mechanisms.

- [[onsager-1944-crystal-statistics-two]] (Onsager 1944): The paper computes the zero-field partition function of the two-dimensional Ising model exactly, and finds an order-disorder transition at a temperature fixed by a condition on the two coupling strengths.
- [[dyson-1969-existence-phase-transition]] (Dyson 1969): A 1969 paper in Communications in Mathematical Physics on a phase transition in a one-dimensional Ising ferromagnet.
- [[fisher-1972-critical-exponents-long]] (Fisher et al. 1972): A renormalization-group derivation of critical exponents for $d$-dimensional systems with an $n$-component order parameter and attractive interactions decaying as $r^{-(d+\sigma)}$.
- [[imry-1975-random-field-instability]] (Imry and Ma 1975): The letter considers phase transitions where the field conjugate to the order parameter is static and random, and shows that for a continuous symmetry the ordered state is unstable to an arbitrarily weak random field below four dimensions.
- [[allen-1979-microscopic-antiphase-boundary]] (Allen and Cahn 1979): A 1979 Acta Metallurgica article by Allen and Cahn whose title states a microscopic theory of antiphase boundary motion and its application to coarsening of antiphase domains.
- [[bricmont-1988-phase-transition-3d]] (Bricmont and Kupiainen 1988): A mathematical physics article whose title concerns a phase transition in the three-dimensional random field Ising model.
- [[aizenman-1989-rounding-first-order]] (Aizenman and Wehr 1989): The letter argues generally that in two dimensions quenched randomness eliminates discontinuities in the density of the variable conjugate to the fluctuating parameter, with analogous results for continuous symmetry breaking up to $d\le 4$.
- [[aizenman-1990-rounding-effects-quenched]] (Aizenman and Wehr 1990): A 1990 article in Communications in Mathematical Physics by Aizenman and Wehr on the effects of quenched randomness on first-order phase transitions.
- [[bray-1994-phase-ordering-kinetics]] (Bray 1994): A review of phase-ordering dynamics, the growth of order by domain coarsening after a quench into a broken-symmetry phase, centered on the scaling regime at long times and on topological defects.
- [[bleher-1995-purity-limiting-gibbs]] (Bleher et al. 1995): A journal article in statistical physics on the purity of the limiting Gibbs state of the Ising model on the Bethe lattice.
- [[fisher-2001-nonequilibrium-dynamics-random]] (Fisher et al. 2001): The paper studies the nonequilibrium dynamics of classical random Ising chains with an asymptotically exact real-space renormalization group, and computes many universal properties of domain-wall coarsening.
- [[castello-2006-ordering-dynamics-two]] (Castelló et al. 2006): The paper extends the voter model with a third, mixed state alongside the two equivalent states, motivated by language competition where the mixed state stands for bilingualism.
- [[burridge-2017-spatial-evolution-human]] (Burridge 2017): A spatial model of language change in which dialect boundaries behave like interfaces with surface tension, reproducing several observations of dialectologists and yielding an analytical form for Séguy's curve.
- [[ding-2023-correlation-length-two]] (Ding and Wirth 2023): A mathematical result on the correlation length of the two-dimensional random field Ising model with i.i.d.
- [[ding-2026-phase-transition-critical]] (Ding et al. 2026): A mathematical study of the two-dimensional random field Ising model in a box of side $N$ with Gaussian field of variance $\epsilon^2$, giving a phase transition in the boundary influence at the critical temperature and the behavior of the correlation...

## Information contraction, hypercontractivity and broadcasting

How fast information about a source is lost along a chain or a tree of noisy channels is measured by contraction coefficients of divergences. The sources cover strong data-processing inequalities and their comparison, maximal correlation and hypercontractivity, logarithmic Sobolev inequalities, and the reconstruction problem for broadcasting on trees and on random directed acyclic graphs.

- [[gross-1975-logarithmic-sobolev-inequalities]] (Gross 1975): A 1975 paper in the American Journal of Mathematics cited for the Gaussian logarithmic Sobolev inequality.
- [[ahlswede-1976-spreading-sets-product]] (Ahlswede and Gács 1976): The paper studies, for i.i.d. pairs of finite-range random variables with positive joint distribution, how large a set $\mathscr{B}$ must be when the conditional probability of landing in it, given that the first coordinate lies in $\mathscr{A}$, exceeds a...
- [[evans-1999-signal-propagation-noisy]] (Evans and Schulman 1999): The paper bounds how fast the information carried by a signal decays as it crosses a noisy channel, and uses the bound to prove depth lower bounds for reliable computation in von Neumann's noisy circuit model.
- [[evans-2000-broadcasting-trees-ising]] (Evans et al. 2000): The paper studies reconstruction of a root bit sent down a noisy tree, and establishes a sharp threshold for general infinite trees in terms of the percolation critical probability.
- [[mossel-2001-reconstruction-trees-beating]] (Mossel 2001): The paper studies the transmission of a symbol from the root of a noisy tree network through independent copies of a Markov channel on each edge, and asks whether the root symbol can be recovered from the symbols at depth $n$.
- [[anantharam-2013-maximal-correlation-hypercontractivity]] (Anantharam et al. 2013): The paper gives a geometric characterization of the Hirschfeld-Gebelein-Rényi maximal correlation of a pair of random variables and of the chordal slope at infinity of the boundary of their hypercontractivity ribbon.
- [[bakry-2014-analysis-geometry-markov]] (Bakry et al. 2014): A monograph in Springer's Grundlehren series on Markov diffusion operators, as the title and series establish.
- [[ledoux-2015-stein-method-logarithmic]] (Ledoux et al. 2015): The paper introduces functional inequalities that link relative entropy, the Stein kernel, relative Fisher information and the Wasserstein distance with respect to a reference distribution on $\mathbb{R}^d$.
- [[polyanskiy-2017-strong-data-processing]] (Polyanskiy and Wu 2017): A survey-and-extension note on strong data-processing inequalities: it reviews contraction coefficients of a single channel, then shows how per-channel inequalities combine into end-to-end bounds for Bayesian networks, with the bounds read as site...
- [[polyanskiy-2019-application-information-percolation]] (Polyanskiy and Wu 2019): The paper proves impossibility results for reconstruction on graphs by applying strong data-processing inequalities, bounding the mutual information between far-apart variables of a Markov random field by the probability of an open path in bond percolation.
- [[makur-2020-broadcasting-random-directed]] (Makur et al. 2020): A study of whether a single source bit can be reconstructed from the values at a deep layer of an infinite directed acyclic graph whose edges are noisy binary channels and whose vertices apply a Boolean processing function.
- [[makur-2020-comparison-contraction-coefficients]] (Makur and Zheng 2020): A study of contraction coefficients, the distribution-dependent constants that sharpen data processing inequalities for $f$-divergences into strong data processing inequalities, and of how the coefficients for different $f$ compare.

## Correlation lengths, light cones and decay of correlations

These sources bound how far and how fast influence spreads. They are the Lieb and Robinson bound with its classical and long-range versions, the passage from a spectral gap to exponential clustering, Ornstein and Zernike asymptotics and Green function asymptotics of random walks, uniqueness of Gibbs measures under weak dependence, sharpness of the percolation transition, random walks on trees, and the measured scale-free correlations of starling flocks.

- [[ornstein-1914-accidental-deviations-density]] (Ornstein and Zernike 1914): A 1914 paper in the Amsterdam Academy Proceedings whose title concerns accidental density deviations and opalescence at the critical point of a single substance.
- [[ney-1966-martin-boundary-random]] (Ney and Spitzer 1966): The paper gives a concrete realization of the Martin boundary for random walks on the integer lattice, through the asymptotic behavior of the relativized Green function.
- [[dobrushin-1968-description-random-field]] (Dobrushin 1968): A 1968 paper on describing a random field through conditional probabilities and on conditions for its regularity, as its title and venue establish.
- [[dobrushin-1970-prescribing-system-random]] (Dobrushin 1970): A 1970 paper on specifying a system of random variables through conditional distributions, as its title and venue establish.
- [[lieb-1972-finite-group-velocity]] (Lieb and Robinson 1972): A 1972 paper in Communications in Mathematical Physics on the finite group velocity of quantum spin systems, as its title states.
- [[marchioro-1978-velocity-perturbation-infinite]] (Marchioro et al. 1978): A 1978 article in the Journal of Statistical Physics on the velocity of a perturbation in infinite lattice systems.
- [[carne-1985-transmutation-formula-markov]] (Carne 1985): According to the zbMATH review, the paper proves a Markov-chain analogue of Hadamard's transmutation formula and uses it to give a short proof of the transition-probability inequality of Varopoulos (1985).
- [[varopoulos-1985-long-range-estimates]] (Varopoulos 1985): A 1985 paper on long-range estimates for Markov chains.
- [[lyons-1990-random-walks-percolation]] (Lyons 1990): The paper defines an average number of branches per vertex, the branching number, for an arbitrary infinite locally finite tree, and shows it governs random walk and percolation on the tree, where it marks phase transitions.
- [[lyons-1992-random-walk-random]] (Lyons and Pemantle 1992): The paper shows that, for certain random environments on an arbitrary infinite locally finite tree, transience or recurrence of a random walk is decided by the branching number of the tree.
- [[bubley-1997-path-coupling-technique]] (Bubley and Dyer 1997): A conference paper introducing path coupling, a variant of the coupling technique for bounding the mixing rates of Markov chains used in Markov chain Monte Carlo.
- [[campanino-2003-ornstein-zernike-finite]] (Campanino et al. 2003): A rigorous derivation of the Ornstein-Zernike asymptotic formula for the decay of the two-point function of finite-range Ising-type models on $\mathbb Z^d$ throughout the high-temperature region.
- [[biskup-2004-scaling-chemical-distance]] (Biskup 2004): A theorem on the graph distance within the infinite cluster of long-range percolation on $\mathbb Z^d$, showing that it grows as a power of the logarithm of the Euclidean distance when connection probabilities decay as a power with exponent between $d$ and...
- [[hastings-2004-locality-quantum-markov]] (Hastings 2004): The Letter considers gapped systems with quantum or Markov dynamics and nearly degenerate low-lying states, and proves a decomposition of ground or stationary state correlation functions into an exponentially decaying piece and a piece set by matrix...
- [[bravyi-2006-lieb-robinson-bounds]] (Bravyi et al. 2006): The paper draws consequences of the Lieb-Robinson bound, an effective light cone with exponentially decaying tails for local Hamiltonian evolution, for the speed at which correlations and entanglement can be generated.
- [[hastings-2006-spectral-gap-exponential]] (Hastings and Koma 2006): The paper relates the spectral gap above the ground state to the decay of ground-state correlations in quantum spin and fermion systems with short-range interactions, proving exponential clustering under the gap assumption and treating power-law...
- [[nachtergaele-2006-lieb-robinson-bounds]] (Nachtergaele and Sims 2006): The paper proves a Lieb-Robinson bound on the group velocity for a broad class of discrete quantum systems on a vertex set with a metric, and uses it to show that a nonvanishing spectral gap implies exponential clustering of correlations in the ground state.
- [[raz-2009-estimating-lieb-robinson]] (Raz and Sims 2009): The paper proves locality estimates of Lieb-Robinson type for classical systems of oscillators on a lattice, covering the harmonic case and several anharmonic perturbations with long-range interactions.
- [[cavagna-2010-scale-free-correlations]] (Cavagna et al. 2010): The paper reports measurements on large flocks of starlings showing that the range of velocity correlations between birds scales with the linear size of the flock, so that correlations are scale free.
- [[metivier-2014-spreading-perturbations-long]] (Métivier et al. 2014): Lieb-Robinson-type bounds for a large class of classical Hamiltonian lattice models, including interactions of arbitrarily long range.
- [[duminil-copin-2016-proof-sharpness-phase]] (Duminil-Copin and Tassion 2016): A new proof of sharpness of the phase transition for Bernoulli percolation and the Ising model, valid for infinite-range models on locally finite transitive infinite graphs.
- [[kuwahara-2020-strictly-linear-light]] (Kuwahara and Saito 2020): For quantum systems in $D$ spatial dimensions with interactions decaying as $R^{-\alpha}$, the paper proves a linear light cone for $\alpha>2D+1$ and gives a state-transfer protocol that violates it for $\alpha<2D+1$.
- [[tran-2020-hierarchy-linear-light]] (Tran et al. 2020): For quantum many-body systems with power-law interactions decaying as $1/r^\alpha$, the paper proves that different information-processing tasks obey linear light cones at different thresholds of $\alpha$, and that these thresholds are tight.
- [[ballu-2024-asymptotics-green-functions]] (Ballu 2024): A preprint deriving an asymptotic equivalent of the Green function of a discrete Markov-additive process with a finite set $E$, which gives a new proof of a 2020 result of Dussaule and generalizes the Ney-Spitzer theorem to a spatially non-homogeneous case.

## Products of random matrices and alternating projections

Relayed messages are transformed by a product of maps, and repeated fusion is a product of projections. This group holds the multiplicative ergodic theory of random matrix products and the theory of alternating projections in Hilbert space, including angles between subspaces, rates of convergence and the cases where products of projections fail to converge.

- [[friedrichs-1937-certain-inequalities-characteristic]] (Friedrichs 1937): A 1937 article in the Transactions of the American Mathematical Society on inequalities and characteristic value problems for analytic functions and functions of two variables.
- [[von-neumann-1950-functional-operators-volume]] (Neumann 1950): A volume of the Annals of Mathematics Studies series, number 22, on the geometry of orthogonal spaces, as its title and series establish.
- [[furstenberg-1960-products-random-matrices]] (Furstenberg and Kesten 1960): A 1960 article in The Annals of Mathematical Statistics on products of random matrices, as its title and venue establish.
- [[prager-1960-convergence-principle-hilbert]] (Práger 1960): A 1960 article in the Czechoslovak Mathematical Journal, written in Russian, on a convergence principle in Hilbert space, as the title and the records (Crossref, zbMATH Zbl 0090.08902, Czech Digital Mathematics Library) establish.
- [[halperin-1962-product-projection-operators]] (Halperin 1962): A 1962 note on products of projection operators, cited for Halperin's theorem on cyclic products of projections.
- [[amemiya-1965-convergence-random-products]] (Amemiya and Ando 1965): A 1965 paper in Acta Scientiarum Mathematicarum (Szeged) on convergence of random products of contractions in Hilbert space, as its title states.
- [[kesten-1966-additional-limit-theorems]] (Kesten and Stigum 1966): A 1966 article in The Annals of Mathematical Statistics on limit theorems for indecomposable multidimensional Galton-Watson processes.
- [[oseledets-1968-multiplicative-ergodic-theorem]] (Oseledets 1968): A 1968 article in the Transactions of the Moscow Mathematical Society, per its title on Lyapunov characteristic numbers for dynamical systems and a multiplicative ergodic theorem.
- [[guivarc-h-1985-frontiere-furstenberg-proprietes]] (Guivarc'h and Raugi 1985): A paper in French on the asymptotic behavior of products $X_n = Y_1 \cdots Y_n$ of independent, identically distributed random elements of a connected semisimple Lie group.
- [[kayalar-1988-error-bounds-method]] (Kayalar and Weinert 1988): A 1988 article on error bounds for the method of alternating projections, published in Mathematics of Control, Signals, and Systems.
- [[gol-dsheid-1989-lyapunov-indices-product]] (Gol'dsheid and Margulis 1989): A survey-length article on Lyapunov indices of products of random matrices.
- [[badea-2012-rate-convergence-method]] (Badea et al. 2012): The paper generalizes the cosine of the Friedrichs angle between two subspaces to a parameter for several closed subspaces of a Hilbert space and uses it to study the rate of the von Neumann-Halperin cyclic alternating projections.
- [[kopecka-2017-strange-products-projections]] (Kopecká and Paszkiewicz 2017): In every infinite-dimensional Hilbert space there exist three orthogonal projections onto closed subspaces such that, from any nonzero starting point, some sequence of applications of the three projections fails to converge in norm.

## Renormalization, aggregation and long memory

Coarse-graining has an information-theoretic reading and a time-series one. The sources connect the renormalization group with principal components, mutual information and the information bottleneck, report coarse-graining of neural populations, and treat the temporal and cross-sectional aggregation of autoregressions, including the route by which an aggregate of heterogeneous units acquires long memory.

- [[working-1960-correlation-first-differences]] (Working 1960): A one-page note in Econometrica, volume 28, on the correlation of first differences of averages in a random chain, as its title and venue establish.
- [[amemiya-1972-effect-aggregation-prediction]] (Amemiya and Wu 1972): The paper treats temporal aggregation of an autoregressive process of order $p$ and the prediction of the aggregate variable.
- [[granger-1980-long-memory-relationships]] (Granger 1980): A 1980 article in the Journal of Econometrics on long-memory relationships and the aggregation of dynamic models, as its title and venue establish.
- [[zaffaroni-2004-contemporaneous-aggregation-linear]] (Zaffaroni 2004): A 2004 Journal of Econometrics paper on contemporaneous aggregation of linear dynamic models in large economies, as its title and venue establish.
- [[puplinskaite-2009-aggregation-random-coefficient]] (Puplinskaitė and Surgailis 2009): A 2009 article in the Lithuanian Mathematical Journal on aggregation of random-coefficient AR(1) processes with infinite variance and common innovations, per the title and the Crossref record.
- [[leipus-2013-aggregation-long-memory]] (Leipus et al. 2013): A review of contemporaneous aggregation of random-coefficient AR(1) and related models, with attention to the long memory that the aggregated series can have although each individual series does not.
- [[bradde-2017-pca-meets-rg]] (Bradde and Bialek 2017): The paper argues that choosing which principal components of a covariance matrix to keep is analogous to the momentum-shell renormalization group when the eigenvalue spectrum is nearly continuous, and uses the analogy to define relevant and irrelevant...
- [[lin-2017-why-does-deep]] (Lin et al. 2017): The paper argues that the success of deep learning depends on physics as well as mathematics: functions of practical interest can often be approximated with exponentially fewer parameters than generic functions, because of properties such as symmetry,...
- [[koch-janusz-2018-mutual-information-neural]] (Koch-Janusz and Ringel 2018): The paper presents a neural-network algorithm that identifies relevant degrees of freedom in a spatial region and performs real-space renormalization group steps, trained by estimating mutual information between spatially separated regions.
- [[meshulam-2019-coarse-graining-fixed]] (Meshulam et al. 2019): A phenomenological coarse-graining procedure for activity in a large neural population, applied to recordings of more than a thousand hippocampal cells, with evidence for scaling and an approach to a nontrivial fixed point.
- [[lenggenhager-2020-optimal-renormalization-group]] (Lenggenhager et al. 2020): The paper studies the information-theoretic properties of real-space coarse-graining.
- [[gordon-2021-relevance-renormalization-group]] (Gordon et al. 2021): The paper establishes an equivalence between the field-theoretic notion of relevance in the renormalization group and an information-theoretic notion of relevance defined through the information bottleneck.

## Sensing, prediction and rational inattention

An agent with limited channels must choose what to sense. The sources give physical limits of concentration sensing by cells, the past and future information bottleneck and its relation to slowness and predictive coding, optimal prediction under resource constraints, rational inattention in static and dynamic form, and the approximation guarantee for greedy submodular selection.

- [[berg-1977-physics-chemoreception]] (Berg and Purcell 1977): A 1977 Biophysical Journal article on the physics of chemoreception.
- [[nemhauser-1978-analysis-approximations-maximizing]] (Nemhauser et al. 1978): A 1978 article in Mathematical Programming on approximations for maximizing submodular set functions, first of a pair as the title indicates.
- [[bialek-2005-physical-limits-biochemical]] (Bialek and Setayeshgar 2005): The paper revisits and generalizes the Berg and Purcell argument that molecule-counting noise limits how precisely a cell can measure a chemical concentration, and applies it to signaling inside the cell.
- [[creutzig-2008-predictive-coding-slowness]] (Creutzig and Sprekeler 2008): The paper relates two principles of sensory coding, predictive coding and slowness, by stating an information-bottleneck objective for temporally local predictive coding and showing that linear slow feature analysis is a variant of it.
- [[creutzig-2009-past-future-information]] (Creutzig et al. 2009): An information-theoretic framework that extracts the part of an input's past that is predictive of the output's future, which leads to a generalized eigenvalue problem.
- [[mackowiak-2009-optimal-sticky-prices]] (Maćkowiak and Wiederholt 2009): The paper models price-setting firms that decide what to attend to under a constraint on information flow, and studies how that attention shapes price responses to idiosyncratic and aggregate shocks.
- [[mora-2010-limits-sensing-temporal]] (Mora and Wingreen 2010): Lower bounds on the uncertainty with which a single cell can sense a ramp, that is a temporal change in concentration, extending the Berg and Purcell analysis of static concentration sensing.
- [[still-2014-information-bottleneck-approach]] (Still 2014): A synthesis of work on automated predictive model building that is motivated by rate-distortion theory and the information bottleneck method.
- [[chalk-2018-unified-efficient-predictive]] (Chalk et al. 2018): The paper builds a single framework that contains efficient coding, sparse coding and predictive coding as special cases and extends to new regimes such as sparse predictive coding.
- [[mackowiak-2018-dynamic-rational-inattention]] (Maćkowiak et al. 2018): A 2018 article in the Journal of Economic Theory on dynamic rational inattention, with analytical results as its stated subject.
- [[sachdeva-2021-optimal-prediction-resource]] (Sachdeva et al. 2021): The paper computes, with the information bottleneck, the trade-off between representing past input faithfully and predicting future input, for input dynamics of increasing complexity, and relates the optimal representations to biological prediction.
- [[mackowiak-2023-rational-inattention-review]] (Maćkowiak et al. 2023): A review of the literature on rational inattention, the theory in which agents cannot process all available information but choose which pieces to attend to.

## Organizations, markets and teams as information processors

Economics and organization theory have long described firms, teams and markets as systems that aggregate dispersed information under communication limits. This group holds team theory, decentralized information processing, hierarchies of knowledge, organizational codes and interpretation, the informational efficiency of prices and its limits, the informational size of message spaces, memory as a substitute for money, and the philosophical account of group agency.

- [[hayek-1945-use-knowledge-society]] (Hayek 1945): A 1945 article in the American Economic Review cited for the claim that prices communicate dispersed knowledge.
- [[radner-1962-team-decision-problems]] (Radner 1962): A 1962 article in The Annals of Mathematical Statistics on team decision problems, as the title and venue establish.
- [[marschak-1972-economic-teams]] (Marschak and Radner 1972): A 1972 monograph from the Cowles Foundation, published by Yale University Press, whose title establishes team theory as its subject.
- [[arrow-1974-limits-organization]] (Arrow 1974): A book published by Norton in 1974 in the Fels Lectures on Public Policy Analysis series; the library record lists 86 pages.
- [[galbraith-1974-organization-design-information]] (Galbraith 1974): The paper explains why task uncertainty is related to organizational form, using Herbert Simon's theory of cognitive limits as the guide.
- [[mount-1974-informational-size-message]] (Mount and Reiter 1974): A 1974 article in the Journal of Economic Theory whose title concerns the informational size of message spaces.
- [[grossman-1976-efficiency-competitive-stock]] (Grossman 1976): A 1976 article in The Journal of Finance cited as the source of the fully revealing equilibrium in rational-expectations aggregation.
- [[feder-1980-futures-markets-firm]] (Feder et al. 1980): An economics paper on the production decisions of a competitive firm that can trade in a futures market under price uncertainty.
- [[grossman-1980-impossibility-informationally-efficient]] (Grossman and Stiglitz 1980): A 1980 article in the American Economic Review on the impossibility of informationally efficient markets, known in the vault only through secondary summaries.
- [[hellwig-1980-aggregation-information-competitive]] (Hellwig 1980): A 1980 article in the Journal of Economic Theory cited as the source of noisy, partially revealing rational-expectations equilibria.
- [[jordan-1982-competitive-allocation-process]] (Jordan 1982): A 1982 article in the Journal of Economic Theory whose title concerns the informational efficiency of the competitive allocation process.
- [[daft-1984-model-organizations-interpretation]] (Daft and Weick 1984): A comparative model of organizations as interpretation systems with four interpretation modes (enacting, discovering, undirected viewing, conditioned viewing).
- [[march-1991-exploration-exploitation-organizational]] (March 1991): A paper on the relation between exploring new possibilities and exploiting old certainties in organizational learning, modeled in two situations: mutual learning between members and an organizational code, and learning under competition for primacy.
- [[radner-1993-organization-decentralized-information]] (Radner 1993): A decision-theoretic model of a firm whose managers are information processors of limited capacity, with efficiency measured by the number of processors and the delay between receiving information and implementing a decision.
- [[kocherlakota-1998-money-memory]] (Kocherlakota 1998): The paper studies feasible allocations in economic environments without commitment and shows that any allocation feasible with money is also feasible with memory, so that money is technologically equivalent to a primitive form of memory.
- [[garicano-2000-hierarchies-organization-knowledge]] (Garicano 2000): The paper studies how communication allows specialized acquisition of knowledge and argues that a knowledge-based hierarchy is a natural organizational form when matching problems to those who can solve them is costly.
- [[cremer-2007-language-firm]] (Crémer et al. 2007): An economic theory of efficient technical languages and how they interact with the scope and structure of organizations.
- [[list-2011-group-agency-possibility]] (List and Pettit 2011): A book asking whether companies, churches and states are genuine agents, how their behavior is explained and whether they can be held accountable.
- [[steinwender-2018-real-effects-information]] (Steinwender 2018): The paper uses the establishment of the transatlantic telegraph in 1866 as a historical experiment to estimate how information frictions distort international trade.

## Distance, borders and scaling in social systems

This group collects empirical regularities of human collectives: the gravity law of trade and the border effect, the persistence of the distance effect, the size of nations, urban scaling, the geography of communication and friendship, travel-time budgets, and the decay of dialect similarity with distance, with the historical accounts of nations as communities of communication.

- [[innis-1950-empire-communications]] (Innis 1950): A 1950 book published by Clarendon Press, Oxford, on empire and communications, known in the vault only through secondary sources.
- [[deutsch-1953-nationalism-social-communication]] (Deutsch 1953): A book on the foundations of nationality, whose title ties nationalism to social communication.
- [[savage-1960-statistical-model-gross]] (Savage and Deutsch 1960): The paper proposes a null model for matrices of transaction flows among actors, in which the baseline expectation assumes complete indifference among actors and departures from it are the objects of interest.
- [[seguy-1971-relation-entre-distance]] (Séguy 1971): A 1971 article in Revue de Linguistique Romane whose title concerns the relation between spatial distance and lexical distance.
- [[anderson-1983-imagined-communities-reflections]] (Anderson 1983): A 1983 book published by Verso on the origin and spread of nationalism, as its title and subtitle state.
- [[marchetti-1994-anthropological-invariants-travel]] (Marchetti 1994): A paper arguing that personal travel is governed more by basic instincts than by economic drives, which the author offers as an explanation for the mismatch between cost-benefit analysis and observed traveler behavior.
- [[mccallum-1995-national-borders-matter]] (McCallum 1995): A 1995 article in the American Economic Review on regional trade patterns between Canada and the United States, whose title states that national borders matter.
- [[engel-1996-how-wide-border]] (Engel and Rogers 1996): An economics paper on how national borders affect price behavior between US and Canadian locations.
- [[alesina-1997-number-size-nations]] (Alesina and Spolaore 1997): The paper models the equilibrium number of countries under different political regimes and degrees of economic integration, as a trade-off between the benefits of large jurisdictions and the costs of heterogeneity in large populations.
- [[rauch-1999-networks-versus-markets]] (Rauch 1999): A 1999 article in the Journal of International Economics comparing networks and markets in international trade, as the title and venue establish.
- [[anderson-2003-gravity-gravitas-solution]] (Anderson and Wincoop 2003): The paper argues that commonly estimated gravity equations for trade flows lack a theoretical foundation, develops a method that estimates a theoretical gravity equation and computes the comparative statics of trade frictions, and applies it to the...
- [[mokhtarian-2004-ttb-not-ttb]] (Mokhtarian and Chen 2004): A review and analysis of the empirical literature on travel time and money budgets, in Transportation Research Part A.
- [[liben-nowell-2005-geographic-routing-social]] (Liben-Nowell et al. 2005): The paper proposes a model relating geography to friendship in a social network, in which the chance of befriending a person is inversely proportional to the number of closer people, and shows that short chains can be found in every network that obeys the...
- [[bettencourt-2007-growth-innovation-scaling]] (Bettencourt et al. 2007): An empirical and theoretical study of urban systems showing that many city quantities are power laws in population size, with exponents that fall into distinct classes, and deriving growth equations from these scaling relations.
- [[berthelon-2008-conservation-distance-international]] (Berthelon and Freund 2008): An article in the Journal of International Economics on the conservation of distance in international trade, as the title and venue establish.
- [[disdier-2008-puzzling-persistence-distance]] (Disdier and Head 2008): A meta-analysis of estimated distance effects on bilateral trade, which asks whether the effect has fallen over time.
- [[lambiotte-2008-geographical-dispersal-mobile]] (Lambiotte et al. 2008): The paper analyzes a communication network built from the records of a mobile phone company, covering 2.5 million customers with known home locations, and relates link probability to the distance between customers.
- [[nerbonne-2010-measuring-diffusion-linguistic]] (Nerbonne 2010): The article examines how linguistic variation depends on geographical distance as a probe of diffusion through ordinary social contact, and asks what feature-level diffusion dynamics are compatible with the sublinear aggregate curve reported since Séguy.
- [[bettencourt-2013-origins-scaling-cities]] (Bettencourt 2013): A theoretical framework in which a small set of locally operating principles yields scaling relations for the social, spatial and infrastructural properties of cities, compared against data from thousands of cities.
- [[chaney-2018-gravity-equation-international]] (Chaney 2018): The paper offers an explanation for the role of distance in the gravity equation of trade, under assumptions about the firm size distribution and how the distance of a firm's exports depends on its size.
- [[ribeiro-2023-mathematical-models-explain]] (Ribeiro and Rybski 2023): A synthetic review of the mathematical models proposed to explain urban scaling, the power-law growth of urban quantities with city population.

## Thermodynamics of information

These sources cover stochastic thermodynamics: dissipation as a relative entropy between forward and reversed paths and its estimation from data, information flow in bipartite and causal networks, the minimal cost of measurement and erasure, and semantic information defined through viability.

- [[gomez-marin-2007-bounding-dissipation-stochastic]] (Gomez-Marin et al. 2007): The paper extends an exact expression for the average dissipated work in driven systems from Hamiltonian dynamics to stochastic dynamics, writes it as a relative entropy between forward and backward path probabilities, and derives lower bounds on...
- [[kawai-2007-dissipation-phase-space]] (Kawai et al. 2007): For a Hamiltonian system driven between two canonical equilibrium states, the average dissipated work equals $kT$ times the relative entropy between the phase-space densities of the forward and time-reversed protocols, taken at the same intermediate time.
- [[sagawa-2009-minimal-energy-cost]] (Sagawa and Ueda 2009): The Letter derives lower bounds on the work needed to measure and to erase information in a memory in contact with a heat bath, and calls the result a second law of information thermodynamics.
- [[roldan-2010-estimating-dissipation-single]] (Roldán and Parrondo 2010): The time-reversal asymmetry of a stationary time series carries information about the entropy production of the mechanism that generated it, even without knowledge of that mechanism.
- [[ito-2013-information-thermodynamics-causal]] (Ito and Sagawa 2013): The letter describes nonequilibrium dynamics of several interacting fluctuating systems with a causal network (Bayesian network) and derives generalizations of the second law and the fluctuation theorem that include an informational term set by the network...
- [[hartich-2014-stochastic-thermodynamics-bipartite]] (Hartich et al. 2014): The paper studies the stationary state of a Markov process on a bipartite system, in which only one of two variables changes in any jump, and relates work extraction, transfer entropy and a Maxwell's demon interpretation of one subsystem.
- [[horowitz-2014-thermodynamics-continuous-information]] (Horowitz and Esposito 2014): The paper gives a thermodynamic formalism for information transfer between two interacting systems, autonomous or driven, within stochastic thermodynamics, in which the entropy balance of one system acquires a term tied to the mutual information rate.
- [[kolchinsky-2018-semantic-information-autonomous]] (Kolchinsky and Wolpert 2018): The paper defines semantic information as the syntactic information a physical system has about its environment that is causally necessary for the system to maintain its own existence, and analyzes it with non-equilibrium statistical physics.

## Evolution and selection of collectives

Selection among collectives is treated with the Price equation and with models of evolutionary transitions in individuality.

- [[price-1970-selection-covariance]] (Price 1970): A two-page note in Nature expressing the change in a gene frequency as a covariance between offspring number and gene frequency, plus a transmission term.
- [[harman-2020-when-science-mirrors]] (Harman 2020): A historical article on the origins of the Price equation, arguing that George Price's turn to mathematical population genetics was connected to his personal life.
- [[bourrat-2022-tradeoff-breaking-model]] (Bourrat et al. 2022): A mathematical and conceptual analysis arguing that particle and collective fitness cannot decouple in evolutionary transitions in individuality, and proposing trait tradeoffs and their breaking as the description of such a transition.

## Language-model agents: debate and latent channels (added December 13, 2026)

These nine sources were added after the original map and are not counted in its total. They concern collectives whose members are language models. One group studies exchange in text and whether it adds anything beyond voting; the other studies exchange of internal vectors and the maps that make one model's coordinates readable by another. Each note was written from the abstract and the sections named in it. Synthesis: [[Multi-agent debate]] and [[Latent communication between language models]].

- [[du-2023-multiagent-debate]] (Du et al. 2023): Several instances of a language model propose answers, read one another's reasoning and revise over rounds; the paper reports gains in reasoning and factual validity over single-model baselines.
- [[choi-2025-debate-or-vote]] (Choi et al. 2025): Majority voting accounts for most of the gain attributed to debate, and in a stochastic-process model the agents' belief trajectories form a martingale, so the exchange alone does not raise expected correctness.
- [[wynn-2025-talk-isnt-always-cheap]] (Wynn et al. 2025): In groups that mix stronger and weaker models, accuracy can fall over debate rounds, with more changes from correct to incorrect than the reverse.
- [[pham-2024-cipher-debate-embeddings]] (Pham et al. 2024): Debaters exchange the probability-weighted average of token embeddings instead of sampled tokens, which requires a shared vocabulary.
- [[ramesh-2025-communicating-activations]] (Ramesh and Li 2025): One model's intermediate activation is grafted into another's forward pass, with a linear map fitted once per model pair when the activation spaces differ.
- [[chen-2025-model-stitching-linear-features]] (Chen et al. 2025): Affine maps between residual streams, trained as approximate inverses, carry sparse autoencoders, probes and steering vectors across model sizes within a family.
- [[moschella-2022-relative-representations]] (Moschella et al. 2022): Representing each sample by cosine similarities to shared anchors gives coordinates invariant to isometries and rescalings of the latent space, which permits zero-shot stitching.
- [[jha-2025-universal-geometry-embeddings]] (Jha et al. 2025): Text embeddings are translated between model spaces without paired data, through per-model adapters into a shared latent.
- [[cloud-2025-subliminal-learning]] (Cloud et al. 2025): A student trained on a teacher's semantically unrelated outputs acquires the teacher's traits when the two share a base model, and not reliably otherwise.

## Related

[[Multi-agent debate]] · [[Latent communication between language models]] · [[Active inference communication and collective boundaries]] · [[Collective active inference]] · [[Markov Blanket]] · [[Coarse Graining]] · [[Communication-constrained inference]] · [[Graph synchronization and connection Laplacians]] · [[Statistical physics of social systems and collective behavior]]
