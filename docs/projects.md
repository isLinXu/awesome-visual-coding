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
| 1 | [**doorlessai/explainer-video**](https://github.com/doorlessai/explainer-video) 🆕 | Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox… | ⭐ 7,824 | +2,298 | — | HTML | `motion-visual-reasoning` |
| 2 | [**iart-ai/motion-skills**](https://github.com/iart-ai/motion-skills) | 56 open-source skills that teach your AI coding agent to make motion graphics… | ⭐ 3,920 | +359 | — | JavaScript | `motion-visual-reasoning` |
| 3 | [**gmidave/ai-motion-studio**](https://github.com/gmidave/ai-motion-studio) 🆕 | all-in-one AI motion graphics & 3D studio toolkit… | ⭐ 707 | +246 | — | Shell | `motion-visual-reasoning` |
| 4 | [**tuzuminami/symplect3d**](https://github.com/tuzuminami/symplect3d) 🆕 | CUDA-independent procedural 3D physics and photoreal CGI rendering engine in R… | ⭐ 100 | ≈+233 | — | Rust | `3d-cad-scene` |
| 5 | [**00vchannel/00GameDevs-VFX-Library**](https://github.com/00vchannel/00GameDevs-VFX-Library) 🆕 | 100+ procedural 3D VFX for Three.js — zero textures, zero GLBs… | ⭐ 279 | +132 | — | JavaScript | `3d-cad-scene` |
| 6 | [**petergpt/astra-hand**](https://github.com/petergpt/astra-hand) 🆕 | Six procedural 3D hands by GPT-6.3-Astra… | ⭐ 53 | ≈+124 | — | C++ | `3d-cad-scene` |
| 7 | [**HarleyCoops/Math-To-Manim**](https://github.com/HarleyCoops/Math-To-Manim) | Create Epic Math and Physics Animations & Study Notes From Text and Images. | ⭐ 3,508 | +117 | — | Python | `motion-visual-reasoning` |
| 8 | [**QwenLM/Qwen-SVG**](https://github.com/QwenLM/Qwen-SVG) 🆕 | （无描述） | ⭐ 3,966 | +111 | — | — | `unified-code-gen` |
| 9 | [**abi/screenshot-to-code**](https://github.com/abi/screenshot-to-code) | Drop in a screenshot and convert it to clean code (HTML/Tailwind/React/Vue) | ⭐ 81,966 | +60 | — | Python | `ui-web-code` |
| 10 | [**kevinraymond/florilegium**](https://github.com/kevinraymond/florilegium) 🆕 | Procedurally generated Delft-blue page margins for LuaLaTeX, with plants… | ⭐ 1,778 | +45 | — | TeX | `chart-diagram` |
| 11 | [**academa-labs/manimgx**](https://github.com/academa-labs/manimgx) 🆕 | The animation engine for agents: blazingly fast math and 3D videos with Manim'… | ⭐ 3,181 | +43 | — | Python | `motion-visual-reasoning` |
| 12 | [**koerye/foliage-mass-prototype**](https://github.com/koerye/foliage-mass-prototype) 🆕 | Vegetation Studio - Real-time procedural 3D foliage & tree generator (Three.js… | ⭐ 230 | +41 | — | TypeScript | `3d-cad-scene` |
| 13 | [**karlmoriaty/AxureRP-return-rp**](https://github.com/karlmoriaty/AxureRP-return-rp) 🆕 | Screenshot or brief in, editable native .rp out… | ⭐ 119 | +41 | — | TypeScript | `ui-web-code` |
| 14 | [**dyfcalid/code-any-shape**](https://github.com/dyfcalid/code-any-shape) 🆕 | ✏️ Code Any Shape: one image in, an editable 3D program out… | ⭐ 316 | +39 | — | Python | `3d-cad-scene` |
| 15 | [**3b1b/videos**](https://github.com/3b1b/videos) | Code for the manim-generated scenes used in 3blue1brown videos | ⭐ 11,658 | +28 | — | Python | `motion-visual-reasoning` |
| 16 | [**syydaniel/awesome-code-animation**](https://github.com/syydaniel/awesome-code-animation) 🆕 | 用代码做动画、做 MV 的开源项目，按画风分好了，每周更新。Open-source tools for making animations and musi… | ⭐ 353 | +26 | — | HTML | `motion-visual-reasoning` |
| 17 | [**LucasJRamos/spritekiln**](https://github.com/LucasJRamos/spritekiln) 🆕 | Animated pixel-art sprites (8-direction top-down or side view) from procedural… | ⭐ 245 | +19 | — | Python | `3d-cad-scene` |
| 18 | [**qualixar/brief2mp4**](https://github.com/qualixar/brief2mp4) 🆕 | Claude Code and Codex skill: turn a written brief into a finished… | ⭐ 162 | +18 | — | Python | `motion-visual-reasoning` |
| 19 | [**GeorgeKiritsis/Scribe**](https://github.com/GeorgeKiritsis/Scribe) 🆕 | The LaTeX editor for working scientists. Paper… | ⭐ 101 | ≈+11 | — | TypeScript | `chart-diagram` |
| 20 | [**DxAThing/Gaokao-Math-Problems-Compilation**](https://github.com/DxAThing/Gaokao-Math-Problems-Compilation) | Open-source LaTeX & TikZ corpus and build pipeline for China Gaokao math exams… | ⭐ 208 | +9 | — | TeX | `chart-diagram` |
| 21 | [**Feynman724/holograph**](https://github.com/Feynman724/holograph) 🆕 | Does your handwritten homework: a neural network (SDT) writes a Markdown/LaTeX… | ⭐ 139 | +9 | — | Python | `chart-diagram` |
| 22 | [**Lone3m-tech/prism-holo-pack**](https://github.com/Lone3m-tech/prism-holo-pack) 🆕 | Zero-dependency native Web tactile booster-pack tearing… | ⭐ 99 | +8 | — | JavaScript | `3d-cad-scene` |
| 23 | [**Chaotic-Pendulum/Gensokyo-3D**](https://github.com/Chaotic-Pendulum/Gensokyo-3D) 🆕 | 幻想乡 3D：由 GPT-6.3 Astra 编写代码、程序化生成的东方幻想乡（33 处区域实时漫游 / 35 个 Blender 工程 / 4K 短片）｜… | ⭐ 124 | +7 | — | C++ | `3d-cad-scene` |
| 24 | [**instruktlabs/kiln**](https://github.com/instruktlabs/kiln) | Build and revise procedural 3D assets with your coding agent… | ⭐ 385 | +6 | — | JavaScript | `3d-cad-scene` |
| 25 | [**OmniSVG/OmniSVG**](https://github.com/OmniSVG/OmniSVG) | [NeurIPS 2025] OmniSVG is the first family of end-to-end multimodal SVG genera… | ⭐ 2,704 | +5 | — | Python | `svg-vector` |
| 26 | [**Leonxlnx/watershed**](https://github.com/Leonxlnx/watershed) 🆕 | A 40-second 4K60 aerial film rendered from procedural 3D landscapes in Python… | ⭐ 313 | +5 | — | Python | `3d-cad-scene` |
| 27 | [**Yusuke710/manim-skill**](https://github.com/Yusuke710/manim-skill) | SKILL.md for creating animations with Manim. | ⭐ 255 | +5 | — | HTML | `motion-visual-reasoning` |
| 28 | [**Noi1r/beamer-skill**](https://github.com/Noi1r/beamer-skill) | A Claude Code skill for creating, compiling, reviewing… | ⭐ 398 | +4 | — | TeX | `chart-diagram` |
| 29 | [**Faust-Donf/beamer-academic**](https://github.com/Faust-Donf/beamer-academic) | 一键从论文生成高质量学术答辩PPT \| AI-powered thesis defense slides generator \| Claude Code &… | ⭐ 364 | +4 | — | TeX | `chart-diagram` |
| 30 | [**AzurIce/ranim**](https://github.com/AzurIce/ranim) | An animation engine implemented in rust, inspired by manim and JAnim | ⭐ 672 | +3 | — | Rust | `motion-visual-reasoning` |
| 31 | [**DominikPeters/tikz-editor**](https://github.com/DominikPeters/tikz-editor) | A WYSIWYG editor for TikZ that parses TikZ code | ⭐ 541 | +3 | — | TypeScript | `chart-diagram` |
| 32 | [**maloyan/manim-web**](https://github.com/maloyan/manim-web) | Mathematical animations for the web — Manim in TypeScript | ⭐ 540 | +3 | — | TypeScript | `motion-visual-reasoning` |
| 33 | [**SadilKhan/Text2CAD**](https://github.com/SadilKhan/Text2CAD) | [NeurIPS'24 Spotlight] Text2CAD: Generating Sequential CAD Designs from Beginn… | ⭐ 512 | +3 | — | Python | `3d-cad-scene` |
| 34 | [**FreedomIntelligence/BlenderLLM**](https://github.com/FreedomIntelligence/BlenderLLM) | BlenderLLM: A LLM specifically designed to generate CAD scripts based on user… | ⭐ 338 | +3 | — | Python | `3d-cad-scene` |
| 35 | [**LeaddeOpenLab/awesome-opus-5-5-video-prompts**](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts) 🆕 | Claude Opus 5.5 video prompts for motion graphics, explainers… | ⭐ 216 | +3 | — | JavaScript | `motion-visual-reasoning` |
| 36 | [**chingswy/Skill-Research-Figure**](https://github.com/chingswy/Skill-Research-Figure) | 用来画专业学术论文tikz图和手绘风格SVG图的Claude Code Skills | ⭐ 199 | +3 | — | Python | `chart-diagram` |
| 37 | [**lukapiskorec/craftbot**](https://github.com/lukapiskorec/craftbot) | An open toolkit that equips a coding agent to design buildings as executable C… | ⭐ 198 | +3 | — | Python | `3d-cad-scene` |
| 38 | [**JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant**](https://github.com/JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant) | Config files for my GitHub profile.基于 Streamlit 和 LaTeX 的自动化高中数学题库管理与智能组卷系统。支持… | ⭐ 171 | +3 | — | Python | `chart-diagram` |
| 39 | [**oil-oil/draw-ui**](https://github.com/oil-oil/draw-ui) | UI design & mockup skill for Claude Code & Codex, from screenshot to code… | ⭐ 583 | +2 | — | Python | `ui-web-code` |
| 40 | [**ManimCommunity/awesome-manim**](https://github.com/ManimCommunity/awesome-manim) | A database with many Manim users and content creators | ⭐ 564 | +2 | — | — | `motion-visual-reasoning` |
| 41 | [**Wing900/ManimCat**](https://github.com/Wing900/ManimCat) | EN: ManimCat: AI-generated math animations from natural language… | ⭐ 528 | +2 | — | TypeScript | `motion-visual-reasoning` |
| 42 | [**zhu-guli326/image2_UI**](https://github.com/zhu-guli326/image2_UI) | Image2 UI by ONDesign — open-source UI generation toolkit for OpenAI Codex… | ⭐ 375 | +2 | — | JavaScript | `ui-web-code` |
| 43 | [**FavioVazquez/showtime**](https://github.com/FavioVazquez/showtime) 🆕 | A local video studio for your coding agent… | ⭐ 363 | +2 | — | Python | `motion-visual-reasoning` |
| 44 | [**Circuit2TikZ/CircuiTikZ-Designer**](https://github.com/Circuit2TikZ/CircuiTikZ-Designer) | A GUI for drawing CircuiTikZ circuits | ⭐ 262 | +2 | — | TypeScript | `chart-diagram` |
| 45 | [**opentikz/opentikz**](https://github.com/opentikz/opentikz) | TikZ for paper diagrams, without hand-writing TikZ — copyable icons… | ⭐ 256 | +2 | — | TeX | `chart-diagram` |
| 46 | [**shun126/DungeonGenerator**](https://github.com/shun126/DungeonGenerator) | Procedural 3D dungeon generator plugin for Unreal Engine 5… | ⭐ 175 | +2 | — | C++ | `3d-cad-scene` |
| 47 | [**0xE1337/thesis-figure-skill**](https://github.com/0xE1337/thesis-figure-skill) | 🎓 Claude Skill: Paste your paper text, auto-generate publication-ready LaTeX/T… | ⭐ 173 | +2 | — | Python | `chart-diagram` |
| 48 | [**database233/curves-retypeset**](https://github.com/database233/curves-retypeset) 🆕 | 《形形色色的曲线》（蒋声 著，上海教育出版社 1985 年“中学生文库”）全书 LaTeX 忠实重排版源码与 TikZ 矢量插图工程 | ⭐ 109 | +2 | — | TeX | `chart-diagram` |
| 49 | [**Mahanaicoach/ai-site-cloner**](https://github.com/Mahanaicoach/ai-site-cloner) | Clone any website into a pixel-accurate Next.js app with AI — Playwright-measu… | ⭐ 85 | +2 | — | JavaScript | `ui-web-code` |
| 50 | [**xiaohanyu/awesome-tikz**](https://github.com/xiaohanyu/awesome-tikz) | A curated list of awesome TikZ documentations, libraries and resources | ⭐ 1,830 | +1 | — | — | `chart-diagram` |
| 51 | [**pgf-tikz/pgf**](https://github.com/pgf-tikz/pgf) | A Portable Graphic Format for TeX | ⭐ 1,383 | +1 | — | TeX | `chart-diagram` |
| 52 | [**jeertmans/manim-slides**](https://github.com/jeertmans/manim-slides) | Tool for live presentations using manim | ⭐ 1,019 | +1 | — | Python | `motion-visual-reasoning` |
| 53 | [**xyz2tex/svg2tikz**](https://github.com/xyz2tex/svg2tikz) | An Inkscape extension for exporting SVG paths as TikZ/PGF paths | ⭐ 741 | +1 | — | Python | `chart-diagram` |
| 54 | [**mostafasadeghi97/design2code**](https://github.com/mostafasadeghi97/design2code) | Convert any web design screenshot to clean HTML/CSS code | ⭐ 693 | +1 | — | TypeScript | `ui-web-code` |
| 55 | [**J-Rios/TLG_JoinCaptchaBot**](https://github.com/J-Rios/TLG_JoinCaptchaBot) | Telegram Bot to verify if users joining a group are human… | ⭐ 631 | +1 | — | Python | `motion-visual-reasoning` |
| 56 | [**NoviScl/Design2Code**](https://github.com/NoviScl/Design2Code) | （无描述） | ⭐ 608 | +1 | — | Jupyter Notebook | `ui-web-code` |
| 57 | [**yongkyuns/noon**](https://github.com/yongkyuns/noon) | Animation engine inspired by manim, written in Rust | ⭐ 144 | +1 | — | Rust | `motion-visual-reasoning` |
| 58 | [**wanzhao-ysy/ustc-math-analysis-solutions**](https://github.com/wanzhao-ysy/ustc-math-analysis-solutions) | Exercise solutions for USTC's Lecture Notes on Mathematical Analysis (Volumes… | ⭐ 140 | +1 | — | TeX | `chart-diagram` |
| 59 | [**seeb4coding/SVG-ORA-Studio**](https://github.com/seeb4coding/SVG-ORA-Studio) | SVG ORA Studio is a free and open-source AI-powered vector design platform tha… | ⭐ 110 | +1 | — | TypeScript | `svg-vector` |
| 60 | [**nortikin/sverchok**](https://github.com/nortikin/sverchok) | Node-based visual programming for parametric 3D modeling and computational geo… | ⭐ 2,616 | 0 | — | Python | `motion-visual-reasoning` |
<!-- table:end repos -->
