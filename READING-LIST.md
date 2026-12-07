# Annotated reading list

[Collection](README.md) · [Paper map](docs/paper-map.md) · [BibTeX](references.bib) · [Index by reference number](#by-number)

**66 references from the position paper · 15 further readings.** Each entry links to the source and explains its connection to the framework. **Paper ref.** is the number in the accepted manuscript; **Further reading** marks an addition to this collection. The year describes the linked version. A conference or journal publication is identified separately when the primary link is a preprint.

| Topic | Readings | Guiding question |
| --- | ---: | --- |
| [Intellectual foundations](#topic-foundations) | 13 | Where do induction, deduction, and abduction enter a theory of changes to knowledge? |
| [Representations and deployment](#topic-deployment) | 7 | What can be known from the initial state? Which aspects of an input, modality, or environment make that state unreliable? |
| [Reasoning and verification](#topic-reasoning) | 10 | Which steps propose, compare, or verify candidate answers, and where does feedback come from? |
| [Prompts and in-context learning](#topic-prompting) | 14 | How do instructions, demonstrations, and their order change the task a fixed model can perform? |
| [Retrieval, tools, memory, and search](#topic-systems) | 15 | When is evidence acquired, copied, reordered, retained, or discarded by a program? |
| [Information, computation, and stopping](#topic-information) | 8 | How should a system trade task relevance against compression, acquisition, execution, and the option to stop? |
| [Competing accounts and evaluation](#topic-alternatives) | 8 | When would conditioning, belief-state planning, formal verification, or a simpler observable measure explain just as much? |
| [Abduction across disciplines](#topic-abduction) | 6 | How are candidate explanations formed, and what independent observations or rules could distinguish them? |

<a name="topic-foundations"></a>

## Intellectual foundations

<a name="statistical-intro"></a>

**[Introduction to Statistical Learning Theory](<https://doi.org/10.1007/978-3-540-28650-9_8>)** · **Paper ref. 1**  
Bousquet et al. · Advanced Lectures on Machine Learning, 2004  
An introduction to risk and generalization. Use it to specify what a trained predictor is expected to do before attributing any gain to an inference program. The chapter appeared in the 2004 volume following the 2003 summer school.

<a name="rep-learning"></a>

**[Representation Learning: A Review and New Perspectives](<https://arxiv.org/abs/1206.5538>)** · **Paper ref. 2**  
Bengio et al. · arXiv, 2012 · Also published: IEEE Transactions on Pattern Analysis and Machine Intelligence, 2013  
Explains how the representation is learned. ITL starts one level later, asking which operations can act on what that representation makes available.

<a name="foundation-models"></a>

**[On the Opportunities and Risks of Foundation Models](<https://arxiv.org/abs/2108.07258>)** · **Paper ref. 3**  
Bommasani et al. · arXiv, 2021  
Establishes the setting of a shared pretrained model adapted to many downstream tasks; this motivates separating the fixed model from a task-specific state.

<a name="michalski-itl"></a>

**[Inferential theory of learning as a conceptual basis for multistrategy learning](<https://doi.org/10.1007/bf00993074>)** · **Paper ref. 9**  
Michalski · Machine Learning, 1993  
The conceptual starting point: learning can be a goal-directed change in what is known or how that knowledge is organized.

<a name="formal-methods"></a>

**[Formal Methods: Benefits, Challenges and Future Direction](<https://www.rroij.com/open-access/formal-methods-benefits-challenges-and-future-direction.php?aid=38538>)** · **Paper ref. 10**  
Batra et al. · Journal of Global Research in Computer Sciences, 2013  
Background for the deductive alternative: explicit specifications make some outputs checkable but leave open the choice of which facts and specifications to use.

<a name="expert-systems"></a>

**[Introduction to Expert Systems](<https://obnb.uk/p13115585-introduction-to-expert-systems>)** · **Paper ref. 11**  
Jackson · Addison-Wesley, 1986  
A rule-based point of comparison. Distinguish validity under recorded premises from the problem of obtaining adequate premises. The linked edition is cataloged under 1986.

<a name="peirce"></a>

**[Collected Papers of Charles Sanders Peirce](<https://libraries.indiana.edu/collected-papers-charles-sanders-peirce>)** · **Paper ref. 12**  
Peirce · Harvard University Press, 1931  
Provides the historical basis for abduction: forming a conjecture that would help explain an observation. An explanatory conjecture still needs testing. The eight-volume print collection appeared between 1931 and 1958. The library link describes its electronic counterpart.

<a name="abduction-overview"></a>

**[Approaches to abductive reasoning: an overview](<https://doi.org/10.1007/bf00849080>)** · **Paper ref. 13**  
Paul · Artificial Intelligence Review, 1993  
Surveys approaches to selecting explanatory hypotheses; helpful for distinguishing an explanation operator from generic text generation.

<a name="michalski-chapter"></a>

**[The Inferential Theory of Learning: Developing Foundations for Multistrategy Learning](<https://www.mli.gmu.edu/papers/91-95/MSL4-ITL.pdf>)** · **Paper ref. 14**  
Michalski · Machine Learning: A Multistrategy Approach, Volume IV, 1994  
Develops the multistrategy framework and its semantic transformations. Read alongside the position paper’s modern interpretation of a knowledge state.

<a name="vapnik"></a>

**[Statistical Learning Theory](<https://www.wiley.com/en-us/statistical-learning-theory-p-9780471030034>)** · **Paper ref. 52**  
Vapnik · Wiley, 1998  
A foundational account of learning and generalization. Useful for stating which problems an inference-time operator vocabulary is meant to complement.

<a name="bishop"></a>

**[Pattern Recognition and Machine Learning](<https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/>)** · **Paper ref. 53**  
Bishop · Springer, 2006  
Supplies probabilistic modeling and inference tools for expressing belief updates without requiring a new operator vocabulary.

<a name="harman"></a>

**[The Inference to the Best Explanation](<https://doi.org/10.2307/2183532>)** · **Paper ref. 56**  
Harman · The Philosophical Review, 1965  
The classic formulation of inference to the best explanation; it clarifies why proposing a hypothesis is different from confirming it.

<a name="lipton"></a>

**[Inference to the Best Explanation](<https://www.routledge.com/Inference-to-the-Best-Explanation/Lipton/p/book/9780415242028>)** · **Paper ref. 57**  
Lipton · Routledge, 2004  
Develops how explanations can guide inference; useful background for the paper’s argument against making abduction the sole strategy.


<a name="topic-deployment"></a>

## Representations and deployment

<a name="common-corruptions"></a>

**[Benchmarking Neural Network Robustness to Common Corruptions and Perturbations](<https://arxiv.org/abs/1903.12261>)** · **Paper ref. 4**  
Hendrycks and Dietterich · arXiv, 2019  
Makes corruption severity a controlled change to the input. It is a useful test of whether an intervention helps on a degraded starting state.

<a name="cure-tsr"></a>

**[CURE-TSR: Challenging Unreal and Real Environments for Traffic Sign Recognition](<https://arxiv.org/abs/1712.02463>)** · **Paper ref. 5**  
Temel et al. · arXiv, 2017 · Also published: NIPS workshop on machine learning for intelligent transportation systems, 2017 · [Project](<https://github.com/olivesgatech/CURE-TSR>)  
Pairs real and simulated visual challenges; an example of how acquisition conditions affect what an initial state can support.

<a name="darai"></a>

**[Hierarchical and Multimodal Data for Daily Activity Understanding](<https://arxiv.org/abs/2504.17696>)** · **Paper ref. 6**  
Kaviani et al. · arXiv, 2025  
Offers several sensor views and label granularities. A modality observed only after a request is a concrete example of side information.

<a name="olives"></a>

**[OLIVES Dataset: Ophthalmic Labels for Investigating Visual Eye Semantics](<https://arxiv.org/abs/2209.11195>)** · **Paper ref. 7**  
Prabhushankar et al. · arXiv, 2022 · Also published: NeurIPS 2022  
Longitudinal observations illustrate why the time and source of a measurement matter when defining information available at inference.

<a name="adversarial-examples"></a>

**[Explaining and Harnessing Adversarial Examples](<https://arxiv.org/abs/1412.6572>)** · **Paper ref. 8**  
Goodfellow et al. · arXiv, 2014  
Motivates the possibility of an unreliable initial representation even before a sequence of inferential operations begins.

<a name="fragile-states"></a>

**[Are adversarial examples inevitable?](<https://arxiv.org/abs/1809.02104>)** · **Paper ref. 64**  
Shafahi et al. · arXiv, 2018 · Also published: ICLR 2019  
Provides a geometric basis for the objection that initial representations can be fragile; naming subsequent operations does not guarantee recovery.

<a name="fm-lifecycle"></a>

**[Robustness in foundation models](<https://doi.org/10.1108/FTCGV-05-2026-0117>)** · **Further reading**  
AlRegib and Prabhushankar · Foundations and Trends in Computer Graphics and Vision, 2026 · [Project](<https://github.com/olivesgatech/awesome-foundation-model-lifecycle>)  
The authors’ lifecycle monograph sets inference-time interventions within pretraining, adaptation and post hoc evaluation. It is related reading, not a reference in this position paper.


<a name="topic-reasoning"></a>

## Reasoning and verification

<a name="o1"></a>

**[OpenAI o1 System Card](<https://arxiv.org/abs/2412.16720>)** · **Paper ref. 16**  
OpenAI et al. · arXiv, 2024  
A model-specific primary report used in the paper’s discussion of extended reasoning. Internal operator sequences are an interpretation, not observable labels supplied by the card.

<a name="sonnet"></a>

**[Claude 3.7 Sonnet and Claude Code](<https://www.anthropic.com/news/claude-3-7-sonnet>)** · **Paper ref. 17**  
Anthropic · Anthropic, 2025  
An example of a system offering an extended-thinking mode. A larger reasoning budget enlarges the set of affordable trajectories.

<a name="deepseek-r1"></a>

**[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](<https://arxiv.org/abs/2501.12948>)** · **Paper ref. 18**  
DeepSeek-AI et al. · arXiv, 2025 · [Project](<https://github.com/deepseek-ai/DeepSeek-R1>)  
Separates the training that induces a policy from the reasoning behavior executed when using the frozen model.

<a name="introspective"></a>

**[Introspective Learning : A Two-Stage Approach for Inference in Neural Networks](<https://arxiv.org/abs/2209.08425>)** · **Paper ref. 19**  
Prabhushankar and AlRegib · arXiv, 2022 · Also published: NeurIPS 2022 · [Project](<https://github.com/olivesgatech/Introspective-Learning>)  
An earlier example from the authors: a second predictor uses contrastive features to revisit a first decision. The auxiliary predictor itself requires training.

<a name="cot"></a>

**[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](<https://arxiv.org/abs/2201.11903>)** · **Paper ref. 20**  
Wei et al. · arXiv, 2022 · Also published: NeurIPS 2022  
Makes intermediate steps available to computation; the paper interprets candidate explanations and derived consequences as distinct operations.

<a name="learning-to-reason"></a>

**[Learning to reason with LLMs](<https://openai.com/index/learning-to-reason-with-llms/>)** · **Paper ref. 21**  
OpenAI · OpenAI, 2024  
A primary account of training and inference compute for reasoning models; helps separate how a policy is learned from what it does at test time.

<a name="self-consistency"></a>

**[Self-Consistency Improves Chain of Thought Reasoning in Language Models](<https://arxiv.org/abs/2203.11171>)** · **Paper ref. 22**  
Wang et al. · arXiv, 2022 · Also published: ICLR 2023  
Samples and aggregates candidate solutions. Agreement can change the selected answer without supplying independent evidence about the world.

<a name="tree-of-thoughts"></a>

**[Tree of Thoughts: Deliberate Problem Solving with Large Language Models](<https://arxiv.org/abs/2305.10601>)** · **Paper ref. 23**  
Yao et al. · arXiv, 2023 · Also published: NeurIPS 2023 · [Project](<https://github.com/princeton-nlp/tree-of-thought-llm>)  
Branching, scoring, and pruning make a search frontier visible. More branches consume compute even if no new observation enters.

<a name="verifiers"></a>

**[Training Verifiers to Solve Math Word Problems](<https://arxiv.org/abs/2110.14168>)** · **Further reading**  
Cobbe et al. · arXiv, 2021 · [Project](<https://github.com/openai/grade-school-math>)  
Separates producing candidates from ranking them. A learned score can aid a decoder without supplying independent ground truth.

<a name="process-supervision"></a>

**[Let's Verify Step by Step](<https://arxiv.org/abs/2305.20050>)** · **Further reading**  
Lightman et al. · arXiv, 2023 · [Project](<https://github.com/openai/prm800k>)  
Distinguishes process from outcome supervision and motivates a direct comparison of step-level and terminal evidence when judging a trace.


<a name="topic-prompting"></a>

## Prompts and in-context learning

<a name="prompt-report"></a>

**[The Prompt Report: A Systematic Survey of Prompt Engineering Techniques](<https://arxiv.org/abs/2406.06608>)** · **Paper ref. 27**  
Schulhoff et al. · arXiv, 2024  
Catalogs prompting techniques; the ITL question is which semantic changes those named techniques make to the working context.

<a name="few-shot"></a>

**[Language Models are Few-Shot Learners](<https://arxiv.org/abs/2005.14165>)** · **Paper ref. 28**  
Brown et al. · arXiv, 2020 · Also published: NeurIPS 2020  
Demonstrations adapt behavior within context. Look for insertion of examples followed by association or specialization toward the task.

<a name="bayesian-icl"></a>

**[An Explanation of In-context Learning as Implicit Bayesian Inference](<https://arxiv.org/abs/2111.02080>)** · **Paper ref. 29**  
Xie et al. · arXiv, 2021 · Also published: ICLR 2022  
A direct alternative lens on in-context behavior: examples update beliefs about a latent task. ITL adds a vocabulary for the events that deliver those examples.

<a name="icl-survey"></a>

**[A Survey on In-context Learning](<https://arxiv.org/abs/2301.00234>)** · **Paper ref. 30**  
Dong et al. · arXiv, 2022 · Also published: EMNLP 2024  
Compares mechanisms and design choices for ICL, including selection and use of demonstrations; useful for separating an observed operation from an explanatory theory.

<a name="least-to-most"></a>

**[Least-to-Most Prompting Enables Complex Reasoning in Large Language Models](<https://arxiv.org/abs/2205.10625>)** · **Paper ref. 31**  
Zhou et al. · arXiv, 2022 · Also published: ICLR 2023  
Decomposes a task into subproblems; a sequence of subgoals can remain directed toward the same terminal goal.

<a name="active-prompt"></a>

**[Active Prompting with Chain-of-Thought for Large Language Models](<https://arxiv.org/abs/2302.12246>)** · **Paper ref. 32**  
Diao et al. · arXiv, 2023 · Also published: ACL 2024 · [Project](<https://github.com/shizhediao/active-prompt>)  
Selects examples using uncertainty and obtains annotations for them. Example selection and insertion of the annotation have distinct costs.

<a name="bald-sam"></a>

**[BALD-SAM: Disagreement-based Active Prompting in Interactive Segmentation](<https://arxiv.org/abs/2603.10828>)** · **Paper ref. 33**  
Chowdhury et al. · arXiv, 2026 · [Project](<https://github.com/olivesgatech/BALD-SAM>)  
A visual counterpart to prompt selection: model disagreement guides the next interaction, and the returned prompt can change the segmentation state.

<a name="ape"></a>

**[Large Language Models Are Human-Level Prompt Engineers](<https://arxiv.org/abs/2211.01910>)** · **Paper ref. 34**  
Zhou et al. · arXiv, 2022 · [Project](<https://github.com/keirp/automatic_prompt_engineer>)  
Generates and evaluates candidate instructions. Selecting an instruction is a search operation; the chosen instruction then specializes the working context.

<a name="protegi"></a>

**[Automatic Prompt Optimization with "Gradient Descent" and Beam Search](<https://arxiv.org/abs/2305.03495>)** · **Paper ref. 35**  
Pryzant et al. · arXiv, 2023 · Also published: EMNLP 2023  
Uses textual feedback to propose prompt edits and beam search to keep candidates. Inspection of the feedback source clarifies what is actually new.

<a name="opro"></a>

**[Large Language Models as Optimizers](<https://arxiv.org/abs/2309.03409>)** · **Paper ref. 36**  
Yang et al. · arXiv, 2023 · Also published: ICLR 2024 · [Project](<https://github.com/google-deepmind/opro>)  
Conditions new candidate solutions on previous proposals and scores. The source of the scores matters for information accounting.

<a name="promptbreeder"></a>

**[Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](<https://arxiv.org/abs/2309.16797>)** · **Paper ref. 37**  
Fernando et al. · arXiv, 2023  
Uses variation and selection over prompts; a way to study program branching and the evaluation budget separately.

<a name="mipro"></a>

**[Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs](<https://arxiv.org/abs/2406.11695>)** · **Paper ref. 38**  
Opsahl-Ong et al. · arXiv, 2024 · Also published: EMNLP 2024  
Optimizes instructions and demonstrations across stages. Distinguish the cost of finding a program from the cost of running it for a user.

<a name="dspy"></a>

**[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](<https://arxiv.org/abs/2310.03714>)** · **Further reading**  
Khattab et al. · arXiv, 2023 · [Project](<https://github.com/stanfordnlp/dspy>)  
Provides a programming comparison for explicit multi-step language-model pipelines. Separate the compiled program from any one execution trace.

<a name="lost-middle"></a>

**[Lost in the Middle: How Language Models Use Long Contexts](<https://arxiv.org/abs/2307.03172>)** · **Further reading**  
Liu et al. · arXiv, 2023 · [Project](<https://github.com/nelson-liu/lost-in-the-middle>)  
Shows why placing evidence somewhere in a context need not make it usable to a particular decoder; position and ordering are meaningful controls.


<a name="topic-systems"></a>

## Retrieval, tools, memory, and search

<a name="react"></a>

**[ReAct: Synergizing Reasoning and Acting in Language Models](<https://arxiv.org/abs/2210.03629>)** · **Paper ref. 24**  
Yao et al. · arXiv, 2022 · Also published: ICLR 2023 · [Project](<https://github.com/ysymyth/ReAct>)  
Interleaves reasoning with action and observation. The returned observation, not the decision to act, is the candidate evidence channel.

<a name="o3"></a>

**[Introducing OpenAI o3 and o4-mini](<https://openai.com/index/introducing-o3-and-o4-mini/>)** · **Paper ref. 25**  
OpenAI · OpenAI, 2025  
A concrete system example in which model-side reasoning can be combined with tools; identify the source of each resulting observation.

<a name="function-guide"></a>

**[o3/o4-mini Function Calling Guide](<https://developers.openai.com/cookbook/examples/o-series/o3o4-mini_prompting_guide>)** · **Paper ref. 26**  
Chen and Mital · OpenAI Cookbook, 2025  
A practical source on specifying tool capabilities and calls. A tool declaration, a call request, and the returned observation play different roles in a trace. Archived recipe for the o3/o4-mini models.

<a name="rag"></a>

**[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](<https://arxiv.org/abs/2005.11401>)** · **Paper ref. 39**  
Lewis et al. · arXiv, 2020 · Also published: NeurIPS 2020  
Couples a parametric generator to nonparametric retrieval. Separate query construction, evidence acquisition, and the use of the returned passage.

<a name="in-context-retrieval"></a>

**[In-Context Retrieval-Augmented Language Models](<https://arxiv.org/abs/2302.00083>)** · **Paper ref. 40**  
Ram et al. · arXiv, 2023 · Also published: Transactions of the Association for Computational Linguistics, 2023  
Places retrieved documents in a model’s context without a weight update; a clean example of changing the effective knowledge state.

<a name="retrieved-demos"></a>

**[In-context Learning with Retrieved Demonstrations for Language Models: A Survey](<https://arxiv.org/abs/2401.11624>)** · **Paper ref. 41**  
Luo et al. · arXiv, 2024  
Treats demonstration choice as retrieval: the example pool, ranking step, and visible examples should be distinguished in a trace.

<a name="toolformer"></a>

**[Toolformer: Language Models Can Teach Themselves to Use Tools](<https://arxiv.org/abs/2302.04761>)** · **Paper ref. 42**  
Schick et al. · arXiv, 2023 · Also published: NeurIPS 2023  
Learns tool-use behavior during training. At deployment the call is a program of operations and its result may supply new evidence.

<a name="pal"></a>

**[PAL: Program-aided Language Models](<https://arxiv.org/abs/2211.10435>)** · **Paper ref. 43**  
Gao et al. · arXiv, 2022 · Also published: ICML 2023 · [Project](<https://github.com/reasoning-machines/pal>)  
Moves calculation to an interpreter. A deterministic computation of known inputs can improve accuracy without introducing new task information.

<a name="program-of-thoughts"></a>

**[Program of Thoughts Prompting: Disentangling Computation from Reasoning for Numerical Reasoning Tasks](<https://arxiv.org/abs/2211.12588>)** · **Paper ref. 44**  
Chen et al. · arXiv, 2022  
Separates program construction from execution; useful for distinguishing external computation from an external observation.

<a name="reflexion"></a>

**[Reflexion: Language Agents with Verbal Reinforcement Learning](<https://arxiv.org/abs/2303.11366>)** · **Paper ref. 45**  
Shinn et al. · arXiv, 2023 · Also published: NeurIPS 2023 · [Project](<https://github.com/noahshinn/reflexion>)  
Stores verbal feedback across trials. A memory write can preserve earlier evidence without acquiring it a second time.

<a name="agent-memory"></a>

**[A Survey on the Memory Mechanism of Large Language Model based Agents](<https://arxiv.org/abs/2404.13501>)** · **Paper ref. 46**  
Zhang et al. · arXiv, 2024 · Also published: ACM Transactions on Information Systems, 2025  
Organizes memory mechanisms and motivates distinguishing persistent stores, session state, and the evidence exposed by a read.

<a name="lats"></a>

**[Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models](<https://arxiv.org/abs/2310.04406>)** · **Paper ref. 47**  
Zhou et al. · arXiv, 2023 · Also published: ICML 2024 · [Project](<https://github.com/andyz245/LanguageAgentTreeSearch>)  
Combines search with actions and feedback. Branch expansion and environment observations incur different costs and need separate records.

<a name="context-engineering"></a>

**[A Survey of Context Engineering for Large Language Models](<https://arxiv.org/abs/2507.13334>)** · **Paper ref. 48**  
Mei et al. · arXiv, 2025  
Places retrieval, memory, and context management in one design space. ITL asks which transformation each component performs.

<a name="dpr"></a>

**[Dense Passage Retrieval for Open-Domain Question Answering](<https://arxiv.org/abs/2004.04906>)** · **Further reading**  
Karpukhin et al. · arXiv, 2020 · [Project](<https://github.com/facebookresearch/DPR>)  
Offers a concrete retriever for comparing query reformulation and evidence selection while keeping the corpus fixed.

<a name="self-rag"></a>

**[Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](<https://arxiv.org/abs/2310.11511>)** · **Further reading**  
Asai et al. · arXiv, 2023 · [Project](<https://github.com/AkariAsai/self-rag>)  
An implementation-level comparator for decisions about when to retrieve and critique. An ITL account should distinguish the control signal from the passage obtained.


<a name="topic-information"></a>

## Information, computation, and stopping

<a name="information-bottleneck"></a>

**[The information bottleneck method](<https://arxiv.org/abs/physics/0004057>)** · **Paper ref. 15**  
Tishby et al. · arXiv, 2000  
Defines the trade-off between compression of an input and preservation of a relevant variable; the position paper changes the object being compressed to an inference transcript.

<a name="learning-phases"></a>

**[Understanding and Leveraging the Learning Phases of Neural Networks](<https://arxiv.org/abs/2312.06887>)** · **Paper ref. 49**  
Schneider and Prabhushankar · arXiv, 2023 · Also published: AAAI 2024  
An information-oriented view of changes during training; a foil for the position paper’s focus on changes during deployment.

<a name="adadim"></a>

**[AdaDim: Dimensionality Adaptation for SSL Representational Dynamics](<https://arxiv.org/abs/2505.12576>)** · **Paper ref. 50**  
Kokilepersaud et al. · arXiv, 2025  
Studies encoder and projector dynamics during self-supervised training. Its geometry concerns the formation of the initial state, not acquisition of test-time evidence.

<a name="ib-ml"></a>

**[The Information Bottleneck Problem and Its Applications in Machine Learning](<https://arxiv.org/abs/2004.14941>)** · **Paper ref. 51**  
Goldfeld and Polyanskiy · arXiv, 2020 · Also published: IEEE Journal on Selected Areas in Information Theory, 2020  
Provides information-theoretic background for interpreting the relevance and compression terms in the proposed system-level objective.

<a name="metareasoning"></a>

**[Principles of metareasoning](<https://doi.org/10.1016/0004-3702%2891%2990015-c>)** · **Further reading**  
Russell and Wefald · Artificial Intelligence, 1991  
Asks whether a computation is worth its cost. This is a natural baseline for selecting another ITL operation or stopping.

<a name="adaptive-computation"></a>

**[Adaptive Computation Time for Recurrent Neural Networks](<https://arxiv.org/abs/1603.08983>)** · **Further reading**  
Graves · arXiv, 2016  
Learns when to halt recurrent computation; a precursor for distinguishing adaptive effort from the acquisition of a new observation.

<a name="selective"></a>

**[Selective Classification for Deep Neural Networks](<https://arxiv.org/abs/1705.08500>)** · **Further reading**  
Geifman and El-Yaniv · arXiv, 2017  
Connects abstention to a measurable risk–coverage trade-off; an alternative to requiring a system to decide on every input.

<a name="test-time-scaling"></a>

**[Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>)** · **Further reading**  
Snell et al. · arXiv, 2024  
Compares ways to allocate inference effort by problem difficulty. Match budgets when testing an ITL controller against a scaling baseline.


<a name="topic-alternatives"></a>

## Competing accounts and evaluation

<a name="formal-agents"></a>

**[Position: Trustworthy AI Agents Require the Integration of Large Language Models and Formal Methods](<https://proceedings.mlr.press/v267/zhang25ds.html>)** · **Paper ref. 54**  
Zhang et al. · International Conference on Machine Learning, 2025  
An alternative position about the role of specifications and verifiers; compare its guarantees with what operator labels alone can establish.

<a name="faithfulness"></a>

**[Towards Faithfully Interpretable NLP Systems: How should we define and evaluate faithfulness?](<https://arxiv.org/abs/2004.03685>)** · **Paper ref. 55**  
Jacovi and Goldberg · arXiv, 2020 · Also published: ACL 2020  
Provides a test of explanatory claims: a plausible retrospective description of a trace need not identify what caused the decision.

<a name="amortized"></a>

**[Iterative Amortized Inference: Unifying In-Context Learning and Learned Optimizers](<https://arxiv.org/abs/2510.11471>)** · **Paper ref. 65**  
Mittal et al. · arXiv, 2025  
A competing account of adaptation that emphasizes learned inference algorithms and their training; compare what each framework predicts on held-out traces.

<a name="intentmaking"></a>

**[Intentmaking and Sensemaking: Human Interaction with AI-Guided Mathematical Discovery](<https://arxiv.org/abs/2605.05921>)** · **Paper ref. 66**  
Bäuerle et al. · arXiv, 2026  
Documents a setting where people refine what problem they want to solve. A changing goal should be recorded separately from changing belief about a fixed target.

<a name="pomdp"></a>

**[Planning and acting in partially observable stochastic domains](<https://doi.org/10.1016/s0004-3702%2898%2900023-x>)** · **Further reading**  
Kaelbling et al. · Artificial Intelligence, 1998  
A policy over belief states is a strong alternative for choosing actions and observations. Test whether semantic operator labels add predictive value on top of it.

<a name="clarifying-questions"></a>

**[Asking Clarifying Questions in Open-Domain Information-Seeking Conversations](<https://doi.org/10.1145/3331184.3331265>)** · **Further reading**  
Aliannejadi et al. · Proceedings of the 42nd International ACM SIGIR Conference on Research and Development in Information Retrieval, 2019  
Makes asking a human an explicit information-seeking action. Distinguish resolving ambiguity about an existing goal from revising the goal itself.

<a name="self-correction"></a>

**[Large Language Models Cannot Self-Correct Reasoning Yet](<https://arxiv.org/abs/2310.01798>)** · **Further reading**  
Huang et al. · arXiv, 2023  
Investigates self-correction without external feedback, a useful comparison when asking whether a second reasoning pass adds evidence or rearranges it.

<a name="unfaithful-cot"></a>

**[Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting](<https://arxiv.org/abs/2305.04388>)** · **Further reading**  
Turpin et al. · arXiv, 2023  
Demonstrates a gap between written rationales and decision influences; a visible reasoning trace alone cannot identify the latent operator policy.


<a name="topic-abduction"></a>

## Abduction across disciplines

<a name="holmes"></a>

**[The Abduction of Sherlock Holmes](<https://doi.org/10.1350/ijps.2009.11.2.123>)** · **Paper ref. 58**  
Carson · International Journal of Police Science & Management, 2009  
A study of investigative inference. Distinguish the formation of a candidate explanation from the observations later used to test it.

<a name="medical-abduction"></a>

**[Abductive Reasoning: Philosophical and Educational Perspectives in Medicine](<https://doi.org/10.1007/978-3-662-02833-9_2>)** · **Paper ref. 59**  
Magnani · Advanced Models of Cognition for Medical Training and Practice, 1992  
An application of explanatory reasoning to diagnosis and education; the analogy concerns hypothesis formation rather than clinical guidance.

<a name="fault-abduction"></a>

**[Abductive reasoning in multiple fault diagnosis](<https://doi.org/10.1007/bf00128779>)** · **Paper ref. 60**  
Finin and Morris · Artificial Intelligence Review, 1989  
Shows why several faults can compete as explanations of an observation. It motivates testing hypotheses rather than selecting by simplicity alone.

<a name="visual-abduction"></a>

**[Abductive Reasoning: Logic, Visual Thinking, and Coherence](<https://doi.org/10.1007/978-94-017-0487-8_22>)** · **Paper ref. 61**  
Thagard and Shelley · Logic and Scientific Methods, 1997  
Connects visual reasoning and explanatory coherence; helpful for discussing abduction outside text generation.

<a name="ontology-abduction"></a>

**[A Case for Abductive Reasoning over Ontologies](<https://ceur-ws.org/Vol-216/submission_25.pdf>)** · **Paper ref. 62**  
Elsenbroich et al. · OWL: Experiences and Directions (OWLED), 2006  
Examines abduction with a structured knowledge base, clarifying which assumptions become harder to satisfy with learned representations.

<a name="ordinary-abduction"></a>

**[The Extraordinary Ordinary Powers of Abductive Reasoning](<https://doi.org/10.1177/0959354398086007>)** · **Paper ref. 63**  
Shank · Theory & Psychology, 1998  
A psychological perspective on everyday hypothesis formation; a reminder that abduction is one component of a broader inference process.

<a name="by-number"></a>

## Index by paper reference number

The numbers follow the paper, including its historical and application references. Each link returns to the annotated entry.

| Reference | Reference | Reference |
| --- | --- | --- |
| [1 · Bousquet et al.](#statistical-intro) | [23 · Yao et al.](#tree-of-thoughts) | [45 · Shinn et al.](#reflexion) |
| [2 · Bengio et al.](#rep-learning) | [24 · Yao et al.](#react) | [46 · Zhang et al.](#agent-memory) |
| [3 · Bommasani et al.](#foundation-models) | [25 · OpenAI](#o3) | [47 · Zhou et al.](#lats) |
| [4 · Hendrycks and Dietterich](#common-corruptions) | [26 · Chen and Mital](#function-guide) | [48 · Mei et al.](#context-engineering) |
| [5 · Temel et al.](#cure-tsr) | [27 · Schulhoff et al.](#prompt-report) | [49 · Schneider and Prabhushankar](#learning-phases) |
| [6 · Kaviani et al.](#darai) | [28 · Brown et al.](#few-shot) | [50 · Kokilepersaud et al.](#adadim) |
| [7 · Prabhushankar et al.](#olives) | [29 · Xie et al.](#bayesian-icl) | [51 · Goldfeld and Polyanskiy](#ib-ml) |
| [8 · Goodfellow et al.](#adversarial-examples) | [30 · Dong et al.](#icl-survey) | [52 · Vapnik](#vapnik) |
| [9 · Michalski](#michalski-itl) | [31 · Zhou et al.](#least-to-most) | [53 · Bishop](#bishop) |
| [10 · Batra et al.](#formal-methods) | [32 · Diao et al.](#active-prompt) | [54 · Zhang et al.](#formal-agents) |
| [11 · Jackson](#expert-systems) | [33 · Chowdhury et al.](#bald-sam) | [55 · Jacovi and Goldberg](#faithfulness) |
| [12 · Peirce](#peirce) | [34 · Zhou et al.](#ape) | [56 · Harman](#harman) |
| [13 · Paul](#abduction-overview) | [35 · Pryzant et al.](#protegi) | [57 · Lipton](#lipton) |
| [14 · Michalski](#michalski-chapter) | [36 · Yang et al.](#opro) | [58 · Carson](#holmes) |
| [15 · Tishby et al.](#information-bottleneck) | [37 · Fernando et al.](#promptbreeder) | [59 · Magnani](#medical-abduction) |
| [16 · OpenAI et al.](#o1) | [38 · Opsahl-Ong et al.](#mipro) | [60 · Finin and Morris](#fault-abduction) |
| [17 · Anthropic](#sonnet) | [39 · Lewis et al.](#rag) | [61 · Thagard and Shelley](#visual-abduction) |
| [18 · DeepSeek-AI et al.](#deepseek-r1) | [40 · Ram et al.](#in-context-retrieval) | [62 · Elsenbroich et al.](#ontology-abduction) |
| [19 · Prabhushankar and AlRegib](#introspective) | [41 · Luo et al.](#retrieved-demos) | [63 · Shank](#ordinary-abduction) |
| [20 · Wei et al.](#cot) | [42 · Schick et al.](#toolformer) | [64 · Shafahi et al.](#fragile-states) |
| [21 · OpenAI](#learning-to-reason) | [43 · Gao et al.](#pal) | [65 · Mittal et al.](#amortized) |
| [22 · Wang et al.](#self-consistency) | [44 · Chen et al.](#program-of-thoughts) | [66 · Bäuerle et al.](#intentmaking) |
