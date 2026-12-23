"""
tests/test_html_output.py
Validates the generated HTML files in docs/.
Run: python tests/test_html_output.py
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).parent.parent / "docs"
ERRORS = []


def err(msg: str) -> None:
    ERRORS.append(msg)
    print(f"  ✗ {msg}")


def ok(msg: str) -> None:
    print(f"  ✓ {msg}")


print("\n── Checking file existence ──────────────────────────────────────────")
for rel in ("data/live-papers.json", "data/live-repos.json"):
    p = DOCS / rel
    if p.exists():
        ok(f"{rel} ({p.stat().st_size // 1024} KB)")
    else:
        err(f"{rel} NOT FOUND in docs/")

for fname in ("index.html", "papers.html", "digest.html", "repos.html", "taxonomy.html", "timeline.html"):
    path = DOCS / fname
    if path.exists():
        size_kb = path.stat().st_size // 1024
        ok(f"{fname} ({size_kb} KB)")
        min_size = 3 if fname in ("index.html", "digest.html", "repos.html", "papers.html") else 10
        if size_kb < min_size:
            err(f"{fname} seems too small ({size_kb} KB)!")
    else:
        err(f"{fname} NOT FOUND in docs/")

checks = {
    "index.html": [
        ("Title present", "Awesome Visual Coding"),
        ("Observatory nav", "观测台"),
        ("Papers link", "papers.html"),
        ("Taxonomy link", "taxonomy.html"),
        ("Timeline link", "timeline.html"),
        ("Live GitHub URL", "github.com/isLinXu/awesome-visual-coding"),
        ("Trend chart", "assets/trend-dark.svg"),
        ("Ranking chart", "assets/ranking-dark.svg"),
        ("Landmark Qwen-SVG", "Qwen-SVG"),
        ("D3 credit", "d3js.org"),
    ],
    "digest.html": [
        ("Weekly heading", "周报"),
        ("Track section", "统一代码表征"),
        ("GitHub URL", "github.com/isLinXu/awesome-visual-coding"),
    ],
    "repos.html": [
        ("Live JSON", "data/live-repos.json"),
        ("Search box", 'id="q"'),
        ("Speed sort", "按 7 日增速"),
        ("GitHub URL", "github.com/isLinXu/awesome-visual-coding"),
    ],
    "papers.html": [
        ("Live JSON", "data/live-papers.json"),
        ("Search box", 'id="q"'),
        ("Track chip", "unified-code-gen"),
        ("Pager", 'id="next"'),
        ("GitHub URL", "github.com/isLinXu/awesome-visual-coding"),
    ],
    "taxonomy.html": [
        ("D3 import", "d3js.org"),
        ("Tree data", "RAW_TREE"),
        ("Qwen-SVG entry", "Qwen-SVG"),
        ("OmniSVG entry", "OmniSVG"),
        ("Search input", 'id="search"'),
    ],
    "timeline.html": [
        ("D3 import", "d3js.org"),
        ("Data array", "const DATA ="),
        ("CAT_META config", "CAT_META"),
        ("Qwen-SVG entry", "Qwen-SVG"),
        ("StarVector entry", "StarVector"),
        ("Today line", "Dec 2026"),
        ("Year jump buttons", "jumpYear("),
    ],
}

for fname, tests in checks.items():
    path = DOCS / fname
    if not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    print(f"\n── {fname} ────────────────────────────────────────────────────────")
    for label, needle in tests:
        if needle in content:
            ok(label)
        else:
            err(f"{label}: '{needle}' not found in {fname}")

tl_path = DOCS / "timeline.html"
if tl_path.exists():
    hits = len(re.findall(r'"name":', tl_path.read_text(encoding="utf-8")))
    ok(f"Model 'name' entries in timeline.html: {hits}")
    if hits < 30:
        err(f"Too few models in timeline.html: {hits}")

if ERRORS:
    print(f"\n❌ {len(ERRORS)} error(s):")
    for e in ERRORS:
        print(f"   • {e}")
    sys.exit(1)
print("\n✅ All HTML output checks passed!")
