# Attention as Message Passing among Statistical Agents with Private Frames

December 16, 2026. A complete first draft following this outline is in `agent_message_passing.tex` (36 pages; it adds a short conclusion as a twelfth section, three appendices, and four figures, and has its own supplement, `agent_message_passing_supplement.tex`, 87 pages, built from the v2 supplement, with its expository prose revised to match the main text and with the methods record carried over without commit identifiers or run directories). Outline of a new manuscript that will in time replace `GL(K)_attention_v2.tex`. The v2 manuscript and its supplement stay in place unchanged, and both versions are kept. The new manuscript presents the same construction in the order of its logic: agents, channels, receiver inference, source selection, links, the reduction to transformer attention, and the experiments. It separates what is proved from what is hypothesized and states what each experiment decided. The source map at the end gives the origin of each section in v2, the supplement, the minimal-agent note, and the two link notes. Outcomes of completed experiments are given in words; the numbers stay in the v2 tables and move over with them.

The title is a working title. Alternates: "Gauge-Covariant Message Passing among Gaussian Agents and Its Reduction to Attention" and "Private Frames, Partial Channels, and Group-Valued Links: A Multi-Agent Derivation of Attention".

## Abstract (draft)

We formulate attention as message passing among statistical agents. Each agent holds a Gaussian belief and a prior in a private frame $U_i\in\mathrm{GL}(K)$, transmits a low-rank linear observable of its belief on each of several channels, and updates its belief from the observables it receives. Under exact Gaussian conditioning on a declared comparison record, the receiving map is a Kalman gain, the residual is precision weighted, and the source weights are an expected-likelihood posterior, of which routing by relative entropy is the first mean-field step. Transport between frames is carried by group-valued links $\Theta_{ij}=U_ie^{L_{ij}}U_j^{-1}$ that obey the endpoint law of lattice gauge theory, with a noncompact structure group, directed edges, and generators of low rank. The holonomy of the links determines which beliefs a network of agents can hold in common. With tokens as agents, complete non-overlapping channels, trivial frames, and fixed routing, one round of message passing is the attention sublayer of a post-normalization transformer. In a WikiText-103 language model, learned frames improve prediction over matched controls, group closure of the frames does not, and a transformer matched in total parameters remains better. A controlled test of the derived receiver is outstanding.

## Proved statements and hypotheses

The program has one working hypothesis: a neural network is one realization of a more general dynamics of interacting agents that hold beliefs, compare them, and exchange messages. It predicts that a stack with no learned normalization or MLP, trained by local inference, comes within a stated margin of a matched transformer. This paper does not test that hypothesis. It constructs the communication layer, proves its identities, and tests narrower hypotheses about the layer inside a hybrid language model.

The proved statements carry over from the existing manuscripts. Two are new and must be written out and checked before they enter the text.

