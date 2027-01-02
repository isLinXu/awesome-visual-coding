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
| 1 | [**doorlessai/explainer-video**](https://github.com/doorlessai/explainer-video) 🆕 | Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox… | ⭐ 8,701 | +2,157 | — | HTML | `motion-visual-reasoning` |
| 2 | [**tuzuminami/symplect3d**](https://github.com/tuzuminami/symplect3d) 🆕 | CUDA-independent procedural 3D physics and photoreal CGI rendering engine in R… | ⭐ 512 | ≈+597 | — | Rust | `3d-cad-scene` |
| 3 | [**iart-ai/motion-skills**](https://github.com/iart-ai/motion-skills) | 56 open-source skills that teach your AI coding agent to make motion graphics… | ⭐ 4,051 | +319 | — | JavaScript | `motion-visual-reasoning` |
| 4 | [**MarcelinoBudiman/make-disney-animation**](https://github.com/MarcelinoBudiman/make-disney-animation) 🆕 | AI agent skill for cinematic procedural 3D/2D animation (Disney 12 Principles… | ⭐ 129 | ≈+181 | — | HTML | `3d-cad-scene` |
| 5 | [**00vchannel/00GameDevs-VFX-Library**](https://github.com/00vchannel/00GameDevs-VFX-Library) 🆕 | 100+ procedural 3D VFX for Three.js — zero textures, zero GLBs… | ⭐ 377 | +179 | — | JavaScript | `3d-cad-scene` |
| 6 | [**gmidave/ai-motion-studio**](https://github.com/gmidave/ai-motion-studio) 🆕 | all-in-one AI motion graphics & 3D studio toolkit… | ⭐ 760 | +150 | — | Shell | `motion-visual-reasoning` |
| 7 | [**HarleyCoops/Math-To-Manim**](https://github.com/HarleyCoops/Math-To-Manim) | Create Epic Math and Physics Animations & Study Notes From Text and Images. | ⭐ 3,527 | +106 | — | Python | `motion-visual-reasoning` |
| 8 | [**petergpt/astra-hand**](https://github.com/petergpt/astra-hand) 🆕 | Six procedural 3D hands by GPT-6.3-Astra… | ⭐ 63 | ≈+74 | — | C++ | `3d-cad-scene` |
| 9 | [**abi/screenshot-to-code**](https://github.com/abi/screenshot-to-code) | Drop in a screenshot and convert it to clean code (HTML/Tailwind/React/Vue) | ⭐ 82,001 | +68 | — | Python | `ui-web-code` |
| 10 | [**QwenLM/Qwen-SVG**](https://github.com/QwenLM/Qwen-SVG) 🆕 | （无描述） | ⭐ 3,985 | +52 | — | — | `unified-code-gen` |
| 11 | [**kevinraymond/florilegium**](https://github.com/kevinraymond/florilegium) 🆕 | Procedurally generated Delft-blue page margins for LuaLaTeX, with plants… | ⭐ 1,780 | +42 | — | TeX | `chart-diagram` |
| 12 | [**academa-labs/manimgx**](https://github.com/academa-labs/manimgx) 🆕 | The animation engine for agents: blazingly fast math and 3D videos with Manim'… | ⭐ 3,195 | +41 | — | Python | `motion-visual-reasoning` |
| 13 | [**koerye/foliage-mass-prototype**](https://github.com/koerye/foliage-mass-prototype) 🆕 | Vegetation Studio - Real-time procedural 3D foliage & tree generator (Three.js… | ⭐ 242 | +32 | — | TypeScript | `3d-cad-scene` |
| 14 | [**3b1b/videos**](https://github.com/3b1b/videos) | Code for the manim-generated scenes used in 3blue1brown videos | ⭐ 11,673 | +30 | — | Python | `motion-visual-reasoning` |
| 15 | [**syydaniel/awesome-code-animation**](https://github.com/syydaniel/awesome-code-animation) 🆕 | 用代码做动画、做 MV 的开源项目，按画风分好了，每周更新。Open-source tools for making animations and musi… | ⭐ 361 | +25 | — | HTML | `motion-visual-reasoning` |
| 16 | [**dyfcalid/code-any-shape**](https://github.com/dyfcalid/code-any-shape) 🆕 | ✏️ Code Any Shape: one image in, an editable 3D program out… | ⭐ 321 | +21 | — | Python | `3d-cad-scene` |
| 17 | [**LucasJRamos/spritekiln**](https://github.com/LucasJRamos/spritekiln) 🆕 | Animated pixel-art sprites (8-direction top-down or side view) from procedural… | ⭐ 255 | +20 | — | Python | `3d-cad-scene` |
| 18 | [**qualixar/brief2mp4**](https://github.com/qualixar/brief2mp4) 🆕 | Claude Code and Codex skill: turn a written brief into a finished… | ⭐ 166 | +19 | — | Python | `motion-visual-reasoning` |
| 19 | [**Chaotic-Pendulum/Gensokyo-3D**](https://github.com/Chaotic-Pendulum/Gensokyo-3D) 🆕 | 幻想乡 3D：由 GPT-6.3 Astra 编写代码、程序化生成的东方幻想乡（33 处区域实时漫游 / 35 个 Blender 工程 / 4K 短片）｜… | ⭐ 137 | +16 | — | C++ | `3d-cad-scene` |
| 20 | [**GeorgeKiritsis/Scribe**](https://github.com/GeorgeKiritsis/Scribe) 🆕 | The LaTeX editor for working scientists. Paper… | ⭐ 101 | ≈+11 | — | TypeScript | `chart-diagram` |
| 21 | [**Feynman724/holograph**](https://github.com/Feynman724/holograph) 🆕 | Does your handwritten homework: a neural network (SDT) writes a Markdown/LaTeX… | ⭐ 143 | +10 | — | Python | `chart-diagram` |
| 22 | [**Leonxlnx/watershed**](https://github.com/Leonxlnx/watershed) 🆕 | A 40-second 4K60 aerial film rendered from procedural 3D landscapes in Python… | ⭐ 318 | +9 | — | Python | `3d-cad-scene` |
| 23 | [**SadilKhan/Text2CAD**](https://github.com/SadilKhan/Text2CAD) | [NeurIPS'24 Spotlight] Text2CAD: Generating Sequential CAD Designs from Beginn… | ⭐ 517 | +7 | — | Python | `3d-cad-scene` |
| 24 | [**instruktlabs/kiln**](https://github.com/instruktlabs/kiln) | Build and revise procedural 3D assets with your coding agent… | ⭐ 387 | +7 | — | JavaScript | `3d-cad-scene` |
| 25 | [**Noi1r/beamer-skill**](https://github.com/Noi1r/beamer-skill) | A Claude Code skill for creating, compiling, reviewing… | ⭐ 399 | +5 | — | TeX | `chart-diagram` |
| 26 | [**DxAThing/Gaokao-Math-Problems-Compilation**](https://github.com/DxAThing/Gaokao-Math-Problems-Compilation) | Open-source LaTeX & TikZ corpus and build pipeline for China Gaokao math exams… | ⭐ 210 | +5 | — | TeX | `chart-diagram` |
| 27 | [**Faust-Donf/beamer-academic**](https://github.com/Faust-Donf/beamer-academic) | 一键从论文生成高质量学术答辩PPT \| AI-powered thesis defense slides generator \| Claude Code &… | ⭐ 366 | +4 | — | TeX | `chart-diagram` |
| 28 | [**Lone3m-tech/prism-holo-pack**](https://github.com/Lone3m-tech/prism-holo-pack) 🆕 | Zero-dependency native Web tactile booster-pack tearing… | ⭐ 101 | +4 | — | JavaScript | `3d-cad-scene` |
| 29 | [**DominikPeters/tikz-editor**](https://github.com/DominikPeters/tikz-editor) | A WYSIWYG editor for TikZ that parses TikZ code | ⭐ 542 | +3 | — | TypeScript | `chart-diagram` |
| 30 | [**Wing900/ManimCat**](https://github.com/Wing900/ManimCat) | EN: ManimCat: AI-generated math animations from natural language… | ⭐ 530 | +3 | — | TypeScript | `motion-visual-reasoning` |
| 31 | [**Yusuke710/manim-skill**](https://github.com/Yusuke710/manim-skill) | SKILL.md for creating animations with Manim. | ⭐ 257 | +3 | — | HTML | `motion-visual-reasoning` |
| 32 | [**LeaddeOpenLab/awesome-opus-5-5-video-prompts**](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts) 🆕 | Claude Opus 5.5 video prompts for motion graphics, explainers… | ⭐ 217 | +3 | — | JavaScript | `motion-visual-reasoning` |
| 33 | [**shun126/DungeonGenerator**](https://github.com/shun126/DungeonGenerator) | Procedural 3D dungeon generator plugin for Unreal Engine 5… | ⭐ 177 | +3 | — | C++ | `3d-cad-scene` |
| 34 | [**joanrod/star-vector**](https://github.com/joanrod/star-vector) | StarVector is a foundation model for SVG generation that transforms vectorizat… | ⭐ 4,677 | +2 | — | Python | `svg-vector` |
| 35 | [**OmniSVG/OmniSVG**](https://github.com/OmniSVG/OmniSVG) | [NeurIPS 2025] OmniSVG is the first family of end-to-end multimodal SVG genera… | ⭐ 2,703 | +2 | — | Python | `svg-vector` |
| 36 | [**xiaohanyu/awesome-tikz**](https://github.com/xiaohanyu/awesome-tikz) | A curated list of awesome TikZ documentations, libraries and resources | ⭐ 1,831 | +2 | — | — | `chart-diagram` |
| 37 | [**jeertmans/manim-slides**](https://github.com/jeertmans/manim-slides) | Tool for live presentations using manim | ⭐ 1,020 | +2 | — | Python | `motion-visual-reasoning` |
| 38 | [**FreedomIntelligence/BlenderLLM**](https://github.com/FreedomIntelligence/BlenderLLM) | BlenderLLM: A LLM specifically designed to generate CAD scripts based on user… | ⭐ 338 | +2 | — | Python | `3d-cad-scene` |
| 39 | [**lukapiskorec/craftbot**](https://github.com/lukapiskorec/craftbot) | An open toolkit that equips a coding agent to design buildings as executable C… | ⭐ 198 | +2 | — | Python | `3d-cad-scene` |
| 40 | [**JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant**](https://github.com/JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant) | Config files for my GitHub profile.基于 Streamlit 和 LaTeX 的自动化高中数学题库管理与智能组卷系统。支持… | ⭐ 171 | +2 | — | Python | `chart-diagram` |
| 41 | [**database233/curves-retypeset**](https://github.com/database233/curves-retypeset) 🆕 | 《形形色色的曲线》（蒋声 著，上海教育出版社 1985 年“中学生文库”）全书 LaTeX 忠实重排版源码与 TikZ 矢量插图工程 | ⭐ 109 | +2 | — | TeX | `chart-diagram` |
| 42 | [**Mahanaicoach/ai-site-cloner**](https://github.com/Mahanaicoach/ai-site-cloner) | Clone any website into a pixel-accurate Next.js app with AI — Playwright-measu… | ⭐ 86 | +2 | — | JavaScript | `ui-web-code` |
| 43 | [**pgf-tikz/pgf**](https://github.com/pgf-tikz/pgf) | A Portable Graphic Format for TeX | ⭐ 1,384 | +1 | — | TeX | `chart-diagram` |
| 44 | [**AzurIce/ranim**](https://github.com/AzurIce/ranim) | An animation engine implemented in rust, inspired by manim and JAnim | ⭐ 672 | +1 | — | Rust | `motion-visual-reasoning` |
| 45 | [**J-Rios/TLG_JoinCaptchaBot**](https://github.com/J-Rios/TLG_JoinCaptchaBot) | Telegram Bot to verify if users joining a group are human… | ⭐ 631 | +1 | — | Python | `motion-visual-reasoning` |
| 46 | [**NoviScl/Design2Code**](https://github.com/NoviScl/Design2Code) | （无描述） | ⭐ 608 | +1 | — | Jupyter Notebook | `ui-web-code` |
| 47 | [**oil-oil/draw-ui**](https://github.com/oil-oil/draw-ui) | UI design & mockup skill for Claude Code & Codex, from screenshot to code… | ⭐ 582 | +1 | — | Python | `ui-web-code` |
| 48 | [**ManimCommunity/awesome-manim**](https://github.com/ManimCommunity/awesome-manim) | A database with many Manim users and content creators | ⭐ 563 | +1 | — | — | `motion-visual-reasoning` |
| 49 | [**maloyan/manim-web**](https://github.com/maloyan/manim-web) | Mathematical animations for the web — Manim in TypeScript | ⭐ 540 | +1 | — | TypeScript | `motion-visual-reasoning` |
| 50 | [**zhu-guli326/image2_UI**](https://github.com/zhu-guli326/image2_UI) | Image2 UI by ONDesign — open-source UI generation toolkit for OpenAI Codex… | ⭐ 375 | +1 | — | JavaScript | `ui-web-code` |
| 51 | [**FavioVazquez/showtime**](https://github.com/FavioVazquez/showtime) 🆕 | A local video studio for your coding agent… | ⭐ 364 | +1 | — | Python | `motion-visual-reasoning` |
| 52 | [**opentikz/opentikz**](https://github.com/opentikz/opentikz) | TikZ for paper diagrams, without hand-writing TikZ — copyable icons… | ⭐ 256 | +1 | — | TeX | `chart-diagram` |
| 53 | [**chingswy/Skill-Research-Figure**](https://github.com/chingswy/Skill-Research-Figure) | 用来画专业学术论文tikz图和手绘风格SVG图的Claude Code Skills | ⭐ 200 | +1 | — | Python | `chart-diagram` |
| 54 | [**0xE1337/thesis-figure-skill**](https://github.com/0xE1337/thesis-figure-skill) | 🎓 Claude Skill: Paste your paper text, auto-generate publication-ready LaTeX/T… | ⭐ 173 | +1 | — | Python | `chart-diagram` |
| 55 | [**yongkyuns/noon**](https://github.com/yongkyuns/noon) | Animation engine inspired by manim, written in Rust | ⭐ 144 | +1 | — | Rust | `motion-visual-reasoning` |
| 56 | [**wanzhao-ysy/ustc-math-analysis-solutions**](https://github.com/wanzhao-ysy/ustc-math-analysis-solutions) | Exercise solutions for USTC's Lecture Notes on Mathematical Analysis (Volumes… | ⭐ 140 | +1 | — | TeX | `chart-diagram` |
| 57 | [**huanglvjing/spotpatch**](https://github.com/huanglvjing/spotpatch) | Click any React UI element, jump to its exact JSX/TSX source… | ⭐ 120 | +1 | — | TypeScript | `ui-web-code` |
| 58 | [**karlmoriaty/AxureRP-return-rp**](https://github.com/karlmoriaty/AxureRP-return-rp) 🆕 | Screenshot or brief in, editable native .rp out… | ⭐ 119 | +1 | — | TypeScript | `ui-web-code` |
| 59 | [**seeb4coding/SVG-ORA-Studio**](https://github.com/seeb4coding/SVG-ORA-Studio) | SVG ORA Studio is a free and open-source AI-powered vector design platform tha… | ⭐ 110 | +1 | — | TypeScript | `svg-vector` |
| 60 | [**fraserlove/nntikz**](https://github.com/fraserlove/nntikz) | A collection of TikZ diagrams of neural networks and deep learning concepts fo… | ⭐ 107 | +1 | — | TeX | `chart-diagram` |
<!-- table:end repos -->
