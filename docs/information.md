# What can a test-time step add?

[Collection](../README.md) · [Accepted paper](https://neurips.cc/virtual/2026/poster/139992) · [Run the exact example](../examples/README.md)

The paper makes two different kinds of mathematical statement. Equations 6–7 bound information gain under a conditional-independence assumption. Equations 4 and 8–10 propose objectives for choosing programs. A bound on a state does not supply the policy or the estimator needed to optimize an objective.

## Define the boundary first (§2; Appendix A.1)

| Symbol | Role |
| --- | --- |
| $K_\theta$ | Knowledge encoded in fixed model parameters during the episode. |
| $K_{\mathrm{ext}}$ | Persistent nonparametric resources such as a corpus, a database, tool availability, or an external memory. The basic notation holds them fixed; §2.3 allows agentic memory to change. |
| $K_{\mathrm{mem}}^t$ | Session information: the input, instructions, demonstrations, previous outputs, and intermediate products available at step $t$. |
| $B_t, S_t, C_t$ | Eq. 1 writes $B_t=K_\theta\cup K_{\mathrm{ext}}\cup K_{\mathrm{mem}}^t$. The conceptual state is $S_t=(B_t,u_t)$, with epistemic status $u_t$; $C_t$ is the visible working context and control state. Content, organization, and certainty need not have a common numerical scale (Table 3). |
| $G,\Omega_G,g$ | $G$ specifies what counts as success; $\Omega_G$ is the task-relevant quantity to infer, such as the correct label. The readout $g$ maps the terminal state to the answer. |
| $Z_t$ | Newly acquired observations: retrieved evidence, tool output, verifier response, environment feedback, or human feedback. Their novelty is conditional on what is already in the chosen state. |
| $X_T$ | The full theoretical transcript: states, chosen operators, observations, activations, queries, actions, search frontiers and epistemic status. A service log is typically a partial observation of this object. |

**Available resource versus known content.** State which random variables the analyst conditions on. Knowing that a catalog exists differs from having the full relevant record in the working state. If the entire record and the lookup key are already part of the mathematical state, a deterministic lookup supplies no new conditional information at that boundary. It can still improve accessibility to a bounded decoder. The same distinction prevents double-counting a memory read or verifier response.

## Choose an operator, then sample its outcome (Eqs. 2–4)

Section 3 gives four reasons to extend classical ITL: human-interpretable symbolic rules do not explain how a randomly initialized model learns its features; a useful organized starting state cannot be assumed for every task; named operations do not specify probabilities for choosing them or for their outcomes; and the classical account has no quantitative criterion for goal satisfaction or propagation of uncertainty. The proposed extension addresses deployment. It does not promise that stochastic operators will repair an ungrounded initial representation.

Classical ITL maps $S_t$ to $S_{t+1}$ via an operation $\tau_t$. A program of $T$ transitions ends in $y_T=g(S_T)$. In the probabilistic extension, a selection policy $\pi(\tau_t\mid S_t,G)$ and a transition kernel $P_{\tau_t}(S_{t+1}\mid S_t,Z_t,K_\theta,G)$ answer different questions: *which operation is attempted*, and *what follows if it is attempted*. A model can follow an implicit mixture over such kernels without exposing labeled steps.

Eq. 4 selects a program to maximize expected terminal goal satisfaction minus a weighted program cost. The paper writes goal satisfaction as $P(G=1\mid S_T)$; here this denotes success under the specified goal. A population accuracy, a calibrated success estimate, and the confidence value stored in a single state are different quantities. In a test, declare which one you measure.

## The one-step bound (Eqs. 6–7)

For a fixed model and goal, assume the next state has no extra access to the target once the current state and incoming observations are specified:

$$
\Omega_G \longrightarrow (S_t,Z_t,K_\theta,G) \longrightarrow S_{t+1}.
$$

Apply data processing, then expand the right-hand side by the mutual-information chain rule. The result is

$$
I(\Omega_G;S_{t+1}\mid K_\theta,G)-I(\Omega_G;S_t\mid K_\theta,G)
\le I(\Omega_G;Z_t\mid S_t,K_\theta,G).
$$

Summing gives Eq. 7: terminal information is bounded by initial information plus the sum of these **conditional** gains. If an operator selector uses a private hint about the target, that hint must be represented in the state or observation for this argument to apply.

Three consequences follow for measurement:

- With no informative $Z_t$, internal sampling, reasoning or sorting cannot increase the left-hand information quantity. It can improve accuracy for a fixed, limited readout by exposing a consequence the readout previously missed.
- A tool call can be expensive and uninformative. Its cost is paid even if its conditional information is zero. An informative reply is an *upper bound* on what a later state gains; that state may throw the useful part away.
- Mutual information is defined over a distribution of tasks, states and observations. One persuasive trace, a longer rationale, or a single change of confidence is not an estimate of it.

## From a representation bottleneck to a system bottleneck (Eqs. 5, 8–9)

Classical IB seeks a representation $Z$ that compresses input $X$ while preserving information about a relevant $Y$. This classical $Z$ is a representation; the time-indexed $Z_t$ above is incoming evidence.

For a complete inference process, the proposed minimization objective is

$$
\mathcal L_{\mathrm{SysIB}}=I(S_T;X_T\mid K_\theta,G)-\beta I(S_T;\Omega_G\mid K_\theta,G)+\lambda_Z C_Z+\lambda_\Pi C_\Pi.
$$

The first term charges for retaining transcript information in the terminal state; the second rewards retaining goal information. Their **trade-off** favors discarding nuisance details. $C_Z$ sums acquisition costs (for example, human queries); $C_\Pi$ sums execution costs (such as branch expansion or token use). Eq. 9 expresses the trade-off in maximization form with weighted computation and acquisition costs. Fix units and weights before comparing policies. Latency, monetary cost, human time, and token count are not interchangeable.

A state that stores the whole conversation may be accurate and costly to retain. A short summary can cost less but lose the one fact needed later. Compression by itself is therefore not the target, and the terminal summary need not be identical to the answer string.

## When the goal changes (Appendix A.2; Eq. 10)

A global objective scores the terminal state against a fixed task. The appendix proposes a local surrogate: at each step, charge for information retained from the current computation $X_t$ given the goal history, reward information about the next subgoal’s target, and charge for both kinds of cost. A separate penalty $\mu D_{\mathrm{drift}}(G_t,G_{t+1}\mid S_t)$ controls how freely the objective may change. The local compression term conditions on $G_{0:t}$; local relevance conditions on $G_{0:t+1}$ as well as the fixed model. $X_t$ here denotes the information processed locally, whereas $X_T$ in Eq. 8 denotes the complete transcript.

An observation can change a belief while leaving the goal fixed; a user can also change the goal with little change in the facts. A fixed goal makes the drift penalty vanish. It **does not** by itself make the sum of local bottlenecks equal the terminal objective; such a decomposition needs additional assumptions about trajectory dependencies. See the [segmentation example](programs.md) for why the difference matters.

## Operational limits (§5)

An online controller would need a task distribution, a state representation, predictable operator outcomes, calibrated costs, and a way to estimate expected benefit before taking an action. Exhaustively simulating each alternative could cost more than the computation being allocated. Human and agent traces may omit rejected alternatives, latent activations, or feedback that was never requested. The [research agenda](debate.md) gives comparisons that can be run with observable events; the [binary example](../examples/README.md) avoids estimation altogether on a deliberately small distribution.
