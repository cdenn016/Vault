# PIFB2 source modules

Compile PIFB2.tex from the parent manuscripts directory, for example with latexmk -pdf PIFB2.tex. The preamble, sections and appendices are separate editable modules. They share the parent references.bib. The figure is inline TikZ; no external image assets are required.

Each module names the parent file as its TeX root. Section numbers in the published document follow LaTeX, while the filename prefix records reading order (including transition and declaration modules).

- 00_preamble.tex: Preamble, title, abstract, and contents
- 01_section.tex: Introduction
- 02_section.tex: Assumptions, Results and Open Obligations
- 03_section.tex: Relation to Existing Programs
- 04_section.tex: Agents over a Continuous Base and Selective Communication
- 05_section.tex: One Collective Variational Free Energy
- 06_section.tex: Precision, Observation, and Symmetry
- 07_section.tex: Belief, Predictive Memory, and Separated Timescales
- 08_section.tex: Statistical Precision as Stiffness and Friction
- 09_section.tex: Meta-Agents as Retained Laws
- 10_section.tex: Cross-Scale Inference without Additional Shadow Postulates
- 11_section.tex: Exact Coarse-Graining and Induced Interactions
- 12_section.tex: The Participatory Loop and the Origin of Priors
- 13_section.tex: What Formation Theory Establishes
- 14_section.tex: Discussion: What the Variational Principle Contributes
- 15_section.tex: From the Inferential Construction to Physical Questions
- 16_section.tex: From the Statistical Theory to a Physical Program
- 17_section.tex: Time as Registered Change: The Information Clock
- 18_section.tex: Observer-Dependent Geometry: The Pullback Construction
- 19_section.tex: Lorentz Geometry from a Two-Component Communication Sector
- 20_section.tex: One World out of Many: Collective Geometry and Operational Agreement
- 21_section.tex: Physical Targets: Gravity, Persistence and Measurement
- 22_section.tex: Consciousness: An Interpretive Stance
- 23_section.tex: Gauge Covariance, Empirical Symmetry and Scientific Agreement
- 24_section.tex: Open Problems with Decisive Next Steps
- 25_section.tex: Conclusion
- 26_section.tex: Derivational and Source Methods
- 27_section.tex: Statements and Declarations
- 28_section.tex: \texorpdfstring{Explicit Gradient Expressions for $\mathrm{GL}(K_q)$ Gaussian Agents}{Explicit Gradient Expressions for GL(Kq) Gaussian Agents
- 29_section.tex: Persistence, Hidden Memory, and the Limits of an Inertial Interpretation
- 30_section.tex: Mathematical Details
- 31_section.tex: Covariance Dynamics and Equilibrium Analysis
- 32_section.tex: Relating the Quadratic Forms to Transported Relative Entropies
- 33_section.tex: Conditional Representation Theorem for the Transported Relative Entropy
- 34_section.tex: Augmented Hierarchical Model, the Rigid-Link Predictive Density, and Mean-Field Fixed Points
- 35_section.tex: Beyond Mean Field: Correlated Posteriors, the Nested Bound, and Fluctuation Corrections
- 36_section.tex: Gibbs Ensembles, Exact Reduction, and Approximation Error
- 37_section.tex: Notation and Conventions

## Reading pointer for agents

Before treating information-accumulation clocks as missing or new, read `17_section.tex`: "Time as Registered Change: The Information Clock" (`sec:time_info`) and its subsection "The scale-dependent clock" (`sec:scale_dependent_time`). They already discuss KL updates, Bateson's difference that makes a difference, coherent and idiosyncratic update aggregation (`eq:coherent_fraction`), and the conditional collective clock slowdown (`prop:meta_clock_slowdown`). Read them alongside the covariance-aggregation convention. PIFB2 is a motivating collection of ideas with mixed levels of development; assess each claim against its own derivation before relying on it.