| | Statement | Source | Status |
| --- | --- | --- | --- |
| P1 | Exact receiver. Conditioning on a Gaussian comparison record gives a Kalman gain as the receiving map, a precision-weighted residual, and expected-likelihood source weights. In the noise-free limit the update is the minimal change of the mean, in the receiver's precision metric, that satisfies the record, and it leaves the component outside the query unchanged. | minimal-agent note, Prop. 1 | proved; float64 checks at dimension at most 6 |
| P2 | Gibbs routing by relative entropy is the exact posterior of a declared compatibility record at every temperature. With the key tied to the content it is the first label update of a structured mean-field approximation to P1. | v2 §6.2; minimal-agent note, Prop. 2 | proved |
| P3 | A layer with a learned constant output map is the weak-prior, equal-precision limit of the channel receiver with orthonormal receiving maps. | supplement S5 | proved |
| P4 | Exponential links obey the endpoint law and are invertible for every generator. A field of invertible links is flat exactly when it is pure gauge. A shared generator gives one holonomy class per layer. | v2 §3.1, §3.5 | proved |
| P5 | Routed transport. For complete non-overlapping channels the message is a routed oblique projection followed by $f(L)$. With trivial frames and fixed routing, the affine chart with a residual is the attention sublayer of a post-normalization, bias-free transformer. | v2 §3.3, §3.4 | proved; float64 checks |
| P6 | The attention operator is covariant under independent frame changes and depends on the agents only through reference moments. The evaluated predictor breaks this covariance through five identified channels. | v2 §4 | proved |
| P7 | Gaussian relative-entropy routing is an exponential-family dot product and reduces to dot-product attention with a key-norm bias under shared key covariance. | v2 §5 | proved |
| N1 | The channel likelihood of the receiver is the Gaussian sum-product message through the pairwise factor $\mathcal N(\mathsf P x_i - T x_j; 0, Q)$, at any channel width. The receiver differs from Gaussian belief propagation in three respects: each channel selects one source where belief propagation multiplies the evidence of all neighbors, messages are formed from full marginals where belief propagation uses cavity marginals, and on the causal graph no message returns to the sender. | new | written as the sum-product proposition of Section 8 of the draft; checked in float64 |
| N2 | For invertible links on a connected graph, a Gaussian belief is shareable exactly when every loop holonomy $H$ fixes it: $H\mu=\mu$ and $H\Sigma H^\top=\Sigma$. A nondegenerate shareable belief exists only if the holonomy group is conjugate into $\mathrm O(K)$; in particular a unipotent holonomy excludes it. | new for Gaussian beliefs under $\mathrm{GL}(K)$; the vector case is due to Singer and Wu, Gao et al., and Hansen and Ghrist | proved as the shareable-beliefs proposition of Section 6 of the draft; checked in float64 |

Each hypothesis has a prediction, an outcome that would count against it, and an experiment.

| | Hypothesis | Prediction and falsifying outcome | Experiment | Status |
| --- | --- | --- | --- | --- |
| H1 | Learned frames carry predictive information that equal capacity placed elsewhere does not. | Learned per-token frames beat frozen or identity frames, an equal-size additive per-token bias, and a transformer with per-token read tables, each by more than $\max(2\mathrm{SE}, 0.03)$ nats. The margin was fixed in advance, with retraction if any comparison fell inside it. | Matched arms, three seeds, $K=128$, WikiText-103. | Run. Holds on all three comparisons and replicates in an eight-layer sweep. Which pathway carries the gain (embedding, attention, block, or decoder) is a follow-up; the four interventions are implemented and not executed. |
| H2 | Group closure of the frames improves prediction. | Exponential $\mathrm{GL}(K)$ frames beat parameter-matched pairs that are not mutual inverses. | Same protocol, three seeds. | Run. Not supported: the non-group pairs match the group frames and slightly exceed them. |
| H3 | Covariance-aware routing improves prediction. | Gaussian relative-entropy routing beats covariance-blind routing. | Same protocol, subword and word-level tokenization. | Run. Undecided: no difference with subword tokens, a small consistent gain with word tokens. A second corpus is required. |
| H4 | Frame covariance can be maintained through the whole stack without loss. | A strictly covariant stack stays within the margin of the hybrid. | Same protocol. | Run. Not supported: the covariant stack is worse than the hybrid and better than its frame-free counterpart. |
| H5 | The derived receiver can replace the learned output map and the identity residual. | A receiver with tied key, derived gain, and precision-weighted residual stays within the margin of a layer with separately learned key, value, and output maps at equal parameter count. A larger gap is the falsifying outcome. | Three seeds at $K=128$ with the same covariance contract in both arms. | Not run as a controlled comparison. Single-seed probes trail the learned layer, and the one receiver arm at small width also differs in its covariance contract; none isolates the receiver. |
| H6 | Routing is concentrated on few sources. | Routing rows have low normalized entropy, and removing all but the highest-weight sources per channel changes the loss little. A steep loss under truncation is the falsifying outcome. | Measured on saved checkpoints of the three-seed suite. | Partial: routing statistics exist for one run. The truncation has not been run. |
| H7 | Channels carry distinct content. | Interventions on single channels change the loss by channel-specific amounts, and exchanging the routing patterns of two channels is costly. Free exchange is the falsifying outcome. | Per-channel interventions on saved checkpoints; a sweep of channel width below completeness. | Not run. |
| H8 | Trained edge-dependent links remain near the flat sector. | With edge-dependent links, trained triangle holonomies stay near the class of the pure-gauge control, measured by the Frobenius defect, and curved links give no gain over the control. A gain from curved links with a growing defect is the falsifying outcome. | Curved links against the pure-gauge control, three seeds. | Run only as amortized ablations at $K=20$, recorded in the supplement; not run at $K=128$ or with latent inference of the links. Both are implemented. This is the flat-bundle conjecture of the March 2026 preprint. |

