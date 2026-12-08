#!/usr/bin/env python3
"""Synchronize assets/index.html from single-source-of-truth tokens, DaisyUI 68 catalog, and examples.

Pure Python 3.10+ standard library.

Usage:
  python scripts/build_studio.py           # regenerate synced blocks in assets/index.html
  python scripts/build_studio.py --check   # verify assets/index.html is up-to-date and all 62 examples exist
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
STUDIO_HTML = ROOT / "assets" / "index.html"
EXAMPLES_DIR = ROOT / "assets" / "examples"

sys.path.insert(0, str(SCRIPTS_DIR))
import daisy68_catalog as d68  # noqa: E402
import verify_contrast as vc  # noqa: E402

CATALOG_62: list[tuple[str, str, str, bool]] = [
    ('architecture', '01', 'Architecture', True),
    ('paved-road-animated', '01c', 'Secure paved road · animated', False),
    ('architecture-delta', '02', 'Architecture delta', True),
    ('it-state', '03', 'IT current-state', True),
    ('flowchart', '04', 'Flowchart', True),
    ('policy-trace-animated', '04c', 'Policy trace · animated', False),
    ('sequence', '05', 'Sequence', True),
    ('state', '06', 'State', True),
    ('er', '07', 'ER', True),
    ('timeline', '08', 'Timeline', True),
    ('swimlane', '09', 'Swimlane', True),
    ('quadrant', '10', 'Quadrant', True),
    ('radar', '11', 'Radar', True),
    ('polar', '12', 'Polar', True),
    ('loop', '13', 'Loop', True),
    ('nested', '14', 'Nested', True),
    ('tree', '15', 'Tree', True),
    ('org-chart', '16', 'Org chart', True),
    ('layers', '17', 'Layers', True),
    ('exploded', '18', 'Exploded axonometric', True),
    ('exploded-phone-animated', '18e', 'Exploded · phone, animated', False),
    ('exploded-unboxing-animated', '18f', 'Exploded · unboxing, animated', False),
    ('exploded-ai-stack-animated', '18g', 'Exploded · AI agent stack, animated', False),
    ('exploded-keyboard-animated', '18h', 'Exploded · keyboard, animated', False),
    ('axonometric-plan', '19', 'Axonometric plan', True),
    ('axonometric-plan-campus-animated', '19d', 'Axonometric plan · campus, animated', False),
    ('axonometric-plan-coffee-shop-animated', '19e', 'Axonometric plan · coffee shop, animated', False),
    ('axonometric-plan-warehouse-animated', '19f', 'Axonometric plan · warehouse, animated', False),
    ('venn', '20', 'Venn', True),
    ('pyramid', '21', 'Pyramid', True),
    ('bar', '22', 'Bar', True),
    ('waterfall', '23', 'Waterfall', True),
    ('treemap', '24', 'Treemap', True),
    ('heatmap', '25', 'Heatmap', True),
    ('line', '26', 'Line', True),
    ('gantt', '27', 'Gantt', True),
    ('scatter', '28', 'Scatter', True),
    ('high-level', '29', 'High-Level', True),
    ('process', '30', 'Process', True),
    ('medallion', '31', 'Medallion', True),
    ('data-flow', '32', 'Data flow', True),
    ('queue-animated', '32a', 'Fan-in queue · animated', False),
    ('dp-integration', '33', 'DP integration', True),
    ('dp-security-matrix', '34', 'DP security matrix', True),
    ('sankey', '35', 'Sankey', True),
    ('fishbone', '36', 'Fishbone', True),
    ('wardley', '37', 'Wardley map', True),
    ('kanban', '38', 'Kanban', True),
    ('journey', '39', 'User journey', True),
    ('deployment', '40', 'Deployment', True),
    ('dependency', '41', 'Dependency graph', True),
    ('uml-class', '42', 'UML class', True),
    ('story-map', '43', 'Story map', True),
    ('db-schema', '44', 'Database schema', True),
    ('service-blueprint', '45', 'Service blueprint', True),
    ('sbgn', '46', 'SBGN', True),
    ('requirement-traceability', '47', 'Requirement traceability', True),
    ('event-modeling', '48', 'Event modeling', True),
    ('steps', '49', 'Steps', True),
    ('unit-grid', '50', 'Unit Grid', True),
    ('schedule-network', '51', 'Schedule network', True),
    ('git-graph', '52', 'Git graph', True),
]


def render_tabs() -> str:
    rows: list[str] = []
    for idx, (slug, code, title, is_core) in enumerate(CATALOG_62):
        cls = "tab active" if idx == 0 else "tab"
        extra = "" if is_core else ' data-variant-item="1"'
        rows.append(
            f'          <button class="{cls}" data-diagram="{slug}"{extra}>'
            f'<span class="eyebrow">{code}</span>{title}</button>'
        )
    return "\n".join(rows)


def replace_marker(text: str, start_marker: str, end_marker: str, payload: str) -> str:
    pattern = re.compile(re.escape(start_marker) + r"[\s\S]*?" + re.escape(end_marker))
    if not pattern.search(text):
        raise ValueError(f"Missing build marker pair: {start_marker} .. {end_marker}")
    return pattern.sub(lambda _: f"{start_marker}\n{payload}\n{end_marker}", text, count=1)


def sync_studio(check_only: bool = False) -> tuple[bool, str]:
    d68.validate_catalog()
    contrast = vc.audit_matrix()
    if contrast["status"] != "OK":
        return False, f"Contrast matrix failed: {contrast['failures']}"

    missing = [slug for slug, _, _, _ in CATALOG_62 if not (EXAMPLES_DIR / f"example-{slug}.html").is_file()]
    if missing:
        return False, f"Missing example file(s) in assets/examples/: {', '.join(missing)}"

    on_disk = {p.name for p in EXAMPLES_DIR.glob("example-*.html")}
    declared = {f"example-{slug}.html" for slug, _, _, _ in CATALOG_62}
    extras = sorted(on_disk - declared)
    if extras:
        return False, f"Undeclared example file(s) in assets/examples/: {', '.join(extras)}"

    if not STUDIO_HTML.is_file():
        return False, f"Missing studio HTML: {STUDIO_HTML}"

    original = STUDIO_HTML.read_text(encoding="utf-8")
    updated = replace_marker(
        original,
        "<!-- BUILD:TABS_START -->",
        "          <!-- BUILD:TABS_END -->",
        render_tabs(),
    )
    tokens_js = (
        f"    const THEMES = {json.dumps(vc.THEMES, ensure_ascii=False)};\n"
        f"    const PALETTES = {json.dumps(vc.PALETTES, ensure_ascii=False)};"
    )
    updated = replace_marker(
        updated,
        "/* BUILD:TOKENS_START */",
        "    /* BUILD:TOKENS_END */",
        tokens_js,
    )
    d68_js = f"    const DAISY_68 = {json.dumps(d68.DAISY_68_ITEMS, ensure_ascii=False)};"
    updated = replace_marker(
        updated,
        "/* BUILD:DAISY68_START */",
        "    /* BUILD:DAISY68_END */",
        d68_js,
    )

    if check_only:
        if updated != original:
            return False, "assets/index.html is out of sync; run python scripts/build_studio.py"
        return True, f"OK build_studio: {len(CATALOG_62)} examples, {len(vc.THEMES)}x{len(vc.PALETTES)} tokens, {len(d68.DAISY_68_ITEMS)} visual components in sync"

    STUDIO_HTML.write_text(updated, encoding="utf-8")
    return True, f"Synced {STUDIO_HTML} ({len(CATALOG_62)} examples, {len(d68.DAISY_68_ITEMS)} components, {len(updated)} chars)"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or check otto-diagram-studio assets/index.html.")
    parser.add_argument("--check", action="store_true", help="Check synchronization without writing")
    args = parser.parse_args(argv)
    ok, msg = sync_studio(check_only=args.check)
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
