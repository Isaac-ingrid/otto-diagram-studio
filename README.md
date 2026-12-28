<p align="right">
  <strong>English</strong> | <a href="./README.zh-CN.md">简体中文</a> | <a href="./SKILL.md">SKILL.md</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/en/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/en/hero-light.svg">
    <img src="./assets/readme/en/hero-light.svg" width="100%" alt="otto-diagram-studio hero showing 68 static-first SVG diagram types, 16x8 calibrated WCAG contrast skins, 12 spring motion cards, 68 visual UI previews, and a studio specimen panel reporting 5,488 checks with a minimum of approximately 4.63551:1 and 27/27 passing unit tests">
  </picture>
</p>

**`otto-diagram-studio` is a host-neutral Agent Skill and offline visual workbench for 68 static-first SVG diagram types, 16×8 WCAG-calibrated skins, 12 spring-physics interactive diagram cards, and 68 theme-reactive DaisyUI v5 component previews.** Token contrast, SVG naming and geometry, common external resources, and studio build blocks are checked locally with zero-dependency Python 3.10+ standard-library scripts.

<p align="center">
  <a href="#quick-start">Quick Start</a> |
  <a href="#why-it-exists">Why It Exists</a> |
  <a href="#four-mode-workflow">Workflow</a> |
  <a href="#studio-workbench">Workbench</a> |
  <a href="#configuration-and-compatibility">Compatibility</a> |
  <a href="#boundaries-privacy-and-security">Boundaries &amp; Privacy</a> |
  <a href="#repository-layout">Layout</a>
</p>

## Quick Start

**Prerequisites:** Python 3.10+ (standard library only; no `pip` or `npm` packages required) and any modern browser to preview `assets/index.html`.

### 1. Install the Skill

**Hand the repository URL to your coding agent (recommended):**

```text
Please install and use this skill: https://github.com/Isaac-ingrid/otto-diagram-studio
```

**Or install via CLI:**

```bash
npx skills add https://github.com/Isaac-ingrid/otto-diagram-studio
```

**Or clone manually** into your agent client's local skills directory:

```bash
git clone https://github.com/Isaac-ingrid/otto-diagram-studio.git
```

### 2. Verify Locally

```bash
python -m unittest discover -s tests -v
```

*Done when:* all 27 tests pass (`Ran 27 tests ... OK`), verifying the 5,488 contrast checks (minimum ≈ `4.63551:1`), all 5 offline templates and 78 examples for SVG accessibility and safety, all 68 DaisyUI SVG previews, `references/diagram-catalog.md` parity, and `assets/index.html` synchronization.

### 3. Open the Offline Workbench or Try a Prompt

Open [`assets/index.html`](./assets/index.html) directly in a browser to browse the 68-type Swiss-grid gallery, 12 interactive motion scenes, and 68 live-themed component cards. Browse the [selection guide](./references/diagram-catalog.md) or open a standalone example, such as [RAG with tool calls](./assets/examples/example-rag-agent.html), [trace waterfall](./assets/examples/example-trace-waterfall.html), [bowtie risk](./assets/examples/example-bowtie-risk.html), [conversion funnel](./assets/examples/example-funnel.html) or [ADR comparison](./assets/examples/example-comparison-matrix.html).

Try these prompts with your agent.

```text
Use otto-diagram-studio to draw a static-first SVG architecture diagram for Reader -> Edge CDN -> API Gateway -> Auth / Billing using a light single-focal palette, and run lint_diagram.py before delivery.
```

```text
Use otto-diagram-studio to pick a dark low-glare skin and categorical palette, verify contrast with verify_contrast.py, and output a ready-to-save Client Profile markdown snippet.
```

```text
Use otto-diagram-studio to build an offline interactive card page featuring 3D trapezoid vertical swipe cards, dashed/solid bidirectional FLOW connectors, and prefers-reduced-motion support.
```

## Why It Exists

Diagram generation often breaks down in three predictable ways: crowded boxes with overlapping labels, dark/light palettes whose accent text drops below WCAG 4.5:1 contrast, and bloated interactive demos that rely on heavy third-party frameworks.

`otto-diagram-studio` keeps static-first diagrams and interactive web showcases cleanly separated while backing both with deterministic local checks:

- **Single-focal 68-type catalog:** 5 starter templates (`assets/templates/`) and 78 live examples (`assets/examples/`: all 68 core visual types + 10 animated interactive diagrams) organized in a clean subfolder layout.
- **Mathematically verified 16×8 color system:** 8 dark skins + 8 light skins paired with 8 categorical palettes (`1,024` swatches across five uses plus `368` role checks, verified against a 4.5:1 threshold via `scripts/verify_contrast.py`).
- **Zero-dependency interactive motion & 68 UI previews:** CSS `linear()` spring physics for 12 card idioms (including 3D trapezoid vertical swipe, FLIP reordering, `morphClip` expansion, and WAAPI data drawing) alongside 68 bespoke inline SVG previews mapped to DaisyUI v5's 7 official categories.

## Four-Mode Workflow

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/en/workflow-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/en/workflow-light.svg">
    <img src="./assets/readme/en/workflow-light.svg" width="100%" alt="Four-mode workflow diagram showing Step 1 pick one of 68 diagram types via diagram-catalog.md, Step 2 calibrate 16x8 WCAG skins via verify_contrast.py, Step 3 compose 12 spring cards and 68 UI previews via build_studio.py, and Step 4 enforce SVG accessibility and safety gates via lint_diagram.py">
  </picture>
