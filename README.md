# Awesome Code World Models

**English** · [简体中文](README.zh-CN.md) · [Machine-readable catalog](data/catalog.json) · [Citation](#citation)

A collection of papers, open-source projects, and benchmarks on code world models. Topics include executable environment models, physical simulation, interactive world generation, and program execution.

We welcome [pull requests](https://github.com/Fangkang515/Awesome-Code-World-Models/compare) for new papers, projects, and corrections.

### Where to start

| If you want to… | Read these together |
| --- | --- |
| Learn rules from interaction | [WorldCoder](https://arxiv.org/abs/2402.12275) revises a program as an agent explores. [GIF-MCTS](https://arxiv.org/abs/2405.15383) searches over candidate simulators using recorded transitions. |
| Build a world a robot can use | [Code2Worlds](https://aigeeksgroup.github.io/Code2Worlds/) builds a dynamic Blender scene. [Code2Worlds-2](https://aigeeksgroup.github.io/Code2Worlds-2/) compiles it for MuJoCo and uses contact, stability, and reachability checks. |
| Trace a game rule into the pixels | [Programmable World Model](https://arxiv.org/abs/2609.10540) projects persistent entity state into a video renderer. [BoxWorld](https://arxiv.org/abs/2610.36371) tests whether changing a precondition changes the visible outcome. |
| Compare modeling software with building it | [Meta CWM](https://arxiv.org/abs/2510.02387) learns from interpreter and container traces. [Agent World Model](https://arxiv.org/abs/2602.10090) builds runnable environments with tools and databases. |

**136 methods · 24 benchmarks and evaluation studies · 4 surveys**　|　Curated through 2026-12-09

## Browse the collection

- [Learning executable dynamics](#dynamics) (27)
- [Symbolic planning models](#symbolic) (14)
- [Physical simulation and system identification](#physics) (20)
- [Building interactive environments](#environments) (18)
- [Rendering interactive world state](#visual-rules) (15)
- [Video from executable scenes](#visual-scenes) (12)
- [Executable software environments](#software-programs) (8)
- [Predicting interfaces as code](#gui) (2)
- [Modeling program execution](#execution) (11)
- [Learned software environment simulators](#software) (9)
- [Benchmarks and evaluation studies](#benchmark) (24)
- [Surveys and perspectives](#survey) (4)

<a id="dynamics"></a>

## Learning executable dynamics

A program updates the environment after an action. Many of these methods discover the program by testing candidate rules against experience.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-11-26 | **[PlaySmith](https://arxiv.org/abs/2611.35702)**<br>From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model | Tracks objects across screenshots, fits an action-conditioned motion predictor, and rolls it forward to select controls in 2D browser games. |
| 2026-11-18 | **[ABSClaw](https://arxiv.org/abs/2611.24517)**<br>ABSClaw: From Invented Worlds to Reality-Grounded Social Simulation | Compiles a social simulation from a request by composing 26 state-transition operations. Census, survey, geospatial and network data ground the simulated population. |
| 2026-10-13 | **[Write Once, Plan Many](https://arxiv.org/abs/2610.19234)**<br>Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene | Builds a renderer and transition model from a domain description and one practice scene, testing simulated actions before reusing the resulting planner. |
| 2026-10-09 | **[RoleWorld](https://arxiv.org/abs/2610.13172)**<br>RoleWorld: Knowledge Transfer in World Modeling with Functional Role Abstractions | Learns transition rules over functional object roles. In a new game, the agent tests role assignments and estimates parameters while retaining those rules. |
| 2026-10-08 | **[Memento 3](https://arxiv.org/abs/2610.11794)**<br>Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks | Compiles revisable rulebooks into executable models and checks proposed changes by replaying previous game transitions before using them for planning. |
| 2026-09-30 | **[Kepler](https://arxiv.org/abs/2610.00834)**<br>Kepler: Auditable World Models for ARC-AGI-3<br>[Repository](https://github.com/Cveinnt/kepler) · [Project resources](https://kepler-harness.vercel.app/) | Checks candidate game models against past transitions and tests their predictions during ARC-AGI-3 play, with public traces for auditing each run. |
| 2026-09-30 | **[Schema](https://arxiv.org/abs/2609.39140)**<br>Schema: Discovering Unknown Environments via Agentic Program Induction<br>[Repository](https://github.com/guanning03/Schema) · [Project resources](https://schema-harness.github.io/) | Keeps game hypotheses as programs in a persistent workspace, checks them against interaction history, and compares each planned step with the actual outcome. |
| 2026-08-14 | **[Twin](https://arxiv.org/abs/2608.14490)**<br>Twin: Playing an Unknown Game with a Test-Time Digital Twin<br>[Repository](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3) · [Project resources](https://arc-agi-3-twin.vercel.app/) | Writes a game simulator during play, repairs it with mismatches from recorded transitions, and searches the simulator for actions that reach an inferred goal. |
| 2026-07-30 | **[Tycho](https://arxiv.org/abs/2607.28287)**<br>Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3<br>[Repository](https://github.com/NIMI-research/Tycho) | Constructs game-specific Moore-machine models from interaction and studies when to build, repair, or consult them during ARC-AGI-3 play. |
| 2026-07-28 | **[VisualPatchWorld](https://arxiv.org/abs/2607.25236)**<br>VisualPatchWorld: Code LLMs as Hypothesis Generators for Executable World Models<br>[Repository](https://github.com/HKBU-KnowComp/VisualPatchWorld) | Generates candidate dynamics programs, fits their constants to offline traces, and selects by multi-step error. Scene graphs connect the chosen program to visual control. |
| 2026-07-01 | **[OPINE-World](https://arxiv.org/abs/2607.01531)**<br>OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3<br>[Repository](https://github.com/david-courtis/opine-world) | Revises the object vocabulary, rules, and goals of a game together. Unresolved interactions guide which actions the agent tries next. |
| 2026-06-14 | **[Mind-Studio](https://arxiv.org/abs/2606.16070)**<br>Mind-Studio: Executable World Models with Lookahead Evaluation for Partially Observable Games | Synthesizes runnable Pygame-style models from selected Atari trajectories and screenshot-derived object information. Lookahead tests start the model and emulator from the same state. |
| 2026-05-29 | **[PatchWorld](https://arxiv.org/abs/2605.30880)**<br>PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments<br>[Repository](https://github.com/HKBU-KnowComp/PatchWorld) | Converts offline text-agent trajectories into Python programs that maintain belief state, then repairs prediction failures by replaying counterexamples. |
| 2026-05-23 | **[GameCWM distillation](https://arxiv.org/abs/2605.24375)**<br>Distilling Game Code World Model Generation into Lightweight Large Language Models | Trains a smaller language model to implement game rules in Python using supervised examples and rewards from structural and semantic execution checks. |
| 2026-05-16 | **[Alice](https://arxiv.org/abs/2605.16725)**<br>Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models<br>[Repository](https://github.com/ssw03270/BABAinWonderland_NeurIPS-26) · [Project resources](https://ssw03270.github.io/BABAinWonderland_NeurIPS-26_Page/) | Learns dynamics online in a puzzle game with misleading rule labels. A change that breaks an earlier prediction guides both model revision and exploration. |
| 2026-05-06 | **[Executable World Models for ARC-AGI-3](https://arxiv.org/abs/2605.05138)**<br>Executable World Models for ARC-AGI-3 in the Era of Coding Agents<br>[Repository](https://github.com/astroseger/arc-3-agents-baseline1/tree/main/papers/paper01/secure_baseline1) | A coding agent maintains a Python game model, replays observations to verify it, and simplifies the model before using it to plan. |
| 2026-01-26 | **[CASSANDRA](https://arxiv.org/abs/2601.18620)**<br>CASSANDRA: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling | Combines generated code for deterministic updates with a learned graphical model for stochastic variables in simulated businesses. |
| 2025-10-14 | **[OneLife](https://arxiv.org/abs/2510.12088)**<br>One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration<br>[Repository](https://github.com/codezakh/onelife) · [Project resources](https://onelife-worldmodel.github.io/) | Infers probabilistic rules with explicit preconditions and effects from one episode of unguided exploration in an object-based Crafter environment. |
| 2025-10-06 | **[Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542)** | Compiles written rules and trajectories into Python functions for legal moves, transitions, and termination. Tree search uses the simulator, with hidden-state inference for imperfect-information games. |
| 2025-08-15 | **[Finite Automata Extraction](https://arxiv.org/abs/2508.11836)**<br>Finite Automata Extraction: Low-data World Model Learning as Programs from Gameplay Video | Recovers executable game behavior from video using finite automata expressed in Retro Coder, a domain-specific language for sprite-based worlds. |
| 2025-05-16 | **[PoE-World](https://arxiv.org/abs/2505.10819)**<br>PoE-World: Compositional World Modeling with Products of Programmatic Experts<br>[Repository](https://github.com/topwasu/poe-world) · [Project resources](https://topwasu.github.io/poe-world) | Combines multiple programmatic predictors as a weighted product of experts to model stochastic object behavior and plan in Atari games. |
| 2024-11-24 | **[PIANIST](https://arxiv.org/abs/2411.15998)**<br>PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making | Generates executable functions for game transitions, legal actions, and players' information sets from written rules, then uses the partially observable model in Monte Carlo tree search. |
| 2024-05-24 | **[GIF-MCTS](https://arxiv.org/abs/2405.15383)**<br>Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search<br>[Repository](https://github.com/nicoladainese96/code-world-models) · [Project resources](https://sites.google.com/view/code-world-models/home) | Searches over generating, improving, and fixing Python simulators using execution feedback. Its CWMB benchmark pairs descriptions with trajectories from 18 RL environments. |
| 2024-02-19 | **[WorldCoder](https://arxiv.org/abs/2402.12275)**<br>WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment<br>[Repository](https://github.com/haotang1995/WorldCoder) · [Project resources](https://haotang1995.github.io/projects/worldcoder) | Writes a Python model from environment interactions and retains hypotheses that both explain experience and offer a planner a path to reward. |
| 2022 | **[AutumnSynth](https://riadas.github.io/files/autumn_popl_submission.pdf)**<br>Combining Functional and Automata Synthesis to Discover Causal Reactive Programs<br>[Repository](https://github.com/zenna/CausalDiscovery.jl) · [Project resources](https://riadas.github.io/files/autumn_working_draft.pdf) | Alternates between synthesizing a transition function and introducing latent state with automata so an Autumn program can reproduce observed interactions. |
| 2021-07-27 | **[EMPA](https://arxiv.org/abs/2107.12544)**<br>Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning<br>[Repository](https://github.com/tsividis/Theory-based-RL) | Infers probabilistic game-engine programs from interaction and simulates them to choose exploratory actions and plan in arcade-style worlds. |
| 2017 | **[Game Engine Learning from Video](https://www.ijcai.org/proceedings/2017/518)**<br>[Repository](https://github.com/mguzdial3/VideoGameEngineLearning) | Infers game-engine rules from Super Mario Bros. gameplay footage and uses the reconstructed engine to forecast frames and train a playing agent. |

<a id="symbolic"></a>

## Symbolic planning models

The model encodes action preconditions, effects, or observation rules in a form a planner can query.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-10-29 | **[Algebraic World Model](https://arxiv.org/abs/2610.40503)**<br>Algebraic World Model: From Exploration to Proofs<br>[Project resources](https://ephemeral6.github.io/awm-site/) | Tests Python hypotheses during exploration, then translates their typed game rules into Lean to prove reachability properties of the inferred model. |
| 2026-08-17 | **[PDDLCoder](https://arxiv.org/abs/2608.16637)**<br>PDDLCoder: Agentic PDDL Generation for LLM-Assisted Symbolic Planning | Iteratively writes and checks PDDL domains and problems from natural language. Its NL-pddlgym environments test whether the resulting plans can execute. |
| 2026-06-14 | **[PO-PDDL](https://arxiv.org/abs/2606.15654)**<br>PO-PDDL: Learning Symbolic POMDPs from Visual Demonstrations for Robot Planning Under Uncertainty | Infers latent state sequences from robot demonstrations and learns relational action and observation rules for planning under partial observability. |
| 2026-05-13 | **[Pinductor](https://arxiv.org/abs/2605.13740)**<br>Learning POMDP World Models from Observations with Language-Model Priors<br>[Repository](https://github.com/atomresearch/pinductor) | Proposes POMDP models from observation–action histories and refines them against a belief-based likelihood without needing demonstrations of hidden states. |
| 2026-02-11 | **[NeSyS](https://arxiv.org/abs/2602.10480)**<br>Neuro-Symbolic Synergy for World Modeling<br>[Repository](https://github.com/tianyi-lab/NeSyS) | Learns executable rules and a language-model predictor on each other's difficult transitions, then uses the rules to rerank candidate next states. |
| 2026-01-31 | **[TheoryCoder-2](https://arxiv.org/abs/2602.00929)**<br>Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents<br>[Repository](https://github.com/ZerghamAhmed/TheoryCoder) | Synthesizes reusable planning abstractions from interaction and couples them to low-level dynamics, allowing hierarchical planning across related tasks. |
| 2025-12-26 | **[Agent2World](https://arxiv.org/abs/2512.22336)**<br>Agent2World: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback<br>[Repository](https://github.com/DeepExperience/agent2world) · [Project resources](https://agent2world.github.io/) | A developer agent writes PDDL or simulator code. Adaptive tests and simulation check behavior and provide training examples for subsequent model generators. |
| 2025-05-04 | **[POMDP program induction](https://arxiv.org/abs/2505.02216)**<br>LLM-Guided Probabilistic Program Induction for POMDP Model Estimation | Tests candidate probabilistic programs for transitions, observations, rewards, and initial states against empirical data, then uses the learned components for planning. |
| 2025-04-22 | **[WALL-E 2.0](https://arxiv.org/abs/2504.15785)**<br>WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents<br>[Repository](https://github.com/elated-sawyer/WALL-E) | Extracts action rules and graph structure from exploration, encodes them as executable constraints on a language-model predictor, and uses the combined model for lookahead. |
| 2025-03-26 | **[TheoryCoder](https://arxiv.org/abs/2503.20124)**<br>Synthesizing world models for bilevel planning | Grounds supplied high-level actions in a low-level Python transition model learned from observations so a bilevel planner can search grid games. |
| 2025-02-07 | **[Test-time scaling for PDDL](https://arxiv.org/abs/2502.04728)**<br>Generating Symbolic World Models via Test-time Scaling of Large Language Models | Samples several PDDL domain descriptions, selects a candidate, and refines it with verbalized feedback before running a classical planner. |
| 2024-05-07 | **[NL2Plan](https://arxiv.org/abs/2405.04215)**<br>NL2Plan: Robust LLM-Driven Planning from Minimal Text Descriptions<br>[Repository](https://github.com/mrlab-ai/NL2Plan) | Incrementally extracts domain information from a short request, constructs PDDL domain and problem files, and passes the resulting action model to a classical planner. |
| 2023-05-24 | **[LLM domain models for planning](https://arxiv.org/abs/2305.14909)**<br>Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning<br>[Repository](https://github.com/GuanSuns/LLMs-World-Models-for-Planning) · [Project resources](https://guansuns.github.io/pages/llm-dm/) | Builds PDDL action models from language, incorporates validator or human corrections, and gives the resulting domains to a classical planner. |
| 2005 | **[Noisy deictic rules](https://people.csail.mit.edu/lpk/papers/2005/zpk-aaai05.pdf)**<br>Learning Planning Rules in Noisy Stochastic Worlds | Learns relational action rules and derived predicates from transitions in a simulated blocks world, then uses the rules to plan under stochastic outcomes. |

<a id="physics"></a>

## Physical simulation and system identification

These papers build or infer executable physical dynamics. The representations range from sparse equations fitted to measurements to simulators reconstructed from video.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-12-07 | **[AutoSim](https://arxiv.org/abs/2612.11280)**<br>Programmatic Discovery of Physical Dynamics<br>[Repository](https://github.com/SakanaAI/AutoSim) | Fits measured trajectories by having coding agents write, run, and revise the entire simulation program, including its numerical solver. |
| 2026-12-05 | **[Harness4D](https://arxiv.org/abs/2612.08678)**<br>Harness4D: Closed-Loop 4D Perception, Physical Verification, and Interaction-Specific Refinement for Agentic Monocular Real2Sim | Reconstructs multi-object interactions from monocular video as Blender scenes, checking collisions and containment and rolling back failed repairs. |
| 2026-11-30 | **[Code2RSI](https://arxiv.org/abs/2611.40749)**<br>Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models<br>[Project resources](https://aigeeksgroup.github.io/Code2RSI/) | Repairs individual real-to-sim programs from execution feedback and saves successful changes to the tools and instructions used on later scenes. |
| 2026-11-24 | **[CodeWAM](https://arxiv.org/abs/2611.32483)**<br>CodeWAM: A Code World Action Model for End-to-End Autonomous Driving | Executes ego-vehicle dynamics for candidate driving plans and combines the resulting motion with learned visual predictions to select a plan. |
| 2026-10-26 | **[PhysEvolve](https://arxiv.org/abs/2610.34921)**<br>PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds<br>[Repository](https://github.com/yelonhu/PhysEvolve) · [Project resources](https://yelonhu.github.io/physevolve-page/) | Generates executable scenes and uses a deterministic simulator to compare the original trajectory with one obtained after removing a body, producing verified training questions. |
| 2026-10-22 | **[WorldMirror](https://arxiv.org/abs/2610.31834)**<br>WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations<br>[Project resources](https://worldmirror-page.github.io/) | Decomposes robot demonstration videos into background, support geometry, and interactive assets, then revises the assembled world program using verification feedback. |
| 2026-10-20 | **[NeoWorld-3](https://arxiv.org/abs/2610.27690)**<br>NeoWorld-3: From Pixels to Code-Defined Physical Worlds<br>[Project resources](https://neoworldproject.github.io/Studio/) | Represents a scene as a hierarchy of geometry programs and fits object poses and parameters with geometric repair and simulator checks. |
| 2026-10-13 | **[Code2Worlds-2](https://arxiv.org/abs/2610.17651)**<br>Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation<br>[Repository](https://github.com/AIGeeksGroup/Code2Worlds-2) · [Project resources](https://aigeeksgroup.github.io/Code2Worlds-2/) | Compiles generated scenes to MuJoCo MJCF and revises rigid and articulated interactions using contacts, stability, joint limits, and robot reachability. |
| 2026-09-29 | **[Text2Sim](https://arxiv.org/abs/2609.36593)**<br>Text2Sim: Agentic Physics-Based Simulation Generation with Distilled Expertise<br>[Project resources](https://simulation-intelligence.github.io/Text2Sim/) | Writes Genesis simulations from text and uses a critic and reusable debugging instructions to repair rigid, articulated, deformable, or cloth scenes. |
| 2026-09-27 | **[WorldAgent](https://arxiv.org/abs/2609.33208)**<br>WorldAgent: Verification-Guided Agentic Physical World Construction<br>[Project resources](https://wclw1021.github.io/WorldAgent_Web/) | Expands a prompt into an editable world specification and checks geometry and simulated states after each construction step to guide revisions. |
| 2026-08-27 | **[Code as Worlds](https://arxiv.org/abs/2608.27549)**<br>Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning<br>[Repository](https://github.com/MirroS-Lab/Code-as-World) · [Project resources](https://mirros-lab.github.io/code-as-world/) | Proposes executable physical models from video or text, renders and verifies them, and uses accepted programs to train quantitative physical reasoning. |
| 2026-08-25 | **[NeoWorld-Pro](https://arxiv.org/abs/2608.24212)**<br>NeoWorld-Pro: Programming Interactive Scenes from Monocular Images for Embodied Simulation<br>[Repository](https://github.com/NeoWorldProject/NeoWorld-Pro) · [Project resources](https://neoworldproject.github.io/neoworld-pro-website/) | Turns a single image into programs for geometry, articulation, and physical properties, then simulates the assembly to correct contacts and spatial relations. |
| 2026-08-05 | **[PhysMind](https://arxiv.org/abs/2608.04575)**<br>PhysMind: From Video to Executable Worlds for Training-Free Physical Reasoning<br>[Repository](https://github.com/PIER-Lab/PhysMind) · [Project resources](https://physmind.github.io/) | Tracks object poses in video, fits continuous-time analytic dynamics, and reuses the resulting executable world to answer predictive and counterfactual questions. |
| 2026-05-14 | **[ChronoAgentic](https://arxiv.org/abs/2605.14398)**<br>ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction<br>[Project resources](https://uwsbel.github.io/chrono-agentic-website/) | Writes a PyChrono simulation from a scene plan and uses both rendered rollouts and numerical trajectory checks to repair the program. |
| 2026-02-12 | **[Perceptual self-reflection](https://arxiv.org/abs/2602.12311)**<br>Perceptual Self-Reflection in Agentic Physics Simulation Code Generation | Translates natural-language phenomena into simulation code and has a vision-language model evaluate rendered animation frames to identify physical errors. |
| 2026 | **[Plumb](https://yubel426.github.io/Plumb)**<br>Plumb: An Agent Harness for Inverse Physics of Dynamic Scenes<br>[Repository](https://github.com/Inception3D/Plumb) | Fits a MuJoCo scene, its initial state, and physical parameters to video. Estimated depth and camera poses help constrain a coding agent’s reconstruction. |
| 2024-11-12 | **[LLMPhy](https://arxiv.org/abs/2411.08027)**<br>LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines<br>[Repository](https://github.com/merlresearch/llmphy) · [Project resources](https://www.merl.com/research/downloads/LLMPhy) | Runs scene programs proposed by a language model and uses reconstruction error to fit discrete object layouts and continuous physical parameters separately. |
| 2024-10-31 | **[HDTwinGen](https://arxiv.org/abs/2410.23691)**<br>Automatically Learning Hybrid Digital Twins of Dynamical Systems<br>[Repository](https://github.com/samholt/HDTwinGen) | Evolves hybrid dynamical models that combine mechanistic equations and neural terms, fitting each candidate's parameters before revising its structure. |
| 2024-04-29 | **[LLM-SR](https://arxiv.org/abs/2404.18400)**<br>LLM-SR: Scientific Equation Discovery via Programming with Large Language Models<br>[Repository](https://github.com/deep-symbolic-mathematics/LLM-SR) | Searches over equation programs proposed by a language model and fits their parameters to observations, including trajectories of nonlinear oscillators. |
| 2015-09-11 | **[SINDy](https://arxiv.org/abs/1509.03580)**<br>Discovering governing equations from data: Sparse identification of nonlinear dynamical systems | A precursor to program search. Sparse regression selects terms from a function library to recover a differential equation that can be integrated forward in time. |

<a id="environments"></a>

## Building interactive environments

These systems create or reconstruct scenes, tasks, or playable worlds. In many cases a host engine supplies the dynamics and the generated artifact specifies what can interact.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-11-26 | **[VideoCoS](https://arxiv.org/abs/2611.35375)**<br>VideoCoS: When Do Executable World States Help Video Reasoning and Generation?<br>[Project resources](https://videocos.github.io/) | Reconstructs a video as a reusable Blender scene. A second agent queries its geometry or edits and simulates it for viewpoint, object-placement and planning tasks. |
| 2026-10-04 | **[Code2Games](https://arxiv.org/abs/2610.05033)**<br>Code2Games: Enabling Coding Agents for Gaming World Generation<br>[Repository](https://github.com/AIGeeksGroup/Code2Games) · [Project resources](https://aigeeksgroup.github.io/Code2Games/) | Binds game objectives and logic to Blender scene entities, then builds a playable Unreal Engine project using compiler errors and playtest feedback. |
| 2026-07-07 | **[World-Time Compute](https://arxiv.org/abs/2609.09163)**<br>World-Time Compute with Verified Code World Models<br>[Repository](https://github.com/quome-cloud/openworld) | Executes verified symbolic programs to generate labeled trajectories and tests whether training on those trajectories transfers to other program-defined worlds. |
| 2026-07-02 | **[SimWorlds](https://arxiv.org/abs/2607.01766)**<br>SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation<br>[Project resources](https://dynsimworlds.github.io/) | Builds dynamic Blender scenes in stages and inspects engine state to detect mechanism and motion failures missed in the rendered view. |
| 2026-05-10 | **[SimWorld Studio](https://arxiv.org/abs/2605.09423)**<br>SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning<br>[Project resources](https://simworld.org/simworld-studio/) | Writes and runs Unreal Engine code from text or images, repairs worlds from compilation and physics feedback, and exports tasks through a Gym-style interface. |
| 2026-04-20 | **[OpenGame](https://arxiv.org/abs/2604.18394)**<br>OpenGame: Open Agentic Coding for Games<br>[Repository](https://github.com/silentlamp/opengame) | Builds playable web games using a game-specific coding model and reusable project templates and debugging procedures learned from previous builds. |
| 2026-02-12 | **[Code2Worlds](https://arxiv.org/abs/2602.11757)**<br>Code2Worlds: Empowering Coding LLMs for 4D World Generation<br>[Repository](https://github.com/AIGeeksGroup/Code2Worlds) · [Project resources](https://aigeeksgroup.github.io/Code2Worlds/) | Generates objects and the surrounding scene in separate streams, scripts their motion, and revises the simulation code after inspecting rendered dynamics. |
| 2026-01-16 | **[VIGA](https://arxiv.org/abs/2601.11109)**<br>Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning<br>[Repository](https://github.com/Fugtemypt123/VIGA) · [Project resources](https://fugtemypt123.github.io/VIGA-website/) | Alternates Blender program edits with visual inspection to reconstruct editable scenes, including demonstrations of 4D physical interactions. |
| 2025-06-06 | **[ScriptDoctor](https://arxiv.org/abs/2506.06524)**<br>ScriptDoctor: Automatic Generation of PuzzleScript Games via Large Language Models and Tree Search | Generates PuzzleScript grid games, repairs syntax using compiler feedback, and uses tree-search agents to playtest the resulting rules and levels. |
| 2025-02-14 | **[Video2Policy](https://arxiv.org/abs/2502.09886)**<br>Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos<br>[Project resources](https://yewr.github.io/video2policy/) | Reconstructs manipulation tasks from human videos and iterates on LLM-written reward functions to train policies in the reconstructed simulation. |
| 2024-10-04 | **[GenSim2](https://arxiv.org/abs/2410.03645)**<br>GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs<br>[Repository](https://github.com/GenSim2/GenSim2) · [Project resources](https://gensim2.github.io/) | Uses multimodal coding models to construct long-horizon simulation tasks with articulated objects and generates demonstrations using planning and reinforcement learning. |
| 2024-10-02 | **[DreamGarden](https://arxiv.org/abs/2410.01791)**<br>DreamGarden: A Designer Assistant for Growing Games from a Single Prompt<br>[Project resources](https://www.microsoft.com/en-us/research/publication/dreamgarden-a-designer-assistant-for-growing-games-from-a-single-prompt/) | Breaks a design prompt into a hierarchy of Unreal Engine development tasks and lets the designer revise the plan as game code and assets are produced. |
| 2024-09-26 | **[FactorSim](https://arxiv.org/abs/2409.17652)**<br>FactorSim: Generative Simulation via Factorized Representation<br>[Repository](https://github.com/sunfanyunn/FactorSim) · [Project resources](https://ai.stanford.edu/~sunfanyun/factorsim/) | Builds game simulation code from a written specification, factoring the POMDP into components so each generation step works with relevant state variables. |
| 2024-07-12 | **[GAVEL](https://arxiv.org/abs/2407.09388)**<br>GAVEL: Generating Games Via Evolution and Language Models<br>[Repository](https://github.com/gdrtodd/gavel) | Mutates and recombines executable board-game rules in the Ludii language using a language model and evolutionary search. |
| 2024-04-11 | **[Game Generation via LLMs](https://arxiv.org/abs/2404.08706)**<br>Game Generation via Large Language Models | Generates a game's transition rules and level layout together using the Video Game Description Language. |
| 2023-11-02 | **[RoboGen](https://arxiv.org/abs/2311.01455)**<br>RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation<br>[Repository](https://github.com/Genesis-Embodied-AI/RoboGen) · [Project resources](https://robogen-ai.github.io/) | Proposes robot tasks, generates object layouts and training supervision, and learns skills by running the assembled scenes in a supplied simulator. |
| 2023-10-27 | **[Gen2Sim](https://arxiv.org/abs/2310.18308)**<br>Gen2Sim: Scaling up Robot Learning in Simulation with Generative Models<br>[Repository](https://github.com/pushkalkatara/Gen2Sim) · [Project resources](https://gen2sim.github.io/) | Combines generated assets and estimated physical parameters with URDF descriptions, then writes Python rewards for temporally decomposed manipulation tasks. |
| 2023-10-02 | **[GenSim](https://arxiv.org/abs/2310.01361)**<br>GenSim: Generating Robotic Simulation Tasks via Large Language Models<br>[Repository](https://github.com/liruiw/GenSim) | Writes manipulation task programs that place objects and specify goals, then uses generated tasks to collect demonstrations and build curricula. |

<a id="visual-rules"></a>

## Rendering interactive world state

An engine or rule program owns the shared state. A learned renderer turns updates into observations for one or more users.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-12-02 | **[CS:WM](https://arxiv.org/abs/2612.08155)**<br>CS:WM: A Coactive Code World Model for Multi-Agent Environments | A Rust engine resolves all players' actions in one shared state. A neural renderer can then generate a first-person view for any player, including after an off-screen event. |
| 2026-11-23 | **[CineAct](https://arxiv.org/abs/2611.30613)**<br>CineAct: Interaction-State Agents for Playable, Branching Film Generation | Tracks a branching film in a scene graph, verifies the target state and endpoint image for a chosen action, and generates the clip connecting successive endpoints. |
| 2026-11-20 | **[Zing-1.0](https://arxiv.org/abs/2611.27336)**<br>Zing-1.0: A Playable World System Built on Controllable Rendering<br>[Project resources](https://zing.loopit.me/) | WorldKit supplies character, camera and control components for coding agents. A running engine updates the world after each input and sends proxies to a streaming renderer. |
| 2026-11-18 | **[WorldRuler](https://arxiv.org/abs/2611.24869)**<br>WorldRuler: Interactive World Modeling under Configurable Rules<br>[Project resources](https://alaya-lab.github.io/WorldRuler/) | Stores rules, dependencies and object states in an executable graph. Saving the graph preserves a session, while binding its entities to visible objects grounds rule effects. |
| 2026-11-17 | **[Invoker-Render / CWM 2.0](https://arxiv.org/abs/2611.22925)**<br>Code World Model 2.0: Towards Infinite Controllable Video Generation<br>[Repository](https://github.com/inclusionAI/CodeWorldModel) · [Project resources](https://www.inclusion-ai.org/CodeWorldModel/) | Accepts coarse or articulated proxies from an upstream engine. A bidirectional renderer handles clip creation, and a distilled causal renderer serves streaming interaction. |
| 2026-11-11 | **[CoCode-World](https://arxiv.org/abs/2611.15602)**<br>CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models<br>[Repository](https://github.com/IApple233/CoCode-World) · [Project resources](https://iapple233.github.io/CCW/) | Renders both players' views from a shared programmable 3D scene, pairing the proxy views during video synthesis to keep identities consistent under occlusion. |
| 2026-10-26 | **[BoxWorld](https://arxiv.org/abs/2610.36371)**<br>BoxWorld: Let World Engines Control and Video Generators Render<br>[Project resources](https://boxworld-web.github.io) | An agent writes a game engine from user rules. The engine sends object boxes, persistent attributes and changing statuses to a streaming video renderer. |
| 2026-10-20 | **[Matrix-Game 4.0](https://arxiv.org/abs/2610.27999)**<br>Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds<br>[Repository](https://github.com/SkyworkAI/Matrix-Game) · [Project resources](https://matrix-game-v4-0.github.io/page/) | A coding agent implements player requests in game code. The engine resolves interactions, and a causal video model renders low-poly frames using scene captions and visual references. |
| 2026-10-19 | **[Stateful Harness](https://arxiv.org/abs/2610.26811)**<br>State World Models: Execute the Rules, Generate the Pixels<br>[Repository](https://github.com/Zhangyr2022/StateWorldModel) | Resolves a player's move using hidden state and explicit rules, sends the event and a 3D preview to a video model, then reads back the clip for the next turn. |
| 2026-10-15 | **[Mallea](https://arxiv.org/abs/2610.21283)**<br>Mallea: Building, Steering, and Memorizing Worlds with Coding Agent<br>[Repository](https://github.com/lxycopper/Mallea) · [Project resources](https://lxycopper.github.io/Mallea) | A coding agent plans object properties and interaction rules together. Editable object state drives the scene, and a texture memory preserves appearance across views. |
| 2026-10-08 | **[AgentGarten](https://arxiv.org/abs/2610.12374)**<br>AgentGarten: Code Worlds for Evolving Agents<br>[Repository](https://github.com/MirroS-Lab/AgentGarten) · [Project resources](https://mirros-lab.github.io/agent-garten) | Connects game engines and simulators to a shared neural renderer. Agents interact through the generated observations and pass on what they learn as playbooks. |
| 2026-09-22 | **[CoDeR](https://arxiv.org/abs/2609.26458)**<br>Code Plans, Diffusion Renders: Open-Ended Generative World Modeling<br>[Project resources](https://becauseimbatman0.github.io/CoDeR) | Agents translate a world description into rules and modular Three.js code. A diffusion renderer depicts the running world and reuses appearance attached to its surfaces. |
| 2026-09-09 | **[Programmable World Model](https://arxiv.org/abs/2609.10540)**<br>[Repository](https://github.com/AlayaLab/pwm) · [Project resources](https://alaya-lab.github.io/pwm) | A program updates entities, including those off screen. The renderer receives projected 3D boxes encoding their identity, state, and direction. |
| 2026-08-27 | **[Magpie](https://arxiv.org/abs/2608.27168)**<br>Magpie: Real-Time World Renderer for Interactive Games<br>[Project resources](https://zhanxy.xyz/Magpie-website) | Designers author gameplay in an engine. A separate render server turns its simplified frames into the player's view while the engine handles actions and rules. |
| 2026-08-26 | **[CWM (Coding Agent as World Brain)](https://arxiv.org/abs/2608.25927)**<br>Code World Model: Coding Agent as World Brain<br>[Repository](https://github.com/buaacyw/code-world-model) · [Project resources](https://buaacyw.github.io/cwm/) | A coding agent maintains persistent world state and updates it after events. Per-frame spatial constraints become a proxy video that guides the renderer. |

<a id="visual-scenes"></a>

## Video from executable scenes

A scene or simulation program specifies geometry, trajectories, or timed events. Follow its output into the video model to see what the program actually controls.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-12-07 | **[ST-CWM](https://arxiv.org/abs/2612.10326)**<br>From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model | Uses the same spatial and temporal task rules to select robot controls, condition a video generator, and check that visible events occur at the required time. |
| 2026-12-01 | **[FastCWM](https://arxiv.org/abs/2612.01144)**<br>FastCWM: Streaming Code World Models That Learn from Their Own Renders | Generates short patches to a 3D scene program in sync with video chunks. Cached state lets edits branch mid-rollout, and render feedback identifies patches to repair during training. |
| 2026-11-30 | **[NavCWM](https://arxiv.org/abs/2611.41729)**<br>Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering<br>[Repository](https://github.com/chenhongjin811/NavCWM-Code) · [Project resources](https://chenhongjin811.github.io/NavCWM/) | Builds separate visual and collision layers of a scene from partial first-person views. A planner checks reachability before rendering the predicted route. |
| 2026-11-27 | **[Mundo](https://arxiv.org/abs/2611.37932)**<br>Mundo: Towards Customizable World Models<br>[Repository](https://github.com/Luo-Yihang/Mundo) · [Project resources](https://mundo-world-model.github.io/) | Fits an editable scene program to context images. Changing forces or physical properties changes the simulated contacts and motion used to condition video generation. |
| 2026-11-27 | **[VideoRSI](https://arxiv.org/abs/2611.38151)**<br>VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation<br>[Repository](https://github.com/Steller-Chen/VideoRSI-code) · [Project resources](https://steller-chen.github.io/VideoRSI/) | Executes a director agent's scene programs to inspect object and camera trajectories. A 4D verifier filters training examples and checks revisions to the agent workflow. |
| 2026-11-19 | **[Coda-DaVinci](https://arxiv.org/abs/2611.26595)**<br>Coda-DaVinci: Reimagining Video Generation with Code2Video<br>[Repository](https://github.com/FrankYang-17/Coda) · [Project resources](https://coda-davinci.github.io/) | Selects direct or proxy-guided video generation by task. In the proxy branch, agents choose object detail, add simulation where useful, and inspect renders to repair the scene. |
| 2026-11-13 | **[TelePhysica](https://arxiv.org/abs/2611.18078)**<br>TelePhysica: Agentic Reconstruction of Physically Interactive Scenes<br>[Project resources](https://interactive4d.vercel.app/) | Builds a physical scene from a photograph, checks silhouettes and stability under gravity, then uses simulated rigid, articulated, or deformable motion to guide video synthesis. |
| 2026-11-06 | **[Video-Coder](https://arxiv.org/abs/2611.09894)**<br>Video-Coder: Reinforcing Agentic Coding for Video Generation<br>[Repository](https://github.com/CYWang735/Video-Coder) · [Project resources](https://cywang735.github.io/Video-Coder/) | Trains a coding agent to program dynamic 3D scenes. Both successful execution and the quality of the resulting video provide reinforcement-learning rewards. |
| 2026-07-29 | **[VideoCoCo](https://arxiv.org/abs/2607.27380)**<br>VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System | A coding agent scripts the scene and its evolution in Blender. A video editor translates the simulated draft into photorealistic frames. |
| 2026 | **[Code Video Model](https://code-video-model.github.io/tech_report.pdf)**<br>[Repository](https://github.com/code-video-model/CodeVideoModel) · [Project resources](https://code-video-model.github.io/) | Writes a scene program for geometry, motion, and camera placement. It conditions the early denoising steps on rendered previews, then uses a reference image to retain appearance. |
| 2024-09-27 | **[PhysGen](https://arxiv.org/abs/2409.18964)**<br>PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation<br>[Repository](https://github.com/stevenlsw/physgen) · [Project resources](https://stevenlsw.github.io/physgen/) | Estimates physical parameters from one image, simulates rigid bodies under a specified force or torque, then refines the rendered motion with video diffusion. |
| 2023-11-21 | **[GPT4Motion](https://arxiv.org/abs/2311.12631)**<br>GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning<br>[Repository](https://github.com/jiaxilv/GPT4Motion) | GPT-4 writes a Blender script for a physical event such as falling cloth. Diffusion uses the simulated motion to generate the final video. |

<a id="software-programs"></a>

## Executable software environments

Application state and tool behavior live in a runnable environment. Agents can issue new actions and revisit the resulting state.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-10-27 | **[SynthAPI](https://arxiv.org/abs/2610.37648)**<br>Scaling Laws for Tool-Use Agents via Controllable Environment Synthesis | Generates Python tool implementations, database schemas and executable task checks, then varies their diversity to measure generalization. |
| 2026-10-22 | **[Trace2World](https://arxiv.org/abs/2610.30792)**<br>Trace2World: Reconstructing App Worlds from Real Interaction Traces for Scalable GUI Agent Training<br>[Repository](https://github.com/Tongyi-MAI/trace2app) | Reconciles observed app workflows into a shared behavior model, compiles a runnable environment and checks it by replaying the source workflows. |
| 2026-10-19 | **[WildAWM](https://arxiv.org/abs/2610.26828)**<br>Agent World Model in the Wild: Computer-Use Agent Environment Synthesis<br>[Repository](https://github.com/MSR-Orchard/WildAWM) | Synthesizes executable environments whose graphical interface, tool server and command line expose a shared state to computer-use agents. |
| 2026-10-12 | **[Davinci-Tool](https://arxiv.org/abs/2610.16867)**<br>Davinci-Tool: Scaling Agentic Tool-Use Supervision with Verifiable Executable Environments<br>[Repository](https://github.com/MassLab-SII/Davinci-Tool) | Its environment-synthesis pipeline generates tool implementations, restorable states and executable verifiers to compare alternative action sequences. |
| 2026-04-20 | **[Agent-World (RUC)](https://arxiv.org/abs/2604.18292)**<br>Agent-World: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence<br>[Repository](https://github.com/RUC-NLPIR/Agent-World) | Constructs executable tool interfaces and databases around service themes, then uses tool dependencies to synthesize verifiable agent tasks. |
| 2026-02-10 | **[Agent World Model (AWM)](https://arxiv.org/abs/2602.10090)**<br>Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning<br>[Repository](https://github.com/Snowflake-Labs/agent-world-model) | Synthesizes SQL-backed environments, callable tools and task verifiers so agents can change persistent state through an MCP interface. |
| 2026-01-09 | **[EnvScaler](https://arxiv.org/abs/2601.05808)**<br>EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis<br>[Repository](https://github.com/RUC-NLPIR/EnvScaler) | Generates Python classes from state schemas and business rules, checks tool-driven state changes, and builds scenarios with rule-based validators. |
| 2025-12-29 | **[Web World Models](https://arxiv.org/abs/2512.23676)**<br>[Repository](https://github.com/Princeton-AI2-Lab/Web-World-Models) · [Project resources](https://princeton-ai2-lab.github.io/Web-World-Models/) | Implements persistent state and transition rules in web code and uses a language model to produce content conditioned on that state. |

<a id="gui"></a>

## Predicting interfaces as code

The prediction is a renderable description of the next screen. These works evaluate what the user would see after a particular action.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-02-10 | **[Code2World](https://arxiv.org/abs/2602.09856)**<br>Code2World: A GUI World Model via Renderable Code Generation<br>[Repository](https://github.com/AMAP-ML/Code2World) · [Project resources](https://amap-ml.github.io/Code2World/) | Generates renderable code for the screen after a mobile action and uses visual feedback from rendering to refine its predictions. |
| 2026-02-02 | **[gWorld](https://arxiv.org/abs/2602.01576)**<br>Generative Visual Code Mobile World Models<br>[Repository](https://github.com/trillion-labs/gWorld) · [Project resources](https://trillionlabs-gworld.github.io/) | Predicts a mobile action’s next screen as executable web code and renders it to pixels for evaluation against the observed screen. |

<a id="execution"></a>

## Modeling program execution

Here the program itself is the environment being modeled. These papers predict outputs, track interpreter states, or use observed traces to train a reasoner.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-03-11 | **[ExecVerify](https://arxiv.org/abs/2603.11226)**<br>ExecVerify: White-Box RL with Verifiable Stepwise Rewards for Code Execution Reasoning<br>[Repository](https://github.com/tlx000000001/ExecVerify) | Rewards a model for predicting interpreter-verified next statements, variable values and final outputs on generated Python tasks. |
| 2026-03-11 | **[Self-execution simulation](https://arxiv.org/abs/2604.03253)**<br>Self-Execution Simulation Improves Coding Models | Trains on natural-language traces grounded in real execution, then uses simulated tests to rank candidate programs and revise solutions. |
| 2025-09-30 | **[Meta CWM](https://arxiv.org/abs/2510.02387)**<br>CWM: An Open-Weights LLM for Research on Code Generation with World Models<br>[Repository](https://github.com/facebookresearch/cwm) | Mid-trains a language model on Python interpreter traces and agent–container interactions so it can roll out program states and reason about commands. |
| 2025-02-11 | **[CodeI/O](https://arxiv.org/abs/2502.07316)**<br>CodeI/O: Condensing Reasoning Patterns via Code Input-Output Prediction<br>[Repository](https://github.com/hkust-nlp/CodeIO) · [Project resources](https://codei-o.github.io/) | Executes Python functions to construct paired tasks in which a model explains and predicts an output or a compatible input. |
| 2025-02-10 | **[Dynamic execution scratchpads](https://arxiv.org/abs/2503.05703)**<br>What I cannot execute, I do not understand: Training and Evaluating LLMs on Program Execution Traces | Compares line- and instruction-level Python traces and tests whether overwriting a compact working state supports longer simulated executions. |
| 2024-04-23 | **[NExT](https://arxiv.org/abs/2404.14662)**<br>NExT: Teaching Large Language Models to Reason about Code Execution | Self-training uses observed line-level variable states to generate explanations and candidate program repairs, retaining fixes that pass tests. |
| 2023-02-05 | **[LExecutor](https://arxiv.org/abs/2302.02343)**<br>LExecutor: Learning-Guided Execution<br>[Repository](https://github.com/michaelpradel/LExecutor) | A neural model predicts missing values and injects them into a running Python interpreter so an incomplete snippet can continue executing. |
| 2023 | **[CodeExecutor](https://aclanthology.org/2023.findings-acl.308)**<br>Code Execution with Pre-trained Language Models<br>[Repository](https://github.com/microsoft/CodeBERT/tree/master/CodeExecutor) | A transformer learns executed line order and intermediate variable values from Python traces with a curriculum of increasing difficulty. |
| 2021-11-30 | **[Execution scratchpads](https://arxiv.org/abs/2112.00114)**<br>Show Your Work: Scratchpads for Intermediate Computation with Language Models | A transformer emits a scratchpad of intermediate program states before predicting the result of execution. |
| 2020 | **[IPA-GNN](https://proceedings.nips.cc/paper_files/paper/2020/hash/62326dc7c4f7b849d6f013ba46489d6c-Abstract.html)**<br>Learning to Execute Programs with Instruction Pointer Attention Graph Neural Networks<br>[Repository](https://github.com/google-research/google-research/tree/master/ipagnn) | A learned instruction pointer routes recurrent states along a program’s control-flow graph to predict the result of execution. |
| 2014-10-17 | **[Learning to Execute](https://arxiv.org/abs/1410.4615)** | A curriculum trains an LSTM to map character-level programs in a restricted language to their output. |

<a id="software"></a>

## Learned software environment simulators

A learned or prompted model stands in for a browser, terminal, or API and predicts the observation or feedback an action would return.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-10-05 | **[Trace2Env](https://arxiv.org/abs/2610.06100)**<br>From Traces to Agentic Worlds: Agentic Language World Models for Interactive Environment Simulation<br>[Repository](https://github.com/ruyue0001/trace2env) | Distills interaction traces into an indexed description of environment behavior. A world-model agent consults it to predict observations and maintain episode state. |
| 2026-06-23 | **[Qwen-AgentWorld](https://arxiv.org/abs/2606.24597)**<br>Qwen-AgentWorld: Language World Models for General Agents<br>[Project resources](https://github.com/QwenLM/Qwen-AgentWorld) | Predicts action-conditioned observations across terminals, software repositories, tools and other interfaces from real agent trajectories. |
| 2026-02-22 | **[Gecko](https://arxiv.org/abs/2602.19218)**<br>Gecko: A Simulation Environment with Stateful Feedback for Refining Agent Tool Calls<br>[Repository](https://github.com/camel-ai/gecko) · [Project resources](https://camel-ai.github.io/gecko/) | Simulates calls from tool definitions, tracks task state, and lets an agent revise a sequence of calls before executing it with real tools. |
| 2026-02-16 | **[WebWorld (Qwen)](https://arxiv.org/abs/2602.14721)**<br>WebWorld: A Large-Scale World Model for Web Agent Training<br>[Repository](https://github.com/QwenLM/WebWorld) | Learns from browser trajectories to predict the next observation in formats including HTML and accessibility trees, enabling simulated web-agent training. |
| 2026-02-03 | **[SWE-World](https://arxiv.org/abs/2602.03419)**<br>SWE-World: Building Software Engineering Agents in Docker-Free Environments<br>[Repository](https://github.com/RUCAIBox/SWE-World) | Combines a file sandbox with two learned surrogates, one for command observations and another for test reports and task reward. |
| 2025-12-04 | **[GTM](https://arxiv.org/abs/2512.04535)**<br>GTM: Simulating the World of Tools for AI Agents | Trains a generalist tool-response model on synthetic contexts so one checkpoint can emulate many API calls during agent training. |
| 2024-11-10 | **[WebDreamer](https://arxiv.org/abs/2411.06559)**<br>Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents<br>[Repository](https://github.com/OSU-NLP-Group/WebDreamer) | Simulates candidate browser actions in natural language and scores their predicted outcomes before acting on the live page. |
| 2024-10-17 | **[WMA](https://arxiv.org/abs/2410.13232)**<br>Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation<br>[Repository](https://github.com/kyle8581/WMA-Agents) | Trains a world model to describe the changes a browser action would cause and uses those predictions to choose the next action. |
| 2023-09-25 | **[ToolEmu](https://arxiv.org/abs/2309.15817)**<br>Identifying the Risks of LM Agents with an LM-Emulated Sandbox<br>[Repository](https://github.com/ryoungj/ToolEmu) | A prompted language model emulates API responses from tool specifications and interaction history so researchers can evaluate the effects of agent choices. |

<a id="benchmark"></a>

## Benchmarks and evaluation studies

Each entry identifies what is actually tested. Benchmarks introduced alongside a method can also be found in that method’s row.

### Rules and planning

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-07-15 | **[Play-adequacy evaluation](https://arxiv.org/abs/2607.14169)**<br>When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models<br>[Repository](https://github.com/JaviMaligno/code-world-models) | Compares fitted game simulators during actual play and on sampled transitions, showing how omitted, infrequent rules can alter a search planner's decisions. |
| 2025-10-22 | **[WorldTest / AutumnBench](https://arxiv.org/abs/2510.19788)**<br>Benchmarking World-Model Learning with Environment-Level Queries<br>[Project resources](https://archanarw.github.io/projects/autumnbench.html) | Uses 43 interactive grid worlds to ask environment-level questions about reachability and interventions after exploration, going beyond single-transition prediction. |
| 2025-02-18 | **[Text2World](https://arxiv.org/abs/2502.13092)**<br>Text2World: Benchmarking Large Language Models for Symbolic World Model Generation<br>[Repository](https://github.com/Aaron617/text2world) · [Project resources](https://text-to-world.github.io/) | Evaluates PDDL models generated from text across hundreds of domains, using multiple execution-based checks on the generated planning models. |

### Physical simulation

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-11-11 | **[VibePrevisBench](https://arxiv.org/abs/2611.15789)**<br>VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender<br>[Repository](https://github.com/vibeprevisbench/vibeprevisbench) | Reruns Blender scene programs against hidden scene facts and uses a vision-language judge to check whether those facts are visible in the rendered proxy. |
| 2026-10-11 | **[PhySimCode](https://arxiv.org/abs/2610.15722)**<br>PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation<br>[Repository](https://github.com/SourajaKundu/PhySimCode) · [Project resources](https://sourajakundu.github.io/PhySimCode/) | Pairs videos with runnable Python simulations and parameters to test whether a model can recover governing laws, numerical values, and observed motion. |
| 2026-10-06 | **[WorldSolver](https://arxiv.org/abs/2610.08720)**<br>WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?<br>[Repository](https://github.com/sirujiang/WorldSolver) | Leaves the numerical solver blank in a fixed scene and evaluates the generated implementation by executing it and checking rendered behavior and physical plausibility. |
| 2026-10-03 | **[Video2World](https://arxiv.org/abs/2610.04432)**<br>Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos<br>[Repository](https://github.com/AetherLabsAI/Video2World) · [Project resources](https://aetherlabsai.github.io/Video2World/) | Scores reconstructions of robot and human demonstrations on geometry, dynamics, and whether the intended interaction succeeds when executed. |
| 2026-10-02 | **[4DCodeBench](https://arxiv.org/abs/2610.03715)**<br>4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes<br>[Repository](https://github.com/4DCodeBench/4DCodeBench) · [Project resources](https://4dcodebench.com/) | Asks agents to recover executable graphics programs from real and synthetic videos, including deformation, fluid flow, and fracture. |
| 2026-04-26 | **[PhysCodeBench](https://arxiv.org/abs/2604.23580)**<br>PhysCodeBench: Benchmarking Physics-Aware Symbolic Simulation of 3D Scenes via Self-Corrective Multi-Agent Refinement<br>[Project resources](https://sealical.github.io/physcodebench/) | Checks text-generated simulation code with engine-state assertions and conservation residuals, including a cross-engine evaluation. |
| 2026-02-11 | **[SimuScene](https://arxiv.org/abs/2602.10840)**<br>Training and Benchmarking Code Generation for Physics-Inspired Animations<br>[Repository](https://github.com/Yanan-Wang-cs/SimuScene) · [Project resources](https://yanan-wang-cs.github.io/SimuScene/) | Evaluates code-generated animations of physical phenomena and uses questions about the rendered motion to reward model training. |
| 2026-02-09 | **[VisPhyWorld / VisPhyBench](https://arxiv.org/abs/2602.13294)**<br>VisPhyWorld: Probing Physical Reasoning via Code-Driven Video Reconstruction<br>[Repository](https://github.com/TIGER-AI-Lab/VisPhyWorld) · [Project resources](https://tiger-ai-lab.github.io/VisPhyWorld/) | Requires reconstruction of physical scenes as executable code and measures how well the rendered appearance and motion match the observations. |
| 2024-08-21 | **[SimBench](https://arxiv.org/abs/2408.11987)**<br>SimBench: A Framework for Evaluating and Diagnosing LLM-Based Digital-Twin Generation for Multi-Physics Simulation<br>[Repository](https://github.com/uwsbel/ChronoBench) | Uses multi-turn simulator tasks and an expert-guided scoring process to evaluate generated digital twins for the Chrono multiphysics engine. |

### Interactive worlds

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-10-10 | **[ExeWorldBench](https://arxiv.org/abs/2610.15166)**<br>ExeWorldBench: Benchmarking Code-Based Executable 3D World Modeling<br>[Project resources](https://helen1p.github.io/ExeWorldBench/) | Tests executable 3D construction at three scales: individual mechanisms, interacting mechanisms, and complete worlds specified by a goal. |
| 2026-10-03 | **[Spec2Game](https://arxiv.org/abs/2610.04253)**<br>Spec2Game: Can LLMs Generate Complete Playable Games from Detailed Specifications? | Builds complete Pygame projects from detailed specifications. Rule variants expose whether a generated game implements scoring, mechanics, and termination conditions. |
| 2026-10-01 | **[IGMWorld / IGMBench](https://arxiv.org/abs/2610.02331)**<br>World Editing: Intervening on Executable Worlds at Increasing Depth<br>[Repository](https://github.com/vinesmsuic/IGMWorld) · [Project resources](https://vinesmsuic.github.io/IGMWorld/) | Asks agents to modify existing Minecraft and Terraria worlds. Executable checks test requested behavior and whether unrelated properties survive the edit. |

### Program execution

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-05-10 | **[TraceEval](https://arxiv.org/abs/2605.11006)**<br>An Execution-Verified Multi-Language Benchmark for Code Semantic Reasoning<br>[Repository](https://github.com/yikun-li/TraceEval) | Scores predictions of runtime call relationships against calls observed during execution in Python, JavaScript and Java. |
| 2026-02-07 | **[Debugging Code World Models](https://arxiv.org/abs/2602.07672)** | Diagnoses trace failures with permutation programs and real Python tasks, using known next commands to isolate errors in state propagation. |
| 2025-10-03 | **[PLSemanticsBench](https://arxiv.org/abs/2510.03415)**<br>LLMs Lean on Priors, Not Programming Language Semantics<br>[Repository](https://github.com/EngineeringSoftware/PLSemanticsBench) · [Project resources](https://engineeringsoftware.github.io/PLSemanticsBench/) | Changes the formal transition rules of a small C-like language and tests whether models follow them when predicting final states, traces and applied rules. |
| 2025-05-31 | **[CodeSense](https://arxiv.org/abs/2506.00750)**<br>CodeSense: a Real-World Benchmark and Dataset for Code Semantic Reasoning<br>[Repository](https://github.com/codesense-bench/codesense-codes) · [Project resources](https://codesense-bench.github.io/) | Turns test executions from real Python, C and Java repositories into questions about runtime behavior with trace-derived answers. |
| 2024-08-23 | **[CRUXEval-X](https://arxiv.org/abs/2408.13001)**<br>CRUXEval-X: A Benchmark for Multilingual Code Reasoning, Understanding and Execution<br>[Repository](https://github.com/CRUXEVAL-X/cruxeval-x) · [Project resources](https://cruxeval-x.github.io/) | Uses execution-guided translation and repair to evaluate input and output prediction on equivalent programs across 19 languages. |
| 2024-03-25 | **[REval](https://arxiv.org/abs/2403.16437)**<br>Reasoning Runtime Behavior of a Program with LLM: How Far Are We?<br>[Repository](https://github.com/r-eval/REval) | Checks intermediate runtime behavior and consistency between predictions about execution paths, program states and outputs. |
| 2024-01-05 | **[CRUXEval](https://arxiv.org/abs/2401.03065)**<br>CRUXEval: A Benchmark for Code Reasoning, Understanding and Execution<br>[Repository](https://github.com/facebookresearch/cruxeval) · [Project resources](https://crux-eval.github.io/) | Given one of 800 short Python functions, predict its output from the input or provide an input that yields the specified output. |

### Software environments

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026 | **[CodeWorldBench](https://codeworldbench.github.io/)**<br>[Project resources](https://codeworldbench.github.io/benchmark.html) | Runs the same hidden tool calls in a reference environment and an agent-built one. Checks outputs, persistent state changes, and repairs to incorrect behavior across 118 environments. |
| 2024-07-26 | **[AppWorld](https://arxiv.org/abs/2407.18901)**<br>AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents<br>[Repository](https://github.com/StonyBrookNLP/appworld) · [Project resources](https://appworld.dev/) | A hand-built environment with nine connected apps evaluates code-writing agents on tasks that read and change persistent application state. |


<a id="survey"></a>

## Surveys and perspectives

These reviews use different definitions of a world model. Read their scope statements before comparing taxonomies.

| Source date | Paper or project | What it models or tests |
| --- | --- | --- |
| 2026-12-01 | **[Code World Models survey](https://arxiv.org/abs/2612.01249)**<br>Code World Models: Architectures, Capabilities, and Evaluation | Compares which parts of an interactive video world are decided by code, from rules and physics to persistent memory, and which tests distinguish execution errors from rendering errors. |
| 2026-07-15 | **[From Pixels to States](https://arxiv.org/abs/2607.14076)**<br>From Pixels to States: Rethinking Interactive World Models as Game Engines | Uses the action–state–observation loop of game engines to organize work on player control, persistent consequences, and real-time visual interaction. |
| 2026-06-08 | **[Text world models survey](https://arxiv.org/abs/2606.09032)**<br>Bridging the Agent-World Gap: Text World Models for LLM-based Agents<br>[Repository](https://github.com/sustech-nlp/awesome-text-world-models) | Compares learned and code-based transition models for webpages, terminals, and APIs, including how to test an emulator before using it to train or evaluate an agent. |
| 2025-03-22 | **[Planning formalizers survey](https://arxiv.org/abs/2503.18971)**<br>LLMs as Planning Formalizers: A Survey for Leveraging Large Language Models to Construct Automated Planning Models | Surveys how language models turn task descriptions into formal planning models and refine specifications that an automated planner can consume. |

## Citation

```bibtex
@misc{fang2026awesome,
  author = {Fang, Shuangkang},
  title  = {Awesome Code World Models},
  year   = {2026},
  url    = {https://github.com/Fangkang515/Awesome-Code-World-Models}
}
```
