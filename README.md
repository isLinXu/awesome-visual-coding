# Awesome Visual Coding [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Awesome Visual Coding — Coding 会统一一切">
</picture>

**自动跟踪「Visual Coding / 视觉编码」前沿进展的开源情报站。**

我们相信：**Visual Coding 是未来多模态的终局方向，Coding 会统一一切。**
从 **Qwen-SVG** 用纯代码统一视觉、语言与音频生成，到 **SVG / UI / 图表 / TikZ / 3D / CAD / Shader / Manim**，
再到以代码解释器和视觉草稿为核心的 **Code-Driven Visual Reasoning**，本仓库每天由 GitHub Actions
从 arXiv、HuggingFace Daily Papers 与 GitHub 自动抓取、打分、去重、归类，更新论文库、项目增速榜与周报。

[![Last Commit](https://img.shields.io/github/last-commit/isLinXu/awesome-visual-coding?color=blue)](https://github.com/isLinXu/awesome-visual-coding/commits)
[![Track](https://img.shields.io/github/actions/workflow/status/isLinXu/awesome-visual-coding/track.yml?label=track)](.github/workflows/track.yml)
[![Build](https://img.shields.io/github/actions/workflow/status/isLinXu/awesome-visual-coding/deploy.yml?label=pages)](.github/workflows/deploy.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab.svg)](scripts)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Auto Update](https://img.shields.io/badge/update-daily-orange.svg)](.github/workflows/track.yml)

| 收录论文 | 近 7 天新论文 | 跟踪仓库 | 累计 star |
| --: | --: | --: | --: |
| <!--STATS:papers-->193<!--/STATS:papers--> 篇 | <!--STATS:papers_new-->+5<!--/STATS:papers_new--> | <!--STATS:repos-->121<!--/STATS:repos--> 个 | <!--STATS:stars-->173,391<!--/STATS:stars--> |

> 最后自动更新：<!--STATS:updated-->2026-12-23<!--/STATS:updated-->

🔗 **姊妹仓库与相关项目：**
[awesome-native-multimodal-models](https://github.com/isLinXu/awesome-native-multimodal-models) ·
[awesome-visual-reasoning](https://github.com/isLinXu/awesome-visual-reasoning)

---

## 为什么是 Visual Coding？

| 维度 | 传统像素 / 潜空间生成 | Visual Coding（代码作为统一表征） |
| :--- | :--- | :--- |
| 表征空间 | 像素、VQ token、Diffusion 潜变量 | 可执行代码（SVG / HTML / TikZ / Python / CAD / GLSL / JS） |
| 可编辑性 | 局部修改困难、易产生伪影 | 结构化、语义化、可直接按行修改和版本管理 |
| 精确性 | 文字、几何、布局、数据数值易出错 | 像素级精确排版、参数化几何与严格数学约束 |
| 统一性 | 各模态常需独立编解码器 | **一份文档可同时描述图、文、动画、3D、物理甚至音频（如 Qwen-SVG）** |
| 验证闭环 | 难以符号化验证 | 编译/执行 → 渲染成图 → VLM 自检 / DPO / RL 强化 |

```
                          ┌───────────────────────────────────────────┐
                          │   🧩 统一代码表征 (Unified Code-as-Rep)    │
                          │       Qwen-SVG · OmniSyntax · WorldCode   │
                          └────────────────────┬──────────────────────┘
                                               │ 可执行、可编辑、可验证
           ┌──────────────────┬────────────────┼──────────────────┬──────────────────┐
           ▼                  ▼                ▼                  ▼                  ▼
  ┌─────────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────────┐ ┌─────────────────┐
  │ ✏️ SVG & 矢量    │ │ 🌐 UI & Web  │ │ 📊 图表/TikZ │ │ 🧊 3D/CAD/Shader │ │ 🎬 动画 & 推理   │
  │ StarVector      │ │ Design2Code  │ │ ChartMimic   │ │ Text2CAD         │ │ ManimCode       │
  │ OmniSVG         │ │ WebSight     │ │ Plot2Code    │ │ BlenderLLM / LL3M│ │ Visual Sketchpad│
  │ InternSVG       │ │ MT-Web2Code  │ │ DeTikZify    │ │ WorldCoder-Bench │ │ ViperGPT / CodeV│
  └─────────────────┘ └──────────────┘ └──────────────┘ └──────────────────┘ └─────────────────┘
```

## 六大赛道

| 赛道 | 一句话 | 文档 | 必读 | 文档内条目 |
| :-- | :-- | :-- | --: | --: |
| 🧩 **Unified Code-as-Representation** | 纯代码统一视觉、语言、视频、音频与世界模型 | [unified-code-gen.md](docs/unified-code-gen.md) | 2 | <!--STATS:cat_unified-code-gen-->32<!--/STATS:cat_unified-code-gen--> 篇 |
| ✏️ **SVG & Vector Graphics** | 矢量图形与字体的生成、理解、编辑与渲染闭环 | [svg-vector.md](docs/svg-vector.md) | 10 | <!--STATS:cat_svg-vector-->38<!--/STATS:cat_svg-vector--> 篇 |
| 🌐 **UI, Web & Frontend Code** | 截图/草图到 HTML/CSS/React 与 GUI 代码世界模型 | [ui-web-code.md](docs/ui-web-code.md) | 4 | <!--STATS:cat_ui-web-code-->20<!--/STATS:cat_ui-web-code--> 篇 |
| 📊 **Charts, Diagrams & TikZ** | 图表复现、科学插图与 TikZ 程序化合成 | [chart-diagram.md](docs/chart-diagram.md) | 5 | <!--STATS:cat_chart-diagram-->34<!--/STATS:cat_chart-diagram--> 篇 |
| 🧊 **3D, CAD, Shader & Scene Code** | 参数化 CAD、Blender Python、SceneScript 与 Three.js | [3d-cad-scene.md](docs/3d-cad-scene.md) | 7 | <!--STATS:cat_3d-cad-scene-->49<!--/STATS:cat_3d-cad-scene--> 篇 |
| 🎬 **Animation & Code-Driven Reasoning** | Manim 教育动画与代码解释器驱动的视觉推理 | [motion-visual-reasoning.md](docs/motion-visual-reasoning.md) | 6 | <!--STATS:cat_motion-visual-reasoning-->20<!--/STATS:cat_motion-visual-reasoning--> 篇 |

## 怎么用

| 你想…… | 去哪 |
| :-- | :-- |
| 30 秒了解本周 Visual Coding 新动态 | [自动周报](docs/digest.md) |
| 看交互式观测台与全景谱系 | [观测台](https://islinxu.github.io/awesome-visual-coding/) · [论文库](https://islinxu.github.io/awesome-visual-coding/papers.html) · [周报](https://islinxu.github.io/awesome-visual-coding/digest.html) · [仓库](https://islinxu.github.io/awesome-visual-coding/repos.html) · [分类树](https://islinxu.github.io/awesome-visual-coding/taxonomy.html) · [时间线](https://islinxu.github.io/awesome-visual-coding/timeline.html) |
| 精读某个子方向的奠基论文和最新进展 | 上面六个赛道文档（每篇必读均经 arXiv ID 校验） |
| 找最火、增速最快的开源项目 | [项目雷达](docs/projects.md)（按 7 日 star 增速排） |
| 新增赛道 / 调整抓取关键词与黑名单 | 直接改 [`config/taxonomy.yml`](config/taxonomy.yml)，无需动代码 |

## 动态趋势

两张图均由 `scripts/render_charts.py` 从 `data/*.json` 直接渲染为矢量 SVG（支持浅色/深色主题自动切换）。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img src="assets/trend-light.svg" alt="近 12 周 Visual Coding 论文发布趋势，按赛道堆叠">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/distribution-dark.svg">
  <img src="assets/distribution-light.svg" alt="六条赛道的论文占比">
</picture>

## 自动化架构

```
        ┌──────────────────────────────────────────────────────────────┐
        │  GitHub Actions · 每天 02:00 UTC（也可手动触发回填历史）        │
        └───────────────────────────┬──────────────────────────────────┘
                                    ▼
   ┌────────────────┐   ┌────────────────────┐   ┌────────────────────┐
   │ fetch_arxiv.py │   │  track_github.py   │   │ update_metadata.py │
   │  arXiv 检索     │   │  仓库搜索 + star    │   │  统计 / 徽章 / 周报 │
   │  HF Daily 热度  │   │  快照 + 增速计算    │   │  跨文档计数         │
   └───────┬────────┘   └─────────┬──────────┘   └─────────┬──────────┘
           │  打分·归类·去重        │  历史累积              │
           ▼                      ▼                       ▼
   docs/*.md 标记表格        data/repos.json          README 数字
   data/papers.json         (每日 star 快照)          docs/digest.md
           │                      │
           └──────────┬───────────┘
                      ▼
          ┌───────────────────────┐
          │   render_charts.py    │  ← 纯手写 SVG（零额外依赖）
          │   横幅 / 趋势 / 占比 /  │     浅色 + 深色各一套
          │   各赛道 sparkline     │
          └───────────┬───────────┘
                      ▼
                 assets/*.svg
                      │
                      ▼
          check_md.py 自检 → 有变更才 commit（幂等）
```

## 快速开始

```bash
git clone https://github.com/isLinXu/awesome-visual-coding.git
cd awesome-visual-coding
pip install -r requirements.txt

# 1) 校验并填充各赛道的「奠基与必读」
python scripts/seed_classics.py

# 2) 抓论文（历史回填到 2023 年；日常增量直接不加参数即可）
python scripts/fetch_arxiv.py --since 2023-01-01 --sources arxiv
#    日常增量：python scripts/fetch_arxiv.py

# 3) 跟踪 GitHub 仓库（建议带 GITHUB_TOKEN 提升限额）
GITHUB_TOKEN=ghp_xxx python scripts/track_github.py

# 4) 刷新统计、README 数字与周报
python scripts/update_metadata.py

# 5) 渲染 SVG 图表并同步赛道文档 sparkline
python scripts/render_charts.py

# 6) 文档与链接自检
python scripts/check_md.py
```

## 贡献

欢迎推荐经典论文、开源仓库或改进 [`config/taxonomy.yml`](config/taxonomy.yml) 的分类规则，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 引用

```bibtex
@misc{awesome-visual-coding,
  title  = {Awesome Visual Coding: Code Unifies Everything},
  author = {Xu Lin},
  year   = {2026},
  url    = {https://github.com/isLinXu/awesome-visual-coding}
}
```

## 免责声明

论文标题、作者、摘要来自 arXiv API，仓库 star 数来自 GitHub API，均保留原始链接。
自动归类基于关键词加权打分，分数仅代表相关度，不代表论文质量。

## License

[Apache-2.0](LICENSE) · 内容版权归各论文与项目作者所有。
