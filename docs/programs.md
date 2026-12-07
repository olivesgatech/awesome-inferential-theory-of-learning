# From a technique name to a trace

[Collection](../README.md) · [Operator atlas](operators.md) · [Information accounting](information.md)

A transmutation **program** specifies a sequence (or policy for choosing a sequence) of operations. A **trace** is one realized run. Many traces can come from the same program, and the same trace can admit more than one semantic annotation. Keep the observed event, its proposed operator label, and the reason for that label separate.

## Three settings, one vocabulary

The following are interpretations given in §§2.1–2.3 and Table 2. They do not assert that a model explicitly represents these names internally. Arrows indicate order, not numerical changes in mutual information.

| Setting | Example | A possible program | What might be observed? |
| --- | --- | --- | --- |
| Reasoning over outputs | Fast decision | Characterize → predict | A prediction; intermediate labels may be unobservable. |
| Reasoning over outputs | Extended deliberation | Characterize → sort → explain → derive → discriminate; repeat if useful | Sampled candidates, a retained answer, and compute use. A rationale is a report, not a direct measurement of the policy. |
| Intelligent prompting | Few-shot demonstrations | Insert → associate → similize → specialize | Which examples entered the prompt, their order, and the resulting behavior. |
| Reasoning or prompting | Self-consistency | Randomize → replicate → sort → discriminate | Samples and an aggregation rule. Repeated samples from one model are not independent witnesses to the truth. |
| Intelligent prompting | Search over instructions | Specialize or reformulate → insert/delete content → evaluate and sort → discriminate | Candidate prompts, evaluation items, scores, and selected instruction. Keep optimization data separate from test data. |
| Agentic system | Retrieve supporting evidence | Reformulate → associate → sort → insert; optionally abstract the result | Query, ranked passages, returned excerpt, source identity, and the material retained. |
| Agentic system | Use a tool | Characterize → reformulate → derive → insert | Tool selection, arguments, returned result, and error status. Record whether that result contains a previously unavailable observation. |
| Agentic system | Write/read memory | Write: abstract → replicate → insert. Read: associate → sort → discriminate → insert. | What was written, which record was read, when its evidence was first acquired, and whether the store was already visible to the current state. |
| Agentic system | Search a frontier | Replicate → randomize → sort → destroy low-value branches → discriminate | Branches, scores, pruning conditions, final choice, and any external observations purchased on a branch. |

The rows overlap deliberately: self-consistency can be induced through prompting or organized by a controller. The distinction is **where the control is exercised** and **which state changes are observable**. In these deployment examples the base weights remain fixed even if a policy, retriever, or verifier required training beforehand.

## A worked trace: when is the catalog lookup worth doing?

A museum visitor asks for the species in an old photograph. The image has weak color cues, two plausible candidates, and an accession number. For this example the starting state contains the image features and the accession number; it does **not** contain the curator’s catalog entry. The global goal is a defensible species identification. Costs and observations below are illustrative, not reported results.

| Step | Observable event | Operator interpretation | Information and cost |
| --- | --- | --- | --- |
| 0 | Record the visible bill shape, image quality, and two candidate labels. | Characterization; discrimination remains unresolved. | Existing input only. Logging uncertainty makes the unresolved feature visible. |
| 1 | Reword the request as a query keyed to the accession number. | Reformulation. | Internal compute. No new observation has arrived. |
| 2 | Consult the catalog and receive a dated entry with collection location and a field note. | Association and sorting in retrieval; insertion of the returned entry. | A new observation crosses this session’s boundary. Record its source and acquisition cost. Its relevance is still an empirical question. |
| 3 | Apply an identification rule to the original bill shape and the field note. | Derivation, then discrimination. | Internal compute. Reusing the field note does not earn its information gain a second time. |
| 4 | Return one label with the supporting source, or abstain if the entry conflicts with visible evidence. | Prediction or a stop/abstain decision. | The output retains enough provenance to check the decision. Stopping is a policy choice, not an extra primitive in Table 1. |

**Two counterfactuals.** If the catalog returns a duplicate of the original note, there was a paid call, but its incremental information about the target conditional on the state is zero. If the catalog provides an informative note that the summary then discards, the call can carry information without the terminal state retaining it. These are distinct failure modes.

A small [machine-readable version of the trace](../examples/museum-trace.json) shows one way to log events without claiming access to hidden activations or private reasoning. Its labels are illustrative. For real traces, use separate values for *no observation* and *observation unavailable to the evaluator*.

## A contrasting case: the user changes the task

In interactive segmentation, a click can resolve which pixels belong to an object the user has already selected. That is evidence about a fixed target. A later request to segment the entire flock instead of a single bird changes the target. Scoring both masks against the original goal would make a justified change look like an error. Conversely, declaring a new goal after every wrong mask could hide poor performance. Record who changed the scope, the time at which it changed, and how correctness was judged before and after. [BALD-SAM](../READING-LIST.md#bald-sam) motivates the interaction setting; the flock scenario is a companion example for Appendix A.2.
