"""Regression test suite for otto-diagram-studio scripts, contrast matrix, and studio assets."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import build_studio  # noqa: E402
import daisy68_catalog  # noqa: E402
import lint_diagram  # noqa: E402
import verify_contrast  # noqa: E402


class TestVerifyContrast(unittest.TestCase):
    def test_full_matrix_passes_wcag_aa(self) -> None:
        report = verify_contrast.audit_matrix(4.5)
        self.assertEqual(report["status"], "OK", report["failures"])
        self.assertEqual(report["themes"], 16)
        self.assertEqual(report["palettes"], 8)
        self.assertEqual(report["palette_pairs_checked"], 1024)
        self.assertEqual(report["total_checks"], 5488)
        self.assertEqual(report["min_ratio"], min(report["minima"].values()))
        self.assertGreaterEqual(report["min_ratio"], 4.5)
        self.assertEqual(report["failures"], [])

    def test_pair_pass_and_fail(self) -> None:
        self.assertGreaterEqual(verify_contrast.contrast_ratio("#100f0f", "#fffcf0"), 15.0)
        self.assertLess(verify_contrast.contrast_ratio("#cccccc", "#ffffff"), 2.0)

    def test_profile_markdown_verification(self) -> None:
        sample = """<!-- diagram-design-profile
name: Flexoki Test
slug: flexoki-test
source-url: none
created: 2026-12-08
updated: 2026-12-08
notes: test
-->
# Style Guide

| Role | Purpose | Default (light) | Default (dark) |
|---|---|---|---|
| `paper` | Page bg | `#fffcf0` | `#1d232a` |
| `ink` | Text | `#100f0f` | `#ecf0f7` |
| `muted` | Secondary | `#575653` | `#a6b0c3` |
| `accent` | Focal | `#af3029` | `#2dd4bf` |
| `link` | External | `#205ea6` | `#7db4ff` |
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "flexoki-test.md"
            p.write_text(sample, encoding="utf-8")
            ok = verify_contrast.audit_profile(p)
            self.assertEqual(ok["status"], "OK", ok["failures"])

            bad = sample.replace("#af3029", "#eeeeee")
            p2 = Path(td) / "bad.md"
            p2.write_text(bad, encoding="utf-8")
            fail = verify_contrast.audit_profile(p2)
            self.assertEqual(fail["status"], "FAIL")
            self.assertTrue(any(f["role"] == "accent" for f in fail["failures"]))


class TestLintDiagram(unittest.TestCase):
    def test_valid_accessible_svg_passes(self) -> None:
        good_html = """<!doctype html><html lang="en"><body>
<svg role="img" viewBox="0 0 800 400" aria-labelledby="demo-title demo-desc">
  <title id="demo-title">Edge Gateway Architecture</title>
  <desc id="demo-desc">Reader connects through Edge CDN to Origin.</desc>
  <rect x="20" y="20" width="120" height="60" rx="8"/>
</svg></body></html>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "good.html"
            p.write_text(good_html, encoding="utf-8")
            res = lint_diagram.lint_file(p, offline=True)
            self.assertEqual(res["status"], "OK", res["errors"])

    def test_rejects_missing_role_bad_viewbox_onclick_and_remote_offline(self) -> None:
        bad_html = """<!doctype html><html><head>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist"/>
</head><body>
<div onclick="alert(1)"></div>
<svg viewBox="0 0 0 400"><rect width="10" height="10"/></svg>
</body></html>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.html"
            p.write_text(bad_html, encoding="utf-8")
            res = lint_diagram.lint_file(p, offline=True)
            self.assertEqual(res["status"], "FAIL")
            joined = "\n".join(res["errors"])
            self.assertIn("executable attribute", joined)
            self.assertIn("offline mode forbids external", joined)
            self.assertIn("positive", joined)
            self.assertIn('role="img"', joined)

    def test_all_shipped_examples_pass_lint(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "lint_diagram.py"), "--all-examples", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "OK")
        self.assertEqual(payload["checked"], 78)
        self.assertEqual(payload["failed"], 0)


