# 🎬 Animation & Code-Driven Reasoning · 动画编程与代码驱动视觉推理

> 一句话：**代码既是动态视觉的「导演脚本」，也是视觉推理的「草稿纸」。**
> 一边是 Manimator / ManimCode / ManimAgent 生成可控的数学与科普动画；另一边是 VisProg / ViperGPT / Visual Sketchpad / CodeV 通过写代码、画辅助线和调用视觉工具完成可解释的忠实推理。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-motion-visual-reasoning-dark.svg">
  <img src="../assets/spark-motion-visual-reasoning-light.svg" alt="Animation & Code-Driven Reasoning 近 12 周论文发布趋势">
</picture>

[← 3D / CAD / 着色器](3d-cad-scene.md) · [返回总览 →](../README.md)

---

## 1. 两条合流的主线

- **程序化动画（Manim / Motion Graphics）**：Manimator、ManimCode、ManimAgent、LLM2Manim —— 利用渲染截图做视觉自纠错，生成高质量教育动画。
- **Code-Driven Visual Reasoning**：VisProg → ViperGPT → Visual Sketchpad → CodeV —— 从「看图回答」演进为「写代码裁剪/标注/画草稿再思考」。

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2022-11-18 | **Visual Programming: Compositional visual reasoning without training** | Tanmay Gupta, Aniruddha Kembhavi | VisProg：无需训练的组合式视觉编程奠基工作 | [📄 2211.11559](https://arxiv.org/abs/2211.11559) |
| 2023-03-14 | **ViperGPT: Visual Inference via Python Execution for Reasoning** | Dídac Surís, Sachit Menon et al. | ViperGPT：将复杂视觉查询转化为可解释的 Python 视觉模块调用 | [📄 2303.08128](https://arxiv.org/abs/2303.08128) |
| 2024-06-13 | **Visual Sketchpad: Sketching as a Visual Chain of Thought for Multimodal Language Models** | Yushi Hu, Weijia Shi et al. | Visual Sketchpad (NeurIPS 2024)：用代码绘制辅助线和掩码作为视觉 CoT | [📄 2406.09403](https://arxiv.org/abs/2406.09403) |
| 2025-07-18 | **Manimator: Transforming Research Papers into Visual Explanations** | Samarth P, Vyoman Jain et al. | Manimator：将论文与数学概念转化为结构化场景与可执行 Manim 代码 | [📄 2507.14306](https://arxiv.org/abs/2507.14306) |
| 2025-11-24 | **CodeV: Code with Images for Faithful Visual Reasoning via Tool-Aware Policy Optimization** | Xinhai Hou, Shaoyuan Xu et al. | CodeV (CVPR 2026)：通过代码解释器接口与工具感知策略优化实现忠实视觉推理 | [📄 2511.19661](https://arxiv.org/abs/2511.19661) |
| 2026-11-05 | **ManimCode: Learning Visual Self-Correction for Educational Animation** | Zhengyang Liang, Lizi Liao | ManimCode：结合渲染视觉自纠错的 4B 教育动画代码生成模型 | [📄 2611.08294](https://arxiv.org/abs/2611.08294) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-28 | **CodeVFX: Programmable Proxies for Controllable and Editable Visual Effects** | Yuxuan Zhang, Dongxia Liu et al. | Visual effects (VFX) integrate synthetic events into filmed or generated scenes… | [📄 2612.44984](https://arxiv.org/abs/2612.44984) `cs.CV` |
| 2026-12-17 | **Generative Verification of Evolving Code States for Early Feedback and RL Rewards** | Zihan Ma, Taolin Zhang et al. | Code generation in competitive programming and repository-level engineering is a sequence of de… | [📄 2612.29253](https://arxiv.org/abs/2612.29253) [💻](https://github.com/mazihan880/CodeVerifier) 🤗 |
| 2026-12-07 | **RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation** | Ziyao Zeng, Xinlei Yu et al. | Robots can learn manipulation in simulation, but articulated assets suitable for robotic intera… | [📄 2612.10470](https://arxiv.org/abs/2612.10470) `cs.RO` |
| 2026-12-04 | **CodeV: Taming Video Generation via Agentic Coding** | Longbin Ji, Wenxue Li et al. | Recent advances in video generation are shifting the paradigm from coarse-grained synthesis tow… | [📄 2612.07890](https://arxiv.org/abs/2612.07890) `cs.CV` |
| 2026-11-25 | **Solve Vision with Code: Coding Agents Are Stronger Visual Reasoners Than Video Models** | Dezhi Luo, Fengyuan Yu et al. | Video generation models are increasingly evaluated as visual reasoners: given a first frame and… | [📄 2611.34813](https://arxiv.org/abs/2611.34813) `cs.CV` |
| 2026-11-05 | **ManimCode: Learning Visual Self-Correction for Educational Animation** | Zhengyang Liang, Lizi Liao | Manim supports precise, programmatic video generation… | [📄 2611.08294](https://arxiv.org/abs/2611.08294) `cs.CV` |
| 2026-10-19 | **OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory** | Yu Zhou, Cheng-Fu Yang et al. | Multimodal large language models (MLLMs) have made rapid progress on visual reasoning… | [📄 2610.26860](https://arxiv.org/abs/2610.26860) `cs.CL` |
| 2026-10-15 | **3DCodeVerse: Exploring 3D Worlds as Code** | Yipeng Gao, Ziyao Zeng et al. | 3DCodeVerse, a research ecosystem that enables coding agents to create editable and verifiable… | [📄 2610.22341](https://arxiv.org/abs/2610.22341) `cs.CV` |
| 2026-10-06 | **M3SunAgent: Monocular 3D Spatial Understanding Agent for Metric Depth Estimation and 3D Visual Grounding** | Jinsong Zhang, Kejun Wu et al. | Monocular metric depth estimation and 3D visual grounding represent the two complementary corne… | [📄 2610.07982](https://arxiv.org/abs/2610.07982) `cs.CV` |
| 2026-06-29 | **ManimAgent: Self-Evolving Multimodal Agents for Visual Education** | Wenjia Jiang, Zongyuan Cai et al. | Multi-round reflection lets agents built on large language models recover from failures within… | [📄 2606.30296](https://arxiv.org/abs/2606.30296) `cs.AI` |
| 2026-06-15 | **Scaling LLM Reasoning from Minimal Labels: A Semi-Supervised Framework with a Lightweight Verifier** | Keizo Kato, Chenhui Chu et al. | For the development of Large language models (LLMs)… | [📄 2606.16811](https://arxiv.org/abs/2606.16811) `cs.AI` |
| 2026-06-08 | **Orange Lab: Lowering Barriers to Data Mining through Embedded Interactive Workflows** | Matej Bevec, Aleš Erjavec et al. | While visual programming of data analysis workflows has become an important vehicle for the dem… | [📄 2606.09239](https://arxiv.org/abs/2606.09239) `cs.LG` |
| 2026-06-02 | **TurtleAI: Benchmarking Multimodal Models for Visual Programming in Turtle Graphics** | Chao Wen, Jacqueline Staub et al. | Vision-language models (VLMs) have been explored for visual programming… | [📄 2606.03626](https://arxiv.org/abs/2606.03626) `cs.CV` |
| 2026-05-30 | **Grid Programs: A Two-Dimensional, Variable-Free Model of Computation** | Ezequiel López-Rubio | Grid Programs, a novel model of computation in which programs are finite two-dimensional arrang… | [📄 2606.00692](https://arxiv.org/abs/2606.00692) `cs.PL` |
| 2026-05-13 | **Reward-Weighted On-Policy Distillation with an Open Property-Equivalence Verifier for NL-to-SVA Generation** | Qingyun Zou, Yingze Li et al. | Specialized language models for translating natural language (NL) into SystemVerilog assertions… | [📄 2605.13501](https://arxiv.org/abs/2605.13501) `cs.AR` |
| 2026-05-13 | **NIMO Controller: a self-driving laboratory orchestrator based on the Model Context Protocol** | Naruki Yoshikawa, Ryo Tamura | Self-driving laboratories (SDLs) are attracting increasing attention as a means of accelerating… | [📄 2605.15227](https://arxiv.org/abs/2605.15227) `cs.AI` |
| 2026-04-20 | **Training and Agentic Inference Strategies for LLM-based Manim Animation Generation** | Ravidu Suien Rammuni Silva, Ahmad Lotfi et al. | Generating programmatic animation using libraries such as Manim presents unique challenges for… | [📄 2604.18364](https://arxiv.org/abs/2604.18364) `cs.AI` |
| 2026-04-07 | **LLM2Manim: Pedagogy-Aware AI Generation of STEM Animations** | Aastha Joshi, Hongyi Ke et al. | High-quality STEM animations can be useful for learning… | [📄 2604.05266](https://arxiv.org/abs/2604.05266) `cs.MM` |
| 2026-03-15 | **QiMeng-CodeV-SVA: Training Specialized LLMs for Hardware Assertion Generation via RTL-Grounded Bidirectional Data Synthesis** | Yutong Wu, Chenrui Cao et al. | SystemVerilog Assertions (SVAs) are crucial for hardware verification… | [📄 2603.14239](https://arxiv.org/abs/2603.14239) `cs.CL` |
| 2026-03-01 | **pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning** | Zhanpeng Luo, Ce Zhang et al. | Multi-modal Large Language Models (MLLMs) have demonstrated strong capabilities in general-purp… | [📄 2603.00905](https://arxiv.org/abs/2603.00905) `cs.CV` |
| 2025-12-24 | **Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning** | Shengguang Wu, Xiaohan Wang et al. | Spatial reasoning in 3D scenes requires precise geometric calculations that challenge vision-la… | [📄 2512.20934](https://arxiv.org/abs/2512.20934) `cs.CV` |
<!-- table:end papers -->
