# Awesome Inferential Theory of Learning

**Test-time computation in foundation models** · [NeurIPS 2026 position paper](https://neurips.cc/virtual/2026/poster/139992) · [OpenReview](https://openreview.net/forum?id=zuBABOLynT) · [Annotated reading list](READING-LIST.md) · [BibTeX](references.bib)

A model answers a question, checks a source, and revises its answer. The weights can stay fixed throughout. What changed between the first answer and the last? Which step supplied evidence, which step made existing evidence usable, and was the improvement worth the cost?

This collection accompanies **[Inferential Theory of Learning as a Framework for Test-Time Computation in Foundation Models](https://neurips.cc/virtual/2026/poster/139992)** by **Mohit Prabhushankar and Ghassan AlRegib** (Georgia Institute of Technology), NeurIPS 2026, Position Paper Track. It follows the paper from Michalski’s classical inferential theory of learning (ITL) to a proposed probabilistic account of reasoning, prompting, and interaction with external tools.

![A policy chooses an operation on the current state. The operation may work internally or acquire an observation. Both paths update the state, after which the system can stop or choose again.](assets/inference-loop.svg)

*An original guide to §§2–3. The external observation is optional. A deterministic calculator can help a limited decoder without telling the system anything new about the world.*

## The position in three claims

1. **The trajectory matters.** Two systems can emit the same answer even though one recognized a familiar pattern and the other proposed a hypothesis, acquired a measurement, and ruled out an alternative. The final answer alone cannot tell those histories apart.
2. **Operations can be compared across systems.** ITL names changes to a knowledge state: for example, inserting evidence, specializing a rule, deriving a consequence, or deleting an obsolete premise. Retrieval, prompting, and search each compose several such operations.
3. **Choosing the next operation is a decision under uncertainty and cost.** The paper proposes a probabilistic policy over operations and a system-level information bottleneck. The information bound follows under a stated Markov assumption. Learning a useful policy or estimating its information gains on real model traces remains an open problem.

The difference between the three strategies is visible in one bird-identification task. **Induction** generalizes a bill-shape rule from labeled sightings. **Deduction** applies an accepted identification rule to observed features. **Abduction** proposes that unusual lighting explains an unexpected color. The proposal can then guide what to check. The [paper’s spoonbill figure](docs/paper-map.md#figure-1-the-decoder-stays-fixed) illustrates why the intermediate knowledge states matter.

## Explore the collection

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

The [full list](READING-LIST.md) includes every numbered reference in the position paper. Each entry explains a specific connection to ITL. Additional works are labeled **Further reading**. For the authors’ broader framework spanning pretraining, adaptation, and evaluation, see [Awesome Foundation Model Lifecycle](https://github.com/olivesgatech/awesome-foundation-model-lifecycle).

## Cite and contribute

Mohit Prabhushankar and Ghassan AlRegib. **Inferential Theory of Learning as a Framework for Test-Time Computation in Foundation Models.** NeurIPS 2026, Position Paper Track. [Conference record](https://neurips.cc/virtual/2026/poster/139992) · [Citation metadata](CITATION.cff) · [Copy BibTeX](docs/cite.md).

Contributions can add a reading, correct an operator mapping, or propose a comparison with another theory. See [contribution guidelines](CONTRIBUTING.md) and [reuse terms](LICENSE.md).

The original companion text, catalog annotations, diagram, and utilities are shared under [CC BY-NC 4.0](LICENSE.md), the same terms as the lifecycle collection. Figure 1 is credited to the position paper; the paper, its figure, and linked works remain subject to their own terms.
