# ✏️ SVG & Vector Graphics · SVG 与矢量图形

> 一句话：**让 LLM/VLM 直接读写、编辑、反思无限分辨率的矢量代码。**
> 从早期的模板/贝塞尔拟合，到 StarVector / LLM4SVG / OmniSVG 统一建模，再到 CoT 推理（SVGThinker）与渲染反馈闭环（IntroSVG / InternSVG）。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-svg-vector-dark.svg">
  <img src="../assets/spark-svg-vector-light.svg" alt="SVG & Vector Graphics 近 12 周论文发布趋势">
</picture>

[← 统一代码表征](unified-code-gen.md) · [UI 与前端视觉代码 →](ui-web-code.md)

---

## 1. 技术演进

| 阶段 | 代表工作 | 关键思想 |
| :-- | :-- | :-- |
| 代码化范式确立 | StarVector / LLM4SVG | 把图像矢量化建模为代码生成，构建大规模 SVG 数据集 |
| 多模态统一底座 | OmniSVG / InternSVG | 基于 Qwen2.5-VL / InternVL 统一理解、编辑与生成（含动态 SVG） |
| 混合细化与字形 | Chat2SVG / VecGlypher | 结合扩散引导或端到端矢量字形生成 |
| 推理与渲染闭环 | SVGen / SVGThinker / IntroSVG / WildSVG | CoT 分步规划 + 渲染反馈 DPO/RL 自省纠错 |

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2023-12-17 | **StarVector: Generating Scalable Vector Graphics Code from Images and Text** | Juan A. Rodriguez, Abhay Puri et al. | StarVector (CVPR 2025)：将矢量化彻底转化为代码生成任务，并发布 SVG-Stack | [📄 2312.11556](https://arxiv.org/abs/2312.11556) |
| 2024-11-25 | **Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models** | Ronghuan Wu, Wanchao Su et al. | Chat2SVG (CVPR 2025)：LLM 布局原语 + 扩散引导双阶段细化矢量图 | [📄 2411.16602](https://arxiv.org/abs/2411.16602) |
| 2024-12-15 | **Empowering LLMs to Understand and Generate Complex Vector Graphics** | Ximing Xing, Juncheng Hu et al. | LLM4SVG (CVPR 2025)：可学习语义 token 与 SVGX-SFT，让 LLM 懂复杂矢量 | [📄 2412.11102](https://arxiv.org/abs/2412.11102) |
| 2025-04-08 | **OmniSVG: A Unified Scalable Vector Graphics Generation Model** | Yiying Yang, Wei Cheng et al. | OmniSVG (NeurIPS 2025)：基于 Qwen2.5-VL 统一 T2SVG/I2SVG 与 MMSVG-2M | [📄 2504.06263](https://arxiv.org/abs/2504.06263) |
| 2025-08-06 | **SVGen: Interpretable Vector Graphics Generation with Large Language Models** | Feiyu Wang, Zhiyuan Zhao et al. | SVGen：引入 SVG-1M 与 CoT 标注，课程学习 + RL 提升可解释矢量生成 | [📄 2508.09168](https://arxiv.org/abs/2508.09168) |
| 2025-09-29 | **SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation** | Hanqi Chen, Zhongyin Zhao et al. | SVGThinker：CoT 推理驱动的指令对齐 Text-to-SVG 生成 | [📄 2509.24299](https://arxiv.org/abs/2509.24299) |
| 2025-10-13 | **InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models** | Haomin Wang, Jinhui Yin et al. | InternSVG (ICLR 2026)：统一静态、科技插图与动态 SVG 的理解/编辑/生成 | [📄 2510.11341](https://arxiv.org/abs/2510.11341) |
| 2026-02-24 | **WildSVG: Towards Reliable SVG Generation Under Real-Word Conditions** | Marco Terral, Haotian Zhang et al. | WildSVG：面向真实噪声自然图像的鲁棒 SVG 提取与基准 | [📄 2602.21416](https://arxiv.org/abs/2602.21416) |
| 2026-02-25 | **VecGlypher: Unified Vector Glyph Generation with Language Models** | Xiaoke Huang, Bhavul Gauri et al. | VecGlypher：语言模型端到端生成可编辑矢量字体字形 | [📄 2602.21461](https://arxiv.org/abs/2602.21461) |
| 2026-03-10 | **IntroSVG: Learning from Rendering Feedback for Text-to-SVG Generation via an Introspective Generator-Critic Framework** | Feiyu Wang, Jiayuan Yang et al. | IntroSVG：基于渲染反馈的自省式 Generator-Critic + DPO 闭环 | [📄 2603.09312](https://arxiv.org/abs/2603.09312) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-30 | **What Improves a Native Vector Illustration Generator? An Empirical Study of a Set-Flow Model Developed under 43 Blind Pairwise Tests** | Bo-Kai Liao | DreamDraw v40, an open text-to-vector generator that produces layered… | [📄 2612.48847](https://arxiv.org/abs/2612.48847) `cs.CV` |
| 2026-12-24 | **Fetch, Frame, and Focus: Retrieval-Augmented Panoramic-Spotlight Memory for Scalable Vector Graphics Generation** | Qingman Wu, Hanhui Li et al. | Current autoregressive generation of scalable vector graphics (SVG) often struggles to maintain… | [📄 2612.40242](https://arxiv.org/abs/2612.40242) `cs.CV` |
| 2026-12-17 | **Vector Graphics Generation: Structured Visual Program Synthesis, Editing, and Evaluations** | Meng Lou, Linwei Chen et al. | Scalable Vector Graphics (SVG) and related vector formats encode images as editable… | [📄 2612.27804](https://arxiv.org/abs/2612.27804) `cs.CV` |
| 2026-12-11 | **LedgerSVG: Requirement-Ledger Evaluation for Broad-Coverage SVG Generation and Stateful Editing** | Minrui Huang, Miuyi Chan et al. | Multimodal large language models can generate Scalable Vector Graphics (SVG) from text or image… | [📄 2612.18432](https://arxiv.org/abs/2612.18432) `cs.AI` |
| 2026-12-10 | **Beyond Reconstruction: A Multi-Level Benchmark with SVG-Specific Quality Metrics for Image-to-SVG Generation** | Rui Zhang, Junhao Cao et al. | Existing image-to-SVG benchmarks typically focus on individual task settings… | [📄 2612.16386](https://arxiv.org/abs/2612.16386) `cs.CV` |
| 2026-12-10 | **FigArchitect: Multimodal Agent Policies for Native Editable Scientific Figure Generation** | Siyu Yan, Yifan Chang et al. | Scientific figures should accurately convey concepts, equations, data… | [📄 2612.16979](https://arxiv.org/abs/2612.16979) `cs.CV` |
| 2026-12-09 | **StruC: Structured SVG Generation via Contour Latent Flow** | Mingrui Zhao, Pengkai Zhu et al. | Recovering editable vector graphics from a raster image requires inferring the shapes… | [📄 2612.15910](https://arxiv.org/abs/2612.15910) `cs.CV` |
| 2026-12-07 | **PaperAvocado: Text-to-SVG Generation for Academic Illustrations** | MarkX Qian, Biao Wu et al. | Academic methodology diagrams are essential for illustrating model architectures and algorithmi… | [📄 2612.11037](https://arxiv.org/abs/2612.11037) `cs.CL` |
| 2026-11-24 | **FlowVecFont: Scalable Vector Font Generation via Latent Flow Matching** | Takumu Fujioka, Gouhei Tanaka | Fonts are natively represented as vector outlines… | [📄 2611.32327](https://arxiv.org/abs/2611.32327) `cs.CV` |
| 2026-11-18 | **Sightline: Long-Window Speculative Decoding for Fast SVG Generation** | Yanchao Li, Ben Gao et al. | Scalable Vector Graphics (SVG) generation models write a graphic as code with one forward pass… | [📄 2611.23807](https://arxiv.org/abs/2611.23807) `cs.CV` |
| 2026-11-18 | **From Restoration to Redrawing: Revitalizing Ancient Chinese Characters by SVG Code Generation and Editing** | Weiguang Zhang, Linhua Dong et al. | Hanjian manuscripts written on Han Dynasty bamboo and wooden slips are invaluable heritage of a… | [📄 2611.24084](https://arxiv.org/abs/2611.24084) `cs.CV` |
| 2026-11-13 | **Vision-as-a-Tool: Visual Harness for Multimodal Agentic Coding** | Haolin Yang, Wenshan Wu et al. | Multimodal agentic coding requires robust visual reasoning to analyze observations and evaluate… | [📄 2611.17797](https://arxiv.org/abs/2611.17797) `cs.AI` |
| 2026-11-04 | **SVGFaith: A Two-Layer Meta-Evaluation of Faithfulness Metrics for Text-to-SVG Generation** | Guotao Liang, Haitao Zhou et al. | Text-to-SVG systems are commonly evaluated by applying raster-image metrics to rasterised outpu… | [📄 2611.06048](https://arxiv.org/abs/2611.06048) `cs.CV` |
| 2026-09-28 | **DrawingsDreamer: A Unified Multi-View Engineering Drawings Generation Model** | Shurui Liu, Weide Chen et al. | Scalable Vector Graphics (SVG) are essential for modern industrial Computer-Aided Design (CAD)… | [📄 2609.35242](https://arxiv.org/abs/2609.35242) `cs.CV` |
| 2026-09-28 | **IR4RL: Reinforcement Learning from Intermediate Renders for Image-to-Code Generation** | Omri Kaduri, Kate Feingold et al. | Reinforcement learning is increasingly used to post-train vision-language models for image-to-c… | [📄 2609.34587](https://arxiv.org/abs/2609.34587) `cs.CV` |
| 2026-09-24 | **Multimodal Thinking with Renderable Programs** | Sunli Chen, Ding Zhong et al. | Current vision-language models (VLMs) excel at visual content understanding and text-based reas… | [📄 2609.30130](https://arxiv.org/abs/2609.30130) `cs.CV` |
| 2026-09-21 | **RULER: Instance-aware Rubric Rewards for SVG Generation** | Hangyu Ran, Yuhao Zheng et al. | Generating Scalable Vector Graphics (SVG) code from natural-language instructions is an open-en… | [📄 2609.25270](https://arxiv.org/abs/2609.25270) `cs.CV` |
| 2026-09-13 | **Compositional SVG Generation via VLM-Driven Hierarchical Semantic Parsing** | Sehwan Park, Taehoon Kim et al. | While Vision-Language Models (VLMs) excel at visual reasoning, generating structured… | [📄 2609.14657](https://arxiv.org/abs/2609.14657) `cs.CV` |
| 2026-09-05 | **MM-SVGEdit: A Multimodal-Driven SVG Editing for UI Design** | Shibo Yang, Yuqing Gao et al. | In the field of UI design, Scalable Vector Graphics (SVG) is widely used as a design medium… | [📄 2609.06116](https://arxiv.org/abs/2609.06116) `cs.HC` |
| 2026-09-03 | **SVG-Score: Human-Aligned Evaluation of Text-to-SVG Generation** | Marco Cipriano, Leonardo Zini et al. | Scalable Vector Graphics (SVG) generation is attracting increasing attention as generative mode… | [📄 2609.03806](https://arxiv.org/abs/2609.03806) `cs.AI` |
| 2026-08-31 | **CANVAS: Consistency-Aware Navigation via Visual Adaptive Sampling for Long-Context Text-to-SVG Generation** | Yichen Wu, Haoxuan Qu et al. | Autoregressive large models have recently advanced Text-to-SVG generation from simple icons to… | [📄 2608.30689](https://arxiv.org/abs/2608.30689) `cs.CV` |
| 2026-08-27 | **Chart2SVG: Editable SVG Generation from Raster Chart Images** | Jinning Cui, Lu Chen et al. | Chart2SVG, a multimodal large language model that converts static raster charts into structural… | [📄 2608.26544](https://arxiv.org/abs/2608.26544) `cs.LG` |
| 2026-08-26 | **Evaluating Constrained Iterative Refinement for Scalable Vector Graphics Generation with Off-the-Shelf VLMs** | Matthew Perlman, James Beetham et al. | Scalable Vector Graphics (SVGs) power much of the modern visual ecosystem… | [📄 2608.28678](https://arxiv.org/abs/2608.28678) `cs.CV` |
| 2026-08-03 | **SVGEval: A Vision-Grounded Framework for Perceptual-Quality Benchmarking and Evaluation in Text-to-SVG Generation** | Yiming Wang, Ye Chen et al. | Multimodal large models are increasingly used to generate scalable vector graphics (SVG)… | [📄 2608.01977](https://arxiv.org/abs/2608.01977) `cs.CV` |
| 2026-07-30 | **RefineSVG: Visual Feedback-Driven Reinforcement Learning for Image-to-SVG Generation** | Shaobo Liu, Feiqiao Mao et al. | RefineSVG, a single-step closed-loop visual feedback framework that enables multimodal large la… | [📄 2607.27699](https://arxiv.org/abs/2607.27699) `cs.CV` |
| 2026-07-30 | **GVR-Coder: A Visual-Feedback Framework for Structured SVG Generation in Complex Document and Meeting Scenarios** | Yiming Xu, Jihua Kang et al. | In demanding professional environments and meeting review scenarios… | [📄 2607.28073](https://arxiv.org/abs/2607.28073) `cs.LG` |
| 2026-05-25 | **GeoSVG-RL: Geometry-Aware Reinforcement Learning for Layout-Constrained Text-to-SVG Diagram Generation** | Sifan Li, Yujun Cai et al. | Generating structured, editable diagrams remains a significant challenge for contemporary large… | [📄 2605.25447](https://arxiv.org/abs/2605.25447) `cs.CL` |
| 2026-05-02 | **VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation** | Guotao Liang, Zhangcheng Wang et al. | Scalable Vector Graphics (SVG) animation generation is pivotal for professional design due to t… | [📄 2605.01517](https://arxiv.org/abs/2605.01517) `cs.CV` |
| 2026-04-22 | **Render-in-the-Loop: Vector Graphics Generation via Visual Self-Feedback** | Guotao Liang, Zhangcheng Wang et al. | Multimodal Large Language Models (MLLMs) have shown promising capabilities in generating Scalab… | [📄 2604.20730](https://arxiv.org/abs/2604.20730) `cs.CV` |
| 2026-04-18 | **mEOL: Training-Free Instruction-Guided Multimodal Embedder for Vector Graphics and Image Retrieval** | Kyeong Seon Kim, Baek Seong-Eun et al. | Scalable Vector Graphics (SVGs) function both as visual images and as structured code that enco… | [📄 2604.17054](https://arxiv.org/abs/2604.17054) `cs.CV` |
| 2026-04-13 | **LottieGPT: Tokenizing Vector Animation for Autoregressive Generation** | Junhao Chen, Kejun Gao et al. | Despite rapid progress in video generation, existing models are incapable of producing vector a… | [📄 2604.11792](https://arxiv.org/abs/2604.11792) `cs.CV` |
| 2026-04-09 | **Structural Evaluation Metrics for SVG Generation via Leave-One-Out Analysis** | Haonan Zhu, Adrienne Deganutti et al. | SVG generation is typically evaluated by comparing rendered outputs to reference images… | [📄 2604.08809](https://arxiv.org/abs/2604.08809) `cs.LG` |
| 2026-04-06 | **Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling** | Ximing Xing, Ziteng Xue et al. | Recent large language models have shifted SVG generation from differentiable rendering optimiza… | [📄 2604.05072](https://arxiv.org/abs/2604.05072) `cs.LG` |
| 2026-03-17 | **Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning** | Haomin Wang, Qi Wei et al. | With the rapid advancement of vision-language models… | [📄 2603.16189](https://arxiv.org/abs/2603.16189) `cs.CV` |
| 2026-03-13 | **Multimodal OCR: Parse Anything from Documents** | Handong Zheng, Yumeng Li et al. | Multimodal OCR (MOCR), a document parsing paradigm that jointly parses text and graphics into u… | [📄 2603.13032](https://arxiv.org/abs/2603.13032) `cs.CV` |
| 2026-03-10 | **IntroSVG: Learning from Rendering Feedback for Text-to-SVG Generation via an Introspective Generator-Critic Framework** | Feiyu Wang, Jiayuan Yang et al. | Scalable Vector Graphics (SVG) are central to digital design due to their inherent scalability… | [📄 2603.09312](https://arxiv.org/abs/2603.09312) `cs.CV` |
| 2026-02-25 | **VecGlypher: Unified Vector Glyph Generation with Language Models** | Xiaoke Huang, Bhavul Gauri et al. | Vector glyphs are the atomic units of digital typography… | [📄 2602.21461](https://arxiv.org/abs/2602.21461) `cs.CL` |
| 2026-02-24 | **WildSVG: Towards Reliable SVG Generation Under Real-Word Conditions** | Marco Terral, Haotian Zhang et al. | The task of SVG extraction, which consists in translating specific visual inputs from an image… | [📄 2602.21416](https://arxiv.org/abs/2602.21416) `cs.CV` |
| 2026-02-22 | **VectorGym: A Multi-Task Benchmark for SVG Code Generation, Sketching and Editing** | Joan Rodriguez, Haotian Zhang et al. | VectorGym, a comprehensive benchmark suite for Scalable Vector Graphics (SVG) that spans genera… | [📄 2603.29852](https://arxiv.org/abs/2603.29852) `cs.GR` |
| 2026-02-02 | **From Tokens to Numbers: Continuous Number Modeling for SVG Generation** | Michael Ogezi, Martin Bell et al. | For certain image generation tasks, vector graphics such as Scalable Vector Graphics (SVGs) off… | [📄 2602.02820](https://arxiv.org/abs/2602.02820) `cs.LG` |
<!-- table:end papers -->
