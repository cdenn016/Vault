---
type: concept
title: Informational reconstruction of quantum theory
aliases: ["Quantum reconstruction", "Axiomatic reconstruction of QM", "Generalized probabilistic theories"]
tags:
  - cluster/participatory
  - cluster/participatory/quantum-foundations
  - project/multi-agent
status: stable
created: 2026-06-19
updated: 2026-12-14
---

# Informational reconstruction of quantum theory

The *informational reconstruction* program asks a deflationary question about the most successful theory in physics: instead of postulating the Hilbert-space formalism — complex amplitudes, Hermitian operators, the trace rule for outcome probabilities — as an opaque mathematical given, can we *derive* it from transparent, operational principles about how an agent prepares systems, measures them, and updates the probabilities connecting the two? The program's organizing picture is the space of **generalized probabilistic theories (GPTs)**: a state is identified with the list of probabilities it assigns to some fiducial set of measurements, and a candidate theory is fixed by how those numbers relate to one another and to the number of perfectly distinguishable states. Classical probability theory and quantum theory then appear not as incommensurable rivals but as two points in one continuous landscape of conceivable theories, with more exotic alternatives (higher-order interference, super-quantum nonlocality) populating the rest. The reconstruction's goal is to identify the handful of operational axioms that pick out *exactly* the quantum point, thereby explaining *why* the formalism has the shape it does rather than merely asserting that it works.

The canonical instance is Hardy's "five reasonable axioms" ([[hardy-2001-five-axioms]]). Hardy parametrizes a GPT by two integers: $K$, the number of fiducial probabilities ("degrees of freedom") needed to fix a state, and $N$, the maximum number of states that can be reliably distinguished in a single shot. A simplicity relation $K = N^r$ is posited, and five operational axioms — concerning probabilities, simplicity, subspaces, the behaviour of composite systems, and crucially the existence of *continuous* reversible transformations between pure states — force $r = 2$. This $K = N^2$ is precisely the parameter count of the quantum density matrix on an $N$-dimensional Hilbert space, and the rest of the Hilbert-space machinery follows. The decisive observation is that four of the five axioms are shared with classical probability theory; only the continuity axiom is "quantum." Drop it and the theory collapses to the classical $K = N$ (a probability simplex with no continuous reversible mixing of pure states); keep it and one is forced up to quantum theory. Two complementary lines fill in the conceptual content of this skeleton. Spekkens' epistemic toy theory ([[spekkens-2007-toy-theory]]) shows from the *other* direction how much of the "quantum feel" survives in a manifestly classical model governed by a single **knowledge-balance principle** — that an agent in a state of maximal knowledge can answer at most half the questions about the underlying ontic state. From that one restriction emerge noncommutativity, interference, no-cloning, no-broadcasting, the multiplicity of mixed-state decompositions, teleportation, and mutually unbiased bases; the analogy fails exactly at Bell-inequality violation and contextuality, sharply demarcating the genuinely nonclassical residue. The QBist reconstruction of Fuchs and Schack ([[fuchs-schack-2013-bayesian-coherence]]) supplies a third, fully probabilistic recasting: using a symmetric informationally complete measurement (SIC-POVM) as the fiducial reference, the Born rule becomes a *single dimension-dependent deformation* of the classical law of total probability, $q(j) = \sum_i \left[(d+1)\,p(i) - \tfrac{1}{d}\right] r(j\,|\,i)$ — quantum theory written entirely as one coherence constraint among an agent's subjective credences, with no objective state appearing anywhere. Underlying all three is the relational reading of Rovelli ([[rovelli-1996-relational-qm]]), which frames the wavefunction as bookkeeping for the information one system holds about another and explicitly names the derivation of the formalism "from simple informational postulates" as the right interpretive target — prefiguring the whole reconstruction enterprise.

The same method has been turned on space and spacetime symmetry. Müller and Masanes take systems that carry minimal direction information in $d$ spatial dimensions and interact continuously and reversibly in pairs, and show that $d=3$ and that the systems are qubits ([[muller-2013-three-dimensionality-qubit]]). Höhn and Müller ask what group two observers who share no reference frame must negotiate in order to exchange quantum systems by classical request; with a qubit root it is $\mathrm O(3)$, and once outcomes are physical magnitudes, so that measurement devices must preserve the order between observables, it is the orthochronous Lorentz group times a global scale ([[hohn-2016-lorentz-quantum-communication]]). Both reverse the usual order, deriving the symmetry group from the informational structure instead of postulating it; see [[Lorentzian signature from information]].

## Sources

- [[hardy-2001-five-axioms]] — five operational axioms forcing $K = N^2$; the founding reconstruction, with continuity of reversible transformations as the lone "quantum" axiom.
- [[spekkens-2007-toy-theory]] — the knowledge-balance epistemic restriction reproducing much of the quantum phenomenology, demarcating the genuinely nonclassical residue.
- [[fuchs-schack-2013-bayesian-coherence]] — the Born rule as a single SIC-POVM coherence constraint; quantum theory rewritten in pure probability space.
- [[rovelli-1996-relational-qm]] — quantum states as relative information; names derivation-from-informational-postulates as the interpretive goal.
- [[muller-2013-three-dimensionality-qubit]] — three spatial dimensions and the qubit from direction-carrying systems with continuous reversible interaction.
- [[hohn-2016-lorentz-quantum-communication]] — the Lorentz group times scale as the minimal frame group of observers communicating with quantum systems.

## See also

[[Participatory realism (it from bit)]] · [[QBism]] · [[Quantum information geometry]] · [[Lorentzian signature from information]]
