# Awesome Inferential Theory of Learning

**Framework for Test-Time Computation in Foundation Models, including reasoning, intelligent prompting, and agentic AI**

> [!Note]
> [NeurIPS 2026 position paper](https://neurips.cc/virtual/2026/poster/139992) · [OpenReview](https://openreview.net/forum?id=zuBABOLynT) · [Annotated reading list](READING-LIST.md) · [BibTeX](references.bib)

This repository accompanies **[Inferential Theory of Learning as a Framework for Test-Time Computation in Foundation Models](https://neurips.cc/virtual/2026/poster/139992)** by **Mohit Prabhushankar and Ghassan AlRegib** (Georgia Institute of Technology), NeurIPS 2026, Position Paper Track. It follows the paper from Michalski’s classical inferential theory of learning (ITL) to a proposed probabilistic account of reasoning, prompting, and interaction with external tools.

## Why Inferential Theory of Learning?

AI and machine learning provide powerful statistical foundations for training models; HCI and UX establish principles for designing effective human–system interaction; and cognitive science characterizes how people reason, remember, and revise their beliefs. Historically, ML systems were constrained by fixed task specifications and training distributions. With the emergence of large language models and conversational interfaces, however, both casual users and domain specialists continuously adapt foundation models to novel, underspecified problems at inference time. Navigating this shift demands a framework at the intersection of all three disciplines. Existing pairwise bridges—mixed-initiative interfaces, knowledge tracing, and distributed cognition—each capture part of the picture, yet no single theory integrates how human cognition, interface design, and model inference co-evolve. To fill this void, we adopt the Inferential Theory of Learning (ITL) as a unifying foundation for human–AI interaction.

![The position addresses the intersection of AI/ML, HCI/UX, and cognitive science.](assets/why-itl-now.svg)

*Case Study.* A project that outlasts a single chat raises a core question no single discipline answers alone: how does one completed interaction change the starting point of the next? In a semester-long study of [student–AI interactions](https://repository.gatech.edu/server/api/core/bitstreams/9ea00e5c-1d69-4ede-8e4a-66d185991b19/content) in undergraduate and graduate ML courses, student teams used LLMs across weekly checkpoints to prepare for structured debates—iterating through brainstorming, coding, mock debates, and peer review while submitting longitudinal chat logs. Recalling an earlier week’s troubleshooting differs structurally from testing a new experimental setup, just as tightening a debate claim differs from redefining the project’s direction after peer critique. A similar pattern appears in multi-month scientific workflows, such as mathematicians iteratively refining experimental goals with [AlphaEvolve](https://arxiv.org/pdf/2605.05921v1). Formalizing these steps as explicit ITL operations across weeks or months shows whose contribution resolved an uncertainty—and when another round of interaction was worth its cognitive and computational cost.

![A policy chooses an operation on the current state. The operation may work internally or acquire an observation. Both paths update the state, after which the system can stop or choose again.](assets/inference-loop.svg)

*A guide to §§2–3. The external observation is optional. A deterministic calculator can help a limited decoder without telling the system anything new about the world.*

> [!Important]
> **Position: Inferential Theory of Learning should be extended and adopted as a theory of inference-time computation for deployed foundation models**

## The position in three claims

1. **Trajectory must be studied at inference.** Two systems can output the same answer even though one recognized a familiar pattern and the other proposed a hypothesis, acquired a measurement, and ruled out an alternative. The final answer alone cannot tell those histories apart.
2. **Operations can be compared across systems.** ITL describes transmutations as changes to a knowledge state: for example, inserting evidence, specializing a rule, deriving a consequence, or deleting an obsolete premise. Retrieval, prompting, and search each compose several such operations.
3. **Choosing the next operation is a decision under uncertainty and cost.** The paper proposes a probabilistic policy over operations and a system-level information bottleneck. The information bound follows under a stated Markov assumption. Learning a useful policy or estimating its information gains on real model traces remains an open problem.

ITL explicitly instantiates three forms of reasoning. The [paper’s spoonbill figure](docs/paper-map.md#figure-1-the-decoder-stays-fixed) illustrates why the intermediate knowledge states matter for all three types of reasoning:

1. **Induction** generalizes a bill-shape rule from labeled sightings.
2. **Deduction** applies an accepted identification rule to observed features.
3. **Abduction** proposes that unusual lighting explains an unexpected color. The proposal can then guide what to check.

## Explore the repository

| If you want to… | Start here |
| --- | --- |
| Read the paper in order, including the alternative views and appendix | [Paper map and reading routes](docs/paper-map.md) |
| Find work on a technique or look up a numbered reference | [Annotated reading list](READING-LIST.md) · [Index by paper reference number](READING-LIST.md#by-number) |
| Distinguish abstraction from generalization, or deletion from destruction | [Operator atlas: all 21 transmutations](docs/operators.md) |
| Compare reasoning, intelligent prompting, and agentic programs | [Worked trajectories](docs/programs.md) |
| Work through the stochastic policy, information bound, costs, and goal drift | [Mathematical guide](docs/information.md) |
| Challenge the thesis or design a test capable of distinguishing it from alternatives | [Alternative views and research agenda](docs/debate.md) |
| Run a finite example with known information quantities | [Exact binary example](examples/README.md) |

**Browse by topic:** [Foundations](READING-LIST.md#topic-foundations) · [Deployment](READING-LIST.md#topic-deployment) · [Reasoning](READING-LIST.md#topic-reasoning) · [Prompting](READING-LIST.md#topic-prompting) · [Tools and memory](READING-LIST.md#topic-systems) · [Information and stopping](READING-LIST.md#topic-information) · [Alternatives](READING-LIST.md#topic-alternatives) · [Abduction](READING-LIST.md#topic-abduction).

## Six readings to start with

| Work | Question to take into the paper |
| --- | --- |
| [Michalski: classical ITL](https://doi.org/10.1007/BF00993074) · ref. 9 | Can two learning methods differ in the kind of change they make to knowledge, even if they arrive at the same conclusion? |
| [Self-Consistency](https://arxiv.org/abs/2203.11171) · ref. 22 | What changes when the model samples and selects several answers without consulting a source? |
| [In-Context Learning as Implicit Bayesian Inference](https://arxiv.org/abs/2111.02080) · ref. 29 | How far does ordinary conditioning take us in explaining demonstrations? |
| [ReAct](https://arxiv.org/abs/2210.03629) · ref. 24 | Where does a new observation first enter a reasoning-and-action trajectory? |
| [The Information Bottleneck Method](https://arxiv.org/abs/physics/0004057) · ref. 15 | What changes when an inference transcript replaces the input as the object to compress? |
| [Principles of Metareasoning](https://doi.org/10.1016/0004-3702(91)90015-C) · further reading | When is another computation worth more than stopping now? |

The [full list](READING-LIST.md) includes every numbered reference in the position paper. Each entry explains a specific connection to ITL. Additional works are labeled **Further reading**. Note that this repository discusses inferential learning *after* a foundation model is trained. For the authors’ broader framework spanning pretraining, adaptation, alignment, red teaming, and benchmarking, see [Awesome Foundation Model Lifecycle](https://github.com/olivesgatech/awesome-foundation-model-lifecycle).

## Cite and contribute

Mohit Prabhushankar and Ghassan AlRegib. **Inferential Theory of Learning as a Framework for Test-Time Computation in Foundation Models.** NeurIPS 2026, Position Paper Track. [Conference record](https://neurips.cc/virtual/2026/poster/139992) · [Citation metadata](CITATION.cff) · [Copy BibTeX](docs/cite.md).

Contributions can add a reading, correct an operator mapping, or propose a comparison with another theory. See [contribution guidelines](CONTRIBUTING.md) and [reuse terms](LICENSE.md).

The original companion text, catalog annotations, diagram, and utilities are shared under [CC BY-NC 4.0](LICENSE.md).

## Acknowldgement

The work is supported by the Franklin Foundation through the John and Marilu McCarty Chair Professorship and by the ML4Seismic Consortium at Georgia Tech.