class TestDaisy68AndStudio(unittest.TestCase):
    def test_daisy68_catalog_counts_and_xml(self) -> None:
        counts = daisy68_catalog.validate_catalog()
        self.assertEqual(sum(counts.values()), 68)
        self.assertEqual(counts["Actions"], 6)
        self.assertEqual(counts["Data Display"], 19)
        self.assertEqual(counts["Navigation"], 9)
        self.assertEqual(counts["Feedback"], 7)
        self.assertEqual(counts["Data Input"], 15)
        self.assertEqual(counts["Layout"], 8)
        self.assertEqual(counts["Mockup"], 4)

    def test_studio_sync_check_and_templates(self) -> None:
        ok, msg = build_studio.sync_studio(check_only=True)
        self.assertTrue(ok, msg)
        self.assertTrue((ROOT / "assets" / "icons.html").is_file())
        templates = list((ROOT / "assets" / "templates").glob("template*.html"))
        self.assertEqual(len(templates), 5)

    def test_diagram_catalog_doc_matches_shipped_types(self) -> None:
        doc = (ROOT / "references" / "diagram-catalog.md").read_text(encoding="utf-8")
        entries = []
        for line in doc.splitlines():
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(parts) == 4 and parts[0].isdigit() and parts[2].startswith("`") and parts[2].endswith("`"):
                entries.append((parts[0], parts[1].removesuffix(" ★"), parts[2].strip("`")))
        core = [(code, name, slug) for slug, code, name, is_core in build_studio.CATALOG if is_core]
        self.assertEqual([code for code, _, _ in core], [f"{n:02d}" for n in range(1, 69)])
        self.assertEqual(entries, core)


def cli(script, *args):
    proc = subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *args, "--json"],
                          capture_output=True, encoding="utf-8", check=False)
    if proc.stderr:
        raise AssertionError(proc.stderr)
    return proc.returncode, json.loads(proc.stdout)


class TestColorContracts(unittest.TestCase):
    def test_alpha_compositing_and_srgb_breakpoint(self):
        ratio = verify_contrast.contrast_ratio
        self.assertEqual(ratio("#000", "#fff"), 21)
        self.assertEqual(ratio("rgba(20,40,60,0)", "#fff"), 1)
        self.assertAlmostEqual(ratio("rgba(0,0,0,.5)", "#fff"), 3.97665, places=5)
        self.assertAlmostEqual(verify_contrast.relative_luminance("rgba(255,255,255,0.04)", "#000"),
                               0.04 / 12.92, places=10)

    def test_invalid_pairs_and_thresholds_fail_as_json(self):
        for args in [("--pair", "##fff", "#000"), ("--pair", "#fff", "rgba(0,0,0,.3)"),
                     ("--pair", "rgba(256,0,1,.5)", "#fff"), ("--matrix", "--min-ratio", "NaN"),
                     ("--matrix", "--min-ratio", "0"), ("--profile", "no-such-file.md"),
                     ("--export-profile", "mocha", "paired", "--series", "9")]:
            with self.subTest(args=args):
                code, report = cli("verify_contrast.py", *args)
                self.assertNotEqual(code, 0)
                self.assertEqual(report["status"], "FAIL")
                self.assertTrue(report["error"])

    def test_matrix_rejects_bad_card_badge_and_chrome(self):
        t = verify_contrast.THEMES["daisy-dark"]
        with patch.dict(t, wcard=verify_contrast.PALETTES["observable"]["light"][0], pc=t["primary"]), \
             patch.dict(verify_contrast.ON_ACCENT, light=t["wacc"]):
            result = verify_contrast.audit_matrix()
        scopes = [f["scope"] for f in result["failures"]]
        for suffix in ("/wcard", "/badge", "pc/primary", "on-accent"):
            self.assertTrue(any(s.endswith(suffix) for s in scopes), suffix)
        self.assertEqual(result["min_ratio"], 1)

    def test_cli_profile_round_trip(self):
        args = ("--export-profile", "daisy-dark", "paired", "--series", "4", "--date", "2026-01-01")
        code, data = cli("verify_contrast.py", *args)
        self.assertEqual(code, 0)
        self.assertEqual(data["markdown"], cli("verify_contrast.py", *args)[1]["markdown"])
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "profile.md"
            path.write_text(data["markdown"], encoding="utf-8-sig")
            code, report = cli("verify_contrast.py", "--profile", path, "--strict-profile")
        self.assertEqual(code, 0)
        self.assertTrue(report["complete"])
        for idx, skin in enumerate(("light", "dark")):
            entries = [c for c in report["checks"] if c["skin"] == skin and c["role"] == "accent"]
            self.assertEqual(entries[0]["fg"], verify_contrast.PALETTES["paired"][skin][3])
            self.assertEqual(entries[0]["bg"], verify_contrast.THEMES["daisy-dark"][("wbg", "b1")[idx]])

    def test_every_theme_palette_exports_verified_columns(self):
        for theme in verify_contrast.THEMES:
            for palette in verify_contrast.PALETTES:
                md = verify_contrast.render_profile(theme, palette, None, "2026-01-01")
                report = verify_contrast.check_profile(md, strict=True)
                self.assertEqual(report["status"], "OK", (theme, palette, report["failures"]))

    def test_metadata_and_role_corruption(self):
        md = verify_contrast.render_profile("mocha", "okabe", None, "2026-01-01")
        ink = next(line for line in md.splitlines() if "`ink`" in line)
        for bad in [md + md, md.split("-->")[1], md.replace("mocha-okabe", "default"),
                    md.replace("mocha-okabe", "../other"), md.replace("created:", "updated:"),
                    md.replace("2026-01-01", "2026-02-30"), md + ink, md.replace("#100f0f", "red"),
                    md.replace("`cat-7`", "`cat-9`"), md.replace("`soft`", "`other`")]:
            with self.assertRaises(ValueError):
                verify_contrast.check_profile(bad, strict=True)

    def test_profile_checks_badges_and_alpha_text(self):
        md = verify_contrast.render_profile("mocha", "okabe", None, "2026-01-01")
        bad = md.replace("#100f0f", "rgba(0,0,0,.1)").replace("#14191f", "#ffffff")
        report = verify_contrast.check_profile(bad, strict=True)
        self.assertTrue({"ink", "on-accent"} <= {e["role"] for e in report["failures"]})