</p>

| Mode | When to use | Local script gate |
| --- | --- | --- |
| **Static Diagrams** | Architecture, RAG, network topology, traces, risk, distributions and ADRs (68 types) | `python scripts/lint_diagram.py <file> --offline` |
| **Color & Profiles** | Theme/palette pairing, custom hex checks, or `~/.diagram-design/profiles/<slug>.md` export | `python scripts/verify_contrast.py --matrix` |
| **Motion Cards & 68 UI** | Interactive spring card showcases, FLOW connectors, and DaisyUI v5 component lookup | `python scripts/build_studio.py --check` |
| **Export & Audit** | Accessible SVG validation, offline font checks (`--offline`), and regression testing | `python -m unittest discover -s tests -v` |

The four scripts accept `--json`. To check all standalone files, test a translucent foreground, or print a validated two-column Profile to standard output, run the following from the repository root.

```bash
python scripts/lint_diagram.py --all-templates --all-examples --offline
python scripts/verify_contrast.py --pair "rgba(0,0,0,0.7)" "#ffffff"
python scripts/verify_contrast.py --export-profile mocha catppuccin --series 3
```

Use `--date YYYY-MM-DD` to reproduce an export. Check a saved file with `python scripts/verify_contrast.py --profile profile.md --strict-profile`. See [Profile roles and defaults](references/color-and-profiles.md).

## Studio Workbench

Opening [`assets/index.html`](./assets/index.html) provides three self-contained tabs with zero runtime dependencies:

1. **68-Type Gallery (`assets/examples/`):** A borderless multi-column Swiss-grid index showing all 78 canonical examples on one desktop screen with scope pills (`All 78` / `68 Core` / `10 Animated`), search by name, number or slug, keyboard navigation, and a light/dark preview frame switch.
2. **12-Scene Motion Workshop:** Swipe deck, 3D trapezoid vertical swipe, FLIP accordion, specular flip card, arc fan, sticky stack, 3D ring carousel, `morphClip` expand, radial polarity ripple, 3D fold reveal, bottom sheet/popover, and WAAPI data draw + stacked toasts—paired with clickable `S1–S8` focal swatches, `FLOW` line/direction toggles, smooth-brake marquee, and magnetic dock.
3. **Color System & 68 Visual Components:** Live 16×8 skin/palette switcher, 6 curated pairings, one-click Client Profile `.md` copy/download, and 68 theme-reactive SVG component cards with search, category filters, and a 2× code-inspector modal.

## Configuration and Compatibility

- **Configuration:** No configuration, API keys, cloud accounts, or background daemons are required. Optional reusable profiles exported from the workbench can be saved manually to `~/.diagram-design/profiles/<slug>.md`.
- **Host Compatibility:** Fully host-neutral `SKILL.md` format; does not hardcode host-specific directories, commands, or proprietary APIs.
- **Runtime & Verification Status:** Core scripts use Python 3.10+ standard library only. Tested on Windows (Python 3.14 + Chromium) across unit tests, contrast audits, accessibility linting, and desktop (`1440×900`) plus mobile (`390×844`, `prefers-reduced-motion: reduce`) browser checks. macOS and Linux rely on standard-library path handling and remain to be verified on native machines.

## Boundaries, Privacy, and Security

- **Out of scope:** Full multi-page web application architecture or form/routing overhauls (use a dedicated Web UI skill), prose-only copyediting, full slide decks, UI prompt writing, or automated remote repository publishing.
- **Data & Network Boundary:** All Python scripts run 100% offline with zero telemetry and never upload local files. The workbench, templates and examples use local font stacks by default. `lint_diagram.py --offline` detects common HTTP(S) and protocol-relative URLs in HTML, SVG and embedded CSS. Review warnings, dynamic requests, print layout and no-JavaScript visibility in a browser.
- **Write Safety:** Agents only read explicitly targeted diagram or profile files and ask for confirmation before overwriting existing deliverables or writing to home-directory profile paths.

## Repository Layout

```text
otto-diagram-studio/
├── SKILL.md                      # Agent mode routing and execution workflow
├── README.md                     # English documentation (primary)
├── README.zh-CN.md               # Simplified Chinese documentation
├── LICENSE                       # MIT License
├── THIRD_PARTY_LICENSES.txt      # Upstream MIT attributions
├── assets/
│   ├── index.html                # Offline 3-tab studio workbench
│   ├── icons.html                # Embedded SVG icon sheet
│   ├── readme/                   # Dual-theme EN & ZH SVG visuals
│   ├── templates/                # 5 starter templates (light, dark, full, motion, terminal)
│   └── examples/                 # 78 live examples (68 core visual types + 10 animated)
├── references/                   # On-demand guides linked from SKILL.md
├── scripts/                      # verify_contrast.py, lint_diagram.py, daisy68_catalog.py, build_studio.py
├── tests/                        # unittest regression suite (27 tests)
└── evals/                        # Task evaluation cases
```

## License and Attribution

Released under the **MIT License** ([`LICENSE`](./LICENSE)). The original diagram templates and examples, zero-dependency spring motion idioms, and 68-component taxonomy adapt and acknowledge MIT-licensed upstream work from `diagram-design`, `oil-ui`, and `daisyUI`; see [`THIRD_PARTY_LICENSES.txt`](./THIRD_PARTY_LICENSES.txt).
