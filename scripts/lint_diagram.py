#!/usr/bin/env python3
"""Static accessibility, viewBox, and safety linter for standalone SVG/HTML diagrams.

Pure Python 3.10+ standard library.

Usage:
  python scripts/lint_diagram.py path/to/diagram.html [--offline] [--json]
  python scripts/lint_diagram.py --all-examples --all-templates --offline [--json]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import xml.etree.ElementTree as ET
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
    tokens = re.split(r"\s*,\s*|\s+", raw.strip())
    if len(tokens) != 4:
        return f"invalid viewBox {raw!r}: expected 4 numbers"
    nums: list[float] = []
    for tok in tokens:
        if "_" in tok or not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", tok):
            return f"malformed viewBox token {tok!r} in {raw!r}"
        val = float(tok)
        if not math.isfinite(val):
            return f"non-finite viewBox token {tok!r}"
        nums.append(val)
    if nums[2] <= 0 or nums[3] <= 0:
        return f"viewBox width and height must be positive (got {raw!r})"
    return None


# Match CSS references, skipping comments and unrelated quoted strings.
CSS_URL = re.compile(
    r"""(?is)/\*.*?\*/|(?:\burl\(\s*|@import\s*(?=['"]))(?:"([^"]*)"|'([^']*)'|([^'"\s)]+))|"[^"]*"|'[^']*'"""
)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
PAINT = {"fill", "stroke", "filter", "mask", "clip-path", "cursor",
         "marker", "marker-start", "marker-mid", "marker-end"}
HIDDEN = re.compile(r"(?:^|[;{])\s*(?:opacity\s*:\s*0(?:\.0+)?%?|display\s*:\s*none|visibility\s*:\s*hidden)\s*(?:!important\s*)?(?:[;}]|$)", re.I)


class DiagramInspector(HTMLParser):
    def __init__(self, offline: bool = False) -> None:
        super().__init__(convert_charrefs=True)
        self.offline = offline
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.diagram_svgs: list[dict[str, Any]] = []
        self.ids: set[str] = set()
        self.refs: set[str] = set()
        self.stack: list[str] = []  # Every element within an outer SVG.
        self.capture: list[str] = []
        self.in_style = False
        self.styles: list[str] = []
        self.motion = False
        self.visible_selectors: set[str] = set()

    def check_url(self, value: str, where: str, *, script=False, fragment=False) -> None:
        url = re.sub(r"[\t\r\n]", "", value.strip())
        if JS_URL_RE.match(url):
            self.errors.append(f"javascript: URL in {where} is not allowed")
        elif REMOTE_URL_RE.match(url):
            if script:
                self.errors.append(f"remote <script> is not allowed ({where})")
            elif self.offline:
                self.errors.append(f"offline mode forbids external resource in {where}")
        elif fragment and url.startswith("#"):
            self.refs.add(url[1:])

    def check_css(self, css: str, where: str) -> None:
        for match in CSS_URL.finditer(css):
            url = next((v for v in match.groups() if v is not None), "")
            if url:
                self.check_url(url, where, fragment=True)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {k: v or "" for k, v in attrs}
        if "id" in values:
            ident = values["id"]
            if not ident or re.search(r"\s", ident):
                self.errors.append(f"invalid id={ident!r}")
            if ident in self.ids:
                self.errors.append(f"duplicate id={ident!r}")
            self.ids.add(ident)

        self.in_style = tag == "style"
        for key, raw in attrs:
            value = raw or ""
            where = f"<{tag}> {key}"
            if key.startswith("on") and len(key) > 2:
                self.errors.append(f"executable attribute {key!r} on <{tag}> is not allowed")
            if key in {"href", "xlink:href", "src", "action", "formaction", "poster"} or (tag, key) == ("object", "data"):
                self.check_url(value, where, script=tag == "script", fragment=tag in {"use", "image", "textpath", "mpath", "lineargradient", "radialgradient", "pattern"})
            elif key == "srcset":
                for candidate in value.split(","):
                    self.check_url(candidate, where)
            elif key == "style":
                self.styles.append(value)
            elif key in PAINT:
                self.check_css(value, where)

        if not self.stack:
            if tag != "svg":
                return
            self.diagram_svgs.append({"attrs": values, "first_child_tag": None,
                                      "title_id": None, "desc_id": None,
                                      "title_text": None, "desc_text": None})
        svg = self.diagram_svgs[-1]
        if len(self.stack) == 1:
            if svg["first_child_tag"] is None:
                svg["first_child_tag"] = tag
            if tag in {"title", "desc"}:
                if svg[tag + "_text"] is not None:
                    self.errors.append(f"duplicate direct <{tag}> in <svg>")
                svg[tag + "_id"] = values.get("id")
                self.capture = []
        if "foreignobject" in self.stack and tag in VOID:
            return
        self.stack.append(tag)
        if tag in {"animate", "animatetransform", "animatemotion"} or "data-motion-item" in values:
            self.motion = True
        if tag in {"svg", "g", "text", "line", "path", "rect", "circle", "use", "polyline", "polygon"}:
            if values.get("aria-hidden") == "true" or "defs" in self.stack:
                return
            self.visible_selectors.add(tag)
            if "id" in values:
                self.visible_selectors.add("#" + values["id"])
            self.visible_selectors.update("." + name for name in values.get("class", "").split())
            props = [f"{k}:{values[k]}" for k in ("display", "visibility", "opacity") if k in values]
            style = ";".join([values.get("style", ""), *props])
            if HIDDEN.search(style):
                self.warnings.append(f"line {self.getpos()[0]}: check static visibility of <{tag}> without JS")

    def unknown_decl(self, data: str) -> None:
        if data.startswith("CDATA["):
            self.handle_data(data[6:])

    def handle_data(self, data: str) -> None:
        if self.in_style:
            self.styles.append(data)
        if len(self.stack) >= 2 and self.stack[1] in {"title", "desc"}:
            self.capture.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self.in_style = False
        if not self.stack:
            return
        if "foreignobject" in self.stack and tag in VOID:
            return
        if self.stack[-1] != tag:
            self.errors.append(f"unexpected </{tag}> inside <{self.stack[-1]}>")
            return
        if len(self.stack) == 2 and tag in {"title", "desc"}:
            self.diagram_svgs[-1][tag + "_text"] = "".join(self.capture).strip()
        self.stack.pop()

    def finish(self) -> None:
        self.close()
        if self.stack:
            self.errors.append("unclosed <svg>")
        css = re.sub(r"/\*.*?\*/", "", "\n".join(self.styles), flags=re.S)
        self.check_css(css, "CSS")
        for rule in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
            selector, declarations = rule.groups()
            # Advisory only: match simple selectors, without claiming to evaluate the cascade.
            targets = {part.strip() for part in selector.split(",")}
            if HIDDEN.search(declarations) and self.visible_selectors.intersection(targets):
                self.warnings.append(f"check static visibility without JS for {selector.strip()!r}")
        for ref in sorted(self.refs - self.ids):
            self.errors.append(f"unresolved SVG/CSS reference #{ref}")
        if self.motion or re.search(r"@keyframes\b|\banimation(?:-name)?\s*:", css, re.I):
            if not re.search(r"prefers-reduced-motion\s*:\s*reduce\b", css, re.I):
                self.warnings.append("check prefers-reduced-motion: reduce fallback")
            if not re.search(r"@media\s+print\b", css, re.I):
                self.warnings.append("check @media print fallback")


def lint_file(path: Path, offline: bool = False) -> dict[str, Any]:
    parser = DiagramInspector(offline=offline)
    try:
        source = path.read_text(encoding="utf-8-sig")
        if path.suffix.lower() == ".svg":
            root = ET.fromstring(source)
            if root.tag not in {"svg", "{http://www.w3.org/2000/svg}svg"} or "viewBox" not in root.attrib:
                parser.errors.append("standalone SVG requires an <svg> root with case-sensitive viewBox")
        parser.feed(source)
        parser.finish()
    except (OSError, UnicodeError, ET.ParseError, AssertionError) as exc:
        parser.errors.append(str(exc))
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
            expected = [svg["title_id"], svg["desc_id"]]
            if not all(expected) or attrs.get("aria-labelledby", "").split() != expected:
                errors.append(prefix + "aria-labelledby must bind both direct <title> and <desc> IDs in order")

    return {
        "file": str(path),
        "status": "OK" if not errors else "FAIL",
        "svg_count": len(meaningful),
        "errors": errors,
        "warnings": parser.warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint standalone HTML/SVG diagrams for a11y, viewBox, and safety.")
    parser.add_argument("files", nargs="*", type=Path, help="Diagram HTML file(s) to check")
    parser.add_argument("--all-examples", action="store_true", help="Lint all shipped assets/examples/example-*.html files")
    parser.add_argument("--all-templates", action="store_true", help="Lint all shipped starter templates")
    parser.add_argument("--offline", action="store_true", help="Reject external HTTP(S) font/script/media links")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    targets: list[Path] = list(args.files)
    if args.all_examples:
        targets.extend(sorted((ROOT / "assets" / "examples").glob("example-*.html")))
    if args.all_templates:
        targets.extend(sorted((ROOT / "assets" / "templates").glob("template*.html")))
    if not targets:
        parser.error("Provide one or more file paths or pass --all-examples / --all-templates")

    results = [lint_file(path, offline=args.offline) for path in targets]
    failed = [r for r in results if r["status"] != "OK"]
    summary = {
        "status": "OK" if not failed else "FAIL",
        "checked": len(results),
        "failed": len(failed),
        "warnings": sum(len(r["warnings"]) for r in results),
        "results": results,
    }
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        for r in results:
            for warning in r["warnings"]:
                print(f"WARN {r['file']}: {warning}")
            if r["status"] != "OK":
                print(f"FAIL {r['file']}: {'; '.join(r['errors'])}")
        print(f"{summary['status']} lint_diagram: {summary['checked']} file(s) checked, {summary['failed']} failure(s), {summary['warnings']} warning(s)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
