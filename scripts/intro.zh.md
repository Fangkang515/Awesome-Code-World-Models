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
