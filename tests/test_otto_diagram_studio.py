"""Regression test suite for otto-diagram-studio scripts, contrast matrix, and studio assets."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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
        self.assertEqual(payload["checked"], 62)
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

    def test_diagram_catalog_doc_matches_shipped_52_types(self) -> None:
        doc = (ROOT / "references" / "diagram-catalog.md").read_text(encoding="utf-8")
        doc_slugs = []
        for line in doc.splitlines():
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(parts) == 4 and parts[0].isdigit() and parts[2].startswith("`") and parts[2].endswith("`"):
                doc_slugs.append(parts[2].strip("`"))
        core_slugs = [slug for slug, _, _, is_core in build_studio.CATALOG_62 if is_core]
        self.assertEqual(doc_slugs, core_slugs)


if __name__ == "__main__":
    unittest.main()