class TestDiagramContracts(unittest.TestCase):
    svg = ('<svg role="img" viewBox="-2,0 10 20" aria-labelledby="t d">'
           '<title id="t">A</title><desc id="d">B</desc></svg>')

    def inspect(self, source, offline=True, suffix=".html"):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / ("diagram" + suffix)
            path.write_text(source, encoding="utf-8")
            return lint_diagram.lint_file(path, offline)

    def test_nested_names_cannot_replace_direct_names(self):
        desc = '<desc id="d">B</desc>'
        for tag in ("g", "defs", "svg"):
            nested = f"<{tag}>{desc}</{tag}>"
            self.assertEqual(self.inspect(self.svg.replace(desc, nested))["status"], "FAIL")
            good = self.svg.replace(desc, nested.replace('id="d"', 'id="other"') + desc)
            self.assertEqual(self.inspect(good)["status"], "OK")
        self.assertEqual(self.inspect(self.svg.replace("<title", "<svg/><title"))["status"], "FAIL")

    def test_both_accessible_ids_required(self):
        for source in [self.svg.replace('id="d"', ''), self.svg.replace('id="t"', ''),
                       self.svg.replace('t d', 'd t'), self.svg.replace('t d', 't d ghost'),
                       self.svg.replace('id="d"', 'id="t"'), self.svg.replace('>B<', '> <')]:
            self.assertEqual(self.inspect(source)["status"], "FAIL", source)

    def test_css_and_media_network_references(self):
        for resource in ['<style>@import "//cdn/test";</style>', '<style>@import url(https://cdn);</style>',
                         '<style>@font-face{src:URL( "//cdn/font" )}</style>',
                         '<g style="fill:url(https://cdn/a)"/>', '<image href="//cdn/image"/>',
                         '<use xlink:href="https://cdn/a#icon"/>', '<image href="http://cdn"/>',
                         '<img srcset="icon.png 1x, //cdn/2x.png 2x"/>']:
            with self.subTest(resource=resource):
                if resource.startswith("<img"):
                    source = resource + self.svg
                else:
                    source = self.svg.replace("</svg>", resource + "</svg>")
                self.assertEqual(self.inspect(source, False)["status"], "OK")
                self.assertEqual(self.inspect(source)["status"], "FAIL")
        local = '<style>/* @import "//unused"; */ .a{background:url(data:image/png;base64,AA)}</style>'
        self.assertEqual(self.inspect(local + self.svg)["status"], "OK")

    def test_forward_references_and_dangling_ids(self):
        for ref in ['<use href="#node"/>', '<path marker-end="url(#node)"/>',
                    '<style>path{fill:url(\'#node\')}</style>']:
            bad = self.svg.replace("</svg>", ref + "</svg>")
            good = bad.replace("</svg>", '<defs><g id="node"/></defs></svg>')
            self.assertEqual(self.inspect(bad)["status"], "FAIL")
            self.assertEqual(self.inspect(good)["status"], "OK")

    def test_standalone_xml_and_numbers(self):
        self.assertEqual(self.inspect(self.svg, suffix=".svg")["status"], "OK")
        for source in (self.svg + "<svg/>", self.svg.replace("viewBox", "viewbox"), self.svg[:-6]):
            self.assertEqual(self.inspect(source, suffix=".svg")["status"], "FAIL")
        for value in ("0,,0,10,10", "0 0 1e999 4", "0 0 12px 9"):
            self.assertIsNotNone(lint_diagram.parse_viewbox(value))

    def test_motion_and_visibility_are_advisories(self):
        source = self.svg.replace("</svg>", '<path opacity="0"><animate attributeName="x"/></path></svg>')
        report = self.inspect(source)
        self.assertEqual(report["status"], "OK")
        css = '<style>.topic{opacity:0}</style>'
        hidden = self.svg.replace("</svg>", '<g class="topic"/></svg>')
        self.assertTrue(self.inspect(css + hidden)["warnings"])
        self.assertFalse(self.inspect(css + self.svg)["warnings"])
        for term in ("visibility", "print", "reduced-motion"):
            self.assertIn(term, " ".join(report["warnings"]))

    def test_all_starters_and_examples_offline(self):
        code, result = cli("lint_diagram.py", "--all-examples", "--all-templates", "--offline")
        self.assertEqual((code, result["checked"], result["warnings"]), (0, 83, 0))
        for slug, number, _, core in build_studio.CATALOG:
            if not core or int(number) < 53:
                continue
            with self.subTest(slug=slug):
                html = (ROOT / "assets" / "examples" / f"example-{slug}.html").read_text(encoding="utf-8")
                self.assertNotRegex(html, r"(?i)<(?:script|link)\b")
                self.assertIn("diagram-container", html)
                self.assertIn("@media print", html)
                diagram = re.search(r"<svg\b.*?</svg>", html, re.DOTALL)
                self.assertIsNotNone(diagram)
                svg = ET.fromstring(diagram.group())
                self.assertTrue(svg.findall(".//{*}text"))
        for name in ("index.html", "icons.html"):
            parser = lint_diagram.DiagramInspector(offline=True)
            parser.feed((ROOT / "assets" / name).read_text(encoding="utf-8"))
            parser.finish()
            self.assertEqual(parser.errors, [])


