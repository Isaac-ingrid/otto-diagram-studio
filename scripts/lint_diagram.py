#!/usr/bin/env python3
"""Static accessibility, viewBox, and safety linter for standalone SVG/HTML diagrams.

Pure Python 3.10+ standard library.

Usage:
  python scripts/lint_diagram.py path/to/diagram.html [--offline] [--json]
  python scripts/lint_diagram.py --all-examples [--json]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
MAX_TITLE_LEN = 60

REMOTE_URL_RE = re.compile(r"^\s*(?:https?:)?//", re.IGNORECASE)
JS_URL_RE = re.compile(r"^\s*javascript\s*:", re.IGNORECASE)


def parse_viewbox(raw: str | None) -> str | None:
    if not raw or not raw.strip():
        return "diagram <svg> must have a viewBox attribute"
    tokens = [t for t in re.split(r"[\s,]+", raw.strip()) if t]
    if len(tokens) != 4:
        return f"invalid viewBox {raw!r}: expected 4 numbers"
    nums: list[float] = []
    for tok in tokens:
        if "_" in tok or not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", tok):
            return f"malformed viewBox token {tok!r} in {raw!r}"
        val = float(tok)
        if not math.isfinite(val):
            return f"non-finite viewBox token {tok!r}"
        nums.append(val)
    if nums[2] <= 0 or nums[3] <= 0:
        return f"viewBox width and height must be positive (got {raw!r})"
    return None


class DiagramInspector(HTMLParser):
    def __init__(self, offline: bool = False) -> None:
        super().__init__(convert_charrefs=True)
        self.offline = offline
        self.errors: list[str] = []
        self.svg_stack: list[dict[str, Any]] = []
        self.diagram_svgs: list[dict[str, Any]] = []
        self.all_ids: list[str] = []
        self.capture_tag: str | None = None
        self.capture_buf: list[str] = []
        self.capture_id: str | None = None
        self.in_script = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if "id" in attr_map and attr_map["id"].strip():
            self.all_ids.append(attr_map["id"].strip())

        # Security checks: no inline executable event handlers or javascript: URLs
        for k, v in attr_map.items():
            if k.startswith("on") and len(k) > 2:
                self.errors.append(f"executable attribute {k!r} on <{tag_l}> is not allowed")
            if k in {"href", "xlink:href", "src", "action"} and JS_URL_RE.match(v):
                self.errors.append(f"javascript: URL in {k!r} on <{tag_l}> is not allowed")

        if tag_l == "script":
            self.in_script = True
            src = attr_map.get("src", "")
            if src and REMOTE_URL_RE.match(src):
                self.errors.append(f"remote <script src={src!r}> is not allowed in standalone diagrams")

        if self.offline:
            if tag_l == "link" and REMOTE_URL_RE.match(attr_map.get("href", "")):
                self.errors.append(f"offline mode forbids external <link href={attr_map['href']!r}>")
            if tag_l in {"img", "source", "iframe"} and REMOTE_URL_RE.match(attr_map.get("src", "")):
                self.errors.append(f"offline mode forbids external <{tag_l} src={attr_map['src']!r}>")

        # SVG inspection (top-level non-decorative SVGs)
        if tag_l == "svg":
            entry = {
                "attrs": attr_map,
                "depth": len(self.svg_stack),
                "first_child_tag": None,
                "title_id": None,
                "title_text": None,
                "desc_id": None,
                "desc_text": None,
            }
            self.svg_stack.append(entry)
            return

        if self.svg_stack:
            top = self.svg_stack[-1]
            if top["first_child_tag"] is None:
                top["first_child_tag"] = tag_l
            if tag_l in {"title", "desc"} and len(self.svg_stack) == 1:
                # Only capture direct top-level diagram <title>/<desc> before other children overwrite
                if (tag_l == "title" and top["title_text"] is None) or (tag_l == "desc" and top["desc_text"] is None):
                    self.capture_tag = tag_l
                    self.capture_buf = []
                    self.capture_id = attr_map.get("id", "").strip() or None

    def handle_data(self, data: str) -> None:
        if self.capture_tag is not None:
            self.capture_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "script":
            self.in_script = False
        if self.capture_tag == tag_l and self.svg_stack:
            top = self.svg_stack[-1]
            text = "".join(self.capture_buf).strip()
            if tag_l == "title":
                top["title_id"] = self.capture_id
                top["title_text"] = text
            elif tag_l == "desc":
                top["desc_id"] = self.capture_id
                top["desc_text"] = text
            self.capture_tag = None
            self.capture_buf = []
            self.capture_id = None
        if tag_l == "svg" and self.svg_stack:
            done = self.svg_stack.pop()
            if done["depth"] == 0:
                self.diagram_svgs.append(done)


def lint_file(path: Path, offline: bool = False) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    parser = DiagramInspector(offline=offline)
    parser.feed(text)
    errors = list(parser.errors)

    # Check non-decorative root SVGs
    meaningful = [
        s for s in parser.diagram_svgs
        if s["attrs"].get("aria-hidden", "").lower() != "true"
    ]
    if not meaningful:
        errors.append("no accessible root <svg> found")
    else:
        for idx, svg in enumerate(meaningful, 1):
            attrs = svg["attrs"]
            prefix = f"svg#{idx}: " if len(meaningful) > 1 else ""
            vb_err = parse_viewbox(attrs.get("viewbox"))
            if vb_err:
                errors.append(prefix + vb_err)
            if attrs.get("role") != "img":
                errors.append(prefix + 'diagram <svg> must carry role="img"')
            if svg["first_child_tag"] != "title":
                errors.append(prefix + "<title> must be the first child element of <svg>")
            if not svg["title_text"]:
                errors.append(prefix + "<title> must not be empty")
            elif len(svg["title_text"]) > MAX_TITLE_LEN:
                errors.append(prefix + f"<title> exceeds {MAX_TITLE_LEN} characters ({len(svg['title_text'])})")
            if not svg["desc_text"]:
                errors.append(prefix + "<desc> must not be empty")
            labelledby = [tok for tok in attrs.get("aria-labelledby", "").split() if tok]
            if not labelledby:
                errors.append(prefix + "diagram <svg> must declare aria-labelledby")
            else:
                expected = [x for x in (svg["title_id"], svg["desc_id"]) if x]
                if not expected or any(x not in labelledby for x in expected):
                    errors.append(
                        prefix + f"aria-labelledby {labelledby!r} must reference <title> and <desc> IDs {expected!r}"
                    )

    # Check duplicate accessible naming IDs
    seen: set[str] = set()
    for elem_id in parser.all_ids:
        if elem_id in seen:
            errors.append(f"duplicate id={elem_id!r}")
        seen.add(elem_id)

    return {
        "file": str(path),
        "status": "OK" if not errors else "FAIL",
        "svg_count": len(meaningful),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint standalone HTML/SVG diagrams for a11y, viewBox, and safety.")
    parser.add_argument("files", nargs="*", type=Path, help="Diagram HTML file(s) to check")
    parser.add_argument("--all-examples", action="store_true", help="Lint all shipped assets/examples/example-*.html files")
    parser.add_argument("--offline", action="store_true", help="Reject external HTTP(S) font/script/media links")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    targets: list[Path] = list(args.files)
    if args.all_examples:
        targets.extend(sorted((ROOT / "assets" / "examples").glob("example-*.html")))
    if not targets:
        parser.error("Provide one or more file paths or pass --all-examples")

    results: list[dict[str, Any]] = []
    for path in targets:
        if not path.is_file():
            results.append({"file": str(path), "status": "FAIL", "svg_count": 0, "errors": ["file not found"]})
        else:
            results.append(lint_file(path, offline=args.offline))

    failed = [r for r in results if r["status"] != "OK"]
    summary = {
        "status": "OK" if not failed else "FAIL",
        "checked": len(results),
        "failed": len(failed),
        "results": results,
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if r["status"] != "OK":
                print(f"FAIL {r['file']}: {'; '.join(r['errors'])}")
        print(f"{summary['status']} lint_diagram: {summary['checked']} file(s) checked, {summary['failed']} failure(s)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
