# 🧩 Unified Code-as-Representation · 统一代码表征与全模态生成

> 一句话：**Coding 会统一一切。**
> 不再为图像、视频、音频、文本分别设计互不相通的潜空间与编解码器，而是把一切模态都表示为**统一、可执行、可渲染、可编辑的纯代码**。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-unified-code-gen-dark.svg">
  <img src="../assets/spark-unified-code-gen-light.svg" alt="Unified Code-as-Representation 近 12 周论文发布趋势">
</picture>

[← 返回总览](../README.md) · [SVG 与矢量图形 →](svg-vector.md)

---

## 1. 核心范式跃迁

```
独立编码器 / 潜空间 (CLIP + VAE + Codec)
        │
        ▼
统一离散 Token (Chameleon / Emu3 / AnyGPT)
        │
        ▼
统一可执行代码 (Qwen-SVG / OmniSyntax / Visual Code World Models)
  · CodeImage    → 矢量路径、渐变、布局
  · CodeVideo    → CSS Keyframes / JS 动画状态变换
  · CodeLanguage → 排版字符与轮廓
  · CodeAudio    → MDCT 压缩 + 内嵌 JS 动态合成
```

## 2. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-09 | **Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation** | Zekai Zhang, Yanran Zhang et al. | Qwen-SVG：用纯代码（扩展 SVG）统一视觉、语言与音频生成的里程碑 | [📄 2612.15631](https://arxiv.org/abs/2612.15631) |
| 2026-12-09 | **OmniSyntax: Code as a Unified Multimodal Representation for Agents** | Yuanhao Ban, Hengguang Zhou et al. | OmniSyntax：提出将代码作为智能体的统一多模态表征，告别模态专属编码器 | [📄 2612.15424](https://arxiv.org/abs/2612.15424) |
<!-- table:end classics -->

## 3. 📄 自动跟踪的最新论文

> 每日由 GitHub Actions 从 arXiv 与 HuggingFace Daily Papers 抓取、打分、去重后写入；按提交日期倒序，表内最多保留 1000 条，更早的仍留在 `data/papers.json`。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-28 | **Code2Pref: Visual Code as an Interface for Constructing Multimodal Preference** | Tianyi Xiong, Chenxi Liu et al. | Reward models are essential for evaluating and aligning visual generative models… | [📄 2612.45136](https://arxiv.org/abs/2612.45136) `cs.CV` |
| 2026-12-23 | **Visual Coding: From Human Intent to Executable Visual Artifacts** | Yuzhu Wang, Tianfei Ren et al. | Visual coding translates human intent into visual artifacts by generating, editing… | [📄 2612.39129](https://arxiv.org/abs/2612.39129) `cs.AI` |
| 2026-12-18 | **PITA: Unified Multimodal Flow Modeling in Raw Pixel Space** | Yi Zhang, Run Luo et al. | Unified continuous multimodal flows model images and text inside a single flow-matching Transfo… | [📄 2612.30448](https://arxiv.org/abs/2612.30448) [💻](https://github.com/yizhangagi/PITA) 🤗 |
| 2026-12-12 | **CoTAG: Post-Training Visual Autoregressive Models in Native Code Space** | Chao Tang, Ye Tian et al. | Post-training an autoregressive (AR) image generator with reinforcement learning currently requ… | [📄 2612.20154](https://arxiv.org/abs/2612.20154) `cs.CV` |
| 2026-12-09 | **Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation** | Zekai Zhang, Yanran Zhang et al. | Language conveys meaning through characters, images and videos capture appearance and motion in… | [📄 2612.15631](https://arxiv.org/abs/2612.15631) `cs.AI` [💻](https://github.com/QwenLM/Qwen-SVG) |
| 2026-12-09 | **OmniSyntax: Code as a Unified Multimodal Representation for Agents** | Yuanhao Ban, Hengguang Zhou et al. | Multimodal models typically require a dedicated encoder and alignment training for each new mod… | [📄 2612.15424](https://arxiv.org/abs/2612.15424) `cs.LG` |
| 2026-12-09 | **Code-Native Visual Intelligence** | Zechuan Zhang, Anmin Liu et al. | Visual outputs in AI typically come from trained neural decoders or scripts that call external… | [📄 2612.14575](https://arxiv.org/abs/2612.14575) `cs.CV` |
| 2026-12-04 | **A Large Scale Study to Understand Unreal Engine Blueprint Visual Scripting** | Kalvin Eng, Abram Hindle | Video game development increasingly relies on visual programming languages like Unreal Engine's… | [📄 2612.06767](https://arxiv.org/abs/2612.06767) `cs.SE` |
| 2026-11-29 | **CineCoder: Training Visual Coding Agents via Agentic RL for Consistent Multi-Shot Video Generation** | Zexuan Yan, Yue Ma et al. | Recent advances in video diffusion models and LLM-driven coding agents have enabled promising p… | [📄 2611.39699](https://arxiv.org/abs/2611.39699) `cs.CV` |
| 2026-11-27 | **Bowerbird: Evolving and Internalizing Behavioral Strategies for Long-Horizon Visual Coding** | Hai-Long Sun, Chenglei Wang et al. | Multimodal agents can now develop websites from reference screenshots through long-horizon work… | [📄 2611.37943](https://arxiv.org/abs/2611.37943) `cs.CV` |
| 2026-11-26 | **GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development** | Yusong Sun, Jingtan Chen et al. | Games are a compelling showcase for frontier coding agents… | [📄 2611.36351](https://arxiv.org/abs/2611.36351) `cs.AI` |
| 2026-10-26 | **UMM-JEPA: Generative Pretraining via Masked Next-Scale Representation Prediction for Unified Multimodal Models** | Yucheng Zhou, Yunjia Xi et al. | Unified multimodal models can support both visual understanding and generation… | [📄 2611.18668](https://arxiv.org/abs/2611.18668) `cs.CV` |
| 2026-10-16 | **RAP: A Dataset for Paper-to-Poster Generation via Declarative Markup from Human-Crafted Exemplars** | Haonan Han, Yukang Lin et al. | Making a conference poster is visual coding in miniature: an entire paper must be compressed on… | [📄 2610.23230](https://arxiv.org/abs/2610.23230) `cs.CV` |
| 2026-10-13 | **How Far Can Coding Agents Go in Visual Generation?** | Hengguang Zhou, Yuanhao Ban et al. | Modern image generation largely relies on specialized generative models that leave the process… | [📄 2610.19025](https://arxiv.org/abs/2610.19025) `cs.CV` |
| 2026-10-12 | **Making Language the Low-Rate Code of Vision: Successive Refinement from Words to Pixels** | Ruilin Gong, Hao Gong | An ordered visual code lets a short prefix stand in for an image… | [📄 2610.16552](https://arxiv.org/abs/2610.16552) `cs.AI` |
| 2026-10-07 | **From Pixel to Coding: Evaluating the Figure Reproduction Capabilities of MLLMs** | Zijian Chen, Zhengyu Chen et al. | Multimodal Large Language Models (MLLMs) have demonstrated impressive capabilities in both visu… | [📄 2610.10066](https://arxiv.org/abs/2610.10066) `cs.CV` |
| 2026-08-31 | **PPTBench: Can Coding Agents Reconstruct the Visual World through Structured, Editable Slides** | Xiaoqiu Wang, Yizhe Chi et al. | Coding agents are increasingly moving beyond text-based software tasks to reconstruct visual ta… | [📄 2609.29718](https://arxiv.org/abs/2609.29718) `cs.CL` |
| 2026-08-28 | **CommerceVibe: Learning to Design E-Commerce Creatives as Executable Visual Code via Dual-Feedback Reinforcement Learning** | Yajiao Xu, Jin Zhang et al. | High-quality e-commerce creatives are essential for presenting products and conveying marketing… | [📄 2608.27893](https://arxiv.org/abs/2608.27893) `cs.CV` |
| 2026-08-18 | **Code as Representation: A Compilable Parsing Paradigm for Academic Documents** | Rihui Jin, Jun Wang et al. | Academic papers are a primary carrier of scientific knowledge… | [📄 2608.17550](https://arxiv.org/abs/2608.17550) `cs.CV` |
| 2026-08-17 | **TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation** | Xiaoan Liu, Lichen Ma et al. | Cross-border e-commerce image translation is essential for global retail… | [📄 2608.16284](https://arxiv.org/abs/2608.16284) `cs.CV` |
| 2026-07-22 | **Nova3D: Code-Native Generation of Programmable 3D Assets** | Nimra Noor, Muhammad Bilal et al. | Current 3D generative models mostly produce a final surface: a visually strong but largely opaq… | [📄 2607.22738](https://arxiv.org/abs/2607.22738) `cs.GR` |
| 2026-06-26 | **UNICS: Multilingual Code Search via Unified Pseudocode and Contrastive Transfer Learning** | Ye Fan, Jidong Ge et al. | While pre-trained models have achieved remarkable success in code search… | [📄 2606.27747](https://arxiv.org/abs/2606.27747) `cs.SE` |
| 2026-06-16 | **FllumaOne: A Code-Native Multimodal CAD Dataset with Executable Programs and Kernel-Validated Feature Histories** | Jizong Zhan | Parametric computer-aided design records both final geometry and the ordered construction histo… | [📄 2606.17696](https://arxiv.org/abs/2606.17696) `cs.AI` |
| 2026-06-16 | **Unified Multimodal Autoregressive Modeling with Shared Context-Visual Tokenizer is Key to Unification** | Wujian Peng, Lingchen Meng et al. | Unified Multimodal Modeling aims to integrate visual understanding and generation within a sing… | [📄 2606.18249](https://arxiv.org/abs/2606.18249) `cs.CV` |
| 2026-06-15 | **LLM-based Visual Code Completion for Aerospace Geometric Design** | Hau Kit Yong, Robert Marsh et al. | Recent advances in both Large Language Models (LLMs) and Vision Language Models (VLMs) have see… | [📄 2606.16806](https://arxiv.org/abs/2606.16806) `cs.CL` |
| 2026-06-01 | **AdaCodec: A Predictive Visual Code for Video MLLMs** | Haowen Hou, Zhen Huang et al. | Video is temporally redundant: adjacent frames usually share most objects, background… | [📄 2606.02569](https://arxiv.org/abs/2606.02569) `cs.CV` |
| 2026-05-29 | **TeachObs: A Human-Validated Benchmark for Multimodal Teaching Observation and Model Evaluation** | Yeil Jeong, Youngjin Yoo et al. | Classroom videos contain observable teaching practices… | [📄 2605.30673](https://arxiv.org/abs/2605.30673) `cs.CL` |
| 2026-05-09 | **When LLMs Team Up: A Coordinated Attack Framework for Automated Cyber Intrusions** | Minfeng Qi, Tianqing Zhu et al. | Automated intrusion-style workflows require LLM agents to reason over partial observations… | [📄 2605.08763](https://arxiv.org/abs/2605.08763) `cs.CR` |
| 2026-04-09 | **An Eye for Trust: An Exploration of Developers' Trust Perceptions Through Urgency and Reputation** | Sara Yabesi, Mahta Amini et al. | Code reuse is a widespread practice across software development projects… | [📄 2604.08713](https://arxiv.org/abs/2604.08713) `cs.SE` |
| 2026-02-15 | **GUI-GENESIS: Automated Synthesis of Efficient Environments with Verifiable Rewards for GUI Agent Post-Training** | Yuan Cao, Dezhi Ran et al. | Post-training GUI agents in interactive environments is critical for developing generalization… | [📄 2602.14093](https://arxiv.org/abs/2602.14093) `cs.AI` |
| 2026-02-06 | **DesignAsCode: Bridging Structural Editability and Visual Fidelity in Graphic Design Generation** | Ziyuan Liu, Shizhao Sun et al. | Graphic design generation demands a delicate balance between high visual fidelity and fine-grai… | [📄 2602.17690](https://arxiv.org/abs/2602.17690) `cs.GR` |
| 2026-02-02 | **Generative Visual Code Mobile World Models** | Woosung Koh, Sungjun Han et al. | Mobile Graphical User Interface (GUI) World Models (WMs) offer a promising path for improving m… | [📄 2602.01576](https://arxiv.org/abs/2602.01576) `cs.LG` |
| 2026-01-28 | **Compression Tells Intelligence: Visual Coding, Visual Token Technology, and the Unification** | Xin Jin, Jinming Liu et al. | "Compression Tells Intelligence", is supported by research in artificial intelligence… | [📄 2601.20742](https://arxiv.org/abs/2601.20742) `cs.CV` |
| 2026-01-14 | **SpikeVAEDiff: Neural Spike-based Natural Visual Scene Reconstruction via VD-VAE and Versatile Diffusion** | Jialu Li, Taiyan Zhou | Reconstructing natural visual scenes from neural activity is a key challenge in neuroscience an… | [📄 2601.09213](https://arxiv.org/abs/2601.09213) `cs.CV` |
<!-- table:end papers -->
