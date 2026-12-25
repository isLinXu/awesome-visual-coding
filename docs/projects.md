# 🚀 项目雷达 · GitHub Tracker

> 每日快照 star 数，按 **7 日增速** 排序。增速比总量更能反映「现在大家在做什么」。
> 数据来自 `data/repos.json`（含每个仓库的 star 历史），由 `scripts/track_github.py` 维护。

[← 返回总览](../README.md) · [自动周报](digest.md)

---

## 榜单口径

| 项目 | 说明 |
| :-- | :-- |
| 入选 | 配置中的种子仓库 + 按赛道关键词搜索命中（`stars ≥ 阈值`、近半年有 push、非归档、不在黑名单） |
| 排序 | 7 日 star 增量 → 30 日增量 → 总 star；**快照不足 7 天时用日均增速折算兜底** |
| `≈+N` | **估算值**：按 `总 star ÷ 仓库存活天数 × 7` 折算，不是实测增量，仅供建库首日排序参考 |
| `—` | 该窗口无法计算，也没有估算依据（如缺少创建时间） |
| `🆕` | 仓库创建于近 120 天内 |

## 当前榜单

先看增速，再看明细——条形长度是 7 日 star 增量，颜色是所属赛道：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/ranking-dark.svg">
  <img src="../assets/ranking-light.svg" alt="项目 star 增速 Top 12">
</picture>

完整名单含语言、赛道、30 日增量：