class TestCatalogContracts(unittest.TestCase):
    def test_build_and_preview_reports(self):
        for args in [("daisy68_catalog.py",), ("build_studio.py", "--check")]:
            code, data = cli(*args)
            self.assertEqual((code, data["components"]), (0, 68))
            if args[0] == "build_studio.py":
                self.assertEqual((data["core"], data["examples"]), (68, 78))
        html = (ROOT / "assets" / "index.html").read_text(encoding="utf-8")
        labels = dict(re.findall(r'data-scope="(\w+)"[^>]*>[^<\d]*(\d+)', html))
        self.assertEqual(labels, {"all": "78", "core": "68", "animated": "10"})

    def test_preview_validation_rejects_invalid_svg_contracts(self):
        item = daisy68_catalog.DAISY_68_ITEMS[0]
        for bad in ["<svg/>", item["svg"].replace("</svg>", "<g id='q'/><g id='q'/></svg>"),
                    item["svg"].replace("</svg>", '<path fill="url(#absent)"/></svg>')]:
            with patch.dict(item, svg=bad), self.assertRaises(ValueError):
                daisy68_catalog.validate_catalog()

    def test_missing_or_duplicate_build_markers(self):
        for text in ("start", "end start", "start end start end"):
            with self.assertRaises(ValueError):
                build_studio.replace_marker(text, "start", "end", "new")

    def test_animation_catalog_parity(self):
        doc = (ROOT / "references" / "diagram-catalog.md").read_text(encoding="utf-8")
        variants = {slug for slug, _, _, core in build_studio.CATALOG if not core}
        self.assertEqual({s.removeprefix("example-") for s in re.findall(r"\b([a-z0-9-]+-animated)\b", doc)}, variants)
        starred = {line.split("|")[1].strip() for line in doc.splitlines()
                   if line.startswith("|") and "★" in line}
        self.assertEqual(starred, {code[:2] for _, code, _, core in build_studio.CATALOG if not core})


if __name__ == "__main__":
    unittest.main()
