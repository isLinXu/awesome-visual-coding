"""
data.py — Curated model & taxonomy data for Awesome Visual Coding visualizations.
All landmark records, taxonomy tree, and metadata live here.
"""

META = {
    "title": "Awesome Visual Coding",
    "subtitle": "Code Unifies Everything · 视觉编码观测台",
    "github_url": "https://github.com/isLinXu/awesome-visual-coding",
    "paper_count": "0",
    "last_updated": "2026-12-23",
    "categories": {
        "unified-code-gen": {
            "label": "Unified Code-as-Rep",
            "zh": "统一代码表征",
            "emoji": "🧩",
            "color": "#FF6B6B",
        },
        "svg-vector": {
            "label": "SVG & Vector Graphics",
            "zh": "SVG 与矢量图形",
            "emoji": "✏️",
            "color": "#4ECDC4",
        },
        "ui-web-code": {
            "label": "UI & Web Code",
            "zh": "UI 与前端代码",
            "emoji": "🌐",
            "color": "#58A6FF",
        },
        "chart-diagram": {
            "label": "Charts & TikZ",
            "zh": "图表与 TikZ",
            "emoji": "📊",
            "color": "#F7B731",
        },
        "3d-cad-scene": {
            "label": "3D, CAD & Scene",
            "zh": "3D / CAD / 场景",
            "emoji": "🧊",
            "color": "#A55EEA",
        },
        "motion-visual-reasoning": {
            "label": "Animation & Reasoning",
            "zh": "动画与代码推理",
            "emoji": "🎬",
            "color": "#26DE81",
        },
    },
}