<!-- table:start repos -->
| 排名 | 项目 | 一句话 | ⭐ | 7 日 Δ | 30 日 Δ | 语言 | 赛道 |
| --: | :-- | :-- | --: | --: | --: | :-- | :-- |
| 1 | [**doorlessai/explainer-video**](https://github.com/doorlessai/explainer-video) 🆕 | Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox… | ⭐ 6,260 | ≈+2,306 | — | HTML | `motion-visual-reasoning` |
| 2 | [**QwenLM/Qwen-SVG**](https://github.com/QwenLM/Qwen-SVG) 🆕 | （无描述） | ⭐ 3,913 | ≈+1,611 | — | — | `unified-code-gen` |
| 3 | [**abi/screenshot-to-code**](https://github.com/abi/screenshot-to-code) | Drop in a screenshot and convert it to clean code (HTML/Tailwind/React/Vue) | ⭐ 81,935 | ≈+504 | — | Python | `ui-web-code` |
| 4 | [**gmidave/ai-motion-studio**](https://github.com/gmidave/ai-motion-studio) 🆕 | All-in-one AI motion graphics & 3D studio toolkit — 38 open-source video, 3D… | ⭐ 571 | ≈+500 | — | Shell | `motion-visual-reasoning` |
| 5 | [**academa-labs/manimgx**](https://github.com/academa-labs/manimgx) 🆕 | The animation engine for agents: blazingly fast math and 3D videos with Manim'… | ⭐ 3,149 | ≈+272 | — | Python | `motion-visual-reasoning` |
| 6 | [**kevinraymond/florilegium**](https://github.com/kevinraymond/florilegium) 🆕 | Procedurally generated Delft-blue page margins for LuaLaTeX, with plants… | ⭐ 1,736 | ≈+217 | — | TeX | `chart-diagram` |
| 7 | [**Leonxlnx/watershed**](https://github.com/Leonxlnx/watershed) 🆕 | A 40-second 4K60 aerial film rendered from procedural 3D landscapes in Python… | ⭐ 308 | ≈+166 | — | Python | `3d-cad-scene` |
| 8 | [**iart-ai/motion-skills**](https://github.com/iart-ai/motion-skills) | 56 open-source skills that teach your AI coding agent to make motion graphics… | ⭐ 3,685 | ≈+139 | — | JavaScript | `motion-visual-reasoning` |
| 9 | [**dyfcalid/code-any-shape**](https://github.com/dyfcalid/code-any-shape) 🆕 | ✏️ Code Any Shape: one image in, an editable 3D program out… | ⭐ 296 | ≈+115 | — | Python | `3d-cad-scene` |
| 10 | [**Chaotic-Pendulum/Gensokyo-3D**](https://github.com/Chaotic-Pendulum/Gensokyo-3D) 🆕 | 幻想乡 3D：由 GPT-6.3 Astra 编写代码、程序化生成的东方幻想乡（33 处区域实时漫游 / 35 个 Blender 工程 / 4K 短片）｜… | ⭐ 120 | ≈+76 | — | C++ | `3d-cad-scene` |
| 11 | [**syydaniel/awesome-code-animation**](https://github.com/syydaniel/awesome-code-animation) 🆕 | 用代码做动画、做 MV 的开源项目，按画风分好了，每周更新。Open-source tools for making animations and musi… | ⭐ 334 | ≈+45 | — | HTML | `motion-visual-reasoning` |
| 12 | [**koerye/foliage-mass-prototype**](https://github.com/koerye/foliage-mass-prototype) 🆕 | Vegetation Studio - Real-time procedural 3D foliage & tree generator (Three.js… | ⭐ 202 | ≈+40 | — | TypeScript | `3d-cad-scene` |
| 13 | [**3b1b/videos**](https://github.com/3b1b/videos) | Code for the manim-generated scenes used in 3blue1brown videos | ⭐ 11,636 | ≈+37 | — | Python | `motion-visual-reasoning` |
| 14 | [**Feynman724/holograph**](https://github.com/Feynman724/holograph) 🆕 | Does your handwritten homework: a neural network (SDT) writes a Markdown/LaTeX… | ⭐ 133 | ≈+35 | — | Python | `chart-diagram` |
| 15 | [**HarleyCoops/Math-To-Manim**](https://github.com/HarleyCoops/Math-To-Manim) | Create Epic Math and Physics Animations & Study Notes From Text and Images. | ⭐ 3,414 | ≈+34 | — | Python | `motion-visual-reasoning` |
| 16 | [**ammarkassabli/ai-site-cloner**](https://github.com/ammarkassabli/ai-site-cloner) 🆕 | AI Site Cloner: Pixel-Accurate Next.js Replication with Spec-Gated AI Builders | ⭐ 121 | ≈+34 | — | HTML | `ui-web-code` |
| 17 | [**OmniSVG/OmniSVG**](https://github.com/OmniSVG/OmniSVG) | [NeurIPS 2025] OmniSVG is the first family of end-to-end multimodal SVG genera… | ⭐ 2,701 | ≈+30 | — | Python | `svg-vector` |
| 18 | [**Foadsf/vintage-latex**](https://github.com/Foadsf/vintage-latex) 🆕 | Twenty LuaLaTeX and MetaPost (fiziko) examples of the old scientific-paper aes… | ⭐ 457 | ≈+30 | — | PowerShell | `chart-diagram` |
| 19 | [**joanrod/star-vector**](https://github.com/joanrod/star-vector) | StarVector is a foundation model for SVG generation that transforms vectorizat… | ⭐ 4,676 | ≈+29 | — | Python | `svg-vector` |
| 20 | [**FavioVazquez/showtime**](https://github.com/FavioVazquez/showtime) 🆕 | A local video studio for your coding agent… | ⭐ 361 | ≈+29 | — | Python | `motion-visual-reasoning` |
| 21 | [**Yukinonooo/SVGFaith**](https://github.com/Yukinonooo/SVGFaith) 🆕 | SVGFaith: a two-layer meta-evaluation of faithfulness metrics for text-to-SVG… | ⭐ 207 | ≈+28 | — | Python | `svg-vector` |
| 22 | [**00vchannel/00GameDevs-VFX-Library**](https://github.com/00vchannel/00GameDevs-VFX-Library) 🆕 | 100+ procedural 3D VFX for Three.js — zero textures, zero GLBs… | ⭐ 190 | ≈+26 | — | JavaScript | `3d-cad-scene` |
| 23 | [**qualixar/brief2mp4**](https://github.com/qualixar/brief2mp4) 🆕 | Claude Code and Codex skill: turn a written brief into a finished… | ⭐ 147 | ≈+25 | — | Python | `motion-visual-reasoning` |
| 24 | [**LucasJRamos/spritekiln**](https://github.com/LucasJRamos/spritekiln) 🆕 | Animated pixel-art sprites (8-direction top-down or side view) from procedural… | ⭐ 228 | ≈+25 | — | Python | `3d-cad-scene` |
| 25 | [**karlmoriaty/AxureRP-return-rp**](https://github.com/karlmoriaty/AxureRP-return-rp) 🆕 | Screenshot or brief in, editable native .rp out… | ⭐ 118 | ≈+20 | — | TypeScript | `ui-web-code` |
| 26 | [**database233/curves-retypeset**](https://github.com/database233/curves-retypeset) 🆕 | 《形形色色的曲线》（蒋声 著，上海教育出版社 1985 年“中学生文库”）全书 LaTeX 忠实重排版源码与 TikZ 矢量插图工程 | ⭐ 107 | ≈+19 | — | TeX | `chart-diagram` |
| 27 | [**Lone3m-tech/prism-holo-pack**](https://github.com/Lone3m-tech/prism-holo-pack) 🆕 | Zero-dependency native Web tactile booster-pack tearing… | ⭐ 95 | ≈+18 | — | JavaScript | `3d-cad-scene` |
| 28 | [**leodavincs/kalem**](https://github.com/leodavincs/kalem) 🆕 | Claude Code skill: her sahnenin kendi kalemi var… | ⭐ 133 | ≈+17 | — | Python | `motion-visual-reasoning` |
| 29 | [**LeaddeOpenLab/awesome-opus-5-5-video-prompts**](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts) 🆕 | Claude Opus 5.5 video prompts for motion graphics, explainers… | ⭐ 214 | ≈+17 | — | JavaScript | `motion-visual-reasoning` |
| 30 | [**oil-oil/draw-ui**](https://github.com/oil-oil/draw-ui) | UI design & mockup skill for Claude Code & Codex, from screenshot to code… | ⭐ 581 | ≈+17 | — | Python | `ui-web-code` |
| 31 | [**wn-mitch/tikz-flora**](https://github.com/wn-mitch/tikz-flora) 🆕 | Procedural watercolour botanical margin flora for LuaLaTeX | ⭐ 114 | ≈+14 | — | Lua | `chart-diagram` |
| 32 | [**instruktlabs/kiln**](https://github.com/instruktlabs/kiln) | Build and revise procedural 3D assets with your coding agent… | ⭐ 380 | ≈+14 | — | JavaScript | `3d-cad-scene` |
| 33 | [**wrong-nebula/procgen-hy4**](https://github.com/wrong-nebula/procgen-hy4) 🆕 | Procedural 3D kit modeler and verification harness that Hy4 Flash can drive | ⭐ 65 | ≈+14 | — | Python | `3d-cad-scene` |
| 34 | [**pachterlab/Manimble**](https://github.com/pachterlab/Manimble) 🆕 | Edit manim slides | ⭐ 144 | ≈+13 | — | Swift | `motion-visual-reasoning` |
| 35 | [**DominikPeters/tikz-editor**](https://github.com/DominikPeters/tikz-editor) | A WYSIWYG editor for TikZ that parses TikZ code | ⭐ 539 | ≈+12 | — | TypeScript | `chart-diagram` |
| 36 | [**Faust-Donf/beamer-academic**](https://github.com/Faust-Donf/beamer-academic) | 一键从论文生成高质量学术答辩PPT \| AI-powered thesis defense slides generator \| Claude Code &… | ⭐ 362 | ≈+12 | — | TeX | `chart-diagram` |
| 37 | [**potamides/DeTikZify**](https://github.com/potamides/DeTikZify) | Synthesizing Graphics Programs for Scientific Figures and Sketches with TikZ. | ⭐ 1,836 | ≈+11 | — | Python | `chart-diagram` |
| 38 | [**maloyan/manim-web**](https://github.com/maloyan/manim-web) | Mathematical animations for the web — Manim in TypeScript | ⭐ 539 | ≈+11 | — | TypeScript | `motion-visual-reasoning` |
| 39 | [**Wing900/ManimCat**](https://github.com/Wing900/ManimCat) | EN: ManimCat: AI-generated math animations from natural language… | ⭐ 527 | ≈+11 | — | TypeScript | `motion-visual-reasoning` |
| 40 | [**zhu-guli326/image2_UI**](https://github.com/zhu-guli326/image2_UI) | Image2 UI by ONDesign — open-source UI generation toolkit for OpenAI Codex… | ⭐ 374 | ≈+11 | — | JavaScript | `ui-web-code` |
| 41 | [**lukapiskorec/craftbot**](https://github.com/lukapiskorec/craftbot) | An open toolkit that equips a coding agent to design buildings as executable C… | ⭐ 196 | ≈+11 | — | Python | `3d-cad-scene` |
| 42 | [**Noi1r/beamer-skill**](https://github.com/Noi1r/beamer-skill) | A Claude Code skill for creating, compiling, reviewing… | ⭐ 394 | ≈+10 | — | TeX | `chart-diagram` |
| 43 | [**opentikz/opentikz**](https://github.com/opentikz/opentikz) | TikZ for paper diagrams, without hand-writing TikZ — copyable icons… | ⭐ 254 | ≈+9 | — | TeX | `chart-diagram` |
| 44 | [**varkor/quiver**](https://github.com/varkor/quiver) | A modern commutative diagram editor for the web. | ⭐ 3,647 | ≈+9 | — | JavaScript | `chart-diagram` |
| 45 | [**cvlab-columbia/viper**](https://github.com/cvlab-columbia/viper) | Code for the paper "ViperGPT: Visual Inference via Python Execution for Reason… | ⭐ 1,714 | ≈+9 | — | Jupyter Notebook | `motion-visual-reasoning` |
| 46 | [**DxAThing/Gaokao-Math-Problems-Compilation**](https://github.com/DxAThing/Gaokao-Math-Problems-Compilation) | Open-source LaTeX & TikZ corpus and build pipeline for China Gaokao math exams… | ⭐ 202 | ≈+8 | — | TeX | `chart-diagram` |
| 47 | [**google/visualblocks**](https://github.com/google/visualblocks) | Visual Blocks for ML is a Google visual programming framework that lets you cr… | ⭐ 1,376 | ≈+7 | — | TypeScript | `motion-visual-reasoning` |
| 48 | [**martin98-afk/CanvasMind**](https://github.com/martin98-afk/CanvasMind) | A modern low-code visual programming IDE built on NodeGraphQt and qfluentwidge… | ⭐ 442 | ≈+7 | — | Python | `motion-visual-reasoning` |
| 49 | [**ximinng/LLM4SVG**](https://github.com/ximinng/LLM4SVG) | [CVPR 2025] Official implementation for "Empowering LLMs to Understand and Gen… | ⭐ 678 | ≈+6 | — | Python | `svg-vector` |
| 50 | [**AzurIce/ranim**](https://github.com/AzurIce/ranim) | An animation engine implemented in rust, inspired by manim and JAnim | ⭐ 671 | ≈+6 | — | Rust | `motion-visual-reasoning` |
| 51 | [**huanglvjing/spotpatch**](https://github.com/huanglvjing/spotpatch) | Click any React UI element, jump to its exact JSX/TSX source… | ⭐ 119 | ≈+6 | — | TypeScript | `ui-web-code` |
| 52 | [**ringhyacinth/Meow-Generator**](https://github.com/ringhyacinth/Meow-Generator) | A playful procedural 3D kitten generator built with Three.js. | ⭐ 125 | ≈+6 | — | JavaScript | `3d-cad-scene` |
| 53 | [**Yusuke710/manim-skill**](https://github.com/Yusuke710/manim-skill) | SKILL.md for creating animations with Manim. | ⭐ 252 | ≈+5 | — | HTML | `motion-visual-reasoning` |
| 54 | [**marcelo-earth/generative-manim**](https://github.com/marcelo-earth/generative-manim) | 🎨 LLM for video generation ⚡️ | ⭐ 954 | ≈+5 | — | Python | `motion-visual-reasoning` |
| 55 | [**chingswy/Skill-Research-Figure**](https://github.com/chingswy/Skill-Research-Figure) | 用来画专业学术论文tikz图和手绘风格SVG图的Claude Code Skills | ⭐ 198 | ≈+5 | — | Python | `chart-diagram` |
| 56 | [**jeertmans/manim-slides**](https://github.com/jeertmans/manim-slides) | Tool for live presentations using manim | ⭐ 1,018 | ≈+4 | — | Python | `motion-visual-reasoning` |
| 57 | [**mostafasadeghi97/design2code**](https://github.com/mostafasadeghi97/design2code) | Convert any web design screenshot to clean HTML/CSS code | ⭐ 693 | ≈+4 | — | TypeScript | `ui-web-code` |
| 58 | [**SadilKhan/Text2CAD**](https://github.com/SadilKhan/Text2CAD) | [NeurIPS'24 Spotlight] Text2CAD: Generating Sequential CAD Designs from Beginn… | ⭐ 509 | ≈+4 | — | Python | `3d-cad-scene` |
| 59 | [**0xE1337/thesis-figure-skill**](https://github.com/0xE1337/thesis-figure-skill) | 🎓 Claude Skill: Paste your paper text, auto-generate publication-ready LaTeX/T… | ⭐ 172 | ≈+4 | — | Python | `chart-diagram` |
| 60 | [**maximecb/noisecraft**](https://github.com/maximecb/noisecraft) | Browser-based visual programming language and platform for sound synthesis. | ⭐ 1,230 | ≈+4 | — | JavaScript | `motion-visual-reasoning` |
<!-- table:end repos -->