H5, H8, and the width sweep of H7 need new training runs on a GPU. H6, the per-channel interventions of H7, and the pathway follow-up of H1 need only saved checkpoints.

## Sections

### 1. Introduction

The introduction poses the question the paper answers: what a unit of an attention layer holds, in which coordinates, and how a message written in the sender's coordinates is re-expressed in the receiver's. It states the construction in one paragraph and the contributions in a second: the exact receiver and its relation to a learned layer (P1 to P3), the link structure and the criterion for shareable beliefs (P4, N2), the reduction to transformer attention (P5 to P7), the relation to message passing on graphs (N1), and the experimental results on H1 to H4. It states the working hypothesis of the program, that this paper does not test it, and that a transformer matched in total parameters outperforms the trained model.

Related work is organized by what each line leaves open. Learned multi-agent communication uses a message in the receiver's coordinates as sent. Probabilistic accounts of attention derive the weights and leave the receiver's update to design. Connection Laplacians, synchronization, and discourse sheaves provide private spaces with translations between them, and Salahshour (2026) treats collectives with fixed, reciprocal, unitary translations of deterministic states. The present construction has belief-valued states, a noncompact structure group, directed links of low rank, and translations that are learned or inferred. Earlier preprints of this program are cited by the version that first contains each claim.

### 2. Statistical agents with private frames

An agent is a triple $(q_i,p_i,U_i)$: a Gaussian belief $q_i=\mathcal N(\mu_i,\Sigma_i)$, a prior, and a frame $U_i\in\mathrm{GL}(K)$ that identifies the agent's coordinates with a shared reference space. The reference moments are $\xi_i=U_i^{-1}\mu_i$ and $C_i=U_i^{-1}\Sigma_iU_i^{-\top}$. An independent frame change $g_i$ at each agent acts on $(\mu_i,\Sigma_i,U_i)$ and leaves the reference moments invariant; this is the gauge freedom of the construction, and every later statement is either invariant under it or specifies how covariance fails. The Gaussian family is chosen for closed forms and is not required by the geometry of frames and links. The bundle formulation, with frames in a principal $\mathrm{GL}(K)$-bundle over a single context and beliefs as sections of the associated statistical bundle, is stated briefly and developed in an appendix.

### 3. Partial channels

On channel $h$ a sender transmits the pushforward of its reference belief under a sending map $T_h$ of rank $s_h<K$, the law $\mathcal N(T_h\xi_j,T_hC_jT_h^\top)$. The transmitted law is invariant under the sender's frame change and independent of the component of the belief in $\ker T_h$. That transmission is partial is an assumption of the model, stated as such. A set of channels is complete and non-overlapping when the stacked sending map is invertible, which gives complementary oblique projectors $\Pi_h$ with $\sum_h\Pi_h=I$. The section states the disclosure property of complete sets: a receiver that selects the same sender on every channel obtains that sender's whole reference belief, so what remains private is the frame, and each channel selects its source independently.

### 4. Receiver inference

The receiver's update is derived by exact conditioning. Receiver $i$ compares its query observable $S_Q\xi_i$ with the received observable under a declared Gaussian record, and its posterior mean given source $j$ is $\xi_i+G_{ij}(T\xi_j-S_Q\xi_i)$ with $G_{ij}=C_iS_Q^\top(S_QC_iS_Q^\top+TC_jT^\top+N)^{-1}$ (P1). The receiving map is therefore a state-dependent Kalman gain determined by the receiver's covariance, the residual is weighted by the receiver's share of the posterior precision, and in the noise-free limit the update leaves the component of the belief outside the query unchanged. A layer with a learned constant output map and an identity residual has the same algebraic form and is a stated limit of this receiver (P3). The section is explicit that no result shows a trained output map approximates a gain; that question is H5.

