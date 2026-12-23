"""
tests/test_data.py
Validates scripts/data.py structure and category alignment with config/taxonomy.yml.
Run: python tests/test_data.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import yaml
from data import META, TAXONOMY_TREE, TIMELINE_MODELS

ERRORS = []


def err(msg: str) -> None:
    ERRORS.append(msg)
    print(f"  ✗ {msg}")


def ok(msg: str) -> None:
    print(f"  ✓ {msg}")


cfg = yaml.safe_load((ROOT / "config" / "taxonomy.yml").read_text(encoding="utf-8"))
cfg_ids = {c["id"] for c in cfg["categories"]}
meta_ids = set(META["categories"].keys())

if cfg_ids == meta_ids:
    ok(f"Categories aligned ({len(cfg_ids)} tracks)")
else:
    err(f"Category mismatch: config={sorted(cfg_ids)} vs data.META={sorted(meta_ids)}")

if len(TAXONOMY_TREE.get("children", [])) == len(cfg_ids):
    ok(f"TAXONOMY_TREE has {len(cfg_ids)} top-level branches")
else:
    err(f"TAXONOMY_TREE branch count {len(TAXONOMY_TREE.get('children', []))} != {len(cfg_ids)}")

if len(TIMELINE_MODELS) >= 30:
    ok(f"TIMELINE_MODELS has {len(TIMELINE_MODELS)} entries")
else:
    err(f"Too few TIMELINE_MODELS entries: {len(TIMELINE_MODELS)}")

for m in TIMELINE_MODELS:
    if m.get("cat") not in cfg_ids:
        err(f"Unknown category '{m.get('cat')}' in TIMELINE_MODELS entry '{m.get('name')}'")
    if not (2020 <= int(m.get("year", 0)) <= 2027):
        err(f"Suspicious year {m.get('year')} in TIMELINE_MODELS entry '{m.get('name')}'")

if ERRORS:
    print(f"\n❌ {len(ERRORS)} error(s)")
    sys.exit(1)
print("\n✅ All data.py checks passed!")
