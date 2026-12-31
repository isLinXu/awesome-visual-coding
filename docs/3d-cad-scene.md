# 🧊 3D, CAD, Shader & Scene Code · 3D / CAD / 着色器与场景代码

> 一句话：**用可执行程序构建精确、参数化、可物理交互的三维世界。**
> 覆盖 CadQuery / OpenSCAD 参数化建模、Blender Python 脚本与智能体、SceneScript 结构化场景重建、GLSL 着色器以及 Three.js / WebGL 浏览器原生 3D 世界。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-3d-cad-scene-dark.svg">
  <img src="../assets/spark-3d-cad-scene-light.svg" alt="3D, CAD, Shader & Scene Code 近 12 周论文发布趋势">
</picture>

[← 图表、插图与 TikZ](chart-diagram.md) · [动画编程与代码驱动视觉推理 →](motion-visual-reasoning.md)

---

## 1. 子方向地图

- **参数化 CAD 代码**：Text2CAD、CAD-GPT、CADCodeVerify（VLM 自问自检迭代修改 CadQuery 代码）。
- **Blender & 通用 3D 程序**：BlenderLLM、LL3M（多智能体 + BlenderRAG）、Code Any Shape。
- **结构化场景与可交互世界**：SceneScript、WorldCoder-Bench（Three.js/WebGL + 运行时状态校验）、GLSL Shader 生成。

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2024-03-19 | **SceneScript: Reconstructing Scenes With An Autoregressive Structured Language Model** | Armen Avetisyan, Christopher Xie et al. | SceneScript (Meta)：用自回归结构化语言命令直接重建完整 3D 室内场景 | [📄 2403.13064](https://arxiv.org/abs/2403.13064) |
| 2024-09-25 | **Text2CAD: Generating Sequential CAD Models from Beginner-to-Expert Level Text Prompts** | Mohammad Sadil Khan, Sankalp Sinha et al. | Text2CAD (NeurIPS 2024 Spotlight)：从文本描述端到端生成参数化 CAD 序列 | [📄 2409.17106](https://arxiv.org/abs/2409.17106) |
| 2024-10-07 | **Generating CAD Code with Vision-Language Models for 3D Designs** | Kamel Alrashedy, Pradyumna Tambwekar et al. | CADCodeVerify (ICLR 2025)：VLM 自动生成验证问题迭代修复 3D CAD 代码 | [📄 2410.05340](https://arxiv.org/abs/2410.05340) |
| 2024-12-16 | **BlenderLLM: Training Large Language Models for Computer-Aided Design with Self-improvement** | Yuhao Du, Shunian Chen et al. | BlenderLLM：自改进训练 LLM 生成 Blender CAD 脚本，含 BlendNet/CADBench | [📄 2412.14203](https://arxiv.org/abs/2412.14203) |
| 2024-12-27 | **CAD-GPT: Synthesising CAD Construction Sequence with Spatial Reasoning-Enhanced Multimodal LLMs** | Siyu Wang, Cailian Chen et al. | CAD-GPT (AAAI 2025)：空间推理增强 MLLM 合成 CAD 建模序列 | [📄 2412.19663](https://arxiv.org/abs/2412.19663) |
| 2025-08-11 | **LL3M: Large Language 3D Modelers** | Sining Lu, Guan Chen et al. | LL3M：多智能体 + BlenderRAG 编写可读可编辑的 Blender 3D 代码 | [📄 2508.08228](https://arxiv.org/abs/2508.08228) |
| 2026-06-01 | **WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis** | Shuo Lu, Yinuo Xu et al. | WorldCoder-Bench：评测 Three.js/WebGL 浏览器原生 3D 物理世界代码合成 | [📄 2606.01869](https://arxiv.org/abs/2606.01869) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-29 | **ShaderArt: Image-Conditioned Shader Code Generation with Vision-Language Models** | Leeyam Gabay, Michael Werman | Vision-language models can now translate an image directly into working code… | [📄 2612.47350](https://arxiv.org/abs/2612.47350) `cs.CV` |
| 2026-12-23 | **Code2Object : Benchmarking and Harnessing Agentic 3D Code Generation** | Qinfeng Xiao, Chenhan Jiang et al. | Frontier MLLMs excel at structured mechanical CAD modeling… | [📄 2612.39734](https://arxiv.org/abs/2612.39734) `cs.CV` |
| 2026-12-21 | **PhysCAD: physics-grounded text-to-CAD benchmarking and preference optimization** | Zhijing Yang, Jiahan Chen et al. | Large language models have enabled Text-to-CAD systems that generate editable parametric models… | [📄 2612.35089](https://arxiv.org/abs/2612.35089) `cs.CV` |
| 2026-12-15 | **DraftForge: Dimensioned Engineering Drawings to CadQuery** | Siddhartha Datta | Mechanical parts are still often specified by 2D engineering drawings… | [📄 2612.23643](https://arxiv.org/abs/2612.23643) `cs.AI` |
| 2026-12-10 | **3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications** | Junwei He, Hongbo Ma et al. | Modern 3D generative models produce realistic meshes, radiance fields, and Gaussian splats… | [📄 2612.17181](https://arxiv.org/abs/2612.17181) `cs.GR` [💻](https://github.com/Halley-Lab/Awesome-3D-Coding) |
| 2026-12-07 | **Code Any Shape: Feedforward 3D Program Generation from a Single Image** | Zehan Zheng, Wei Cao et al. | Most 3D shapes are represented as meshes or other dense formats… | [📄 2612.11712](https://arxiv.org/abs/2612.11712) `cs.CV` |
| 2026-12-07 | **VidCADeau: Operation-Grounded Video-to-CAD Generation with Human-Derived Camera Motion** | Husam Jubran, Jürg Alexander Schiffmann | Recovering editable parametric CAD models from video requires inferring not only object geometr… | [📄 2612.10776](https://arxiv.org/abs/2612.10776) `cs.CV` |
| 2026-12-07 | **CADeau: Multimodal Generation of CAD Models from Text and Images** | Husam Jubran, Jürg Alexander Schiffmann | Computer-aided design (CAD) models provide editable geometry for inspection, modification… | [📄 2612.10754](https://arxiv.org/abs/2612.10754) `cs.CV` |
| 2026-12-01 | **VISTA-CAD: Vision-Informed Structured Text-to-Parametric CAD with Deterministic Verification** | Mohammed Musthafa Rafi, Aditya Balu et al. | Large language models (LLMs) can generate parametric CAD programs from text and images… | [📄 2612.02631](https://arxiv.org/abs/2612.02631) `cs.CV` |
| 2026-11-29 | **Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours** | Yichen Yu, Qiao Jin | A VR sketch is drawn in 3D and placed where its object should be… | [📄 2611.39576](https://arxiv.org/abs/2611.39576) `cs.CV` |
| 2026-11-28 | **EvoSkill3D: Benchmarking Skill-Centric Recursive Self-Improvement in 3D Coding Agents** | Bolong Feng, Tianyu He et al. | Recent advances in LLM-based agents have enabled code-driven 3D modeling… | [📄 2611.38648](https://arxiv.org/abs/2611.38648) `cs.CV` |
| 2026-11-28 | **Mining and Simulating Engineer Workflows for Agentic CAD Modeling** | Sunqi Fan, Runqi Yin et al. | Large Language Models (LLMs) are increasingly employed to automate CAD modeling… | [📄 2611.38444](https://arxiv.org/abs/2611.38444) `cs.AI` |
| 2026-11-27 | **ICAD: Search-based Algorithm for CAD Reconstruction** | Albert Garifullin, Nikolay Mayorov et al. | A search-based approach to CAD reverse engineering that recovers a CAD program from a triangle… | [📄 2611.37246](https://arxiv.org/abs/2611.37246) `cs.GR` |
| 2026-11-20 | **From Point Clouds to Engineering Models: Benchmarking Agentic 3D Reconstruction in the Built Environment** | Changyu Du, Stavros Nousias et al. | Coding agents can translate 3D measurements into CAD geometry… | [📄 2611.28197](https://arxiv.org/abs/2611.28197) `cs.AI` |
| 2026-11-06 | **PhyCAD: Physics-Aware Text-to-CAD Generation via Hierarchical Reinforcement Learning** | Yuxin Cui, Weijie Zheng et al. | Language-driven computer-aided design (CAD) generation enables the creation of editable paramet… | [📄 2611.09401](https://arxiv.org/abs/2611.09401) `cs.AI` |
| 2026-11-06 | **Done Is Not Correct: Measuring Silent Failures and Self-Verification Calibration When LLM Agents Take CAD Actions** | Carson Rodrigues, Clive Rodrigues et al. | When a large language model (LLM) agent writes parametric CAD code from a natural-language spec… | [📄 2611.10063](https://arxiv.org/abs/2611.10063) `cs.SE` |
| 2026-11-02 | **Intent2CAD: How Semantic-Parametric Supervision Shapes Text-to-CAD Generation** | Jinbo Yang, Mingyue Yuan et al. | Text-to-CAD generation aims to make CAD modeling more accessible by generating executable CAD p… | [📄 2611.03449](https://arxiv.org/abs/2611.03449) `cs.CV` |
| 2026-10-20 | **From Abstraction to Action: DSLs for Natural Language Abstraction Interpretation and Execution** | Amit Lisha, Reut Tsarfaty | Natural-language instructions often rely on high-level abstractions… | [📄 2610.28311](https://arxiv.org/abs/2610.28311) `cs.CL` |
| 2026-10-16 | **CRAFT: Corrective and Robust Multi-Agent Framework for Text-to-Parametric CAD** | Mohammed Musthafa Rafi, Anushrut Jignasu et al. | Text-to-CAD generation has the potential to make mechanical CAD more accessible… | [📄 2611.00076](https://arxiv.org/abs/2611.00076) `cs.CV` |
| 2026-10-11 | **Rethinking Human Intent-to-CAD: Parametric CAD Model Generation via Cooperative Multi-Task Alignment and Spatial-Aware Reinforcement Learning** | Qingwang Zhang, Jiahao Li et al. | Parametric Computer-Aided-Design (CAD) modeling from human intent remains challenging… | [📄 2610.15681](https://arxiv.org/abs/2610.15681) `cs.CV` |
| 2026-10-08 | **Look Where You Can: Active View Selection for CAD Reconstruction under Occlusion** | Kartik Bali, Mahish Guru et al. | CAD reconstruction methods assume a luxury reality rarely grants: unrestricted visual access to… | [📄 2610.11954](https://arxiv.org/abs/2610.11954) `cs.CV` |
| 2026-10-03 | **CADForge: Agentic Single-View CAD Reconstruction with Explicit Geometry Reasoning** | Keyang Lu, Zhifei Yang et al. | Reconstructing editable parametric CAD models from a single-view image is of great practical va… | [📄 2610.04262](https://arxiv.org/abs/2610.04262) `cs.AI` |
| 2026-10-01 | **StepCAD: Mesh-to-CAD Code Generation via LLM Policy and Geometry-Guided Search** | Ghadi Nehme, Faez Ahmed | Recovering executable CAD programs from 3D meshes is challenging due to the compositional natur… | [📄 2610.03799](https://arxiv.org/abs/2610.03799) `cs.CV` |
| 2026-09-07 | **CIT-CAD: Constraint Intent Tree-based CAD Code Generation and Verification** | Yali Du, Hui Sun et al. | Natural-language Computer-Aided Design (CAD) code generation aims to turn design intent into ex… | [📄 2609.07434](https://arxiv.org/abs/2609.07434) `cs.AI` |
| 2026-09-03 | **LLM-Aided Design for Manufacturing: A Multi-Agent System for Intent-Preserving Redesign of CAD for Improved Manufacturability** | Kojo Welbeck, Xiangyu Shi et al. | Autonomous, intent-preserving Design for Manufacturing (DFM) redesign of CAD parts: given an en… | [📄 2609.05559](https://arxiv.org/abs/2609.05559) `cs.CE` |
| 2026-08-25 | **IterCAD: Iterative Program Repair for CAD Code Generation from Orthographic Views** | Yuchuan Wu, Ke Niu et al. | Generating executable parametric CAD code from dimension-annotated orthographic drawings is a c… | [📄 2608.24020](https://arxiv.org/abs/2608.24020) `cs.CV` |
| 2026-08-25 | **ExpConCAD: Experience-Guided Text-to-CAD Generation from Shape Descriptions with Implicit Spatial Constraints** | Jingyao Liu, Jinkang Tang et al. | Text-to-CAD aims to generate executable CAD programs from natural-language descriptions… | [📄 2608.24760](https://arxiv.org/abs/2608.24760) `cs.CL` |
| 2026-08-24 | **MIRAGE-CAD: Construction-Mediated Multimodal Generation of Executable CAD Programs** | Jizong Zhan | Recovering an executable parametric CAD program from an observed object is fundamentally ambigu… | [📄 2608.28669](https://arxiv.org/abs/2608.28669) `cs.CV` |
| 2026-08-19 | **BIMScript: Material-Aware Structured Scene Programs for BIM Ingestion** | Prakash Kondibhau Naikade, Thomas B. Moeslund et al. | Structured-language models such as SceneScript reconstruct a scene as a short program of parame… | [📄 2608.21447](https://arxiv.org/abs/2608.21447) `cs.CV` |
| 2026-08-06 | **RA-CAD: Learning Post-Execution Critique for State-Aware Text-to-CAD Generation** | Shuhao Yan, Changhao He et al. | Text-to-CAD generation translates natural-language design intent into editable and executable p… | [📄 2608.05714](https://arxiv.org/abs/2608.05714) `cs.AI` |
| 2026-07-30 | **IndustryForge-27B: A Domain-Enhanced Multimodal Foundation Model for Industrial CAD** | Nianchen Deng, Jiaxin Ai et al. | Automating industrial CAD design and manufacturing places distinctive demands on multimodal fou… | [📄 2607.28050](https://arxiv.org/abs/2607.28050) `cs.AI` |
| 2026-07-30 | **Drawing-Recode: Annotation Grounding for Parametric CAD Code Generation from Raster 2D CAD Drawings** | Mingi Kim, Yongjun Kim et al. | Recovering Parametric CAD sequences from raster-format 2D Computer-Aided Design (CAD) drawings… | [📄 2607.27558](https://arxiv.org/abs/2607.27558) `cs.CV` |
| 2026-07-25 | **Wrong Design Intent Is Worse Than Never Conditioning: A Derangement-Control Diagnosis of Header Conditioning in CAD Program Completion** | Yang Xiao | Fine-tuned code LLMs are routinely conditioned on a design-intent specification… | [📄 2607.23191](https://arxiv.org/abs/2607.23191) `cs.LG` |
| 2026-07-09 | **Ortho2CAD: 3D CAD generation from orthographic drawings using vision language models** | Aditya Joglekar, Amit Regmi et al. | Engineering design intent is often communicated through rasterized orthographic drawings… | [📄 2607.08891](https://arxiv.org/abs/2607.08891) `cs.CE` |
| 2026-07-07 | **ArtisanCAD: An Industrial-Level CAD Agent with Expert-Grounded Knowledge Distillation** | Yunhan Xu, Qifeng Wu et al. | Computer-aided design (CAD) for industrial components requires long-horizon procedural modeling… | [📄 2607.05750](https://arxiv.org/abs/2607.05750) `cs.AI` |
| 2026-07-06 | **ASSEMCAD: Production-Ready CAD Assembly Generation from Natural Language** | Yurui Dong, Shu Zou et al. | Recent advances in large language models and programmatic CAD have significantly improved Text-… | [📄 2607.05123](https://arxiv.org/abs/2607.05123) `cs.AI` |
| 2026-07-02 | **Recovery Algorithm for Correlated Errors in Permutation-Invariant Quantum Codes** | Omprakash Chandra, Yingkai Ouyang et al. | Quantum Error Recovery (QER) uses knowledge of the error channel acting on a quantum system to… | [📄 2607.02346](https://arxiv.org/abs/2607.02346) `quant-ph` |
| 2026-06-01 | **WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis** | Shuo Lu, Yinuo Xu et al. | Large language models (LLMs) are increasingly asked not only to write static interfaces… | [📄 2606.01869](https://arxiv.org/abs/2606.01869) `cs.AI` |
| 2026-05-18 | **Text2CAD-Bench: A Benchmark for LLM-based Text-to-Parametric CAD Generation** | Liang Wang, Zhaoyang Xi et al. | Text-to-CAD generation translates natural-language descriptions of 3D parts into executable par… | [📄 2605.18430](https://arxiv.org/abs/2605.18430) `cs.LG` |
| 2026-05-14 | **SR-Platform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis** | Ben Wei Lim, Minh Duc Le et al. | Generating robot simulation environments remains a major bottleneck in simulation-based robot l… | [📄 2605.14700](https://arxiv.org/abs/2605.14700) `cs.RO` |
| 2026-05-11 | **BenchCAD: A Comprehensive, Industry-Standard Benchmark for Programmatic CAD** | Haozhe Zhang, Kaichen Liu et al. | Industrial Computer-Aided Design (CAD) code generation requires models to produce executable pa… | [📄 2605.10865](https://arxiv.org/abs/2605.10865) `cs.AI` |
| 2026-05-07 | **Text-to-CAD Retrieval: a Strong Baseline** | Honghu Pan, Zibo Du et al. | Text-based retrieval of Computer-Aided Design (CAD) models is a critical yet underexplored task… | [📄 2605.05572](https://arxiv.org/abs/2605.05572) `cs.CV` |
| 2026-04-11 | **Learning Hierarchical and Geometry-Aware Graph Representations for Text-to-CAD** | Shengjie Gong, Wenjie Peng et al. | Text-to-CAD code generation is a long-horizon task that translates textual instructions into lo… | [📄 2604.10075](https://arxiv.org/abs/2604.10075) `cs.AI` |
| 2026-03-27 | **CADSmith: Multi-Agent CAD Generation with Programmatic Geometric Validation** | Jesse Barkley, Rumi Loghmani et al. | Existing methods for text-to-CAD generation either operate in a single pass with no geometric v… | [📄 2603.26512](https://arxiv.org/abs/2603.26512) `cs.AI` |
| 2026-03-13 | **Design-Specification Tiling for ICL-based CAD Code Generation** | Yali Du, San-Zhuo Xi et al. | Large language models~(LLMs) have demonstrated remarkable capabilities in code generation… | [📄 2603.12712](https://arxiv.org/abs/2603.12712) `cs.SE` |
| 2026-03-12 | **Towards High-Fidelity CAD Generation via LLM-Driven Program Generation and Text-Based B-Rep Primitive Grounding** | Jiahao Li, Qingwang Zhang et al. | The field of Computer-Aided Design (CAD) generation has made significant progress in recent yea… | [📄 2603.11831](https://arxiv.org/abs/2603.11831) `cs.CV` |
| 2026-02-18 | **CADReasoner: Iterative Program Editing for CAD Reverse Engineering** | Soslan Kabisov, Vsevolod Kirichuk et al. | Computer-Aided Design (CAD) powers modern engineering… | [📄 2603.29847](https://arxiv.org/abs/2603.29847) `cs.GR` |
| 2026-02-18 | **CADEvolve: Creating Realistic CAD via Program Evolution** | Maksim Elistratov, Marina Barannikov et al. | Computer-Aided Design (CAD) delivers rapid, editable modeling for engineering and manufacturing… | [📄 2602.16317](https://arxiv.org/abs/2602.16317) `cs.GR` |
| 2026-02-03 | **Clarify Before You Draw: Proactive Agents for Robust Text-to-CAD Generation** | Bo Yuan, Zelin Zhao et al. | Large language models have recently enabled text-to-CAD systems that synthesize parametric CAD… | [📄 2602.03045](https://arxiv.org/abs/2602.03045) `cs.LG` |
| 2026-01-19 | **STEP-LLM: Generating CAD STEP Models from Natural Language with Large Language Models** | Xiangyu Shi, Junyang Ding et al. | Computer-aided design (CAD) is vital to modern manufacturing… | [📄 2601.12641](https://arxiv.org/abs/2601.12641) `cs.AI` |
| 2025-12-29 | **CME-CAD: Heterogeneous Collaborative Multi-Expert Reinforcement Learning for CAD Code Generation** | Ke Niu, Haiyang Yu et al. | Computer-Aided Design (CAD) is essential in industrial design… | [📄 2512.23333](https://arxiv.org/abs/2512.23333) `cs.CV` |
<!-- table:end papers -->
