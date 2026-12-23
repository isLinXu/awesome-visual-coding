# 🌐 UI, Web & Frontend Code · UI 与前端视觉代码

> 一句话：**从「看图写网页」到「多轮局部重构」与「可渲染的 GUI 世界模型」。**
> HTML/CSS/Tailwind/React 是天然带布局引擎和文字渲染保真度的视觉编程语言。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-ui-web-code-dark.svg">
  <img src="../assets/spark-ui-web-code-light.svg" alt="UI, Web & Frontend Code 近 12 周论文发布趋势">
</picture>

[← SVG 与矢量图形](svg-vector.md) · [图表、插图与 TikZ →](chart-diagram.md)

---

## 1. 这条赛道在解决什么

- **Screenshot / Sketch → Code**：Design2Code、WebSight、Web2Code 建立了数据集与视觉对齐评测指标。
- **多轮迭代工程**：MT-Web2Code 等把任务推进到缺陷修复、区域重构与增量编辑。
- **Generative Visual Code World Models**：用可渲染 HTML/CSS 预测 GUI 未来状态，避免像素扩散导致的文字扭曲。

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2024-03-05 | **Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering** | Chenglei Si, Yanzhe Zhang et al. | Design2Code (NAACL 2025)：首个真实网页截图到 HTML/CSS 的评测基准 | [📄 2403.03163](https://arxiv.org/abs/2403.03163) |
| 2024-03-14 | **Unlocking the conversion of Web Screenshots into HTML Code with the WebSight Dataset** | Hugo Laurençon, Léo Tronchon et al. | WebSight：200 万合成 HTML-截图配对数据集，奠定 VLM 前端训练底座 | [📄 2403.09029](https://arxiv.org/abs/2403.09029) |
| 2024-06-28 | **Web2Code: A Large-scale Webpage-to-Code Dataset and Evaluation Framework for Multimodal LLMs** | Sukmin Yun, Haokun Lin et al. | Web2Code：大规模网页转代码数据集与多模态评测框架 | [📄 2406.20098](https://arxiv.org/abs/2406.20098) |
| 2026-08-04 | **MT-Web2Code: Benchmarking Coding Agents on Multi-Turn Regional Reconstruction and Localized Modification** | Qiming Li, Shujie Hu et al. | MT-Web2Code：把网页视觉编码推进到多轮局部重建与迭代修改 | [📄 2608.03474](https://arxiv.org/abs/2608.03474) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-18 | **IterUI: Learning DOM-Grounded Local Visual Code Editing for UI-to-Code** | Guanzhong He, Yunjia Qi et al. | Vision-language models (VLMs) can generate executable webpages from UI screenshots… | [📄 2612.30813](https://arxiv.org/abs/2612.30813) `cs.CV` |
| 2026-11-30 | **Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing** | Hexuan Wang, Zixian Ma et al. | Reinforcement learning for image-to-code generation typically rewards the overall visual simila… | [📄 2612.00307](https://arxiv.org/abs/2612.00307) `cs.CV` |
| 2026-11-23 | **Nemotron-Labs-VisualCreation: Pixel as Code for Agentic Visual Creation** | Guo Chen, Fuxiao Liu et al. | Visual creation demands expressive imagery together with precise control over text, layout… | [📄 2611.31358](https://arxiv.org/abs/2611.31358) `cs.CV` |
| 2026-11-18 | **Are LLMs producing the sum of the web's parts? Structurally comparing model and human visual corpora** | Hamidah Oderinwale, Eliana Gelman | Generative models can produce individual artifacts that closely approximate web-made ones… | [📄 2612.04369](https://arxiv.org/abs/2612.04369) `cs.SI` |
| 2026-11-09 | **LiveWorkspace: Externalizing Visual Understanding as Persistent Shared State for Screenshot-to-Code Agents** | Shijun Xiao, Zonghui Yang et al. | Screenshot-to-Code requires coding agents to sustain visual understanding across code generatio… | [📄 2611.12112](https://arxiv.org/abs/2611.12112) `cs.SE` |
| 2026-10-13 | **State-Aware Generation of Deployable Websites from Visual Prototypes and Requirements** | Ruwei Pan, Junlei Shen et al. | Generating deployable websites from visual prototypes and textual requirements is increasingly… | [📄 2610.17861](https://arxiv.org/abs/2610.17861) `cs.SE` |
| 2026-08-25 | **Rubrics as Visual-Repair Context for Self-Evolving UI-to-Code Generation** | Tianyi Xiong, Zhengyuan Yang et al. | Large vision-language models have shown strong progress in UI-to-code generation… | [📄 2608.24138](https://arxiv.org/abs/2608.24138) `cs.CV` |
| 2026-08-24 | **Secret MCP: Evidence-Bounded and Context-Isolated Design Specification Generation from Web Screenshots** | Yeongjin Jo | Screenshot-to-code systems optimize for rendered implementations… | [📄 2608.24944](https://arxiv.org/abs/2608.24944) `cs.SE` |
| 2026-08-12 | **From Visual Widgets to UI Code: Efficient Tool-Grounded Generation** | Houston H. Zhang, Tao Zhang et al. | Existing screenshot-to-code systems face a trade-off between flexibility and controllability… | [📄 2608.12611](https://arxiv.org/abs/2608.12611) `cs.CV` |
| 2026-08-04 | **MT-Web2Code: Benchmarking Coding Agents on Multi-Turn Regional Reconstruction and Localized Modification** | Qiming Li, Shujie Hu et al. | Recent advances in Large Vision-Language Models (LVLMs) have demonstrated impressive capabiliti… | [📄 2608.03474](https://arxiv.org/abs/2608.03474) `cs.CV` |
| 2026-08-04 | **Pattern over Pixels: Measuring Pattern Completion Bias in Multimodal Code Generation** | Khai-Nguyen Nguyen, Oscar Chaparro et al. | Multimodal large language models (MLLMs) are increasingly used to translate webpage screenshots… | [📄 2608.03691](https://arxiv.org/abs/2608.03691) `cs.SE` |
| 2026-07-07 | **UI2App: Benchmarking Visual Interaction Inference in Executable Web Application Generation** | Grace Man Chen, Litao Guo et al. | Large language models (LLMs) have demonstrated growing competence in generating web pages from… | [📄 2607.06306](https://arxiv.org/abs/2607.06306) `cs.SE` |
| 2026-04-10 | **UIPress: Bringing Optical Token Compression to UI-to-Code Generation** | Dasen Dai, Shuoqi Li et al. | UI-to-Code generation requires vision-language models (VLMs) to produce thousands of tokens of… | [📄 2604.09442](https://arxiv.org/abs/2604.09442) `cs.CL` |
| 2026-04-07 | **Vision-Guided Iterative Refinement for Frontend Code Generation** | Hannah Sansford, Derek H. C. Law et al. | Code generation with large language models often relies on multi-stage human-in-the-loop refine… | [📄 2604.05839](https://arxiv.org/abs/2604.05839) `cs.AI` |
| 2026-04-04 | **From UI to Code: Mobile Ad Regulation via LLM Unified Static-Dynamic Analysis** | Shang Ma, Yanfang Ye et al. | Mobile advertisements (ads) fuel the app economy… | [📄 2604.03561](https://arxiv.org/abs/2604.03561) `cs.SE` |
| 2026-03-27 | **Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification** | Zehai He, Wenyi Hong et al. | Recent advances in large language models have improved the capabilities of coding agents… | [📄 2603.26648](https://arxiv.org/abs/2603.26648) `cs.SE` |
| 2026-03-18 | **SPRITE: From Static Mockups to Engine-Ready Game UI** | Yunshu Bai, RuiHao Li et al. | Game UI implementation requires translating stylized mockups into interactive engine entities… | [📄 2604.18591](https://arxiv.org/abs/2604.18591) `cs.HC` |
| 2026-02-22 | **ComUICoder: Component-based Reusable UI Code Generation for Complex Websites via Semantic Segmentation and Element-wise Feedback** | Jingyu Xiao, Jiantong Qin et al. | Multimodal Large Language Models (MLLMs) have demonstrated strong performance on the UI-to-code… | [📄 2602.19276](https://arxiv.org/abs/2602.19276) `cs.SE` |
| 2026-02-05 | **VisRefiner: Learning from Visual Differences for Screenshot-to-Code Generation** | Jie Deng, Kaichun Yao et al. | Screenshot-to-code generation aims to translate user interface screenshots into executable fron… | [📄 2602.05998](https://arxiv.org/abs/2602.05998) `cs.CV` |
| 2025-12-23 | **VSA:Visual-Structural Alignment for UI-to-Code** | Xian Wu, Ming Zhang et al. | The automation of user interface development has the potential to accelerate software delivery… | [📄 2512.20034](https://arxiv.org/abs/2512.20034) `cs.IR` |
<!-- table:end papers -->
