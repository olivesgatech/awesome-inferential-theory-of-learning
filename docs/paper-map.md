# Read the position paper

[Collection](../README.md) · [Conference record](https://neurips.cc/virtual/2026/poster/139992) · [Reading list](../READING-LIST.md)

**Reading question:** if a deployed model changes its answer while its weights remain fixed, what would let us tell whether it learned a new fact, found a better way to use an old one, or simply guessed differently?

Section and equation numbers below refer to the accepted position paper. Page numbers refer to its 19-page version. The interpretation guides and exercises in this repository are companion material.

| Where to look | What the paper does | Question for the reader |
| --- | --- | --- |
| §1, pp. 1–2; Figure 1 | Illustrates a fixed decoder that first assigns an image to *chair* and later to *spoonbill* as the knowledge state changes. Argues that the sequence of changes is itself an object of study. | What can be inferred from the final prediction alone, and what needs a record of the trajectory? |
| §2, pp. 3–4; Eqs. 1–3; Table 1 | Distinguishes parametric knowledge, persistent external resources, and session memory; describes a program of transformations over them. | Which components can change in this episode? Use the [operator atlas](operators.md) to name the changes. |
| §2.1, pp. 3–5 | Reads fast and slow reasoning as short or longer programs over states. An implicit policy may be modeled without observing its labels inside the model. | Does another sampled answer use new evidence or just more computation? |
| §2.2, p. 5 | Places some control in the construction of a prompt: instructions specialize; examples can be inserted, associated, and compared. | Is a demonstration supplying missing task information, selecting a task the model already knows, or both? |
| §2.3, pp. 5–6 | Makes the environment, tool outputs, retrieval, and persistent memory part of an inference system. | Where in a [program](programs.md) does information cross the system boundary? |
| §3, p. 6; Eq. 4 | Adds selection probabilities, stochastic state transitions, uncertainty, goal satisfaction, and program cost to classical ITL. | What uncertainty does the policy observe? What signals are available only to an evaluator? |
| §3.1, pp. 7–9; Eqs. 5–9; Table 2 | Bounds information gain by incoming side information; proposes a bottleneck between the full transcript and final task-facing state. | Which part follows from data processing? Which part is a proposed objective? See the [mathematical guide](information.md). |
| §4, pp. 9–10 | Considers induction, deduction, abduction, an inadequate initial state, and repeated conditioning as alternatives or objections. | What would an ITL account predict better than a simpler account? See [five competing views](debate.md). |
| §5, p. 10 | Suggests trajectory-based reasoning complexity, information-source attribution, user-controlled budgets, and adaptive acquisition. Discusses the difficulty of estimating value online. | Which of these could be measured without assuming access to a model’s hidden reasoning? |
| References, pp. 11–14 | Provides the 66 numbered sources used in the paper. | Use the [numbered index](../READING-LIST.md#by-number) to recover a citation. |
| Appendix A.1, p. 15; Table 3 | Interprets knowledge content, organization, and certainty for each source of knowledge. | When is provenance more informative than a scalar confidence score? |
| Appendix A.2, pp. 15–16; Eq. 10 | Proposes a sequence of local bottlenecks and a penalty for changes in intermediate goals. | Did the latest observation change a belief about the goal, or did the user change the goal itself? |
| Appendix A.3, pp. 16–19; Table 4 | Defines the notation for states, goals, observations, costs, transcripts, programs, and information terms. | What is present in the mathematical transcript but missing from a real system log? |

## Figure 1: the decoder stays fixed

![Figure 1: the spoonbill example moves through three knowledge states. The decision function initially assigns the example to chair and finally assigns it to spoonbill.](../assets/figure-1-knowledge-states.png)

*Figure 1 from Prabhushankar and AlRegib’s position paper, §1. The red point is the example being classified. The change in answer illustrates what a new state can make available to the same decoder; by itself it does not tell us whether external evidence was acquired.*

## Three reading routes

**For a theory reading group.** Start with [Michalski](../READING-LIST.md#michalski-itl) and [the original information bottleneck](../READING-LIST.md#information-bottleneck), then read §§2, 3.1 and Appendix A.2. Derive Eq. 6 before reading the discussion. Compare Eq. 4 with [metareasoning](../READING-LIST.md#metareasoning) and [belief-state planning](../READING-LIST.md#pomdp). Discuss which pieces require a semantic taxonomy and which do not.

**For a systems researcher.** Read §§2.1–2.3 and Table 2 alongside [Self-Consistency](../READING-LIST.md#self-consistency), [ReAct](../READING-LIST.md#react), [PAL](../READING-LIST.md#pal), and [Reflexion](../READING-LIST.md#reflexion). Take one observable log and mark each external response. Replaying the same response is a different experiment from making a fresh measurement.

**For a seminar on human interaction.** Read §4 and Appendix A.2 alongside [BALD-SAM](../READING-LIST.md#bald-sam), [clarifying questions](../READING-LIST.md#clarifying-questions), and [intentmaking](../READING-LIST.md#intentmaking). Compare a user correcting a wrong answer with a user revising what would count as a useful answer. Ask how an evaluator could tell those apart without looking at the eventual outcome.