### 5. Source selection

With several senders, the receiver assigns weights over sources on each channel. A partial message cannot be compared with a full belief, since the divergence is infinite below full rank, so the comparison is made in a comparison space: the receiver forms a query law through $S_Q$, which is not transmitted, and each sender emits a key law through $S_K$. The cost of source $j$ is the relative entropy $D_{ij}$ from the query law to the key law. With a source prior $\pi_{ij}$, whose support defines the communication graph, the minimizer of expected cost plus relative entropy to the prior is $\beta_{ij}\propto\pi_{ij}e^{-D_{ij}/\tau}$. The weights are directed, state dependent, and specific to each channel; the maps $S_Q$ and $S_K$ are parameters shared by all agents. The section states the probabilistic status of the weights (P2) and their relation to the expected-likelihood weights of the exact receiver.

### 6. Group-valued links and holonomy

The link from $j$ to $i$ is $\Theta_{ij}=U_ie^{L_{ij}}U_j^{-1}$ with generator $L_{ij}\in\mathfrak{gl}(K,\mathbb R)$ in reference coordinates. It obeys the endpoint law $\Theta_{ij}\mapsto g_i\Theta_{ij}g_j^{-1}$ of a lattice link variable and is invertible for every generator (P4). A channel supplies a generator of low rank: $e^{OT}=I+O\varphi_1(TO)T$ acts as the identity on $\ker T$, differs from it only within the image of $O$, and has the singular map $OT$ as its first-order term. Links are directed, the two directions of an edge are not assumed inverse, and the structure group is noncompact. The holonomy of a loop is the ordered product of its links; a field of invertible links is flat exactly when it is pure gauge. The section then states which beliefs a network can hold in common (N2), credits the vector case under compact groups to the synchronization and sheaf literature, and gives the consequence specific to Gaussian beliefs under $\mathrm{GL}(K)$. Edge-dependent and latent generators are summarized here and developed in the supplement.

### 7. Reduction to transformer attention

Tokens are agents at a single context, the support of the source prior is the causal graph, and layers are rounds of message passing with one sending map and one receiving map per layer, hence one shared generator $L=OT$. For complete non-overlapping channels the message is $m_i=\sum_jU_if(L)\Pi(\boldsymbol\beta_{ij})U_j^{-1}\mu_j$ (P5). With trivial frames, fixed routing, and the affine chart with a residual, this is the attention sublayer of a post-normalization, bias-free transformer, with $S_Q$, $S_K$, $T$, and $\widetilde O$ in the roles of $W_Q$, $W_K$, $W_V$, and $W_O$; relative-entropy routing reduces to dot-product attention with a key-norm bias under shared key covariance (P7). Masks and positional biases are source priors, and rotary encodings are pure-gauge rotations of the comparison space. With a shared generator, every triangle of a layer has the holonomy class of $e^{L}$ and loops through depth close, so the holonomy of such a model is fixed by one matrix per layer. Edge-dependent links remove that restriction, which is the subject of H8.

### 8. Relation to message passing on graphs

The layer is related to message passing on graphs in two exact ways. As a neural scheme it is a message-passing network on the causal graph whose edge maps are matrices conjugated by vertex frames, and on each edge its comparison maps are the restriction maps of a cellular sheaf. As Bayesian message passing, the receiver's likelihood is a Gaussian sum-product message at any channel width, and the receiver differs from Gaussian belief propagation in the three respects of N1; the update is filtering with data association. For a complete set of channels with one routing pattern, the message at fixed routing has the form of the gauge-covariant hopping term of lattice gauge theory, a consensus step with transport.

### 9. Language-model experiments

