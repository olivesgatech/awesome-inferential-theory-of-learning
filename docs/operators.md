# Atlas of transmutations

[Collection](../README.md) · [Program examples](programs.md) · [Paper, §2 and Table 1](https://neurips.cc/virtual/2026/poster/139992)

A **transmutation** names a semantic change to an inferential state. This atlas covers the ten families and 21 named operations in Table 1. The running examples here use a museum bird-identification task. They illustrate how to use the vocabulary; they are not annotations supplied by the paper. A single observable action can support more than one interpretation.

| Family | Operator | What changes? | Example in a bird-identification session |
| --- | --- | --- | --- |
| Scope | Generalization (`gen`) | A statement about particular instances becomes a broader rule or hypothesis. | From several labeled sightings, propose a tentative bill-shape rule for the group. |
| Scope | Specialization (`spec`) | A broad rule or task is restricted to a narrower case. | Limit candidate labels to the species represented in this museum collection. |
| Detail | Abstraction (`abs`) | Detail is discarded while the task-relevant structure is retained. | Replace a long field note with bill shape, feather color, and habitat. |
| Detail | Concretion (`conc`) | An abstract role or schema is instantiated with a specific object or action. | Fill the field-record schema with the observed marsh location and flat bill. |
| Links | Association (`assoc`) | A relationship between pieces of knowledge is created or strengthened. | Link a specimen’s accession number to a catalog record. |
| Links | Disassociation (`disassoc`) | An unsupported relationship is weakened or removed. | Unlink a photograph wrongly associated with that accession number. |
| Analogy | Similization (`sim`) | One case is understood through a structural resemblance to another. | Compare this bill profile with a labeled exemplar to transfer a diagnostic cue. |
| Analogy | Dissimilization (`dissim`) | A meaningful difference limits an analogy. | Note that pink plumage is shared, but the curved and spoon-shaped bills differ. |
| Description and choice | Characterization (`char`) | Relevant properties of a task, state, or candidate are made explicit. | Describe which anatomical features the photograph actually shows. |
| Description and choice | Discrimination (`disc`) | Competing candidates are separated or judged against a criterion. | Eliminate a proposed label that conflicts with the bill shape. |
| Explanation and consequence | Explanation (`expl`) | A premise or mechanism is proposed to account for an observation. | Propose that lighting accounts for an unexpected color; record it as a hypothesis. |
| Explanation and consequence | Prediction (`pred`) | An expected observation, answer, or outcome follows from the current state. | Predict the bill profile a side-view photograph would show if a label were correct. |
| Transformation | Derivation (`deriv`) | A consequence is computed from given premises or rules. | Apply a recorded identification key to the already observed bill and leg features. |
| Transformation | Reformulation (`reform`) | The same question or content receives a different representation. | Turn the visitor’s prose question into a structured catalog query. |
| Transformation | Randomization (`rand`) | Variation is introduced to explore alternatives. | Sample alternative search terms before ranking the candidates. |
| Contents | Insertion (`ins`) | A fact, constraint, example, or intermediate product is added. | Add a curator’s newly returned field note to the session. |
| Contents | Deletion (`del`) | A state item is removed. | Drop a duplicate note while retaining its independent source record. |
| Candidate structures | Replication (`rep`) | A useful state or structure is copied or propagated. | Copy the current candidate state into two branches with different working hypotheses. |
| Candidate structures | Destruction (`destr`) | A candidate structure or search branch is discarded. | Prune the branch that requires the specimen to have a curved bill. |
| Order | Sorting (`sort`) | Candidates or records are ordered by a stated priority. | Rank field-guide records by locality and feature match. |
| Order | Unsorting (`unsort`) | An imposed ordering is relaxed to permit exploration. | Re-open the shortlist without its original popularity ordering. |

## Distinctions that affect an annotation

- **Generalization vs. abstraction.** A tentative rule applies to more cases; a compressed description can still refer to exactly one case.
- **Deletion vs. destruction.** Removing a duplicate note changes the contents of one state. Pruning a hypothesis branch changes the search frontier.
- **Reformulation vs. acquisition.** Rewriting a query need not add evidence, but it can determine which evidence a subsequent lookup returns.
- **Explanation vs. derivation.** A hypothesis can account for a feature without being entailed by it. Computing what follows from accepted premises is a different step.
- **Discrimination vs. sorting.** An ordering does not by itself decide whether a candidate passes a test. Record the criterion that turned a rank into a choice.
- **Randomization vs. new evidence.** A fresh random seed can generate different candidates. Independent randomness alone supplies no new information about the target given the current state.

The paper permits extensions to the vocabulary. A proposed new primitive should identify a change that cannot be described well as a composition of existing operators, and give an example where the distinction matters for measurement or prediction.
