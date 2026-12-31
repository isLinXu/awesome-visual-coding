# 📊 Charts, Diagrams & TikZ · 图表、插图与 TikZ

> 一句话：**科研图表与示意图的本质是数据 + 绘图程序。**
> 相比像素生成容易画错数值和标签，用 matplotlib / plotly / Vega-Lite / TikZ / Mermaid 代码生成具有天然精确性与可复现性。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-chart-diagram-dark.svg">
  <img src="../assets/spark-chart-diagram-light.svg" alt="Charts, Diagrams & TikZ 近 12 周论文发布趋势">
</picture>

[← UI 与前端视觉代码](ui-web-code.md) · [3D / CAD / 着色器 →](3d-cad-scene.md)

---

## 1. 两大分支

- **Chart-to-Code**：Plot2Code、ChartMimic、Chart2Code、RealChart2Code —— 评测 LMM 跨模态理解图表并反推出精确绘图脚本的能力。
- **Scientific Vector / TikZ**：AutomaTikZ、DeTikZify、TikZero —— 从文本或手绘草图直接生成语义保持的 LaTeX/TikZ 矢量插图。

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2023-09-30 | **AutomaTikZ: Text-Guided Synthesis of Scientific Vector Graphics with TikZ** | Jonas Belouadi, Anne Lauscher et al. | AutomaTikZ (ICLR 2024)：用 TikZ 合成科学矢量插图，发布 DaTikZ | [📄 2310.00367](https://arxiv.org/abs/2310.00367) |
| 2024-05-13 | **Plot2Code: A Comprehensive Benchmark for Evaluating Multi-modal Large Language Models in Code Generation from Scientific Plots** | Chengyue Wu, Yixiao Ge et al. | Plot2Code (NAACL 2025)：覆盖 matplotlib/plotly 的科学绘图代码基准 | [📄 2405.07990](https://arxiv.org/abs/2405.07990) |
| 2024-05-24 | **DeTikZify: Synthesizing Graphics Programs for Scientific Figures and Sketches with TikZ** | Jonas Belouadi, Simone Paolo Ponzetto et al. | DeTikZify (NeurIPS 2024)：草图与科研图转可编辑 TikZ，引入 MCTS 细化 | [📄 2405.15306](https://arxiv.org/abs/2405.15306) |
| 2024-06-14 | **ChartMimic: Evaluating LMM's Cross-Modal Reasoning Capability via Chart-to-Code Generation** | Cheng Yang, Chufan Shi et al. | ChartMimic (ICLR 2025)：4,800 三元组评测 LMM 图表转代码跨模态推理 | [📄 2406.09961](https://arxiv.org/abs/2406.09961) |
| 2025-10-20 | **From Charts to Code: A Hierarchical Benchmark for Multimodal Models** | Jiahao Tang, Henry Hengyuan Zhao et al. | Chart2Code：层级化图表复现、编辑与长表可视化生成基准 | [📄 2510.17932](https://arxiv.org/abs/2510.17932) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-21 | **Drawing Feynman Diagrams with the TikZ Library feynmangraphz** | Michael Ratz | This article describes feynmangraphz, a TikZ library for drawing Feynman diagrams… | [📄 2612.47853](https://arxiv.org/abs/2612.47853) `hep-ph` |
| 2026-11-30 | **SciChartAlign: Scientific Chart-Message Aligned Dataset and Applications** | Hyeonseok Kang, Hyuk Namgoong et al. | A scientific chart both represents experimental data and serves as evidence for the message an… | [📄 2611.41210](https://arxiv.org/abs/2611.41210) `cs.CL` |
| 2026-11-23 | **Beyond Static Charts: Benchmarking Interactive Chart-to-Code Generation for MLLMs** | Yuhan Bian, Haoyu Liu et al. | In recent years, multimodal large language models (MLLMs) have achieved significant progress in… | [📄 2611.31345](https://arxiv.org/abs/2611.31345) `cs.AI` |
| 2026-11-20 | **Sketch2TikZ: Multi-Reward Reinforcement Learning for Converting Hand-Drawn Sketches to Executable TikZ** | Shubham Paliwal, Arushi Jain et al. | Automatic digitization of hand-drawn sketches into editable formats is crucial for modern docum… | [📄 2611.27620](https://arxiv.org/abs/2611.27620) `cs.CV` |
| 2026-11-07 | **Simple Test-Time Refinement for Plot-to-Code Generation via Visual-Code Diagnostics** | Peiming Guo, Jinpeng Huang et al. | Plot-to-code generation has been greatly advanced by recent multimodal large language models (M… | [📄 2611.10840](https://arxiv.org/abs/2611.10840) `cs.CL` |
| 2026-10-20 | **TriGeoBench: A Multimodal Mathematical Geometry Benchmark with Figures and TikZ** | Jing Wang, Yitong Yang et al. | Multimodal Large Language Models show strong vision-language capabilities… | [📄 2610.27626](https://arxiv.org/abs/2610.27626) `cs.AI` |
| 2026-10-18 | **HistGramBench: Measuring Structural Recovery When Multimodal Models Redraw Historical Mathematical Diagrams as TikZ** | Minh Quang Tran, Carter He et al. | Digital libraries preserve mathematical books printed from the sixteenth to the twentieth centu… | [📄 2611.00081](https://arxiv.org/abs/2611.00081) `cs.CV` |
| 2026-10-10 | **Learning after Execution with Action-Specific Credit** | Yufeng Tian, Jiahao Tang et al. | Execution is often used as terminal feedback: it scores a generated program… | [📄 2610.14573](https://arxiv.org/abs/2610.14573) `cs.AI` |
| 2026-10-09 | **MathVis: Can AI Reason through Drawing? A Benchmark for Mathematical Figure Generation** | Jingjing Wei, Hao Zhao et al. | MathVis, a benchmark designed to evaluate LLMs' ability to visualize frontier mathematical prob… | [📄 2610.12954](https://arxiv.org/abs/2610.12954) `cs.AI` |
| 2026-09-26 | **IChart2Code: Benchmarking Multimodal Large Language Models for Interactive Chart Code Generation** | Xu Zhang, Ling Xu et al. | Interactive chart code generation requires models to reproduce a reference chart's appearance a… | [📄 2609.32413](https://arxiv.org/abs/2609.32413) `cs.SE` |
| 2026-09-21 | **ChartJudgeBench: Evaluating LMM Judges for Chart-to-Code Generation** | Lijian Wu, Henry Hengyuan Zhao et al. | Building strong chart-to-code systems increasingly relies on reinforcement learning… | [📄 2609.24210](https://arxiv.org/abs/2609.24210) `cs.CV` |
| 2026-09-01 | **EdiTikZ: Scientific Figure Editing from Revision Trajectories** | Christian Greisinger, Zhixue Zhao et al. | Vision-language models (VLMs) have shown strong performance in generating scientific figures fr… | [📄 2609.01409](https://arxiv.org/abs/2609.01409) `cs.AI` |
| 2026-08-18 | **REChart: Reasoning-Efficient Chart Editing with Large Reasoning Models** | Yuanbang Liu, Chenxi Ruan et al. | Chart editing requires inferring and modifying visualization code from a reference chart image… | [📄 2608.17414](https://arxiv.org/abs/2608.17414) `cs.CV` |
| 2026-08-16 | **Who Leads Now? Token-Level Modality Arbitration for Chart-to-Code Generation** | Qinghao Fu, Yarong Wang et al. | Chart-to-code generation requires a model to read the fine-grained visual details of a chart an… | [📄 2608.15510](https://arxiv.org/abs/2608.15510) `cs.AI` |
| 2026-08-13 | **Edit2TikZ: A Comprehensive and Challenging Benchmark for Scientific Figure Editing with TikZ** | Zongyun Zhang, Jiacheng Ruan et al. | Although multimodal large language models (MLLMs) have shown substantial potential in visual un… | [📄 2608.13441](https://arxiv.org/abs/2608.13441) `cs.CV` |
| 2026-08-12 | **Diagram-MMU: A Multi-Modal Benchmark for Scientific Diagrams** | Weihao Bo, Shan Zhang et al. | Multimodal Large Language Models (MLLMs) have been growing the capability for scientific writin… | [📄 2608.12262](https://arxiv.org/abs/2608.12262) `cs.CV` |
| 2026-07-06 | **What You See Is What You Get: Observation-Aligned Supervision for Chart-to-Code Generation** | Tianhao Niu, Qingfu Zhu et al. | Chart-to-code generation is commonly trained through supervised fine-tuning on reference plotti… | [📄 2607.04726](https://arxiv.org/abs/2607.04726) `cs.CL` |
| 2026-07-02 | **PairCoder++: Pair Programming as a Universal Paradigm for Verified Code-Driven Multimodal and Structured-Artifact Generation** | Junhao Chen, Xiang Li et al. | Code is the medium through which large language models generate structured artifacts: charts… | [📄 2607.01883](https://arxiv.org/abs/2607.01883) `cs.CL` |
| 2026-06-30 | **UniCoder: Unified Visual-to-Code Generation via Symbolic Rewards and Reference-Guided Code Optimization** | Yaozhi Zheng, Yilei Jiang et al. | Visual-to-Code generation, which transforms scientific plots, vector graphics… | [📄 2606.31732](https://arxiv.org/abs/2606.31732) `cs.CV` |
| 2026-06-09 | **Self-Distillation Policy Optimization via Visual Feedback: Bridging Code and Visual Artifacts** | Haoyu Dong | Code-generating large language models (LLMs) increasingly produce visual artifacts such as char… | [📄 2606.10334](https://arxiv.org/abs/2606.10334) `cs.AI` |
| 2026-05-12 | **ALGOGEN: Tool-Generated Verifiable Traces for Reliable Algorithm Visualization** | Kunpeng Liao, Yuexiao Ma et al. | Algorithm Visualization (AV) helps students build mental models by animating algorithm executio… | [📄 2605.12159](https://arxiv.org/abs/2605.12159) `cs.AI` |
| 2026-04-27 | **Aligned Multi-View Scripts for Universal Chart-to-Code Generation** | Zhihan Zhang, Lizi Liao | Chart-to-code generation converts a chart image into an executable plotting script… | [📄 2604.24559](https://arxiv.org/abs/2604.24559) `cs.CL` |
| 2026-04-24 | **CharTide: Data-Centric Chart-to-Code Generation via Tri-Perspective Tuning and Inquiry-Driven Evolution** | Xiangxi Zheng, Kuang He et al. | Chart-to-code generation demands strict visual precision and syntactic correctness from Vision-… | [📄 2604.22192](https://arxiv.org/abs/2604.22192) `cs.CV` |
| 2026-04-09 | **Imperfect Visual Verification for Code Edition : A Case Study on TikZ** | Charly Reux, Mathieu Acher et al. | LLMs have significantly advanced code generation… | [📄 2606.15693](https://arxiv.org/abs/2606.15693) `cs.SE` |
| 2026-04-07 | **Scientific Graphics Program Synthesis via Dual Self-Consistency Reinforcement Learning** | Juekai Lin, Yun Zhu et al. | Graphics Program Synthesis is pivotal for interpreting and editing visual data… | [📄 2604.06079](https://arxiv.org/abs/2604.06079) `cs.CV` |
| 2026-04-02 | **MM-ReCoder: Advancing Chart-to-Code Generation with Reinforcement Learning and Self-Correction** | Zitian Tang, Xu Zhang et al. | Multimodal Large Language Models (MLLMs) have recently demonstrated promising capabilities in m… | [📄 2604.01600](https://arxiv.org/abs/2604.01600) `cs.AI` |
| 2026-03-26 | **RealChart2Code: Advancing Chart-to-Code Generation with Real Data and Multi-Task Evaluation** | Jiajun Zhang, Yuying Li et al. | Vision-Language Models (VLMs) have demonstrated impressive capabilities in code generation acro… | [📄 2603.25804](https://arxiv.org/abs/2603.25804) `cs.CL` |
| 2026-03-24 | **GeoTikzBridge: Advancing Multimodal Code Generation for Geometric Perception and Reasoning** | Jiayin Sun, Caixia Sun et al. | Multimodal Large Language Models (MLLMs) have recently demonstrated remarkable perceptual and r… | [📄 2603.22687](https://arxiv.org/abs/2603.22687) `cs.CV` |
| 2026-03-13 | **Visual-ERM: Reward Modeling for Visual Equivalence** | Ziyu Liu, Shengyuan Ding et al. | Vision-to-code tasks require models to reconstruct structured visual inputs, such as charts… | [📄 2603.13224](https://arxiv.org/abs/2603.13224) `cs.CV` |
| 2026-03-09 | **Text to Automata Diagrams: Comparing TikZ Code Generation with Direct Image Synthesis** | Ethan Young, Zichun Wang et al. | Diagrams are widely used in teaching computer science courses… | [📄 2603.07936](https://arxiv.org/abs/2603.07936) `cs.CV` |
| 2026-03-03 | **TikZilla: Scaling Text-to-TikZ with High-Quality Data and Reinforcement Learning** | Christian Greisinger, Steffen Eger | Large language models (LLMs) are increasingly used to assist scientists across diverse workflow… | [📄 2603.03072](https://arxiv.org/abs/2603.03072) `cs.AI` |
| 2026-03-02 | **Kruskal-EDS: Edge Dynamic Stratification** | Yves Mercadier | \textbf{Kruskal-EDS} (\emph{Edge Dynamic Stratification})… | [📄 2603.02006](https://arxiv.org/abs/2603.02006) `cs.DS` |
| 2026-02-23 | **De-rendering, Reasoning, and Repairing Charts with Vision-Language Models** | Valentin Bonas, Martin Sinnona et al. | Data visualizations are central to scientific communication, journalism… | [📄 2602.20291](https://arxiv.org/abs/2602.20291) `cs.CV` |
| 2026-02-11 | **Chart Specification: Structural Representations for Incentivizing VLM Reasoning in Chart-to-Code Generation** | Minggui He, Mingchen Dai et al. | Vision-Language Models (VLMs) have shown promise in generating plotting code from chart images… | [📄 2602.10880](https://arxiv.org/abs/2602.10880) `cs.CV` |
| 2026-01-07 | **SciFig: Towards Automating Editable Figure Generation for Scientific Papers** | Siyuan Huang, Yifan Zhou et al. | High-quality methodology figures are central to scientific communication… | [📄 2601.04390](https://arxiv.org/abs/2601.04390) `cs.AI` |
<!-- table:end papers -->