The construction is trained on WikiText-103 as a hybrid: the communication layer is surrounded by a normalization, an MLP, and a linear decoder, and all parameters are trained by backpropagation of the next-token cross-entropy. The section reports first that a dense transformer matched in total parameters is better in perplexity and wall-clock time. It then reports one table of matched arms over three seeds and takes the hypotheses in order: H1 holds, H2 is not supported and group structure is retained for its exact identities only, H3 is undecided, and H4 is not supported. H5 to H8 are stated with their experiments and marked as not run or run in part.

### 10. Discussion

The paper establishes a construction with exact identities, a working language model built from it, and experimental results of which two contradict the expectations under which the model was designed. The limits are stated directly: the stack is a hybrid, no single free energy governs its layers, complete channels disclose a full reference belief when they agree on a source, and trained links at one width were numerically singular at working precision while those at a larger width were well conditioned. The discussion closes with the results that would change the assessment: a controlled outcome for the derived receiver in either direction, and the outcome of curved links against their control.

### 11. Future directions

Three directions follow and are not tested here. The model has two timescales, beliefs and routing weights within a round and protocol maps and per-token priors and frames over training; the separation is imposed by the training procedure and is not derived. Language change implies drift of the slow variables across eras; models trained on different periods are comparable only through quantities invariant under the redundancies of the maps, the orthogonal alignment used for diachronic word embeddings is a flat link between eras, and we expect per-token priors and frames to change before the protocol maps. A trained language model is a fixed prior shared by a population of agents that subsequently communicate, which is the subject of the collective-agents manuscript.

### Supplement

The supplement holds the chart conversion between linear and exponential links with its logarithm domain, the interface balance laws, the proof of the normal form, the receiver energy and its updates, the latent-link model and its field equation, the holonomy diagnostics, the numerical identity checks, and the full run record.

## Source map

| Section | Draws on |
| --- | --- |
| 1 | v2 §1 and §1.1; [[Public priority record]] for the dated claims; [[salahshour-2026-collective-hold-in-common]] |
| 2 | v2 §2.1, §2.2, Appendix A |
| 3 | v2 §2.3 (sending map), §3.3 item 1 (oblique projectors), §6.2 (disclosure) |
| 4 | minimal-agent note §3 and §4; supplement S5 |
| 5 | v2 §2.3, §2.4, §6.1, §6.2; supplement S5, tied-record remark |
| 6 | v2 §3.1, §3.2, §3.5; `dynamic_links.tex`; `edge_latent_links.tex`; supplement S3, S6 |
| 7 | v2 §2.2 (token tables), §3.3, §3.4, §5, Appendix D |
| 8 | v2 §1 (graph and sheaf citations), §3.3 (hopping term); N1 is new |
| 9 | v2 §7, Appendix F; supplement S10 |
| 10 | v2 §8.1, §8.3 |
| 11 | new; v2 §8.2 for the non-neural path |

## Open choices

Six choices are the author's; the outline and the draft assume the first option in each.

Complete or narrow channels (decided December 16, 2026: complete). Complete non-overlapping sets are assumed because P5 requires them, with the disclosure property stated in Section 3. Narrow sets keep private only the part of a belief that neither the content maps nor the key maps read, which is generically nothing once the two widths together reach $K$, and they lose P5.

Which receiver is the model. The exact receiver is derived as theory in Section 4 and the learned-output layer is evaluated as the working model, connected by P3 and tested by H5. If H5 is run and holds, the derived receiver becomes the model.

Terminology (decided December 16, 2026: as below). "Channel" is used in Sections 3 to 6 and "head" from Section 7. "Modality" is not used, since no result identifies heads of a text model with sensory modalities.

N1 and N2 (deferred by the author on December 16, 2026). Both bear on the boundary with belief propagation and with Salahshour (2026). They are written out in the draft as Proposition 13 (shareable beliefs) and Proposition 16 (sum-product form) and checked numerically in float64, but their proofs have not been checked by anyone other than their author. The draft keeps them; the alternative is to hold them back until such a check.

Experiments before posting. Posting is assumed with H1 to H4 decided and H5 to H8 stated with their experiments. H6 needs only saved checkpoints and could be added first.

Code availability. Decided December 16, 2026: Section 9.1 names the public repository at the author's request.
