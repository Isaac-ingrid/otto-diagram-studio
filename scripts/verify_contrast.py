#!/usr/bin/env python3
"""WCAG 2.x contrast verifier for otto-diagram-studio's 16 skins x 8 palettes and Client Profiles.

Pure Python 3.10+ standard library. Single source of truth for the 16 calibrated
skins (8 dark + 8 light) and 8 categorical palettes (1,024 combinations on each surface).

Usage:
  python scripts/verify_contrast.py --matrix [--json]
  python scripts/verify_contrast.py --pair "#af3029" "#fffcf0" [--min-ratio 4.5] [--json]
  python scripts/verify_contrast.py --profile path/to/profile.md [--strict-profile] [--json]
  python scripts/verify_contrast.py --export-profile mocha catppuccin [--series 3] [--date YYYY-MM-DD]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

THEMES: dict[str, dict[str, str]] = {
    "daisy-dark": {
        "name": "DaisyUI Dark", "pol": "dark", "wpol": "light",
        "b1": "#1d232a", "b2": "#191e24", "b3": "#14191f",
        "bc": "#ecf0f7", "muted": "#a6b0c3", "primary": "#9aa0ff", "pc": "#14191f",
        "neutral": "#11161c", "nc": "#ecf0f7",
        "border": "rgba(236,240,247,0.10)", "borderStrong": "rgba(236,240,247,0.22)",
        "wbg": "#e6eaf1", "wcard": "#ffffff", "wink": "#242b36", "wmut": "#4b5565",
        "wrule": "rgba(36,43,54,0.18)", "wacc": "#b53200", "wlnk": "#1d4ed8", "sacc": "#2dd4bf",
    },
    "dracula": {
        "name": "Dracula", "pol": "dark", "wpol": "dark",
        "b1": "#282a36", "b2": "#21222c", "b3": "#191a22",
        "bc": "#f8f8f2", "muted": "#b4c0e2", "primary": "#ff79c6", "pc": "#191a22",
        "neutral": "#1b1c24", "nc": "#f8f8f2",
        "border": "rgba(180,192,226,0.14)", "borderStrong": "rgba(180,192,226,0.28)",
        "wbg": "#282a36", "wcard": "#303341", "wink": "#f8f8f2", "wmut": "#b4c0e2",
        "wrule": "rgba(180,192,226,0.24)", "wacc": "#ff79c6", "wlnk": "#8be9fd", "sacc": "#ff79c6",
    },
    "mocha": {
        "name": "Catppuccin Mocha", "pol": "dark", "wpol": "dark",
        "b1": "#1e1e2e", "b2": "#181825", "b3": "#11111b",
        "bc": "#cdd6f4", "muted": "#bac2de", "primary": "#fab387", "pc": "#11111b",
        "neutral": "#141420", "nc": "#cdd6f4",
        "border": "rgba(205,214,244,0.12)", "borderStrong": "rgba(205,214,244,0.25)",
        "wbg": "#1e1e2e", "wcard": "#28283d", "wink": "#cdd6f4", "wmut": "#bac2de",
        "wrule": "rgba(205,214,244,0.22)", "wacc": "#fab387", "wlnk": "#89b4fa", "sacc": "#fab387",
    },
    "tokyo": {
        "name": "Tokyo Night", "pol": "dark", "wpol": "dark",
        "b1": "#1a1b26", "b2": "#16161e", "b3": "#101017",
        "bc": "#c0caf5", "muted": "#9aa5ce", "primary": "#7aa2f7", "pc": "#101017",
        "neutral": "#13141c", "nc": "#c0caf5",
        "border": "rgba(192,202,245,0.12)", "borderStrong": "rgba(192,202,245,0.25)",
        "wbg": "#1a1b26", "wcard": "#24283b", "wink": "#c0caf5", "wmut": "#9aa5ce",
        "wrule": "rgba(192,202,245,0.24)", "wacc": "#bb9af7", "wlnk": "#7dcfff", "sacc": "#bb9af7",
    },
    "dim": {
        "name": "DaisyUI Dim", "pol": "dark", "wpol": "dark",
        "b1": "#2a303c", "b2": "#242933", "b3": "#1e222b",
        "bc": "#ecf0f7", "muted": "#b2bcd1", "primary": "#93c5fd", "pc": "#1e222b",
        "neutral": "#1a1e26", "nc": "#ecf0f7",
        "border": "rgba(236,240,247,0.10)", "borderStrong": "rgba(236,240,247,0.22)",
        "wbg": "#2a303c", "wcard": "#2d3542", "wink": "#ecf0f7", "wmut": "#b2bcd1",
        "wrule": "rgba(236,240,247,0.22)", "wacc": "#fbbf24", "wlnk": "#67e8f9", "sacc": "#fbbf24",
    },
    "rosepine": {
        "name": "Rosé Pine", "pol": "dark", "wpol": "dark",
        "b1": "#191724", "b2": "#1f1d2e", "b3": "#13111c",
        "bc": "#e0def4", "muted": "#a8a4c2", "primary": "#ebbcba", "pc": "#191724",
        "neutral": "#13111c", "nc": "#e0def4",
        "border": "rgba(224,222,244,0.12)", "borderStrong": "rgba(224,222,244,0.24)",
        "wbg": "#191724", "wcard": "#26233a", "wink": "#e0def4", "wmut": "#a8a4c2",
        "wrule": "rgba(224,222,244,0.22)", "wacc": "#f6c177", "wlnk": "#9ccfd8", "sacc": "#f6c177",
    },
    "gruvbox-dk": {
        "name": "Gruvbox Dark", "pol": "dark", "wpol": "dark",
        "b1": "#282828", "b2": "#1d2021", "b3": "#161819",
        "bc": "#ebdbb2", "muted": "#c4b594", "primary": "#fe8019", "pc": "#1d2021",
        "neutral": "#161819", "nc": "#ebdbb2",
        "border": "rgba(235,219,178,0.12)", "borderStrong": "rgba(235,219,178,0.25)",
        "wbg": "#282828", "wcard": "#32302f", "wink": "#ebdbb2", "wmut": "#c4b594",
        "wrule": "rgba(235,219,178,0.22)", "wacc": "#fabd2f", "wlnk": "#83a598", "sacc": "#fabd2f",
    },
    "everforest": {
        "name": "Everforest Dark", "pol": "dark", "wpol": "dark",
        "b1": "#2d353b", "b2": "#272e33", "b3": "#1e2326",
        "bc": "#d3c6aa", "muted": "#a7b3a8", "primary": "#a7c080", "pc": "#1e2326",
        "neutral": "#1e2326", "nc": "#d3c6aa",
        "border": "rgba(211,198,170,0.13)", "borderStrong": "rgba(211,198,170,0.25)",
        "wbg": "#2d353b", "wcard": "#293138", "wink": "#d3c6aa", "wmut": "#a7b3a8",
        "wrule": "rgba(211,198,170,0.22)", "wacc": "#e69875", "wlnk": "#7fbbb3", "sacc": "#e69875",
    },
    "flexoki": {
        "name": "Flexoki Paper", "pol": "light", "wpol": "light",
        "b1": "#fffcf0", "b2": "#f2f0e5", "b3": "#e6e4d9",
        "bc": "#100f0f", "muted": "#575653", "primary": "#af3029", "pc": "#fffcf0",
        "neutral": "#1c1b1a", "nc": "#fffcf0",
        "border": "rgba(16,15,15,0.12)", "borderStrong": "rgba(16,15,15,0.24)",
        "wbg": "#fffcf0", "wcard": "#ffffff", "wink": "#100f0f", "wmut": "#575653",
        "wrule": "rgba(16,15,15,0.18)", "wacc": "#af3029", "wlnk": "#205ea6", "sacc": "#af3029",
    },
    "latte": {
        "name": "Catppuccin Latte", "pol": "light", "wpol": "light",
        "b1": "#eff1f5", "b2": "#e6e9ef", "b3": "#dce0e8",
        "bc": "#4c4f69", "muted": "#555870", "primary": "#b53200", "pc": "#ffffff",
        "neutral": "#2d3142", "nc": "#f5f5f5",
        "border": "rgba(76,79,105,0.14)", "borderStrong": "rgba(76,79,105,0.28)",
        "wbg": "#eff1f5", "wcard": "#ffffff", "wink": "#4c4f69", "wmut": "#555870",
        "wrule": "rgba(76,79,105,0.20)", "wacc": "#b53200", "wlnk": "#1858d6", "sacc": "#b53200",
    },
    "corporate": {
        "name": "Corporate Light", "pol": "light", "wpol": "light",
        "b1": "#f4f6f9", "b2": "#e9edf3", "b3": "#dde3ec",
        "bc": "#1e293b", "muted": "#475569", "primary": "#1d4ed8", "pc": "#ffffff",
        "neutral": "#0f172a", "nc": "#f8fafc",
        "border": "rgba(30,41,59,0.12)", "borderStrong": "rgba(30,41,59,0.24)",
        "wbg": "#f4f6f9", "wcard": "#ffffff", "wink": "#1e293b", "wmut": "#475569",
        "wrule": "rgba(30,41,59,0.18)", "wacc": "#1d4ed8", "wlnk": "#0f766e", "sacc": "#1d4ed8",
    },
    "nord": {
        "name": "Nord Light", "pol": "light", "wpol": "light",
        "b1": "#eceff4", "b2": "#e5e9f0", "b3": "#d8dee9",
        "bc": "#2e3440", "muted": "#4c566a", "primary": "#3b5998", "pc": "#ffffff",
        "neutral": "#2e3440", "nc": "#eceff4",
        "border": "rgba(46,52,64,0.12)", "borderStrong": "rgba(46,52,64,0.25)",
        "wbg": "#eceff4", "wcard": "#ffffff", "wink": "#2e3440", "wmut": "#4c566a",
        "wrule": "rgba(46,52,64,0.18)", "wacc": "#3b5998", "wlnk": "#0e7490", "sacc": "#3b5998",
    },
    "emerald": {
        "name": "Emerald Editorial", "pol": "light", "wpol": "light",
        "b1": "#f3f7f4", "b2": "#e7f0ea", "b3": "#d9e6de",
        "bc": "#172b24", "muted": "#3f5a50", "primary": "#0e6b63", "pc": "#ffffff",
        "neutral": "#132620", "nc": "#f3f7f4",
        "border": "rgba(23,43,36,0.12)", "borderStrong": "rgba(23,43,36,0.24)",
        "wbg": "#f3f7f4", "wcard": "#ffffff", "wink": "#172b24", "wmut": "#3f5a50",
        "wrule": "rgba(23,43,36,0.18)", "wacc": "#0e6b63", "wlnk": "#1d4ed8", "sacc": "#0e6b63",
    },
    "cupcake": {
        "name": "Cupcake Warm", "pol": "light", "wpol": "light",
        "b1": "#faf7f5", "b2": "#efeae6", "b3": "#e5ded8",
        "bc": "#291334", "muted": "#5d4967", "primary": "#a61e69", "pc": "#ffffff",
        "neutral": "#291334", "nc": "#faf7f5",
        "border": "rgba(41,19,52,0.12)", "borderStrong": "rgba(41,19,52,0.24)",
        "wbg": "#faf7f5", "wcard": "#ffffff", "wink": "#291334", "wmut": "#5d4967",
        "wrule": "rgba(41,19,52,0.18)", "wacc": "#a61e69", "wlnk": "#2c53b8", "sacc": "#a61e69",
    },
    "silk": {
        "name": "Silk Minimal", "pol": "light", "wpol": "light",
        "b1": "#f8f8f6", "b2": "#efefe9", "b3": "#e4e4dc",
        "bc": "#1c1917", "muted": "#57534e", "primary": "#a04708", "pc": "#ffffff",
        "neutral": "#1c1917", "nc": "#f8f8f6",
        "border": "rgba(28,25,23,0.12)", "borderStrong": "rgba(28,25,23,0.24)",
        "wbg": "#f8f8f6", "wcard": "#ffffff", "wink": "#1c1917", "wmut": "#57534e",
        "wrule": "rgba(28,25,23,0.18)", "wacc": "#a04708", "wlnk": "#1d4ed8", "sacc": "#a04708",
    },
    "caramel": {
        "name": "Caramel Studio", "pol": "light", "wpol": "light",
        "b1": "#faf4ec", "b2": "#f2e7d8", "b3": "#e8d8c3",
        "bc": "#2c1d11", "muted": "#614a37", "primary": "#9a3412", "pc": "#ffffff",
        "neutral": "#2c1d11", "nc": "#faf4ec",
        "border": "rgba(44,29,17,0.12)", "borderStrong": "rgba(44,29,17,0.24)",
        "wbg": "#faf4ec", "wcard": "#ffffff", "wink": "#2c1d11", "wmut": "#614a37",
        "wrule": "rgba(44,29,17,0.18)", "wacc": "#9a3412", "wlnk": "#1d4ed8", "sacc": "#9a3412",
    },
}

PALETTES: dict[str, dict[str, Any]] = {
    "observable": {
        "name": "Observable10",
        "light": ["#2c53b8", "#8e5500", "#b8311b", "#0c7166", "#1f7634", "#b32463", "#7b39d1", "#565b66"],
        "dark": ["#7db4ff", "#fbbf24", "#ff8484", "#5eead4", "#7ee081", "#f9a8d4", "#c4b5fd", "#cbd5e1"],
    },
    "okabe": {
        "name": "Okabe-Ito",
        "light": ["#8a5400", "#00649e", "#007355", "#766500", "#00598a", "#a64500", "#9c3e75", "#4c5460"],
        "dark": ["#f5b74a", "#67cbff", "#5ee2b3", "#f0e442", "#79b8ff", "#ff9b63", "#f4a3d2", "#cbd5e1"],
    },
    "paired": {
        "name": "Paired Vivid",
        "light": ["#1d5fa7", "#237435", "#be2c2c", "#984d00", "#6c3db5", "#8a4b1f", "#0b6e75", "#525866"],
        "dark": ["#7dc2ff", "#7de086", "#ff8787", "#fbbf59", "#c7a3ff", "#e8b07b", "#5ce1e6", "#cbd5e1"],
    },
    "catppuccin": {
        "name": "Catppuccin",
        "light": ["#1e5ad8", "#9e4d00", "#b92848", "#0d706a", "#267428", "#a82d7d", "#7430c9", "#52576b"],
        "dark": ["#89b4fa", "#fab387", "#f38ba8", "#94e2d5", "#a6e3a1", "#f5c2e7", "#cba6f7", "#bac2de"],
    },
    "kanagawa": {
        "name": "Kanagawa",
        "light": ["#2b5a8e", "#8f5614", "#ad3038", "#1d6f67", "#3f6e33", "#8d3b68", "#6d48a6", "#58564f"],
        "dark": ["#7fb4ca", "#e6c384", "#ff7582", "#7aa89f", "#98bb6c", "#dc8ba5", "#b39df3", "#c8c093"],
    },
    "cyber": {
        "name": "Cyber Neon",
        "light": ["#006694", "#a81d6f", "#6a2cd4", "#007452", "#9e4900", "#b82040", "#1f54d4", "#4d5566"],
        "dark": ["#5ce1ff", "#ff75d8", "#c299ff", "#5cf2b6", "#ffb84d", "#ff7a90", "#82aaff", "#d0d7e5"],
    },
    "nord-cat": {
        "name": "Nord Polar",
        "light": ["#2f5d8a", "#994c2e", "#a83340", "#196d6b", "#406b35", "#804775", "#4c5499", "#4c566a"],
        "dark": ["#88c0d0", "#dc937c", "#eb7e89", "#8fbcbb", "#a3be8c", "#d19ac2", "#94a9e6", "#d8dee9"],
    },
    "pastel": {
        "name": "Warm Editorial",
        "light": ["#345f8c", "#9c5119", "#ad3838", "#1f7062", "#476e2c", "#9e3b68", "#6b479e", "#5b554e"],
        "dark": ["#99c2eb", "#f0b27a", "#f1948a", "#76d7c4", "#a9dfbf", "#f4a7c8", "#c39bd3", "#d5cfc7"],
    },
}


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    cleaned = hex_color.strip().removeprefix("#")
    if len(cleaned) == 3:
        cleaned = "".join(c * 2 for c in cleaned)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", cleaned):
        raise ValueError(f"Invalid hex color: {hex_color!r}")
    return int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16)


def color(value: str) -> tuple[int, int, int, float]:
    match = re.fullmatch(
        r"rgba\(\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})\s*,\s*([0-9]*\.?[0-9]+)\s*\)",
        value.strip(), re.I,
    )
    if not match:
        return (*hex_to_rgb(value), 1.0)
    r, g, b = map(int, match.groups()[:3])
    alpha = float(match[4])
    if max(r, g, b) > 255 or not 0 <= alpha <= 1:
        raise ValueError(f"Invalid RGBA color: {value!r}")
    return r, g, b, alpha


def relative_luminance(value: str, background: str | None = None) -> float:
    def channel(v: float) -> float:
        s = v / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b, alpha = color(value)
    if alpha < 1:
        if background is None or color(background)[3] != 1:
            raise ValueError("Translucent colors require an opaque background")
        # Composite in sRGB before linearization, without rounding to 8 bits.
        r, g, b = (x * alpha + y * (1 - alpha) for x, y in zip((r, g, b), color(background)))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = relative_luminance(fg, bg), relative_luminance(bg)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


ON_ACCENT = {"dark": "#14191f", "light": "#ffffff"}
CHROME = {"b1": ["bc", "muted", "primary", "sacc"], "b2": ["bc", "muted", "primary", "sacc"],
          "b3": ["bc", "muted", "primary", "sacc"], "primary": ["pc"], "neutral": ["nc"]}


def audit_matrix(min_ratio: float = 4.5) -> dict[str, Any]:
    failures = []
    minima = {}
    counts = {}

    def check(group: str, scope: str, fg: str, bg: str) -> None:
        ratio = contrast_ratio(fg, bg)
        counts[group] = counts.get(group, 0) + 1
        minima[group] = min(ratio, minima.get(group, 21))
        if ratio < min_ratio:
            failures.append({"scope": scope, "fg": fg, "bg": bg, "ratio": round(ratio, 5)})

    if len(THEMES) != 16 or len(PALETTES) != 8 or any(
        len(p[pol]) != 8 for p in PALETTES.values() for pol in ON_ACCENT
    ):
        raise ValueError("Expected 16 themes and 8 palettes of 8 light and 8 dark colors")
    for key, t in THEMES.items():
        on = ON_ACCENT[t["wpol"]]
        for bg in ("wbg", "wcard"):
            for role in ("wink", "wmut", "wacc", "wlnk"):
                check("roles", f"{key}:{role}/{bg}", t[role], t[bg])
        check("roles", f"{key}:on-accent", on, t["wacc"])
        for bg, roles in CHROME.items():
            for role in roles:
                check("roles", f"{key}:{role}/{bg}", t[role], t[bg])
        for pkey, pal in PALETTES.items():
            for i, swatch in enumerate(pal[t["wpol"]]):
                scope = f"{key}:{pkey}:S{i + 1}"
                check("palette", scope + "/wbg", swatch, t["wbg"])
                check("card", scope + "/wcard", swatch, t["wcard"])
                check("badge", scope + "/badge", on, swatch)
                # Stage labels use the outer polarity, even on a light well in a dark UI.
                for bg in ("b1", "b2"):
                    check("stage", scope + "/" + bg, pal[t["pol"]][i], t[bg])
    return {
        "status": "FAIL" if failures else "OK", "themes": len(THEMES), "palettes": len(PALETTES),
        "palette_pairs_checked": counts["palette"], "role_checks": counts["roles"],
        "counts": counts, "total_checks": sum(counts.values()),
        "minima": {k: round(v, 5) for k, v in minima.items()},
        "min_ratio": round(min(minima.values()), 5), "threshold": min_ratio, "failures": failures,
    }


PROFILE_ROLES = {
    "paper": "Page background", "paper-2": "Card background", "ink": "Primary text",
    "muted": "Secondary text", "soft": "Sublabels", "rule": "Decorative hairline",
    "rule-solid": "Decorative border", "accent": "Focal text", "on-accent": "Solid badge text",
    "accent-tint": "Decorative fill", "link": "External links",
    **{f"cat-{i}": f"Series {i}" for i in range(1, 9)},
}


def profile_base(theme: str, pol: str) -> dict[str, str]:
    t = THEMES[theme]
    if pol != t["wpol"]:
        t = THEMES["flexoki" if pol == "light" else "daisy-dark"]
    # DaisyUI Dark has a light diagram well. Its dark column uses the outer skin.
    if t["wpol"] != pol:
        t = dict(t, wbg=t["b1"], wcard=t["b2"], wink=t["bc"], wmut=t["muted"],
                 wacc=t["sacc"], wlnk="#7db4ff", wrule=t["border"])
    return {"paper": t["wbg"], "paper-2": t["wcard"], "ink": t["wink"], "muted": t["wmut"],
            "soft": t["wmut"], "rule": t["wrule"], "rule-solid": t["borderStrong"],
            "link": t["wlnk"], "accent": t["wacc"], "on-accent": ON_ACCENT[pol]}


def render_profile(theme: str, palette: str, series: int | None, day: str) -> str:
    columns = []
    for pol in ("light", "dark"):
        roles = profile_base(theme, pol)
        roles.update({f"cat-{i}": c for i, c in enumerate(PALETTES[palette][pol], 1)})
        if series is not None:
            roles["accent"] = roles[f"cat-{series}"]
        r, g, b = hex_to_rgb(roles["accent"])
        roles["accent-tint"] = f"rgba({r},{g},{b},{0.11 if pol == 'light' else 0.18})"
        columns.append(roles)
    slug = f"{theme}-{palette}" + (f"-s{series}" if series else "")
    lines = ["<!-- diagram-design-profile", f"name: {THEMES[theme]['name']} · {PALETTES[palette]['name']}",
             f"slug: {slug}", "source-url: none", f"created: {day}", f"updated: {day}",
             "notes: Generated from otto-diagram-studio", "-->", "# Style Guide", "",
             "| Role | Purpose | Default (light) | Default (dark) |", "|---|---|---|---|"]
    for role, purpose in PROFILE_ROLES.items():
        lines.append(f"| `{role}` | {purpose} | `{columns[0][role]}` | `{columns[1][role]}` |")
    return "\n".join(lines + ["", "Font source: `system`", ""])


def check_profile(text: str, min_ratio: float = 4.5, strict: bool = False) -> dict[str, Any]:
    text = text.replace("\r\n", "\n")
    marker = "<!-- diagram-design-profile"
    header, sep, body = text.strip().partition("-->")
    if not sep or not header.startswith(marker + "\n") or text.count(marker) != 1:
        raise ValueError("Expected one diagram-design-profile header at the start")
    meta = {}
    for line in header.splitlines()[1:]:
        key, colon, value = line.partition(":")
        if not colon or not key.strip() or key.strip() in meta:
            raise ValueError("Malformed or duplicate profile metadata")
        meta[key.strip()] = value.strip()
    for field in ("name", "slug", "source-url", "created", "updated", "notes"):
        if not meta.get(field):
            raise ValueError(f"Missing metadata: {field}")
    if meta["slug"] == "default" or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", meta["slug"]):
        raise ValueError("Invalid or reserved profile slug")
    for field in ("created", "updated"):
        if date.fromisoformat(meta[field]).isoformat() != meta[field]:
            raise ValueError(f"Expected YYYY-MM-DD for {field}")
    if meta["created"] > meta["updated"]:
        raise ValueError("updated precedes created")
    if not body.lstrip().startswith("# Style Guide\n"):
        raise ValueError("Missing # Style Guide")
    rows = {}
    if strict and not re.search(r"(?im)^\|\s*Role\s*\|[^|]+\|[^|]*light[^|]*\|[^|]*dark[^|]*\|\s*$", body):
        raise ValueError("Expected Role, Purpose, light and dark column headings")
    for line in body.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0].lower() == "role" or re.fullmatch(r":?-+:?", cells[0]):
            continue
        if len(cells) != 4 or not all(re.fullmatch(r"`[^`]+`", cells[i]) for i in (0, 2, 3)):
            raise ValueError("Malformed profile table row")
        role = cells[0][1:-1]
        if role.startswith("cat-") and role not in PROFILE_ROLES:
            raise ValueError(f"Unknown series role: {role}")
        if role in rows:
            raise ValueError(f"Duplicate role: {role}")
        rows[role] = (cells[2][1:-1], cells[3][1:-1])
        for value in rows[role]:
            color(value)
    # Older studio exports placed the swatches after the table.
    legacy = {}
    for line in body.splitlines():
        if not line.startswith("Series ("):
            continue
        match = re.fullmatch(r"Series \(.+ (light|dark)\): (.+)", line)
        if not match or match[1] in legacy:
            raise ValueError("Invalid legacy series")
        legacy[match[1]] = [v.strip() for v in match[2].split(",")]
    if legacy:
        if strict or any(k.startswith("cat-") for k in rows) or any(len(legacy.get(k, [])) != 8 for k in ON_ACCENT):
            raise ValueError("Use eight explicit cat-* rows for a complete profile")
        for i, pair in enumerate(zip(legacy["light"], legacy["dark"]), 1):
            rows[f"cat-{i}"] = pair
        rows.setdefault("on-accent", (ON_ACCENT["light"], ON_ACCENT["dark"]))
    required = set(PROFILE_ROLES) if strict else {"paper", "ink", "muted", "accent", "link"}
    if any(k.startswith("cat-") for k in rows):
        required.update(f"cat-{i}" for i in range(1, 9))
        required.add("on-accent")
    if missing := sorted(required - rows.keys()):
        raise ValueError("Missing required roles: " + ", ".join(missing))

    failures, checks = [], []
    for idx, skin in enumerate(("light", "dark")):
        for role in ("ink", "muted", "soft", "accent", "link", *(k for k in rows if k.startswith("cat-"))):
            if role not in rows:
                continue
            pairs = [(role, "paper")]
            if "paper-2" in rows:
                pairs.append((role, "paper-2"))
            if "on-accent" in rows and (role == "accent" or role.startswith("cat-")):
                pairs.append(("on-accent", role))
            for foreground, background in pairs:
                fg, bg = rows[foreground][idx], rows[background][idx]
                ratio = contrast_ratio(fg, bg)
                entry = {"skin": skin, "role": foreground, "surface": background,
                         "fg": fg, "bg": bg, "ratio": round(ratio, 5)}
                checks.append(entry)
                if ratio < min_ratio:
                    failures.append(entry)
    return {"status": "FAIL" if failures else "OK", "checks": checks, "failures": failures,
            "complete": not legacy and PROFILE_ROLES.keys() <= rows.keys(), "threshold": min_ratio}


def audit_profile(profile_path: Path, min_ratio: float = 4.5, strict: bool = False) -> dict[str, Any]:
    try:
        result = check_profile(profile_path.read_text(encoding="utf-8-sig"), min_ratio, strict)
    except (OSError, ValueError) as exc:
        result = {"status": "FAIL", "error": str(exc), "failures": []}
    return {"profile": str(profile_path), **result}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check diagram contrast or print a two-column Client Profile.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--matrix", action="store_true", help="Check wells, cards, badges and chrome")
    group.add_argument("--pair", nargs=2, metavar=("FG", "BG"), help="Hex or rgba() foreground on opaque background")
    group.add_argument("--profile", type=Path, help="Check a Client Profile Markdown file")
    group.add_argument("--export-profile", nargs=2, metavar=("THEME", "PALETTE"), help="Write verified Markdown to stdout")
    parser.add_argument("--strict-profile", action="store_true", help="Require the complete export schema with --profile")
    parser.add_argument("--series", help="Use series 1..8 as export accent")
    parser.add_argument("--date", help="Export date (YYYY-MM-DD, default UTC today)")
    parser.add_argument("--min-ratio", default=4.5)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        threshold = float(args.min_ratio)
        if not 1 <= threshold <= 21:
            raise ValueError("--min-ratio must be finite and in [1, 21]")
        if args.strict_profile and not args.profile:
            raise ValueError("--strict-profile requires --profile")
        if not args.export_profile and (args.series is not None or args.date is not None):
            raise ValueError("--series and --date require --export-profile")
        if args.matrix:
            result = audit_matrix(threshold)
        elif args.pair:
            fg, bg = args.pair
            ratio = contrast_ratio(fg, bg)
            result = {"status": "OK" if ratio >= threshold else "FAIL", "fg": fg, "bg": bg,
                      "ratio": round(ratio, 5), "threshold": threshold}
        elif args.profile:
            result = audit_profile(args.profile, threshold, args.strict_profile)
        else:
            theme, palette = args.export_profile
            if theme not in THEMES or palette not in PALETTES:
                raise ValueError("Unknown theme or palette key")
            series = int(args.series) if args.series is not None else None
            if series is not None and not 1 <= series <= 8:
                raise ValueError("--series must be in [1, 8]")
            day = args.date if args.date is not None else datetime.now(timezone.utc).date().isoformat()
            markdown = render_profile(theme, palette, series, day)
            result = check_profile(markdown, threshold, strict=True)
            if result["status"] == "OK":
                result["markdown"] = markdown
    except (KeyError, ValueError) as exc:
        result = {"status": "FAIL", "error": str(exc)}

    if args.json:
        print(json.dumps(result, indent=2))
    elif "error" in result:
        print(result["error"], file=sys.stderr)
    elif "markdown" in result:
        sys.stdout.reconfigure(encoding="utf-8")
        print(result["markdown"], end="")
    elif args.matrix:
        print(f"{result['status']} contrast matrix: {result['palette_pairs_checked']} palette pairs, "
              f"{result['total_checks']} total checks, min {result['min_ratio']:.5f}:1 "
              f"(threshold {threshold:g}:1, {len(result['failures'])} failure(s))")
    elif args.pair:
        print(f"{result['status']} pair {fg} on {bg}: {ratio:.5f}:1 (min {threshold:g}:1)")
    else:
        print(f"{result['status']} profile: {len(result['checks'])} checks, complete={result['complete']}, "
              f"{len(result['failures'])} failure(s)")
    if not args.json:
        for failure in result.get("failures", [])[:10]:
            print(failure, file=sys.stderr)
    return 0 if result["status"] == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