TAXONOMY_TREE = {
    "name": "Visual Coding",
    "description": "Code as a unified, executable, editable, verifiable representation for vision & multimodal AI",
    "children": [
        {
            "name": "Unified Code-as-Rep",
            "color": "#FF6B6B",
            "description": "Pure code unifying vision, language, video, audio & world models",
            "children": [
                {
                    "name": "Pure Code Multimodal",
                    "color": "#FF8787",
                    "description": "Extended SVG / syntax unifying all modalities",
                    "children": [
                        {"name": "Qwen-SVG", "year": 2026, "arxiv": "2612.15631", "github": "https://github.com/QwenLM/Qwen-SVG"},
                        {"name": "OmniSyntax", "year": 2026, "arxiv": "2612.15424", "github": ""},
                        {"name": "Code-Native Visual Intelligence", "year": 2026, "arxiv": "2612.14575", "github": ""},
                        {"name": "CoTAG", "year": 2026, "arxiv": "2612.20154", "github": ""},
                    ],
                },
                {
                    "name": "Agentic Visual Coding",
                    "color": "#FFA8A8",
                    "description": "Long-horizon & RL-trained visual coding agents",
                    "children": [
                        {"name": "CineCoder", "year": 2026, "arxiv": "2611.39699", "github": ""},
                        {"name": "Bowerbird", "year": 2026, "arxiv": "2611.37943", "github": ""},
                        {"name": "GameAtlas", "year": 2026, "arxiv": "2611.36351", "github": ""},
                        {"name": "RAP (Paper-to-Poster)", "year": 2026, "arxiv": "2610.23230", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "SVG & Vector Graphics",
            "color": "#4ECDC4",
            "description": "Infinite-resolution vector graphics generation, understanding & editing",
            "children": [
                {
                    "name": "Foundation SVG Models",
                    "color": "#45B7D1",
                    "description": "End-to-end multimodal SVG generation",
                    "children": [
                        {"name": "StarVector", "year": 2023, "arxiv": "2312.11556", "github": "https://github.com/joanrod/star-vector"},
                        {"name": "Chat2SVG", "year": 2024, "arxiv": "2411.16602", "github": ""},
                        {"name": "LLM4SVG", "year": 2024, "arxiv": "2412.11102", "github": "https://github.com/ximinng/LLM4SVG"},
                        {"name": "OmniSVG", "year": 2025, "arxiv": "2504.06263", "github": "https://github.com/OmniSVG/OmniSVG"},
                        {"name": "InternSVG", "year": 2025, "arxiv": "2510.11341", "github": "https://github.com/hmwang2002/InternSVG"},
                        {"name": "VecGlypher", "year": 2026, "arxiv": "2602.21461", "github": ""},
                    ],
                },
                {
                    "name": "Reasoning & Feedback RL",
                    "color": "#74C0FC",
                    "description": "CoT planning and rendering-feedback optimization",
                    "children": [
                        {"name": "SVGen", "year": 2025, "arxiv": "2508.09168", "github": ""},
                        {"name": "SVGThinker", "year": 2025, "arxiv": "2509.24299", "github": ""},
                        {"name": "WildSVG", "year": 2026, "arxiv": "2602.21416", "github": ""},
                        {"name": "IntroSVG", "year": 2026, "arxiv": "2603.09312", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "UI & Web Code",
            "color": "#58A6FF",
            "description": "Screenshot/sketch to HTML/CSS/React & GUI code world models",
            "children": [
                {
                    "name": "UI-to-Code Benchmarks",
                    "color": "#79C0FF",
                    "description": "Webpage screenshot conversion datasets & evals",
                    "children": [
                        {"name": "Design2Code", "year": 2024, "arxiv": "2403.03163", "github": "https://github.com/NoviScl/Design2Code"},
                        {"name": "WebSight", "year": 2024, "arxiv": "2403.09029", "github": ""},
                        {"name": "Web2Code", "year": 2024, "arxiv": "2406.20098", "github": ""},
                    ],
                },
                {
                    "name": "Iterative UI Editing",
                    "color": "#A5D8FF",
                    "description": "Multi-turn & DOM-grounded localized editing",
                    "children": [
                        {"name": "MT-Web2Code", "year": 2026, "arxiv": "2608.03474", "github": ""},
                        {"name": "IterUI", "year": 2026, "arxiv": "2612.30813", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "Charts & TikZ",
            "color": "#F7B731",
            "description": "Executable scientific plots, charts & vector diagrams",
            "children": [
                {
                    "name": "Chart-to-Code",
                    "color": "#FED330",
                    "description": "matplotlib / plotly / Vega-Lite synthesis & editing",
                    "children": [
                        {"name": "Plot2Code", "year": 2024, "arxiv": "2405.07990", "github": ""},
                        {"name": "ChartMimic", "year": 2024, "arxiv": "2406.09961", "github": "https://github.com/ChartMimic/ChartMimic"},
                        {"name": "Chart2Code", "year": 2025, "arxiv": "2510.17932", "github": ""},
                    ],
                },
                {
                    "name": "TikZ & Scientific Figures",
                    "color": "#FA8231",
                    "description": "Semantics-preserving LaTeX/TikZ graphics programs",
                    "children": [
                        {"name": "AutomaTikZ", "year": 2023, "arxiv": "2310.00367", "github": ""},
                        {"name": "DeTikZify", "year": 2024, "arxiv": "2405.15306", "github": "https://github.com/potamides/DeTikZify"},
                    ],
                },
            ],
        },
        {
            "name": "3D, CAD & Scene",
            "color": "#A55EEA",
            "description": "Parametric CAD, Blender Python, SceneScript & browser 3D worlds",
            "children": [
                {
                    "name": "Parametric CAD",
                    "color": "#D2B4DE",
                    "description": "Sequential & physics-grounded CAD code",
                    "children": [
                        {"name": "Text2CAD", "year": 2024, "arxiv": "2409.17106", "github": "https://github.com/SadilKhan/Text2CAD"},
                        {"name": "CADCodeVerify", "year": 2024, "arxiv": "2410.05340", "github": ""},
                        {"name": "CAD-GPT", "year": 2024, "arxiv": "2412.19663", "github": ""},
                        {"name": "PhysCAD", "year": 2026, "arxiv": "2612.35089", "github": ""},
                    ],
                },
                {
                    "name": "Blender, Scene & WebGL",
                    "color": "#BB8FCE",
                    "description": "Structured 3D scene languages & procedural worlds",
                    "children": [
                        {"name": "SceneScript", "year": 2024, "arxiv": "2403.13064", "github": "https://github.com/facebookresearch/scenescript"},
                        {"name": "BlenderLLM", "year": 2024, "arxiv": "2412.14203", "github": "https://github.com/FreedomIntelligence/BlenderLLM"},
                        {"name": "LL3M", "year": 2025, "arxiv": "2508.08228", "github": ""},
                        {"name": "WorldCoder-Bench", "year": 2026, "arxiv": "2606.01869", "github": ""},
                    ],
                },
            ],
        },
        {
            "name": "Animation & Reasoning",
            "color": "#26DE81",
            "description": "Programmatic animation & code-driven visual reasoning",
            "children": [
                {
                    "name": "Manim & Motion Code",
                    "color": "#2BCB7A",
                    "description": "Educational animation scripts with visual self-correction",
                    "children": [
                        {"name": "Manimator", "year": 2025, "arxiv": "2507.14306", "github": ""},
                        {"name": "ManimCode", "year": 2026, "arxiv": "2611.08294", "github": ""},
                    ],
                },
                {
                    "name": "Code-Driven Visual Reasoning",
                    "color": "#7BED9F",
                    "description": "Python execution, sketching & tool-aware visual CoT",
                    "children": [
                        {"name": "VisProg", "year": 2022, "arxiv": "2211.11559", "github": "https://github.com/allenai/visprog"},
                        {"name": "ViperGPT", "year": 2023, "arxiv": "2303.08128", "github": "https://github.com/cvlab-columbia/viper"},
                        {"name": "Visual Sketchpad", "year": 2024, "arxiv": "2406.09403", "github": "https://github.com/Yushi-Hu/VisualSketchpad"},
                        {"name": "CodeV", "year": 2025, "arxiv": "2511.19661", "github": ""},
                    ],
                },
            ],
        },
    ],
}

TIMELINE_MODELS = [
    {"name": "VisProg", "org": "AllenAI", "year": 2022, "month": 11, "cat": "motion-visual-reasoning", "arxiv": "2211.11559", "landmark": True, "note": "Training-free compositional visual programming"},
    {"name": "ViperGPT", "org": "Columbia", "year": 2023, "month": 3, "cat": "motion-visual-reasoning", "arxiv": "2303.08128", "landmark": True, "note": "Visual inference via Python execution"},
    {"name": "AutomaTikZ", "org": "Heidelberg", "year": 2023, "month": 10, "cat": "chart-diagram", "arxiv": "2310.00367", "landmark": True, "note": "Text-guided scientific vector graphics with TikZ"},
    {"name": "StarVector", "org": "ServiceNow / Mila", "year": 2023, "month": 12, "cat": "svg-vector", "arxiv": "2312.11556", "landmark": True, "note": "SVG generation & vectorization as code"},
    {"name": "Design2Code", "org": "Stanford", "year": 2024, "month": 3, "cat": "ui-web-code", "arxiv": "2403.03163", "landmark": True, "note": "Real-world screenshot-to-HTML/CSS benchmark"},
    {"name": "WebSight", "org": "HuggingFace", "year": 2024, "month": 3, "cat": "ui-web-code", "arxiv": "2403.09029", "landmark": False, "note": "2M synthetic HTML-screenshot pairs"},
    {"name": "SceneScript", "org": "Meta", "year": 2024, "month": 3, "cat": "3d-cad-scene", "arxiv": "2403.13064", "landmark": True, "note": "Autoregressive structured 3D scene language"},
    {"name": "Plot2Code", "org": "Tencent ARC", "year": 2024, "month": 5, "cat": "chart-diagram", "arxiv": "2405.07990", "landmark": False, "note": "Scientific plotting code benchmark"},
    {"name": "DeTikZify", "org": "Heidelberg", "year": 2024, "month": 5, "cat": "chart-diagram", "arxiv": "2405.15306", "landmark": True, "note": "Sketch & figure to editable TikZ with MCTS"},
    {"name": "Visual Sketchpad", "org": "UW", "year": 2024, "month": 6, "cat": "motion-visual-reasoning", "arxiv": "2406.09403", "landmark": True, "note": "Sketching as visual Chain-of-Thought"},
    {"name": "ChartMimic", "org": "Tsinghua / Tencent", "year": 2024, "month": 6, "cat": "chart-diagram", "arxiv": "2406.09961", "landmark": True, "note": "Cross-modal chart-to-code reasoning benchmark"},
    {"name": "Web2Code", "org": "MBZUAI", "year": 2024, "month": 6, "cat": "ui-web-code", "arxiv": "2406.20098", "landmark": False, "note": "Large-scale webpage-to-code dataset"},
    {"name": "Text2CAD", "org": "DFKI", "year": 2024, "month": 9, "cat": "3d-cad-scene", "arxiv": "2409.17106", "landmark": True, "note": "Text prompts to parametric CAD sequences"},
    {"name": "CADCodeVerify", "org": "Research", "year": 2024, "month": 10, "cat": "3d-cad-scene", "arxiv": "2410.05340", "landmark": False, "note": "VLM visual verification loop for 3D CAD code"},
    {"name": "Chat2SVG", "org": "HKUST", "year": 2024, "month": 11, "cat": "svg-vector", "arxiv": "2411.16602", "landmark": False, "note": "LLM primitives + diffusion-guided refinement"},
    {"name": "LLM4SVG", "org": "CUHK / etc.", "year": 2024, "month": 12, "cat": "svg-vector", "arxiv": "2412.11102", "landmark": False, "note": "Semantic tokens & SVGX-SFT 580k pairs"},
    {"name": "BlenderLLM", "org": "CUHK-SZ", "year": 2024, "month": 12, "cat": "3d-cad-scene", "arxiv": "2412.14203", "landmark": True, "note": "Self-improvement LLM for Blender CAD scripts"},
    {"name": "CAD-GPT", "org": "Research", "year": 2024, "month": 12, "cat": "3d-cad-scene", "arxiv": "2412.19663", "landmark": False, "note": "Spatial reasoning MLLM for CAD sequences"},
    {"name": "OmniSVG", "org": "OmniSVG Team", "year": 2025, "month": 4, "cat": "svg-vector", "arxiv": "2504.06263", "landmark": True, "note": "Unified multimodal SVG model on Qwen2.5-VL"},
    {"name": "Manimator", "org": "Research", "year": 2025, "month": 7, "cat": "motion-visual-reasoning", "arxiv": "2507.14306", "landmark": False, "note": "Papers & math concepts to Manim code"},
    {"name": "SVGen", "org": "Research", "year": 2025, "month": 8, "cat": "svg-vector", "arxiv": "2508.09168", "landmark": False, "note": "SVG-1M CoT + curriculum + RL"},
    {"name": "LL3M", "org": "Research", "year": 2025, "month": 8, "cat": "3d-cad-scene", "arxiv": "2508.08228", "landmark": True, "note": "Multi-agent BlenderRAG 3D code modeler"},
    {"name": "SVGThinker", "org": "Research", "year": 2025, "month": 9, "cat": "svg-vector", "arxiv": "2509.24299", "landmark": False, "note": "Reasoning-driven text-to-SVG generation"},
    {"name": "InternSVG", "org": "Shanghai AI Lab", "year": 2025, "month": 10, "cat": "svg-vector", "arxiv": "2510.11341", "landmark": True, "note": "Unified static, scientific & animated SVG MLLM"},
    {"name": "Chart2Code", "org": "Research", "year": 2025, "month": 10, "cat": "chart-diagram", "arxiv": "2510.17932", "landmark": False, "note": "Hierarchical chart reproduction & editing benchmark"},
    {"name": "CodeV", "org": "Research", "year": 2025, "month": 11, "cat": "motion-visual-reasoning", "arxiv": "2511.19661", "landmark": True, "note": "Code with images via tool-aware policy optimization"},
    {"name": "WildSVG", "org": "Research", "year": 2026, "month": 2, "cat": "svg-vector", "arxiv": "2602.21416", "landmark": False, "note": "Real-world noisy image SVG extraction"},
    {"name": "VecGlypher", "org": "Research", "year": 2026, "month": 2, "cat": "svg-vector", "arxiv": "2602.21461", "landmark": False, "note": "Unified vector glyph generation with LLMs"},
    {"name": "IntroSVG", "org": "Research", "year": 2026, "month": 3, "cat": "svg-vector", "arxiv": "2603.09312", "landmark": True, "note": "Introspective generator-critic DPO rendering feedback"},
    {"name": "WorldCoder-Bench", "org": "Research", "year": 2026, "month": 6, "cat": "3d-cad-scene", "arxiv": "2606.01869", "landmark": True, "note": "Physically grounded Three.js/WebGL 3D worlds"},
    {"name": "MT-Web2Code", "org": "Research", "year": 2026, "month": 8, "cat": "ui-web-code", "arxiv": "2608.03474", "landmark": True, "note": "Multi-turn regional reconstruction & web editing"},
    {"name": "RAP", "org": "Research", "year": 2026, "month": 10, "cat": "unified-code-gen", "arxiv": "2610.23230", "landmark": False, "note": "Paper-to-poster visual coding via declarative markup"},
    {"name": "ManimCode", "org": "Research", "year": 2026, "month": 11, "cat": "motion-visual-reasoning", "arxiv": "2611.08294", "landmark": True, "note": "Visual self-correction for educational animations"},
    {"name": "CineCoder", "org": "Research", "year": 2026, "month": 11, "cat": "unified-code-gen", "arxiv": "2611.39699", "landmark": False, "note": "Agentic RL visual coding for multi-shot video"},
    {"name": "Bowerbird", "org": "Research", "year": 2026, "month": 11, "cat": "unified-code-gen", "arxiv": "2611.37943", "landmark": False, "note": "Long-horizon visual coding strategy evolution"},
    {"name": "Qwen-SVG", "org": "Qwen Team", "year": 2026, "month": 12, "cat": "unified-code-gen", "arxiv": "2612.15631", "landmark": True, "note": "Unified vision-language-audio via pure code"},
    {"name": "OmniSyntax", "org": "Research", "year": 2026, "month": 12, "cat": "unified-code-gen", "arxiv": "2612.15424", "landmark": True, "note": "Code as a unified multimodal representation"},
    {"name": "Code-Native VI", "org": "Research", "year": 2026, "month": 12, "cat": "unified-code-gen", "arxiv": "2612.14575", "landmark": False, "note": "Code-native visual intelligence"},
    {"name": "IterUI", "org": "Research", "year": 2026, "month": 12, "cat": "ui-web-code", "arxiv": "2612.30813", "landmark": False, "note": "DOM-grounded local visual code editing"},
    {"name": "PhysCAD", "org": "Research", "year": 2026, "month": 12, "cat": "3d-cad-scene", "arxiv": "2612.35089", "landmark": False, "note": "Physics-grounded text-to-CAD optimization"},
]
