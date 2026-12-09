# Awesome Code World Models · 代码世界模型

[English](README.md) · **简体中文** · [结构化目录](data/catalog.json) · [引用](#citation)

本仓库整理了代码世界模型（Code World Models）相关的论文、开源项目和评测基准，涵盖可执行环境建模、物理仿真、交互世界生成和程序执行建模等方向。

欢迎提交 [Pull Request](https://github.com/Fangkang515/Awesome-Code-World-Models/compare)，补充相关论文、项目或更正条目信息。

### 从哪里读起

| 想研究的问题 | 对照阅读 |
| --- | --- |
| 如何从交互中学出规则？ | [WorldCoder](https://arxiv.org/abs/2402.12275) 让智能体边探索边修订程序；[GIF-MCTS](https://arxiv.org/abs/2405.15383) 用已记录的状态转移搜索候选模拟器。 |
| 怎样让生成的世界可供机器人交互？ | [Code2Worlds](https://aigeeksgroup.github.io/Code2Worlds/) 构建动态 Blender 场景；[Code2Worlds-2](https://aigeeksgroup.github.io/Code2Worlds-2/) 将场景编译到 MuJoCo，用接触、稳定性和可达性检查结果。 |
| 一条游戏规则如何变成画面里的结果？ | [Programmable World Model](https://arxiv.org/abs/2609.10540) 把持续存在的实体状态投影为视频条件；[BoxWorld](https://arxiv.org/abs/2610.36371) 检查前提的改变能否产生不同的可见结果。 |
| 预测软件的行为，与生成能运行的软件环境有何区别？ | [Meta CWM](https://arxiv.org/abs/2510.02387) 从解释器和容器轨迹学习；[Agent World Model](https://arxiv.org/abs/2602.10090) 直接生成含工具和数据库的可运行环境。 |

**136 项方法 · 24 项基准与评测研究 · 4 篇综述**　|　整理截至 2026-12-09

## 分类索引

- [从观测和规则学习可执行动力学](#dynamics) (27)
- [符号规划模型](#symbolic) (14)
- [物理仿真与系统辨识](#physics) (20)
- [构建可交互环境](#environments) (18)
- [渲染交互世界的状态](#visual-rules) (15)
- [用可执行场景生成视频](#visual-scenes) (12)
- [可执行的软件环境](#software-programs) (8)
- [用代码预测界面](#gui) (2)
- [对程序执行过程建模](#execution) (11)
- [学习式软件环境模拟器](#software) (9)
- [基准与评测研究](#benchmark) (24)
- [综述与研究视角](#survey) (4)

<a id="dynamics"></a>

## 从观测和规则学习可执行动力学

程序给出动作之后的环境状态。许多方法会反复执行候选规则，与真实交互记录比较，再修订程序。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-11-26 | **[PlaySmith](https://arxiv.org/abs/2611.35702)**<br>From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model | 从截图追踪游戏物体，用动作与位移的关系拟合运动预测程序，再向前模拟多步，为二维浏览器游戏选择动作。 |
| 2026-11-18 | **[ABSClaw](https://arxiv.org/abs/2611.24517)**<br>ABSClaw: From Invented Worlds to Reality-Grounded Social Simulation | 组合 26 种状态转移操作，把自然语言需求编译成社会模拟，并用人口普查、调查、地理和网络数据设定模拟人群。 |
| 2026-10-13 | **[Write Once, Plan Many](https://arxiv.org/abs/2610.19234)**<br>Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene | 从领域描述和一个练习场景生成渲染与状态转移程序，通过图像重建和模拟动作校验规则，再复用规划器。 |
| 2026-10-09 | **[RoleWorld](https://arxiv.org/abs/2610.13172)**<br>RoleWorld: Knowledge Transfer in World Modeling with Functional Role Abstractions | 从交互中学习面向物体功能角色的转移规则。进入新游戏后，智能体沿用这些规则，通过实验识别角色并估计参数。 |
| 2026-10-08 | **[Memento 3](https://arxiv.org/abs/2610.11794)**<br>Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks | 把可修订的规则手册编译为环境模型，用历史轨迹回放检查修改，再据此探索和规划。 |
| 2026-09-30 | **[Kepler](https://arxiv.org/abs/2610.00834)**<br>Kepler: Auditable World Models for ARC-AGI-3<br>[代码](https://github.com/Cveinnt/kepler) · [项目主页](https://kepler-harness.vercel.app/) | 用既有交互检验候选游戏模型，在执行计划时核对预测，并公开 ARC-AGI-3 的运行轨迹供复查。 |
| 2026-09-30 | **[Schema](https://arxiv.org/abs/2609.39140)**<br>Schema: Discovering Unknown Environments via Agentic Program Induction<br>[代码](https://github.com/guanning03/Schema) · [项目主页](https://schema-harness.github.io/) | 在工作区中维护描述游戏机制的程序，用交互历史检验假设，在模型内搜索计划，并在真实环境中逐步核对结果。 |
| 2026-08-14 | **[Twin](https://arxiv.org/abs/2608.14490)**<br>Twin: Playing an Unknown Game with a Test-Time Digital Twin<br>[代码](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3) · [项目主页](https://arc-agi-3-twin.vercel.app/) | 边玩边编写游戏模拟器，用预测与观测的差异修复模型，再通过搜索寻找能达到推断目标的动作。 |
| 2026-07-30 | **[Tycho](https://arxiv.org/abs/2607.28287)**<br>Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3<br>[代码](https://github.com/NIMI-research/Tycho) | 从交互中构建描述游戏规则的摩尔机模型，在 ARC-AGI-3 中研究何时值得建立、修复或调用模型。 |
| 2026-07-28 | **[VisualPatchWorld](https://arxiv.org/abs/2607.25236)**<br>VisualPatchWorld: Code LLMs as Hypothesis Generators for Executable World Models<br>[代码](https://github.com/HKBU-KnowComp/VisualPatchWorld) | 从视觉观测提取场景图，让模型提出若干动力学程序，用离线轨迹拟合参数，再按多步预测误差选择控制模型。 |
| 2026-07-01 | **[OPINE-World](https://arxiv.org/abs/2607.01531)**<br>OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3<br>[代码](https://github.com/david-courtis/opine-world) | 在探索中同时修订物体类别、交互规则和游戏目标，用尚未解释的交互决定下一步尝试什么动作。 |
| 2026-06-14 | **[Mind-Studio](https://arxiv.org/abs/2606.16070)**<br>Mind-Studio: Executable World Models with Lookahead Evaluation for Partially Observable Games | 从筛选过的 Atari 轨迹及截图提取的物体信息生成 Pygame 风格的模拟器，并从同一状态比较模型与原模拟器的多步预测。 |
| 2026-05-29 | **[PatchWorld](https://arxiv.org/abs/2605.30880)**<br>PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments<br>[代码](https://github.com/HKBU-KnowComp/PatchWorld) | 从文本智能体的离线交互轨迹生成维护信念状态的 Python 程序，通过回放反例修复预测错误。 |
| 2026-05-23 | **[GameCWM distillation](https://arxiv.org/abs/2605.24375)**<br>Distilling Game Code World Model Generation into Lightweight Large Language Models | 用监督样例和代码执行检查得到的奖励训练较小的语言模型，使其能够把游戏规则实现为 Python 程序。 |
| 2026-05-16 | **[Alice](https://arxiv.org/abs/2605.16725)**<br>Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models<br>[代码](https://github.com/ssw03270/BABAinWonderland_NeurIPS-26) · [项目主页](https://ssw03270.github.io/BABAinWonderland_NeurIPS-26_Page/) | 在规则标签具有误导性的解谜游戏中在线学习动力学。若新规则破坏了旧预测，就用这类冲突指导下一轮修订与探索。 |
| 2026-05-06 | **[Executable World Models for ARC-AGI-3](https://arxiv.org/abs/2605.05138)**<br>Executable World Models for ARC-AGI-3 in the Era of Coding Agents<br>[代码](https://github.com/astroseger/arc-3-agents-baseline1/tree/main/papers/paper01/secure_baseline1) | 编码智能体编写 Python 游戏模型，通过回放历史观测核验模型，简化其结构后再用它规划动作。 |
| 2026-01-26 | **[CASSANDRA](https://arxiv.org/abs/2601.18620)**<br>CASSANDRA: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling | 在商业模拟环境中用生成的代码处理确定性状态更新，用学习到的概率图模型描述随机变量。 |
| 2025-10-14 | **[OneLife](https://arxiv.org/abs/2510.12088)**<br>One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration<br>[代码](https://github.com/codezakh/onelife) · [项目主页](https://onelife-worldmodel.github.io/) | 在基于物体表示的 Crafter 环境中，从单次无指导探索学习带前提和效果的概率规则。 |
| 2025-10-06 | **[Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542)** | 把文字规则和轨迹转成枚举合法动作、计算转移及判断终局的 Python 函数，供树搜索调用。在不完全信息游戏中另行推断隐状态。 |
| 2025-08-15 | **[Finite Automata Extraction](https://arxiv.org/abs/2508.11836)**<br>Finite Automata Extraction: Low-data World Model Learning as Programs from Gameplay Video | 从游戏录像提取有限自动机，用面向精灵图游戏的 Retro Coder 语言将其表达为可执行的行为程序。 |
| 2025-05-16 | **[PoE-World](https://arxiv.org/abs/2505.10819)**<br>PoE-World: Compositional World Modeling with Products of Programmatic Experts<br>[代码](https://github.com/topwasu/poe-world) · [项目主页](https://topwasu.github.io/poe-world) | 将多个程序预测器组合成加权专家乘积，学习随机的物体运动与交互，并用于 Atari 游戏规划。 |
| 2024-11-24 | **[PIANIST](https://arxiv.org/abs/2411.15998)**<br>PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making | 根据文字规则生成状态转移、合法动作和玩家信息集等函数，在部分可观测的多人游戏中用蒙特卡洛树搜索决策。 |
| 2024-05-24 | **[GIF-MCTS](https://arxiv.org/abs/2405.15383)**<br>Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search<br>[代码](https://github.com/nicoladainese96/code-world-models) · [项目主页](https://sites.google.com/view/code-world-models/home) | 用执行反馈指导蒙特卡洛树搜索，生成、改进并修复 Python 模拟器。配套 CWMB 收录 18 个带文字描述及轨迹的强化学习环境。 |
| 2024-02-19 | **[WorldCoder](https://arxiv.org/abs/2402.12275)**<br>WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment<br>[代码](https://github.com/haotang1995/WorldCoder) · [项目主页](https://haotang1995.github.io/projects/worldcoder) | 从环境交互编写 Python 模型，保留既能解释既有经验、又能让规划器找到奖励路径的候选程序。 |
| 2022 | **[AutumnSynth](https://riadas.github.io/files/autumn_popl_submission.pdf)**<br>Combining Functional and Automata Synthesis to Discover Causal Reactive Programs<br>[代码](https://github.com/zenna/CausalDiscovery.jl) · [项目主页](https://riadas.github.io/files/autumn_working_draft.pdf) | 交替合成转移函数和引入隐状态的自动机，得到能重现观测交互的 Autumn 程序。 |
| 2021-07-27 | **[EMPA](https://arxiv.org/abs/2107.12544)**<br>Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning<br>[代码](https://github.com/tsividis/Theory-based-RL) | 从交互中推断概率游戏引擎程序，用内部模拟选择探索动作，并在街机风格的游戏中规划。 |
| 2017 | **[Game Engine Learning from Video](https://www.ijcai.org/proceedings/2017/518)**<br>[代码](https://github.com/mguzdial3/VideoGameEngineLearning) | 从《超级马力欧兄弟》录像推断游戏引擎规则，用重建的引擎预测后续画面并训练游戏智能体。 |

<a id="symbolic"></a>

## 符号规划模型

模型把动作的前提、效果或观测规则写成规划器可以查询的形式。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-10-29 | **[Algebraic World Model](https://arxiv.org/abs/2610.40503)**<br>Algebraic World Model: From Exploration to Proofs<br>[项目主页](https://ephemeral6.github.io/awm-site/) | 在探索中检验并修订 Python 假设，再将游戏对象和规则形式化为 Lean 程序，以证明所学模型中的可达性。 |
| 2026-08-17 | **[PDDLCoder](https://arxiv.org/abs/2608.16637)**<br>PDDLCoder: Agentic PDDL Generation for LLM-Assisted Symbolic Planning | 从自然语言反复生成、分析和修订 PDDL 领域及问题描述，并在配套的 NL-pddlgym 环境中检查计划能否执行。 |
| 2026-06-14 | **[PO-PDDL](https://arxiv.org/abs/2606.15654)**<br>PO-PDDL: Learning Symbolic POMDPs from Visual Demonstrations for Robot Planning Under Uncertainty | 从机器人演示视频推断隐状态序列，学习带关系结构的动作与观测规则，用于部分可观测条件下的规划。 |
| 2026-05-13 | **[Pinductor](https://arxiv.org/abs/2605.13740)**<br>Learning POMDP World Models from Observations with Language-Model Priors<br>[代码](https://github.com/atomresearch/pinductor) | 从动作与观测历史提出候选 POMDP 模型，以信念状态上的似然迭代筛选和改进模型，无需获取演示中的隐状态。 |
| 2026-02-11 | **[NeSyS](https://arxiv.org/abs/2602.10480)**<br>Neuro-Symbolic Synergy for World Modeling<br>[代码](https://github.com/tianyi-lab/NeSyS) | 用双方各自难以解释的轨迹交替训练符号规则和语言模型预测器，再用可执行规则重排候选下一状态。 |
| 2026-01-31 | **[TheoryCoder-2](https://arxiv.org/abs/2602.00929)**<br>Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents<br>[代码](https://github.com/ZerghamAhmed/TheoryCoder) | 从交互经验合成可复用的高层规划抽象，并与低层动力学结合，用于相关任务上的分层规划。 |
| 2025-12-26 | **[Agent2World](https://arxiv.org/abs/2512.22336)**<br>Agent2World: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback<br>[代码](https://github.com/DeepExperience/agent2world) · [项目主页](https://agent2world.github.io/) | 开发智能体编写 PDDL 或模拟器代码，测试智能体通过自适应测试和模拟检查其行为，并用测试反馈训练后续的世界模型生成器。 |
| 2025-05-04 | **[POMDP program induction](https://arxiv.org/abs/2505.02216)**<br>LLM-Guided Probabilistic Program Induction for POMDP Model Estimation | 用经验数据检验候选概率程序，分别拟合转移、观测、奖励及初始状态分布，再用学习到的组件规划。 |
| 2025-04-22 | **[WALL-E 2.0](https://arxiv.org/abs/2504.15785)**<br>WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents<br>[代码](https://github.com/elated-sawyer/WALL-E) | 从探索轨迹提取动作规则和图结构，编码成约束语言模型预测的可执行规则，再用组合模型进行前瞻规划。 |
| 2025-03-26 | **[TheoryCoder](https://arxiv.org/abs/2503.20124)**<br>Synthesizing world models for bilevel planning | 从观测中学习低层 Python 转移模型，并以此实现给定的高层动作抽象，支持网格游戏中的双层规划。 |
| 2025-02-07 | **[Test-time scaling for PDDL](https://arxiv.org/abs/2502.04728)**<br>Generating Symbolic World Models via Test-time Scaling of Large Language Models | 采样多份 PDDL 领域描述，选择候选并根据文字反馈细化，再交给经典规划器搜索计划。 |
| 2024-05-07 | **[NL2Plan](https://arxiv.org/abs/2405.04215)**<br>NL2Plan: Robust LLM-Driven Planning from Minimal Text Descriptions<br>[代码](https://github.com/mrlab-ai/NL2Plan) | 从简短的文字需求逐步提取领域信息，生成 PDDL 领域与问题文件，再将所得动作模型交给经典规划器。 |
| 2023-05-24 | **[LLM domain models for planning](https://arxiv.org/abs/2305.14909)**<br>Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning<br>[代码](https://github.com/GuanSuns/LLMs-World-Models-for-Planning) · [项目主页](https://guansuns.github.io/pages/llm-dm/) | 根据文字描述编写 PDDL 动作模型，结合验证工具或人工反馈修订，最后用经典规划器产生计划。 |
| 2005 | **[Noisy deictic rules](https://people.csail.mit.edu/lpk/papers/2005/zpk-aaai05.pdf)**<br>Learning Planning Rules in Noisy Stochastic Worlds | 从模拟积木世界的状态转移学习关系动作规则和派生谓词，再据此规划可能产生随机结果的动作。 |

<a id="physics"></a>

## 物理仿真与系统辨识

从测量数据中辨识动力学方程，或从视频等输入重建可执行的物理场景。重点是哪些物理量和运动规律能被显式求解。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-12-07 | **[AutoSim](https://arxiv.org/abs/2612.11280)**<br>Programmatic Discovery of Physical Dynamics<br>[代码](https://github.com/SakanaAI/AutoSim) | 编码智能体编写并运行完整的仿真程序，根据轨迹测量误差修改物理模型和数值求解器。 |
| 2026-12-05 | **[Harness4D](https://arxiv.org/abs/2612.08678)**<br>Harness4D: Closed-Loop 4D Perception, Physical Verification, and Interaction-Specific Refinement for Agentic Monocular Real2Sim | 从单目视频重建多物体交互的 Blender 场景，检查碰撞与包含关系，并回退未通过验证的修复。 |
| 2026-11-30 | **[Code2RSI](https://arxiv.org/abs/2611.40749)**<br>Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models<br>[项目主页](https://aigeeksgroup.github.io/Code2RSI/) | 根据执行反馈修复单个真实场景的仿真程序，再将有效经验写入后续场景可复用的工具和指令。 |
| 2026-11-24 | **[CodeWAM](https://arxiv.org/abs/2611.32483)**<br>CodeWAM: A Code World Action Model for End-to-End Autonomous Driving | 执行自车动力学代码，计算各候选驾驶方案对应的运动，再结合学习得到的视觉预测选择方案。 |
| 2026-10-26 | **[PhysEvolve](https://arxiv.org/abs/2610.34921)**<br>PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds<br>[代码](https://github.com/yelonhu/PhysEvolve) · [项目主页](https://yelonhu.github.io/physevolve-page/) | 生成可执行场景，用确定性仿真器对照原始轨迹与移除某个物体后的轨迹，构造可验证的因果训练题。 |
| 2026-10-22 | **[WorldMirror](https://arxiv.org/abs/2610.31834)**<br>WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations<br>[项目主页](https://worldmirror-page.github.io/) | 从机器人演示中分离背景、支撑几何和可交互物体，再利用验证反馈修订组装好的世界程序。 |
| 2026-10-20 | **[NeoWorld-3](https://arxiv.org/abs/2610.27690)**<br>NeoWorld-3: From Pixels to Code-Defined Physical Worlds<br>[项目主页](https://neoworldproject.github.io/Studio/) | 用层次化几何程序表示场景，通过参数与位姿拟合、几何修复及仿真检查重建可交互场景。 |
| 2026-10-13 | **[Code2Worlds-2](https://arxiv.org/abs/2610.17651)**<br>Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation<br>[代码](https://github.com/AIGeeksGroup/Code2Worlds-2) · [项目主页](https://aigeeksgroup.github.io/Code2Worlds-2/) | 把生成的场景编译为 MuJoCo MJCF，再根据接触、稳定性、关节限位和机器人可达性修正刚体与关节交互。 |
| 2026-09-29 | **[Text2Sim](https://arxiv.org/abs/2609.36593)**<br>Text2Sim: Agentic Physics-Based Simulation Generation with Distilled Expertise<br>[项目主页](https://simulation-intelligence.github.io/Text2Sim/) | 根据文本编写 Genesis 仿真程序，通过评审智能体和可复用的调试指令修正刚体、关节体、可变形体和布料场景。 |
| 2026-09-27 | **[WorldAgent](https://arxiv.org/abs/2609.33208)**<br>WorldAgent: Verification-Guided Agentic Physical World Construction<br>[项目主页](https://wclw1021.github.io/WorldAgent_Web/) | 将提示扩展为可编辑的世界描述，在每个构建步骤检查几何和仿真状态，并据此修正描述。 |
| 2026-08-27 | **[Code as Worlds](https://arxiv.org/abs/2608.27549)**<br>Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning<br>[代码](https://github.com/MirroS-Lab/Code-as-World) · [项目主页](https://mirros-lab.github.io/code-as-world/) | 根据视频或文本提出可执行物理模型，通过渲染与验证筛选程序，再用这些程序训练定量物理推理能力。 |
| 2026-08-25 | **[NeoWorld-Pro](https://arxiv.org/abs/2608.24212)**<br>NeoWorld-Pro: Programming Interactive Scenes from Monocular Images for Embodied Simulation<br>[代码](https://github.com/NeoWorldProject/NeoWorld-Pro) · [项目主页](https://neoworldproject.github.io/neoworld-pro-website/) | 从单张图像生成描述几何、关节与物理属性的程序，并通过组装仿真校正接触和空间关系。 |
| 2026-08-05 | **[PhysMind](https://arxiv.org/abs/2608.04575)**<br>PhysMind: From Video to Executable Worlds for Training-Free Physical Reasoning<br>[代码](https://github.com/PIER-Lab/PhysMind) · [项目主页](https://physmind.github.io/) | 从视频跟踪物体位姿并拟合连续时间动力学，再以同一个可执行世界回答预测和反事实问题。 |
| 2026-05-14 | **[ChronoAgentic](https://arxiv.org/abs/2605.14398)**<br>ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction<br>[项目主页](https://uwsbel.github.io/chrono-agentic-website/) | 从场景计划生成 PyChrono 仿真程序，结合渲染序列和数值轨迹检查修复代码。 |
| 2026-02-12 | **[Perceptual self-reflection](https://arxiv.org/abs/2602.12311)**<br>Perceptual Self-Reflection in Agentic Physics Simulation Code Generation | 将自然语言描述的现象转为仿真代码，并用视觉语言模型检查动画帧以识别物理错误。 |
| 2026 | **[Plumb](https://yubel426.github.io/Plumb)**<br>Plumb: An Agent Harness for Inverse Physics of Dynamic Scenes<br>[代码](https://github.com/Inception3D/Plumb) | 让编程智能体从视频拟合 MuJoCo 场景、初始状态和物理参数，并用估计的深度与相机位姿约束重建。 |
| 2024-11-12 | **[LLMPhy](https://arxiv.org/abs/2411.08027)**<br>LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines<br>[代码](https://github.com/merlresearch/llmphy) · [项目主页](https://www.merl.com/research/downloads/LLMPhy) | 运行语言模型提出的场景程序，根据重建误差分别估计离散的物体布局和连续的物理参数。 |
| 2024-10-31 | **[HDTwinGen](https://arxiv.org/abs/2410.23691)**<br>Automatically Learning Hybrid Digital Twins of Dynamical Systems<br>[代码](https://github.com/samholt/HDTwinGen) | 演化结合机理方程和神经网络项的动力学模型，先拟合候选模型参数，再根据评估结果修订其结构。 |
| 2024-04-29 | **[LLM-SR](https://arxiv.org/abs/2404.18400)**<br>LLM-SR: Scientific Equation Discovery via Programming with Large Language Models<br>[代码](https://github.com/deep-symbolic-mathematics/LLM-SR) | 搜索语言模型提出的方程程序，并用观测数据拟合其参数，例如从非线性振子的轨迹中寻找动力学方程。 |
| 2015-09-11 | **[SINDy](https://arxiv.org/abs/1509.03580)**<br>Discovering governing equations from data: Sparse identification of nonlinear dynamical systems | 程序搜索的早期相关工作。通过稀疏回归从候选函数库中选取项，得到可沿时间积分的微分方程。 |

<a id="environments"></a>

## 构建可交互环境

这些系统生成或重建场景、任务和可玩的世界。许多方法由已有引擎提供动力学，生成的程序或场景规约决定世界里有哪些对象、可以进行哪些交互。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-11-26 | **[VideoCoS](https://arxiv.org/abs/2611.35375)**<br>VideoCoS: When Do Executable World States Help Video Reasoning and Generation?<br>[项目主页](https://videocos.github.io/) | 把视频重建为可复用的 Blender 场景，再由另一个智能体查询几何、编辑对象或执行模拟，以处理视角、物体摆放和规划任务。 |
| 2026-10-04 | **[Code2Games](https://arxiv.org/abs/2610.05033)**<br>Code2Games: Enabling Coding Agents for Gaming World Generation<br>[代码](https://github.com/AIGeeksGroup/Code2Games) · [项目主页](https://aigeeksgroup.github.io/Code2Games/) | 将游戏目标和规则绑定到 Blender 场景实体，利用编译错误与试玩反馈生成可玩的虚幻引擎项目。 |
| 2026-07-07 | **[World-Time Compute](https://arxiv.org/abs/2609.09163)**<br>World-Time Compute with Verified Code World Models<br>[代码](https://github.com/quome-cloud/openworld) | 运行经过校验的符号程序生成带标签的轨迹，再测试用这些轨迹训练的模型能否迁移到其他程序定义的环境。 |
| 2026-07-02 | **[SimWorlds](https://arxiv.org/abs/2607.01766)**<br>SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation<br>[项目主页](https://dynsimworlds.github.io/) | 分阶段生成动态 Blender 场景，读取引擎状态以发现仅从渲染画面难以识别的机构和运动错误。 |
| 2026-05-10 | **[SimWorld Studio](https://arxiv.org/abs/2605.09423)**<br>SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning<br>[项目主页](https://simworld.org/simworld-studio/) | 根据文本或图像编写并运行虚幻引擎代码，利用编译和物理反馈修复世界，并通过 Gym 风格接口导出任务。 |
| 2026-04-20 | **[OpenGame](https://arxiv.org/abs/2604.18394)**<br>OpenGame: Open Agentic Coding for Games<br>[代码](https://github.com/silentlamp/opengame) | 使用面向游戏开发的编码模型生成可玩的网页游戏，复用以往项目中积累的模板与调试流程。 |
| 2026-02-12 | **[Code2Worlds](https://arxiv.org/abs/2602.11757)**<br>Code2Worlds: Empowering Coding LLMs for 4D World Generation<br>[代码](https://github.com/AIGeeksGroup/Code2Worlds) · [项目主页](https://aigeeksgroup.github.io/Code2Worlds/) | 分别生成物体和环境，在组装后的场景中编写运动脚本，并观察渲染出的动态过程以修订仿真代码。 |
| 2026-01-16 | **[VIGA](https://arxiv.org/abs/2601.11109)**<br>Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning<br>[代码](https://github.com/Fugtemypt123/VIGA) · [项目主页](https://fugtemypt123.github.io/VIGA-website/) | 交替编辑 Blender 程序并检查渲染结果以重建可编辑场景，作者还演示了如何加入随时间变化的物理交互。 |
| 2025-06-06 | **[ScriptDoctor](https://arxiv.org/abs/2506.06524)**<br>ScriptDoctor: Automatic Generation of PuzzleScript Games via Large Language Models and Tree Search | 生成 PuzzleScript 网格游戏，利用编译反馈修复语法，再用树搜索智能体试玩生成的规则与关卡。 |
| 2025-02-14 | **[Video2Policy](https://arxiv.org/abs/2502.09886)**<br>Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos<br>[项目主页](https://yewr.github.io/video2policy/) | 从人类操作视频重建仿真任务，反复修订语言模型生成的奖励函数，在重建的环境中训练策略。 |
| 2024-10-04 | **[GenSim2](https://arxiv.org/abs/2410.03645)**<br>GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs<br>[代码](https://github.com/GenSim2/GenSim2) · [项目主页](https://gensim2.github.io/) | 利用多模态编码模型构建涉及关节物体的长时程仿真任务，再用规划和强化学习生成演示轨迹。 |
| 2024-10-02 | **[DreamGarden](https://arxiv.org/abs/2410.01791)**<br>DreamGarden: A Designer Assistant for Growing Games from a Single Prompt<br>[项目主页](https://www.microsoft.com/en-us/research/publication/dreamgarden-a-designer-assistant-for-growing-games-from-a-single-prompt/) | 将设计提示拆为层次化的虚幻引擎开发任务，设计者可在游戏代码和资产生成过程中修订计划。 |
| 2024-09-26 | **[FactorSim](https://arxiv.org/abs/2409.17652)**<br>FactorSim: Generative Simulation via Factorized Representation<br>[代码](https://github.com/sunfanyunn/FactorSim) · [项目主页](https://ai.stanford.edu/~sunfanyun/factorsim/) | 把文字需求分解为因子化 POMDP 的组成部分，让每次代码生成只处理相关状态变量，最终构成可运行的游戏模拟器。 |
| 2024-07-12 | **[GAVEL](https://arxiv.org/abs/2407.09388)**<br>GAVEL: Generating Games Via Evolution and Language Models<br>[代码](https://github.com/gdrtodd/gavel) | 用语言模型和进化搜索对 Ludii 语言中的棋盘游戏规则进行变异与重组，生成可直接执行的新规则。 |
| 2024-04-11 | **[Game Generation via LLMs](https://arxiv.org/abs/2404.08706)**<br>Game Generation via Large Language Models | 使用视频游戏描述语言（VGDL）同时生成游戏的状态转移规则和关卡布局。 |
| 2023-11-02 | **[RoboGen](https://arxiv.org/abs/2311.01455)**<br>RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation<br>[代码](https://github.com/Genesis-Embodied-AI/RoboGen) · [项目主页](https://robogen-ai.github.io/) | 提出机器人任务，生成物体布局和训练监督信号，再在已有仿真器中运行场景以学习技能。 |
| 2023-10-27 | **[Gen2Sim](https://arxiv.org/abs/2310.18308)**<br>Gen2Sim: Scaling up Robot Learning in Simulation with Generative Models<br>[代码](https://github.com/pushkalkatara/Gen2Sim) · [项目主页](https://gen2sim.github.io/) | 结合生成的资产、估计的物理参数与 URDF 描述，为按时间分解的操作子任务编写 Python 奖励函数。 |
| 2023-10-02 | **[GenSim](https://arxiv.org/abs/2310.01361)**<br>GenSim: Generating Robotic Simulation Tasks via Large Language Models<br>[代码](https://github.com/liruiw/GenSim) | 编写设置物体和目标的操作任务程序，利用生成的任务采集演示数据并构建训练课程。 |

<a id="visual-rules"></a>

## 渲染交互世界的状态

引擎或规则程序维护共享状态，学习式渲染器将状态变化转化为一个或多个用户看到的画面。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-12-02 | **[CS:WM](https://arxiv.org/abs/2612.08155)**<br>CS:WM: A Coactive Code World Model for Multi-Agent Environments | Rust 引擎在同一个共享状态中处理所有玩家的动作，神经渲染器为任意玩家生成第一人称画面，也能体现其视野外已发生的事件。 |
| 2026-11-23 | **[CineAct](https://arxiv.org/abs/2611.30613)**<br>CineAct: Interaction-State Agents for Playable, Branching Film Generation | 用场景图记录互动影片的分支，验证所选动作的目标状态和终点画面，再生成连接两个端点的片段。 |
| 2026-11-20 | **[Zing-1.0](https://arxiv.org/abs/2611.27336)**<br>Zing-1.0: A Playable World System Built on Controllable Rendering<br>[项目主页](https://zing.loopit.me/) | WorldKit 为编程智能体提供角色、相机和控制组件。引擎在每次输入后更新世界，并把场景预览交给流式渲染器。 |
| 2026-11-18 | **[WorldRuler](https://arxiv.org/abs/2611.24869)**<br>WorldRuler: Interactive World Modeling under Configurable Rules<br>[项目主页](https://alaya-lab.github.io/WorldRuler/) | 用可执行图存储规则、依赖和对象状态，通过保存图恢复交互进度，并把图中的实体绑定到画面对象以呈现规则的效果。 |
| 2026-11-17 | **[Invoker-Render / CWM 2.0](https://arxiv.org/abs/2611.22925)**<br>Code World Model 2.0: Towards Infinite Controllable Video Generation<br>[代码](https://github.com/inclusionAI/CodeWorldModel) · [项目主页](https://www.inclusion-ai.org/CodeWorldModel/) | 接收上游引擎生成的粗略或带关节的场景预览。双向渲染模型用于片段生成，蒸馏后的因果模型用于流式交互。 |
| 2026-11-11 | **[CoCode-World](https://arxiv.org/abs/2611.15602)**<br>CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models<br>[代码](https://github.com/IApple233/CoCode-World) · [项目主页](https://iapple233.github.io/CCW/) | 用同一个可编程三维场景生成两名玩家的视角，在视频合成时联合处理两路预览，维持遮挡前后的人物身份一致性。 |
| 2026-10-26 | **[BoxWorld](https://arxiv.org/abs/2610.36371)**<br>BoxWorld: Let World Engines Control and Video Generators Render<br>[项目主页](https://boxworld-web.github.io) | 智能体把用户规则写成游戏引擎。引擎向流式视频渲染器传递物体框、持续属性和随交互变化的状态。 |
| 2026-10-20 | **[Matrix-Game 4.0](https://arxiv.org/abs/2610.27999)**<br>Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds<br>[代码](https://github.com/SkyworkAI/Matrix-Game) · [项目主页](https://matrix-game-v4-0.github.io/page/) | 编程智能体将玩家要求写成游戏代码。引擎判定交互结果，因果视频模型根据低多边形预览、场景描述和参考图像生成画面。 |
| 2026-10-19 | **[Stateful Harness](https://arxiv.org/abs/2610.26811)**<br>State World Models: Execute the Rules, Generate the Pixels<br>[代码](https://github.com/Zhangyr2022/StateWorldModel) | 根据隐藏状态和显式规则判定玩家动作的后果，把事件和三维预览传给视频模型，再利用生成的片段更新下一回合的状态。 |
| 2026-10-15 | **[Mallea](https://arxiv.org/abs/2610.21283)**<br>Mallea: Building, Steering, and Memorizing Worlds with Coding Agent<br>[代码](https://github.com/lxycopper/Mallea) · [项目主页](https://lxycopper.github.io/Mallea) | 编程智能体同时规划对象属性和交互规则，以可编辑的对象状态驱动场景，用纹理记忆维持跨视角的外观一致性。 |
| 2026-10-08 | **[AgentGarten](https://arxiv.org/abs/2610.12374)**<br>AgentGarten: Code Worlds for Evolving Agents<br>[代码](https://github.com/MirroS-Lab/AgentGarten) · [项目主页](https://mirros-lab.github.io/agent-garten) | 用一个神经渲染器连接多种游戏引擎和模拟器。智能体根据生成的画面行动，并将经验整理成可供后续智能体复用的策略。 |
| 2026-09-22 | **[CoDeR](https://arxiv.org/abs/2609.26458)**<br>Code Plans, Diffusion Renders: Open-Ended Generative World Modeling<br>[项目主页](https://becauseimbatman0.github.io/CoDeR) | 多个智能体把世界描述转成规则和模块化 Three.js 程序，扩散模型渲染运行中的场景，并复用附着在物体表面的外观信息。 |
| 2026-09-09 | **[Programmable World Model](https://arxiv.org/abs/2609.10540)**<br>[代码](https://github.com/AlayaLab/pwm) · [项目主页](https://alaya-lab.github.io/pwm) | 程序更新实体状态，包括画面外的实体。系统把带有身份、状态和朝向的三维包围盒投影到图像，作为渲染条件。 |
| 2026-08-27 | **[Magpie](https://arxiv.org/abs/2608.27168)**<br>Magpie: Real-Time World Renderer for Interactive Games<br>[项目主页](https://zhanxy.xyz/Magpie-website) | 设计者在游戏引擎中编写玩法。引擎执行动作和规则，独立的渲染服务将简化画面转成玩家视角。 |
| 2026-08-26 | **[CWM (Coding Agent as World Brain)](https://arxiv.org/abs/2608.25927)**<br>Code World Model: Coding Agent as World Brain<br>[代码](https://github.com/buaacyw/code-world-model) · [项目主页](https://buaacyw.github.io/cwm/) | 编程智能体维护世界状态，在事件发生后更新状态，再把逐帧空间约束编译成视频草稿，引导最终渲染。 |

<a id="visual-scenes"></a>

## 用可执行场景生成视频

场景或模拟程序指定几何、轨迹或事件发生的时间。可以沿着程序输出到视频模型的路径，判断哪些画面变化直接受代码控制。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-12-07 | **[ST-CWM](https://arxiv.org/abs/2612.10326)**<br>From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model | 用同一套时空任务规则选择机器人控制、约束视频生成，并检查观众看到的事件是否在规定时间发生。 |
| 2026-12-01 | **[FastCWM](https://arxiv.org/abs/2612.01144)**<br>FastCWM: Streaming Code World Models That Learn from Their Own Renders | 按视频片段同步生成三维场景程序的局部改动，利用缓存状态从中途分支，并在训练时依据渲染反馈定位待修正的改动。 |
| 2026-11-30 | **[NavCWM](https://arxiv.org/abs/2611.41729)**<br>Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering<br>[代码](https://github.com/chenhongjin811/NavCWM-Code) · [项目主页](https://chenhongjin811.github.io/NavCWM/) | 从局部第一人称观测重建场景的视觉层和碰撞层，规划器先检查目标是否可达，再渲染预测路线。 |
| 2026-11-27 | **[Mundo](https://arxiv.org/abs/2611.37932)**<br>Mundo: Towards Customizable World Models<br>[代码](https://github.com/Luo-Yihang/Mundo) · [项目主页](https://mundo-world-model.github.io/) | 把可编辑的场景程序拟合到输入图像；修改作用力或物理属性后，重新模拟接触与运动，并据此生成视频。 |
| 2026-11-27 | **[VideoRSI](https://arxiv.org/abs/2611.38151)**<br>VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation<br>[代码](https://github.com/Steller-Chen/VideoRSI-code) · [项目主页](https://steller-chen.github.io/VideoRSI/) | 执行导演智能体生成的场景程序，读取对象与相机轨迹。四维验证器据此筛选训练样本，并检验智能体工作流程的修改。 |
| 2026-11-19 | **[Coda-DaVinci](https://arxiv.org/abs/2611.26595)**<br>Coda-DaVinci: Reimagining Video Generation with Code2Video<br>[代码](https://github.com/FrankYang-17/Coda) · [项目主页](https://coda-davinci.github.io/) | 按任务选择直接生成或场景预览引导。在后一路径中，智能体选择对象细节、按需加入物理模拟，并检查渲染结果来修正场景。 |
| 2026-11-13 | **[TelePhysica](https://arxiv.org/abs/2611.18078)**<br>TelePhysica: Agentic Reconstruction of Physically Interactive Scenes<br>[项目主页](https://interactive4d.vercel.app/) | 从照片重建物理场景，检查轮廓和重力下的稳定性，再用刚体、关节或可变形物体的模拟运动引导视频生成。 |
| 2026-11-06 | **[Video-Coder](https://arxiv.org/abs/2611.09894)**<br>Video-Coder: Reinforcing Agentic Coding for Video Generation<br>[代码](https://github.com/CYWang735/Video-Coder) · [项目主页](https://cywang735.github.io/Video-Coder/) | 训练编程智能体生成动态三维场景，同时以代码执行情况和生成视频的质量作为强化学习奖励。 |
| 2026-07-29 | **[VideoCoCo](https://arxiv.org/abs/2607.27380)**<br>VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System | 编程智能体用 Blender 描述场景及其变化，视频编辑模型随后将模拟草稿转成写实画面。 |
| 2026 | **[Code Video Model](https://code-video-model.github.io/tech_report.pdf)**<br>[代码](https://github.com/code-video-model/CodeVideoModel) · [项目主页](https://code-video-model.github.io/) | 用场景程序指定几何、运动和相机位置。渲染预览约束前期去噪过程，参考图像提供外观信息。 |
| 2024-09-27 | **[PhysGen](https://arxiv.org/abs/2409.18964)**<br>PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation<br>[代码](https://github.com/stevenlsw/physgen) · [项目主页](https://stevenlsw.github.io/physgen/) | 从单张图片估计物体的物理参数，模拟指定力或力矩作用下的刚体运动，再用视频扩散模型细化画面。 |
| 2023-11-21 | **[GPT4Motion](https://arxiv.org/abs/2311.12631)**<br>GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning<br>[代码](https://github.com/jiaxilv/GPT4Motion) | GPT-4 把布料下落等物理事件写成 Blender 脚本，再用模拟得到的运动引导扩散模型生成视频。 |

<a id="software-programs"></a>

## 可执行的软件环境

应用状态和工具行为由可运行的环境实现。智能体可以发出新的动作，并再次检查由此产生的状态。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-10-27 | **[SynthAPI](https://arxiv.org/abs/2610.37648)**<br>Scaling Laws for Tool-Use Agents via Controllable Environment Synthesis | 生成 Python 工具实现、数据库模式和可执行的任务检查函数，再改变工具、任务和数据库的多样性来测量泛化。 |
| 2026-10-22 | **[Trace2World](https://arxiv.org/abs/2610.30792)**<br>Trace2World: Reconstructing App Worlds from Real Interaction Traces for Scalable GUI Agent Training<br>[代码](https://github.com/Tongyi-MAI/trace2app) | 将真实应用的多条操作轨迹整合为共享行为模型，编译成可运行环境，并回放原轨迹检查实现。 |
| 2026-10-19 | **[WildAWM](https://arxiv.org/abs/2610.26828)**<br>Agent World Model in the Wild: Computer-Use Agent Environment Synthesis<br>[代码](https://github.com/MSR-Orchard/WildAWM) | 合成可执行的计算机环境，让图形界面、工具服务和命令行共享状态，支持智能体跨接口完成任务。 |
| 2026-10-12 | **[Davinci-Tool](https://arxiv.org/abs/2610.16867)**<br>Davinci-Tool: Scaling Agentic Tool-Use Supervision with Verifiable Executable Environments<br>[代码](https://github.com/MassLab-SII/Davinci-Tool) | 其环境合成流程生成工具实现、可恢复状态和可执行验证器，可在相同初始状态下比较不同的操作序列。 |
| 2026-04-20 | **[Agent-World (RUC)](https://arxiv.org/abs/2604.18292)**<br>Agent-World: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence<br>[代码](https://github.com/RUC-NLPIR/Agent-World) | 围绕服务场景构建可执行的工具接口和数据库，再利用工具之间的依赖关系合成可验证的任务。 |
| 2026-02-10 | **[Agent World Model (AWM)](https://arxiv.org/abs/2602.10090)**<br>Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning<br>[代码](https://github.com/Snowflake-Labs/agent-world-model) | 合成由 SQL 数据库支撑的工具环境和任务验证器，让智能体通过 MCP 接口读取和修改持久状态。 |
| 2026-01-09 | **[EnvScaler](https://arxiv.org/abs/2601.05808)**<br>EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis<br>[代码](https://github.com/RUC-NLPIR/EnvScaler) | 从状态模式和业务规则生成可调用的 Python 类，检查工具引发的状态变化，并为任务生成规则验证器。 |
| 2025-12-29 | **[Web World Models](https://arxiv.org/abs/2512.23676)**<br>[代码](https://github.com/Princeton-AI2-Lab/Web-World-Models) · [项目主页](https://princeton-ai2-lab.github.io/Web-World-Models/) | 用网页程序实现持久状态和转移规则，再让语言模型依据当前状态生成叙事和内容。 |

<a id="gui"></a>

## 用代码预测界面

模型把动作后的界面写成可渲染代码，再将渲染结果与真实屏幕比较。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-02-10 | **[Code2World](https://arxiv.org/abs/2602.09856)**<br>Code2World: A GUI World Model via Renderable Code Generation<br>[代码](https://github.com/AMAP-ML/Code2World) · [项目主页](https://amap-ml.github.io/Code2World/) | 为移动端操作后的下一屏生成可渲染代码，再利用渲染得到的视觉反馈改进预测。 |
| 2026-02-02 | **[gWorld](https://arxiv.org/abs/2602.01576)**<br>Generative Visual Code Mobile World Models<br>[代码](https://github.com/trillion-labs/gWorld) · [项目主页](https://trillionlabs-gworld.github.io/) | 将移动端操作后的下一屏预测为可执行的网页代码，渲染后与实际屏幕图像比较。 |

<a id="execution"></a>

## 对程序执行过程建模

这里被建模的环境是程序本身。相关方法预测输出、跟踪解释器状态，或用真实执行轨迹训练推理模型。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-03-11 | **[ExecVerify](https://arxiv.org/abs/2603.11226)**<br>ExecVerify: White-Box RL with Verifiable Stepwise Rewards for Code Execution Reasoning<br>[代码](https://github.com/tlx000000001/ExecVerify) | 用解释器记录的轨迹检验模型预测的下一条语句、变量值和最终输出，以逐步奖励训练执行推理。 |
| 2026-03-11 | **[Self-execution simulation](https://arxiv.org/abs/2604.03253)**<br>Self-Execution Simulation Improves Coding Models | 用真实执行生成的自然语言轨迹训练模型，再让模型模拟测试，以筛选候选程序并迭代修正。 |
| 2025-09-30 | **[Meta CWM](https://arxiv.org/abs/2510.02387)**<br>CWM: An Open-Weights LLM for Research on Code Generation with World Models<br>[代码](https://github.com/facebookresearch/cwm) | 用 Python 解释器轨迹和智能体与容器的交互数据进行中期训练，使语言模型能逐步模拟程序状态并推断命令的后果。 |
| 2025-02-11 | **[CodeI/O](https://arxiv.org/abs/2502.07316)**<br>CodeI/O: Condensing Reasoning Patterns via Code Input-Output Prediction<br>[代码](https://github.com/hkust-nlp/CodeIO) · [项目主页](https://codei-o.github.io/) | 执行 Python 函数以获得输入输出对，再训练模型解释并预测输出，或反推能得到指定输出的输入。 |
| 2025-02-10 | **[Dynamic execution scratchpads](https://arxiv.org/abs/2503.05703)**<br>What I cannot execute, I do not understand: Training and Evaluating LLMs on Program Execution Traces | 比较逐行与逐指令的 Python 执行轨迹，检验持续更新的紧凑工作状态能否支持更长的模拟执行。 |
| 2024-04-23 | **[NExT](https://arxiv.org/abs/2404.14662)**<br>NExT: Teaching Large Language Models to Reason about Code Execution | 让模型参照逐行执行时记录的变量值解释错误并提出修复，用通过测试的修复样例进行自训练。 |
| 2023-02-05 | **[LExecutor](https://arxiv.org/abs/2302.02343)**<br>LExecutor: Learning-Guided Execution<br>[代码](https://github.com/michaelpradel/LExecutor) | 当 Python 片段因缺少输入或变量而无法继续运行时，用神经模型预测缺失值并将其注入解释器。 |
| 2023 | **[CodeExecutor](https://aclanthology.org/2023.findings-acl.308)**<br>Code Execution with Pre-trained Language Models<br>[代码](https://github.com/microsoft/CodeBERT/tree/master/CodeExecutor) | 按照难度递增的顺序，用 Python 轨迹训练模型预测实际执行的代码行及其变量值。 |
| 2021-11-30 | **[Execution scratchpads](https://arxiv.org/abs/2112.00114)**<br>Show Your Work: Scratchpads for Intermediate Computation with Language Models | 训练 Transformer 先写出程序的中间执行状态，再根据这些状态预测输出。 |
| 2020 | **[IPA-GNN](https://proceedings.nips.cc/paper_files/paper/2020/hash/62326dc7c4f7b849d6f013ba46489d6c-Abstract.html)**<br>Learning to Execute Programs with Instruction Pointer Attention Graph Neural Networks<br>[代码](https://github.com/google-research/google-research/tree/master/ipagnn) | 在控制流图上用可学习的指令指针传递隐状态，沿可能的执行路径预测程序结果。 |
| 2014-10-17 | **[Learning to Execute](https://arxiv.org/abs/1410.4615)** | 通过课程学习训练 LSTM，让它读取字符级的简单程序并预测输出。 |

<a id="software"></a>

## 学习式软件环境模拟器

用学习模型或提示驱动的模型模拟浏览器、终端或 API，预测一次操作会返回的观测或反馈。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-10-05 | **[Trace2Env](https://arxiv.org/abs/2610.06100)**<br>From Traces to Agentic Worlds: Agentic Language World Models for Interactive Environment Simulation<br>[代码](https://github.com/ruyue0001/trace2env) | 将交互轨迹整理为可检索的环境行为描述，再由世界模型智能体查阅描述、预测观测并维护当前状态。 |
| 2026-06-23 | **[Qwen-AgentWorld](https://arxiv.org/abs/2606.24597)**<br>Qwen-AgentWorld: Language World Models for General Agents<br>[项目主页](https://github.com/QwenLM/Qwen-AgentWorld) | 利用真实交互轨迹学习动作与下一步观测的关系，覆盖终端、代码仓库和工具接口等数字环境。 |
| 2026-02-22 | **[Gecko](https://arxiv.org/abs/2602.19218)**<br>Gecko: A Simulation Environment with Stateful Feedback for Refining Agent Tool Calls<br>[代码](https://github.com/camel-ai/gecko) · [项目主页](https://camel-ai.github.io/gecko/) | 依据工具定义模拟调用和任务状态，允许智能体在实际调用工具前反复检验并修订操作计划。 |
| 2026-02-16 | **[WebWorld (Qwen)](https://arxiv.org/abs/2602.14721)**<br>WebWorld: A Large-Scale World Model for Web Agent Training<br>[代码](https://github.com/QwenLM/WebWorld) | 从浏览器轨迹学习预测 HTML、无障碍树等格式的下一步观测，以支持在模拟环境中训练网页智能体。 |
| 2026-02-03 | **[SWE-World](https://arxiv.org/abs/2602.03419)**<br>SWE-World: Building Software Engineering Agents in Docker-Free Environments<br>[代码](https://github.com/RUCAIBox/SWE-World) | 用轻量文件沙箱处理编辑，并用两个独立模型分别模拟命令反馈、测试报告及任务奖励。 |
| 2025-12-04 | **[GTM](https://arxiv.org/abs/2512.04535)**<br>GTM: Simulating the World of Tools for AI Agents | 用合成的工具调用上下文训练通用响应模型，让智能体在训练时用同一模型模拟多种 API 的返回值。 |
| 2024-11-10 | **[WebDreamer](https://arxiv.org/abs/2411.06559)**<br>Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents<br>[代码](https://github.com/OSU-NLP-Group/WebDreamer) | 用语言模型描述候选浏览器操作的可能结果并对其评分，再在真实页面上执行选定操作。 |
| 2024-10-17 | **[WMA](https://arxiv.org/abs/2410.13232)**<br>Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation<br>[代码](https://github.com/kyle8581/WMA-Agents) | 训练世界模型用自然语言描述浏览器动作会引起哪些变化，再据此选择下一步动作。 |
| 2023-09-25 | **[ToolEmu](https://arxiv.org/abs/2309.15817)**<br>Identifying the Risks of LM Agents with an LM-Emulated Sandbox<br>[代码](https://github.com/ryoungj/ToolEmu) | 根据工具规格和交互历史，用语言模型模拟 API 响应，评估智能体选用工具后可能产生的后果。 |

<a id="benchmark"></a>

## 基准与评测研究

每条说明都给出具体评测对象。部分基准随方法一起发布，可在对应方法的条目中找到。

### 规则与规划

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-07-15 | **[Play-adequacy evaluation](https://arxiv.org/abs/2607.14169)**<br>When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models<br>[代码](https://github.com/JaviMaligno/code-world-models) | 对比模拟器在采样轨迹上的预测与实际对局表现，检验遗漏低频游戏规则如何改变搜索规划器的决策。 |
| 2025-10-22 | **[WorldTest / AutumnBench](https://arxiv.org/abs/2510.19788)**<br>Benchmarking World-Model Learning with Environment-Level Queries<br>[项目主页](https://archanarw.github.io/projects/autumnbench.html) | 在 43 个交互式网格世界中测试探索后能否回答有关可达性及干预后果的问题，评估超越单步预测的环境理解。 |
| 2025-02-18 | **[Text2World](https://arxiv.org/abs/2502.13092)**<br>Text2World: Benchmarking Large Language Models for Symbolic World Model Generation<br>[代码](https://github.com/Aaron617/text2world) · [项目主页](https://text-to-world.github.io/) | 跨数百个规划领域评估从文字生成的 PDDL 世界模型，用多项基于执行的指标检验模型。 |

### 物理仿真

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-11-11 | **[VibePrevisBench](https://arxiv.org/abs/2611.15789)**<br>VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender<br>[代码](https://github.com/vibeprevisbench/vibeprevisbench) | 重新运行 Blender 场景程序以核对隐藏的场景属性，再用视觉语言模型判断这些属性是否体现在渲染画面中。 |
| 2026-10-11 | **[PhySimCode](https://arxiv.org/abs/2610.15722)**<br>PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation<br>[代码](https://github.com/SourajaKundu/PhySimCode) · [项目主页](https://sourajakundu.github.io/PhySimCode/) | 配对视频、Python 仿真程序与参数，分别检查模型能否还原物理规律、数值参数和观测到的运动。 |
| 2026-10-06 | **[WorldSolver](https://arxiv.org/abs/2610.08720)**<br>WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?<br>[代码](https://github.com/sirujiang/WorldSolver) | 在给定场景中留出数值求解器，让智能体补全代码，再从可执行性、渲染行为和物理合理性评估结果。 |
| 2026-10-03 | **[Video2World](https://arxiv.org/abs/2610.04432)**<br>Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos<br>[代码](https://github.com/AetherLabsAI/Video2World) · [项目主页](https://aetherlabsai.github.io/Video2World/) | 从几何、动力学以及目标交互能否实际完成三个方面，评估由机器人或人类演示视频重建的仿真环境。 |
| 2026-10-02 | **[4DCodeBench](https://arxiv.org/abs/2610.03715)**<br>4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes<br>[代码](https://github.com/4DCodeBench/4DCodeBench) · [项目主页](https://4dcodebench.com/) | 要求智能体从真实或合成视频恢复可执行图形程序，场景涵盖形变、流体运动和断裂。 |
| 2026-04-26 | **[PhysCodeBench](https://arxiv.org/abs/2604.23580)**<br>PhysCodeBench: Benchmarking Physics-Aware Symbolic Simulation of 3D Scenes via Self-Corrective Multi-Agent Refinement<br>[项目主页](https://sealical.github.io/physcodebench/) | 用引擎状态断言和守恒量残差检验文本生成的仿真代码，并通过跨引擎评测考察泛化。 |
| 2026-02-11 | **[SimuScene](https://arxiv.org/abs/2602.10840)**<br>Training and Benchmarking Code Generation for Physics-Inspired Animations<br>[代码](https://github.com/Yanan-Wang-cs/SimuScene) · [项目主页](https://yanan-wang-cs.github.io/SimuScene/) | 评估由代码生成的物理现象动画，并以针对渲染运动的问答结果作为训练奖励。 |
| 2026-02-09 | **[VisPhyWorld / VisPhyBench](https://arxiv.org/abs/2602.13294)**<br>VisPhyWorld: Probing Physical Reasoning via Code-Driven Video Reconstruction<br>[代码](https://github.com/TIGER-AI-Lab/VisPhyWorld) · [项目主页](https://tiger-ai-lab.github.io/VisPhyWorld/) | 要求把观测到的物理场景重建为可执行程序，分别评估渲染外观和运动与观测的一致性。 |
| 2024-08-21 | **[SimBench](https://arxiv.org/abs/2408.11987)**<br>SimBench: A Framework for Evaluating and Diagnosing LLM-Based Digital-Twin Generation for Multi-Physics Simulation<br>[代码](https://github.com/uwsbel/ChronoBench) | 通过多轮仿真任务和专家指导的评分流程，评估为 Chrono 多物理场引擎生成的数字孪生。 |

### 交互世界

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-10-10 | **[ExeWorldBench](https://arxiv.org/abs/2610.15166)**<br>ExeWorldBench: Benchmarking Code-Based Executable 3D World Modeling<br>[项目主页](https://helen1p.github.io/ExeWorldBench/) | 从单个机构、组合机构和按目标生成的完整世界三个层次，评估 3D 场景程序的执行效果。 |
| 2026-10-03 | **[Spec2Game](https://arxiv.org/abs/2610.04253)**<br>Spec2Game: Can LLMs Generate Complete Playable Games from Detailed Specifications? | 要求按详细规格生成完整的 Pygame 游戏，用规则变体验证计分、游戏机制和终止条件的实现。 |
| 2026-10-01 | **[IGMWorld / IGMBench](https://arxiv.org/abs/2610.02331)**<br>World Editing: Intervening on Executable Worlds at Increasing Depth<br>[代码](https://github.com/vinesmsuic/IGMWorld) · [项目主页](https://vinesmsuic.github.io/IGMWorld/) | 要求智能体修改已有的 Minecraft 与 Terraria 世界，用可执行检查同时验证目标行为和编辑后应保留的属性。 |

### 程序执行

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-05-10 | **[TraceEval](https://arxiv.org/abs/2605.11006)**<br>An Execution-Verified Multi-Language Benchmark for Code Semantic Reasoning<br>[代码](https://github.com/yikun-li/TraceEval) | 用 Python、JavaScript 和 Java 程序实际触发的函数调用，检验模型能否从源代码恢复运行时调用关系。 |
| 2026-02-07 | **[Debugging Code World Models](https://arxiv.org/abs/2602.07672)** | 在 Python 任务和可控的置换程序中提供真实的下一条命令，区分选错命令与更新错状态所造成的轨迹误差。 |
| 2025-10-03 | **[PLSemanticsBench](https://arxiv.org/abs/2510.03415)**<br>LLMs Lean on Priors, Not Programming Language Semantics<br>[代码](https://github.com/EngineeringSoftware/PLSemanticsBench) · [项目主页](https://engineeringsoftware.github.io/PLSemanticsBench/) | 改变一门精简类 C 语言的形式语义，检验模型能否依指定规则推导最终状态、执行轨迹和各步使用的规则。 |
| 2025-05-31 | **[CodeSense](https://arxiv.org/abs/2506.00750)**<br>CodeSense: a Real-World Benchmark and Dataset for Code Semantic Reasoning<br>[代码](https://github.com/codesense-bench/codesense-codes) · [项目主页](https://codesense-bench.github.io/) | 执行真实 Python、C 和 Java 项目的测试，将采集的轨迹转成运行时行为问题，并从轨迹提取参考答案。 |
| 2024-08-23 | **[CRUXEval-X](https://arxiv.org/abs/2408.13001)**<br>CRUXEval-X: A Benchmark for Multilingual Code Reasoning, Understanding and Execution<br>[代码](https://github.com/CRUXEVAL-X/cruxeval-x) · [项目主页](https://cruxeval-x.github.io/) | 在 19 种编程语言之间翻译等价程序，通过执行测试修复译文，比较不同语言中的输入与输出预测能力。 |
| 2024-03-25 | **[REval](https://arxiv.org/abs/2403.16437)**<br>Reasoning Runtime Behavior of a Program with LLM: How Far Are We?<br>[代码](https://github.com/r-eval/REval) | 检查模型对执行路径、程序状态和输出的预测，并检验这些预测之间是否一致。 |
| 2024-01-05 | **[CRUXEval](https://arxiv.org/abs/2401.03065)**<br>CRUXEval: A Benchmark for Code Reasoning, Understanding and Execution<br>[代码](https://github.com/facebookresearch/cruxeval) · [项目主页](https://crux-eval.github.io/) | 提供 800 个 Python 短函数，分别要求由输入预测输出和由指定输出构造可行输入。 |

### 软件环境

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026 | **[CodeWorldBench](https://codeworldbench.github.io/)**<br>[项目主页](https://codeworldbench.github.io/benchmark.html) | 向参考环境和智能体构建的环境发出相同的隐藏工具调用，在 118 个环境中检查输出、持久状态的变化，以及错误行为是否得到修复。 |
| 2024-07-26 | **[AppWorld](https://arxiv.org/abs/2407.18901)**<br>AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents<br>[代码](https://github.com/StonyBrookNLP/appworld) · [项目主页](https://appworld.dev/) | 手工构建九个共享数据的应用，用需要读取和修改持久状态的跨应用任务评估编程智能体。 |


<a id="survey"></a>

## 综述与研究视角

各综述对世界模型的定义有所不同。比较分类方式时，请先看每篇综述的收录范围。

| 来源日期 | 论文或项目 | 方法或评测内容 |
| --- | --- | --- |
| 2026-12-01 | **[Code World Models survey](https://arxiv.org/abs/2612.01249)**<br>Code World Models: Architectures, Capabilities, and Evaluation | 比较代码在交互视频中承担的规则、物理和持续记忆等职责，并讨论如何用评测区分执行错误和渲染错误。 |
| 2026-07-15 | **[From Pixels to States](https://arxiv.org/abs/2607.14076)**<br>From Pixels to States: Rethinking Interactive World Models as Game Engines | 从游戏引擎的动作、状态与观测循环出发，梳理玩家控制、动作后果的持续性和实时视觉交互。 |
| 2026-06-08 | **[Text world models survey](https://arxiv.org/abs/2606.09032)**<br>Bridging the Agent-World Gap: Text World Models for LLM-based Agents<br>[代码](https://github.com/sustech-nlp/awesome-text-world-models) | 梳理网页、终端和 API 的学习式与代码式转移模型，讨论把模拟器用于智能体训练或评估前应如何检验它。 |
| 2025-03-22 | **[Planning formalizers survey](https://arxiv.org/abs/2503.18971)**<br>LLMs as Planning Formalizers: A Survey for Leveraging Large Language Models to Construct Automated Planning Models | 综述语言模型如何把任务描述写成形式化规划模型，并修订可供自动规划器使用的规约。 |

## Citation

```bibtex
@misc{fang2026awesome,
  author = {Fang, Shuangkang},
  title  = {Awesome Code World Models},
  year   = {2026},
  url    = {https://github.com/Fangkang515/Awesome-Code-World-Models}
}
```
