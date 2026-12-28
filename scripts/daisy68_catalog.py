"""Bespoke, theme-reactive SVG visual preview catalog for all 68 DaisyUI v5 components.

Every component carries:
  - name: Official DaisyUI v5 component name
  - zh: Concise Chinese title
  - cat: Category (Actions 6, Data Display 19, Navigation 9, Feedback 7, Data Input 15, Layout 8, Mockup 4 = 68)
  - cls: Primary DaisyUI v5 class
  - desc: Short usage note for diagram/workbench UIs
  - snippet: Clean copyable DaisyUI v5 HTML snippet
  - svg: Crisp viewBox="0 0 220 124" inline vector illustration bound to live CSS tokens
"""

from __future__ import annotations
import argparse
import json
import re
import xml.etree.ElementTree as ET


def _svg(body: str) -> str:
    return (
        '<svg class="d68-svg" viewBox="0 0 220 124" width="220" height="124" '
        'fill="none" aria-hidden="true">'
        f"{body}</svg>"
    )


# Helper shorthand tokens for crisp visual consistency across all 68 thumbnails
CARD = 'fill="var(--well-card)" stroke="var(--well-rule)" stroke-width="1.2"'
INK = "var(--well-ink)"
MUTED = "var(--well-muted)"
RULE = "var(--well-rule)"
ACC = "var(--well-accent)"
ACCT = "var(--well-accent-tint)"
C1 = "var(--cat-1)"
C1T = "var(--cat-1-tint)"
C2 = "var(--cat-2)"
C2T = "var(--cat-2-tint)"
C3 = "var(--cat-3)"
C3T = "var(--cat-3-tint)"
C4 = "var(--cat-4)"
C4T = "var(--cat-4-tint)"
C5 = "var(--cat-5)"
C5T = "var(--cat-5-tint)"
C6 = "var(--cat-6)"
C7 = "var(--cat-7)"
BG = "var(--well-bg)"

DAISY_68_ITEMS: list[dict[str, str]] = [
    # ===================== ACTIONS (6) =====================
    {
        "name": "Button",
        "zh": "按钮组",
        "cat": "Actions",
        "cls": ".btn",
        "desc": "实心主操作、柔色次操作与描边幽灵按钮三档层级。",
        "snippet": '<button class="btn btn-primary">Export SVG</button>',
        "svg": _svg(
            f'<rect x="18" y="34" width="72" height="28" rx="8" fill="{ACC}"/>'
            f'<text x="54" y="52" text-anchor="middle" fill="var(--well-on-accent)" font-size="10.5" font-weight="700" font-family="var(--font-sans)">Primary</text>'
            f'<rect x="98" y="34" width="54" height="28" rx="8" fill="{C1T}" stroke="{C1}" stroke-width="1.3"/>'
            f'<text x="125" y="52" text-anchor="middle" fill="{C1}" font-size="10" font-weight="700" font-family="var(--font-sans)">Soft</text>'
            f'<rect x="160" y="34" width="42" height="28" rx="8" {CARD}/>'
            f'<text x="181" y="52" text-anchor="middle" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-sans)">Ghost</text>'
            f'<rect x="44" y="72" width="60" height="22" rx="11" fill="{C4}"/>'
            f'<text x="74" y="86.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Pill CTA</text>'
            f'<rect x="112" y="72" width="64" height="22" rx="6" fill="none" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="3 2"/>'
            f'<text x="144" y="86.5" text-anchor="middle" fill="{ACC}" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Outline</text>'
        ),
    },
    {
        "name": "Dropdown",
        "zh": "下拉菜单",
        "cat": "Actions",
        "cls": ".dropdown",
        "desc": "点击触发锚点展开浮层菜单，用于切换皮肤或导出格式。",
        "snippet": '<details class="dropdown"><summary class="btn">Theme</summary><ul class="menu dropdown-content"><li><a>Nord</a></li></ul></details>',
        "svg": _svg(
            f'<rect x="52" y="14" width="90" height="24" rx="7" fill="{ACC}"/>'
            f'<text x="89" y="29.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="10" font-weight="700" font-family="var(--font-sans)">Actions</text>'
            f'<path d="M124 24l4 4 4-4" stroke="var(--well-on-accent)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="52" y="44" width="116" height="68" rx="9" {CARD}/>'
            f'<rect x="58" y="50" width="104" height="17" rx="5" fill="{ACCT}"/>'
            f'<circle cx="67" cy="58.5" r="3" fill="{ACC}"/>'
            f'<rect x="75" y="55.5" width="52" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="64" y="74" width="66" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.55"/>'
            f'<line x1="60" y1="86" x2="160" y2="86" stroke="{RULE}" stroke-width="1"/>'
            f'<rect x="64" y="93" width="48" height="5.5" rx="2.7" fill="{C3}" opacity="0.8"/>'
        ),
    },
    {
        "name": "FAB / Speed Dial",
        "zh": "悬浮快捷操作",
        "cat": "Actions",
        "cls": ".fab",
        "desc": "右下角主悬浮球与展开式快捷动作气泡。",
        "snippet": '<div class="fab"><button class="btn btn-circle btn-primary">+</button></div>',
        "svg": _svg(
            f'<rect x="24" y="16" width="172" height="92" rx="10" {CARD}/>'
            f'<rect x="38" y="30" width="74" height="8" rx="4" fill="{MUTED}" opacity="0.35"/>'
            f'<rect x="38" y="44" width="54" height="6" rx="3" fill="{MUTED}" opacity="0.22"/>'
            f'<rect x="38" y="64" width="84" height="30" rx="6" fill="{BG}"/>'
            f'<line x1="168" y1="78" x2="168" y2="33" stroke="{RULE}" stroke-width="1.3" stroke-dasharray="2.5 2.5"/>'
            f'<circle cx="168" cy="30" r="10" fill="{C1T}" stroke="{C1}" stroke-width="1.3"/>'
            f'<rect x="164" y="27" width="8" height="6" rx="1.5" fill="{C1}"/>'
            f'<circle cx="168" cy="55" r="10" fill="{C4T}" stroke="{C4}" stroke-width="1.3"/>'
            f'<path d="M164 55h8M168 51v8" stroke="{C4}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<circle cx="168" cy="86" r="14" fill="{ACC}"/>'
            f'<path d="M162 86h12M168 80v12" stroke="var(--well-on-accent)" stroke-width="2" stroke-linecap="round"/>'
        ),
    },
    {
        "name": "Modal",
        "zh": "模态对话框",
        "cat": "Actions",
        "cls": ".modal",
        "desc": "带遮罩与焦点回退的弹层对话框，适合配置确认与代码导出。",
        "snippet": '<dialog class="modal modal-open"><div class="modal-box">...</div></dialog>',
        "svg": _svg(
            f'<rect x="14" y="12" width="192" height="100" rx="10" fill="{INK}" opacity="0.16"/>'
            f'<rect x="36" y="22" width="148" height="80" rx="10" {CARD}/>'
            f'<rect x="48" y="33" width="64" height="7.5" rx="3.5" fill="{INK}"/>'
            f'<circle cx="171" cy="36.5" r="6" fill="{BG}"/>'
            f'<path d="M168.5 34l5 5M173.5 34l-5 5" stroke="{MUTED}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<rect x="48" y="48" width="118" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="48" y="58" width="92" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.32"/>'
            f'<rect x="96" y="75" width="36" height="18" rx="5" fill="{BG}" stroke="{RULE}" stroke-width="1"/>'
            f'<text x="114" y="87" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-sans)">Close</text>'
            f'<rect x="137" y="75" width="38" height="18" rx="5" fill="{ACC}"/>'
            f'<text x="156" y="87" text-anchor="middle" fill="var(--well-on-accent)" font-size="8.5" font-weight="700" font-family="var(--font-sans)">Apply</text>'
        ),
    },
    {
        "name": "Swap",
        "zh": "双态图标切换",
        "cat": "Actions",
        "cls": ".swap",
        "desc": "旋转/翻转切换两个状态图标（如明暗模式、播放/暂停）。",
        "snippet": '<label class="swap swap-rotate"><input type="checkbox"/><span class="swap-on">☀</span><span class="swap-off">☾</span></label>',
        "svg": _svg(
            f'<rect x="38" y="34" width="52" height="52" rx="12" {CARD}/>'
            f'<circle cx="64" cy="60" r="10" fill="{C2}"/>'
            f'<path d="M64 44v3M64 73v3M48 60h3M77 60h3M53 49l2 2M73 69l2 2M75 49l-2 2M55 69l-2 2" stroke="{C2}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M98 48c8-7 16-7 24 0" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M119 44l3 4-5 1" stroke="{ACC}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M122 72c-8 7-16 7-24 0" stroke="{C1}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M101 76l-3-4 5-1" stroke="{C1}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="130" y="34" width="52" height="52" rx="12" fill="{ACC}" opacity="0.14" stroke="{ACC}" stroke-width="1.4"/>'
            f'<path d="M162 49a12 12 0 1 0 7 21 9.5 9.5 0 0 1-7-21z" fill="{ACC}"/>'
        ),
    },
    {
        "name": "Theme Controller",
        "zh": "主题皮肤控制器",
        "cat": "Actions",
        "cls": ".theme-controller",
        "desc": "纯 CSS 变量驱动的无刷新皮肤切换器，支持多色板预览点。",
        "snippet": '<input type="radio" name="theme" class="theme-controller" value="nord"/>',
        "svg": _svg(
            f'<rect x="20" y="36" width="180" height="52" rx="12" {CARD}/>'
            f'<rect x="28" y="44" width="50" height="36" rx="8" fill="{ACCT}" stroke="{ACC}" stroke-width="1.4"/>'
            f'<circle cx="43" cy="56" r="4.5" fill="{ACC}"/><circle cx="54" cy="56" r="4.5" fill="{C1}"/><circle cx="65" cy="56" r="4.5" fill="{C4}"/>'
            f'<text x="53" y="73" text-anchor="middle" fill="{ACC}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">DARK</text>'
            f'<rect x="85" y="44" width="50" height="36" rx="8" fill="{BG}" stroke="{RULE}"/>'
            f'<circle cx="100" cy="56" r="4.5" fill="{C2}"/><circle cx="111" cy="56" r="4.5" fill="{C3}"/><circle cx="122" cy="56" r="4.5" fill="{C5}"/>'
            f'<text x="110" y="73" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">NORD</text>'
            f'<rect x="142" y="44" width="50" height="36" rx="8" fill="{BG}" stroke="{RULE}"/>'
            f'<circle cx="157" cy="56" r="4.5" fill="{C6}"/><circle cx="168" cy="56" r="4.5" fill="{C7}"/><circle cx="179" cy="56" r="4.5" fill="{C1}"/>'
            f'<text x="167" y="73" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">SILK</text>'
        ),
    },
    # ===================== DATA DISPLAY (19) =====================
    {
        "name": "Accordion",
        "zh": "手风琴折叠组",
        "cat": "Data Display",
        "cls": ".collapse-arrow",
        "desc": "互斥展开的分组面板，适合承载多阶段架构说明与 FAQ。",
        "snippet": '<div class="collapse collapse-plus bg-base-100"><input type="radio" name="acc" checked/><div class="collapse-title">Edge Layer</div></div>',
        "svg": _svg(
            f'<rect x="24" y="14" width="172" height="48" rx="8" fill="{ACCT}" stroke="{ACC}" stroke-width="1.3"/>'
            f'<rect x="34" y="23" width="64" height="6.5" rx="3" fill="{ACC}"/>'
            f'<path d="M178 26.5h8" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<rect x="34" y="37" width="144" height="5" rx="2.5" fill="{INK}" opacity="0.5"/>'
            f'<rect x="34" y="47" width="110" height="5" rx="2.5" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="24" y="68" width="172" height="20" rx="7" {CARD}/>'
            f'<rect x="34" y="75" width="76" height="6" rx="3" fill="{MUTED}" opacity="0.65"/>'
            f'<path d="M178 78h8M182 74v8" stroke="{MUTED}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<rect x="24" y="93" width="172" height="20" rx="7" {CARD}/>'
            f'<rect x="34" y="100" width="58" height="6" rx="3" fill="{MUTED}" opacity="0.55"/>'
            f'<path d="M178 103h8M182 99v8" stroke="{MUTED}" stroke-width="1.5" stroke-linecap="round"/>'
        ),
    },
    {
        "name": "Avatar",
        "zh": "头像与协作群组",
        "cat": "Data Display",
        "cls": ".avatar-group",
        "desc": "支持在线状态圆点与重叠群组计数的圆形/方圆头像。",
        "snippet": '<div class="avatar-group -space-x-4"><div class="avatar online">...</div></div>',
        "svg": _svg(
            f'<circle cx="64" cy="62" r="22" fill="{C1}" stroke="var(--well-card)" stroke-width="3"/>'
            f'<text x="64" y="66.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="13" font-weight="700" font-family="var(--font-sans)">AL</text>'
            f'<circle cx="96" cy="62" r="22" fill="{ACC}" stroke="var(--well-card)" stroke-width="3"/>'
            f'<text x="96" y="66.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="13" font-weight="700" font-family="var(--font-sans)">MK</text>'
            f'<circle cx="111" cy="45" r="5.5" fill="{C5}" stroke="var(--well-card)" stroke-width="2"/>'
            f'<circle cx="128" cy="62" r="22" fill="{C4}" stroke="var(--well-card)" stroke-width="3"/>'
            f'<text x="128" y="66.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="13" font-weight="700" font-family="var(--font-sans)">ZN</text>'
            f'<circle cx="160" cy="62" r="22" fill="{BG}" stroke="var(--well-card)" stroke-width="3"/>'
            f'<circle cx="160" cy="62" r="20" fill="none" stroke="{RULE}" stroke-width="1.2"/>'
            f'<text x="160" y="66" text-anchor="middle" fill="{INK}" font-size="11.5" font-weight="700" font-family="var(--font-mono)">+9</text>'
        ),
    },
    {
        "name": "Aura",
        "zh": "氛围光晕层",
        "cat": "Data Display",
        "cls": ".aura",
        "desc": "柔焦色彩光晕衬托核心指标卡或首屏焦点图表。",
        "snippet": '<div class="aura bg-primary/30"><div class="card">WCAG AA</div></div>',
        "svg": _svg(
            f'<defs><radialGradient id="d68-aura-1" cx="38%" cy="42%" r="55%"><stop offset="0%" stop-color="{ACC}" stop-opacity="0.45"/><stop offset="100%" stop-color="{ACC}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="d68-aura-2" cx="68%" cy="62%" r="52%"><stop offset="0%" stop-color="{C1}" stop-opacity="0.42"/><stop offset="100%" stop-color="{C1}" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="86" cy="54" rx="66" ry="44" fill="url(#d68-aura-1)"/>'
            f'<ellipse cx="144" cy="70" rx="62" ry="42" fill="url(#d68-aura-2)"/>'
            f'<rect x="52" y="34" width="116" height="56" rx="12" {CARD}/>'
            f'<rect x="66" y="48" width="44" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="66" y="60" width="88" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="66" y="71" width="60" height="5.5" rx="2.7" fill="{C1}" opacity="0.65"/>'
        ),
    },
    {
        "name": "Badge",
        "zh": "语义徽章",
        "cat": "Data Display",
        "cls": ".badge",
        "desc": "紧凑状态标签，用于标识协议版本、节点角色或对比度通过。",
        "snippet": '<span class="badge badge-primary">WCAG AA</span>',
        "svg": _svg(
            f'<rect x="26" y="34" width="52" height="22" rx="11" fill="{ACC}"/>'
            f'<text x="52" y="48.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="700" font-family="var(--font-mono)">LIVE</text>'
            f'<rect x="86" y="34" width="60" height="22" rx="11" fill="{C1}"/>'
            f'<text x="116" y="48.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="700" font-family="var(--font-mono)">v5.0</text>'
            f'<rect x="154" y="34" width="40" height="22" rx="11" fill="{C5}"/>'
            f'<text x="174" y="48.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="700" font-family="var(--font-mono)">OK</text>'
            f'<rect x="38" y="66" width="70" height="22" rx="11" fill="{C4T}" stroke="{C4}" stroke-width="1.2"/>'
            f'<text x="73" y="80.5" text-anchor="middle" fill="{C4}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">WCAG AA</text>'
            f'<rect x="116" y="66" width="66" height="22" rx="11" {CARD}/>'
            f'<circle cx="129" cy="77" r="3.5" fill="{C3}"/>'
            f'<text x="155" y="80.5" text-anchor="middle" fill="{INK}" font-size="9.5" font-weight="600" font-family="var(--font-mono)">99+ NEW</text>'
        ),
    },
    {
        "name": "Card",
        "zh": "内容卡片",
        "cat": "Data Display",
        "cls": ".card",
        "desc": "标准图文容器卡片：顶部视觉预览区 + 标题摘要 + 操作位。",
        "snippet": '<div class="card bg-base-100 shadow-sm"><figure>...</figure><div class="card-body">...</div></div>',
        "svg": _svg(
            f'<rect x="46" y="12" width="128" height="100" rx="10" {CARD}/>'
            f'<rect x="52" y="18" width="116" height="42" rx="7" fill="{ACCT}"/>'
            f'<path d="M58 52 L82 34 L104 46 L132 26 L162 48 L162 56 L58 56 Z" fill="{ACC}" opacity="0.28"/>'
            f'<circle cx="144" cy="30" r="6" fill="{ACC}"/>'
            f'<rect x="56" y="68" width="68" height="7" rx="3.5" fill="{INK}"/>'
            f'<rect x="56" y="80" width="98" height="5" rx="2.5" fill="{MUTED}" opacity="0.48"/>'
            f'<rect x="128" y="92" width="40" height="14" rx="4.5" fill="{ACC}"/>'
            f'<text x="148" y="102" text-anchor="middle" fill="var(--well-on-accent)" font-size="8" font-weight="700" font-family="var(--font-sans)">Open</text>'
        ),
    },
    {
        "name": "Carousel",
        "zh": "横向轮播",
        "cat": "Data Display",
        "cls": ".carousel",
        "desc": "可滚动吸附的水平画廊卡片带，适合多图型对照展示。",
        "snippet": '<div class="carousel rounded-box"><div class="carousel-item">...</div></div>',
        "svg": _svg(
            f'<rect x="10" y="28" width="38" height="58" rx="8" {CARD} opacity="0.65"/>'
            f'<rect x="56" y="18" width="108" height="76" rx="10" fill="{ACCT}" stroke="{ACC}" stroke-width="1.5"/>'
            f'<rect x="68" y="32" width="42" height="14" rx="4" fill="{ACC}"/>'
            f'<rect x="68" y="54" width="84" height="6" rx="3" fill="{INK}" opacity="0.6"/>'
            f'<rect x="68" y="65" width="58" height="6" rx="3" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="172" y="28" width="38" height="58" rx="8" {CARD} opacity="0.65"/>'
            f'<circle cx="48" cy="56" r="9" {CARD}/><path d="M49.5 52.5L46 56l3.5 3.5" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="172" cy="56" r="9" {CARD}/><path d="M170.5 52.5L174 56l-3.5 3.5" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="98" cy="106" r="3" fill="{MUTED}" opacity="0.4"/><rect x="105" y="103" width="14" height="6" rx="3" fill="{ACC}"/><circle cx="126" cy="106" r="3" fill="{MUTED}" opacity="0.4"/>'
        ),
    },
    {
        "name": "Chat bubble",
        "zh": "对话消息气泡",
        "cat": "Data Display",
        "cls": ".chat",
        "desc": "左右对齐的时序对话气泡，适合 AI 代理协作轨迹与审批记录。",
        "snippet": '<div class="chat chat-start"><div class="chat-bubble">Ready</div></div>',
        "svg": _svg(
            f'<circle cx="32" cy="44" r="10" fill="{C1}"/>'
            f'<rect x="48" y="24" width="100" height="30" rx="10" {CARD}/>'
            f'<rect x="58" y="33" width="66" height="5.5" rx="2.7" fill="{INK}" opacity="0.75"/>'
            f'<rect x="58" y="42" width="44" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<circle cx="188" cy="90" r="10" fill="{ACC}"/>'
            f'<rect x="74" y="68" width="98" height="32" rx="10" fill="{ACC}"/>'
            f'<rect x="85" y="78" width="72" height="5.5" rx="2.7" fill="var(--well-on-accent)" opacity="0.95"/>'
            f'<rect x="85" y="87" width="46" height="4.5" rx="2.2" fill="var(--well-on-accent)" opacity="0.7"/>'
        ),
    },
    {
        "name": "Collapse",
        "zh": "单个折叠面板",
        "cat": "Data Display",
        "cls": ".collapse",
        "desc": "单条可展开说明块，用于按需披露指标定义或原始 token。",
        "snippet": '<div tabindex="0" class="collapse bg-base-100 border"><div class="collapse-title">Tokens</div></div>',
        "svg": _svg(
            f'<rect x="26" y="24" width="168" height="76" rx="10" {CARD}/>'
            f'<rect x="38" y="34" width="76" height="7" rx="3.5" fill="{INK}"/>'
            f'<path d="M174 36l4 4 4-4" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="36" y1="50" x2="184" y2="50" stroke="{RULE}" stroke-width="1"/>'
            f'<rect x="38" y="59" width="4" height="30" rx="2" fill="{ACC}"/>'
            f'<rect x="50" y="61" width="122" height="6" rx="3" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="50" y="72" width="102" height="6" rx="3" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="50" y="83" width="68" height="5" rx="2.5" fill="{C1}" opacity="0.65"/>'
        ),
    },
    {
        "name": "Countdown",
        "zh": "数字翻页倒计时",
        "cat": "Data Display",
        "cls": ".countdown",
        "desc": "等宽 tabular-nums 数字格，用于发布倒计时与 SLA 计时器。",
        "snippet": '<span class="countdown font-mono text-2xl"><span style="--value:48;"></span></span>',
        "svg": _svg(
            f'<rect x="24" y="30" width="46" height="48" rx="9" {CARD}/>'
            f'<line x1="24" y1="54" x2="70" y2="54" stroke="{RULE}" stroke-width="1"/>'
            f'<text x="47" y="61" text-anchor="middle" fill="{INK}" font-size="20" font-weight="700" font-family="var(--font-mono)">12</text>'
            f'<text x="47" y="94" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">HRS</text>'
            f'<text x="78.5" y="60" text-anchor="middle" fill="{ACC}" font-size="18" font-weight="700" font-family="var(--font-mono)">:</text>'
            f'<rect x="87" y="30" width="46" height="48" rx="9" fill="{ACCT}" stroke="{ACC}" stroke-width="1.4"/>'
            f'<line x1="87" y1="54" x2="133" y2="54" stroke="{ACC}" stroke-opacity="0.25" stroke-width="1"/>'
            f'<text x="110" y="61" text-anchor="middle" fill="{ACC}" font-size="20" font-weight="700" font-family="var(--font-mono)">48</text>'
            f'<text x="110" y="94" text-anchor="middle" fill="{ACC}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">MIN</text>'
            f'<text x="141.5" y="60" text-anchor="middle" fill="{ACC}" font-size="18" font-weight="700" font-family="var(--font-mono)">:</text>'
            f'<rect x="150" y="30" width="46" height="48" rx="9" {CARD}/>'
            f'<line x1="150" y1="54" x2="196" y2="54" stroke="{RULE}" stroke-width="1"/>'
            f'<text x="173" y="61" text-anchor="middle" fill="{INK}" font-size="20" font-weight="700" font-family="var(--font-mono)">09</text>'
            f'<text x="173" y="94" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">SEC</text>'
        ),
    },
    {
        "name": "Diff",
        "zh": "前后对比滑块",
        "cat": "Data Display",
        "cls": ".diff",
        "desc": "左右拖拽对比架构改版前后（Before / After Delta）差异。",
        "snippet": '<figure class="diff aspect-16/9"><div class="diff-item-1">Before</div><div class="diff-item-2">After</div><div class="diff-resizer"></div></figure>',
        "svg": _svg(
            f'<rect x="20" y="20" width="180" height="84" rx="10" {CARD}/>'
            f'<path d="M110 20 H190 A10 10 0 0 1 200 30 V94 A10 10 0 0 1 190 104 H110 Z" fill="{ACCT}"/>'
            f'<rect x="34" y="42" width="58" height="38" rx="7" fill="{BG}" stroke="{RULE}" stroke-width="1.2"/>'
            f'<text x="63" y="65" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">OLD</text>'
            f'<rect x="128" y="42" width="58" height="38" rx="7" fill="{ACC}"/>'
            f'<text x="157" y="65" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="700" font-family="var(--font-mono)">NEW</text>'
            f'<line x1="110" y1="16" x2="110" y2="108" stroke="{ACC}" stroke-width="2"/>'
            f'<circle cx="110" cy="62" r="11" fill="{ACC}" stroke="var(--well-card)" stroke-width="2"/>'
            f'<path d="M105 62h10M107.5 59.5L105 62l2.5 2.5M112.5 59.5L115 62l-2.5 2.5" stroke="var(--well-on-accent)" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "name": "Hover 3D card",
        "zh": "3D 悬浮倾斜卡",
        "cat": "Data Display",
        "cls": ".hover-3d",
        "desc": "跟随指针透视倾斜与斜向高光扫过的立体画廊卡片。",
        "snippet": '<div class="hover-3d"><figure class="rounded-2xl">...</figure></div>',
        "svg": _svg(
            f'<polygon points="48,30 182,22 174,102 40,94" fill="{INK}" opacity="0.1"/>'
            f'<polygon points="42,24 176,16 168,96 34,88" fill="var(--well-card)" stroke="{ACC}" stroke-width="1.5"/>'
            f'<polygon points="94,21 124,19 98,92 68,90" fill="{ACC}" opacity="0.14"/>'
            f'<rect x="52" y="34" width="46" height="10" rx="4" transform="rotate(-3 52 34)" fill="{ACC}"/>'
            f'<rect x="52" y="52" width="90" height="6" rx="3" transform="rotate(-3 52 52)" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="52" y="64" width="66" height="6" rx="3" transform="rotate(-3 52 64)" fill="{C1}" opacity="0.65"/>'
            f'<text x="148" y="84" text-anchor="middle" fill="{ACC}" font-size="9" font-weight="700" font-family="var(--font-mono)">3D</text>'
        ),
    },
    {
        "name": "Hover Gallery",
        "zh": "悬浮切片画廊",
        "cat": "Data Display",
        "cls": ".hover-gallery",
        "desc": "鼠标横向划过即切换多帧图型预览（浅色 / 暗色 / 杂志版）。",
        "snippet": '<figure class="hover-gallery"><img src="light.svg"/><img src="dark.svg"/></figure>',
        "svg": _svg(
            f'<rect x="28" y="16" width="164" height="76" rx="10" {CARD}/>'
            f'<rect x="36" y="24" width="148" height="58" rx="6" fill="{C1T}"/>'
            f'<circle cx="72" cy="52" r="14" fill="{C1}" opacity="0.75"/>'
            f'<rect x="98" y="42" width="70" height="8" rx="4" fill="{INK}" opacity="0.75"/>'
            f'<rect x="98" y="55" width="48" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="34" y="99" width="34" height="6" rx="3" fill="{RULE}"/>'
            f'<rect x="74" y="99" width="34" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="114" y="99" width="34" height="6" rx="3" fill="{RULE}"/>'
            f'<rect x="154" y="99" width="34" height="6" rx="3" fill="{RULE}"/>'
        ),
    },
    {
        "name": "Kbd",
        "zh": "键盘快捷键帽",
        "cat": "Data Display",
        "cls": ".kbd",
        "desc": "带微立体底边的按键帽，标注搜索、切换视图或回退热键。",
        "snippet": '<kbd class="kbd">⌘</kbd> + <kbd class="kbd">K</kbd>',
        "svg": _svg(
            f'<rect x="28" y="40" width="44" height="44" rx="9" fill="{INK}" opacity="0.16"/>'
            f'<rect x="28" y="36" width="44" height="42" rx="9" {CARD}/>'
            f'<text x="50" y="62" text-anchor="middle" fill="{INK}" font-size="16" font-weight="700" font-family="var(--font-mono)">⌘</text>'
            f'<text x="86" y="61" text-anchor="middle" fill="{MUTED}" font-size="13" font-weight="700">+</text>'
            f'<rect x="100" y="40" width="44" height="44" rx="9" fill="{ACC}" opacity="0.35"/>'
            f'<rect x="100" y="36" width="44" height="42" rx="9" fill="{ACCT}" stroke="{ACC}" stroke-width="1.4"/>'
            f'<text x="122" y="62" text-anchor="middle" fill="{ACC}" font-size="16" font-weight="700" font-family="var(--font-mono)">K</text>'
            f'<rect x="154" y="44" width="38" height="36" rx="8" fill="{INK}" opacity="0.12"/>'
            f'<rect x="154" y="41" width="38" height="34" rx="8" {CARD}/>'
            f'<text x="173" y="61" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">ESC</text>'
        ),
    },
    {
        "name": "List",
        "zh": "结构化列表",
        "cat": "Data Display",
        "cls": ".list",
        "desc": "带图标槽位、主副文案与右端操作的清爽垂直条目列表。",
        "snippet": '<ul class="list bg-base-100 rounded-box"><li class="list-row">...</li></ul>',
        "svg": _svg(
            f'<rect x="22" y="14" width="176" height="96" rx="10" {CARD}/>'
            f'<rect x="32" y="24" width="18" height="18" rx="5" fill="{ACC}"/>'
            f'<rect x="58" y="26" width="66" height="6" rx="3" fill="{INK}"/>'
            f'<rect x="58" y="36" width="44" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="164" y="28" width="24" height="10" rx="5" fill="{ACCT}"/>'
            f'<line x1="32" y1="48" x2="188" y2="48" stroke="{RULE}"/>'
            f'<rect x="32" y="54" width="18" height="18" rx="5" fill="{C1}"/>'
            f'<rect x="58" y="56" width="78" height="6" rx="3" fill="{INK}" opacity="0.85"/>'
            f'<rect x="58" y="66" width="52" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<line x1="32" y1="78" x2="188" y2="78" stroke="{RULE}"/>'
            f'<rect x="32" y="84" width="18" height="18" rx="5" fill="{C4}"/>'
            f'<rect x="58" y="86" width="58" height="6" rx="3" fill="{INK}" opacity="0.85"/>'
            f'<rect x="58" y="96" width="64" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
        ),
    },
    {
        "name": "Stat",
        "zh": "KPI 指标块",
        "cat": "Data Display",
        "cls": ".stats",
        "desc": "大字号等宽指标卡，展示 WCAG 通过率、图型总数或吞吐趋势。",
        "snippet": '<div class="stats shadow"><div class="stat"><div class="stat-value">98.4%</div></div></div>',
        "svg": _svg(
            f'<rect x="16" y="22" width="188" height="80" rx="10" {CARD}/>'
            f'<line x1="112" y1="30" x2="112" y2="94" stroke="{RULE}"/>'
            f'<text x="28" y="42" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">PASS RATE</text>'
            f'<text x="28" y="69" fill="{ACC}" font-size="20" font-weight="800" font-family="var(--font-mono)">98.4%</text>'
            f'<rect x="28" y="77" width="46" height="14" rx="7" fill="{C5T}"/>'
            f'<text x="51" y="87" text-anchor="middle" fill="{C5}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">↗ +12%</text>'
            f'<text x="124" y="42" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">PAIRS</text>'
            f'<text x="124" y="68" fill="{INK}" font-size="18" font-weight="800" font-family="var(--font-mono)">1,024</text>'
            f'<path d="M124 88 L138 82 L152 85 L168 74 L188 78" stroke="{C1}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "name": "Status",
        "zh": "实时状态点",
        "cat": "Data Display",
        "cls": ".status",
        "desc": "带呼吸环的极简状态圆点，用于服务健康度与同步状态指示。",
        "snippet": '<span class="status status-success animate-ping"></span>',
        "svg": _svg(
            f'<rect x="26" y="22" width="168" height="80" rx="10" {CARD}/>'
            f'<circle cx="52" cy="44" r="9" fill="{C5}" opacity="0.22"/><circle cx="52" cy="44" r="4.5" fill="{C5}"/>'
            f'<text x="68" y="47.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">Healthy</text>'
            f'<circle cx="136" cy="44" r="9" fill="{ACC}" opacity="0.22"/><circle cx="136" cy="44" r="4.5" fill="{ACC}"/>'
            f'<text x="152" y="47.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">Sync</text>'
            f'<circle cx="52" cy="78" r="9" fill="{C2}" opacity="0.22"/><circle cx="52" cy="78" r="4.5" fill="{C2}"/>'
            f'<text x="68" y="81.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">Warn</text>'
            f'<circle cx="136" cy="78" r="9" fill="{C3}" opacity="0.22"/><circle cx="136" cy="78" r="4.5" fill="{C3}"/>'
            f'<text x="152" y="81.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">Down</text>'
        ),
    },
    {
        "name": "Table",
        "zh": "结构化数据表",
        "cat": "Data Display",
        "cls": ".table",
        "desc": "带斑马纹与状态标签的紧凑表格，适合对比度矩阵与 Token 表。",
        "snippet": '<table class="table table-zebra"><thead><tr><th>Token</th><th>CR</th></tr></thead></table>',
        "svg": _svg(
            f'<rect x="18" y="16" width="184" height="92" rx="9" {CARD}/>'
            f'<path d="M18 25 A9 9 0 0 1 27 16 H193 A9 9 0 0 1 202 25 V37 H18 Z" fill="{BG}"/>'
            f'<rect x="28" y="24" width="34" height="5.5" rx="2.7" fill="{INK}" opacity="0.7"/>'
            f'<rect x="86" y="24" width="38" height="5.5" rx="2.7" fill="{INK}" opacity="0.7"/>'
            f'<rect x="152" y="24" width="32" height="5.5" rx="2.7" fill="{INK}" opacity="0.7"/>'
            f'<line x1="18" y1="37" x2="202" y2="37" stroke="{RULE}"/>'
            f'<rect x="28" y="46" width="44" height="5" rx="2.5" fill="{MUTED}" opacity="0.65"/>'
            f'<rect x="86" y="46" width="32" height="5" rx="2.5" fill="{C1}"/>'
            f'<rect x="152" y="43" width="36" height="12" rx="6" fill="{C5T}"/>'
            f'<rect x="18" y="61" width="184" height="22" fill="{BG}" opacity="0.65"/>'
            f'<rect x="28" y="69" width="48" height="5" rx="2.5" fill="{MUTED}" opacity="0.65"/>'
            f'<rect x="86" y="69" width="36" height="5" rx="2.5" fill="{ACC}"/>'
            f'<rect x="152" y="66" width="36" height="12" rx="6" fill="{ACCT}"/>'
            f'<rect x="28" y="92" width="38" height="5" rx="2.5" fill="{MUTED}" opacity="0.65"/>'
            f'<rect x="86" y="92" width="42" height="5" rx="2.5" fill="{C4}"/>'
            f'<rect x="152" y="89" width="36" height="12" rx="6" fill="{C1T}"/>'
        ),
    },
    {
        "name": "Text Rotate",
        "zh": "文字垂直轮播",
        "cat": "Data Display",
        "cls": ".text-rotate",
        "desc": "固定前缀搭配垂直裁切槽位，自动轮换强调关键词。",
        "snippet": '<span class="text-rotate"><span><span>Clearer</span><span>Faster</span></span></span>',
        "svg": _svg(
            f'<rect x="20" y="28" width="180" height="68" rx="10" {CARD}/>'
            f'<text x="34" y="67" fill="{INK}" font-size="14" font-weight="800" font-family="var(--font-sans)">Build</text>'
            f'<rect x="80" y="45" width="106" height="32" rx="8" fill="{ACCT}" stroke="{ACC}" stroke-width="1.3"/>'
            f'<text x="133" y="41" text-anchor="middle" fill="{MUTED}" opacity="0.35" font-size="9.5" font-weight="700" font-family="var(--font-sans)">Crisper</text>'
            f'<text x="133" y="66" text-anchor="middle" fill="{ACC}" font-size="13.5" font-weight="800" font-family="var(--font-sans)">Clearer</text>'
            f'<text x="133" y="89" text-anchor="middle" fill="{MUTED}" opacity="0.35" font-size="9.5" font-weight="700" font-family="var(--font-sans)">Faster</text>'
        ),
    },
    {
        "name": "Timeline",
        "zh": "里程碑时间轴",
        "cat": "Data Display",
        "cls": ".timeline",
        "desc": "横纵双向时间轴节点与连线，适合架构演进与发布路线图。",
        "snippet": '<ul class="timeline"><li><div class="timeline-middle">●</div><div class="timeline-end timeline-box">V6</div></li></ul>',
        "svg": _svg(
            f'<line x1="36" y1="62" x2="124" y2="62" stroke="{ACC}" stroke-width="2.5"/>'
            f'<line x1="124" y1="62" x2="184" y2="62" stroke="{RULE}" stroke-width="2" stroke-dasharray="4 3"/>'
            f'<rect x="22" y="22" width="46" height="22" rx="6" {CARD}/>'
            f'<text x="45" y="36" text-anchor="middle" fill="{INK}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">SPEC</text>'
            f'<circle cx="45" cy="62" r="8" fill="{ACC}"/><path d="M42 62l2 2 4-4" stroke="var(--well-on-accent)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="110" cy="62" r="8" fill="{ACC}"/><path d="M107 62l2 2 4-4" stroke="var(--well-on-accent)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="86" y="78" width="48" height="22" rx="6" fill="{ACCT}" stroke="{ACC}" stroke-width="1.2"/>'
            f'<text x="110" y="92" text-anchor="middle" fill="{ACC}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">BUILD</text>'
            f'<rect x="150" y="22" width="48" height="22" rx="6" {CARD}/>'
            f'<text x="174" y="36" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-mono)">SHIP</text>'
            f'<circle cx="174" cy="62" r="7" fill="var(--well-card)" stroke="{MUTED}" stroke-width="1.8"/>'
        ),
    },
    # ===================== NAVIGATION (9) =====================
    {
        "name": "Breadcrumbs",
        "zh": "面包屑路径",
        "cat": "Navigation",
        "cls": ".breadcrumbs",
        "desc": "清晰的层级路径导航，标记当前所在的图型分类与皮肤。",
        "snippet": '<div class="breadcrumbs text-sm"><ul><li><a>Gallery</a></li><li>Flow</li></ul></div>',
        "svg": _svg(
            f'<rect x="18" y="42" width="184" height="40" rx="10" {CARD}/>'
            f'<text x="34" y="65.5" fill="{MUTED}" font-size="10.5" font-weight="600" font-family="var(--font-sans)">Home</text>'
            f'<path d="M72 58l4 4-4 4" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="84" y="65.5" fill="{MUTED}" font-size="10.5" font-weight="600" font-family="var(--font-sans)">Gallery</text>'
            f'<path d="M128 58l4 4-4 4" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="139" y="51" width="52" height="22" rx="6" fill="{ACCT}"/>'
            f'<text x="165" y="65.5" text-anchor="middle" fill="{ACC}" font-size="10.5" font-weight="700" font-family="var(--font-sans)">Flow</text>'
        ),
    },
    {
        "name": "Dock",
        "zh": "底部磁吸 Dock",
        "cat": "Navigation",
        "cls": ".dock",
        "desc": "底部悬浮快捷栏，支持高斯衰减磁吸放大与当前态指示点。",
        "snippet": '<div class="dock"><button class="dock-active">Scenes</button></div>',
        "svg": _svg(
            f'<rect x="20" y="52" width="180" height="46" rx="16" {CARD}/>'
            f'<rect x="34" y="62" width="22" height="22" rx="6" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="64" y="58" width="24" height="24" rx="7" fill="{C1T}" stroke="{C1}" stroke-width="1.2"/>'
            f'<rect x="95" y="46" width="30" height="30" rx="9" fill="{ACC}"/>'
            f'<circle cx="110" cy="61" r="5" fill="var(--well-on-accent)"/>'
            f'<circle cx="110" cy="88" r="2.8" fill="{ACC}"/>'
            f'<rect x="132" y="58" width="24" height="24" rx="7" fill="{C4T}" stroke="{C4}" stroke-width="1.2"/>'
            f'<rect x="164" y="62" width="22" height="22" rx="6" fill="{BG}" stroke="{RULE}"/>'
        ),
    },
    {
        "name": "Link",
        "zh": "语义超链接",
        "cat": "Navigation",
        "cls": ".link",
        "desc": "具备高对比度与 hover 下划线反馈的正文与外链样式。",
        "snippet": '<a class="link link-primary">Open raw SVG ↗</a>',
        "svg": _svg(
            f'<rect x="22" y="24" width="176" height="76" rx="10" {CARD}/>'
            f'<rect x="36" y="38" width="60" height="6" rx="3" fill="{MUTED}" opacity="0.45"/>'
            f'<text x="104" y="44" fill="{C1}" font-size="10.5" font-weight="700" font-family="var(--font-sans)">style-guide.md</text>'
            f'<line x1="104" y1="47" x2="178" y2="47" stroke="{C1}" stroke-width="1.4"/>'
            f'<rect x="36" y="60" width="144" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.35"/>'
            f'<text x="36" y="83" fill="{ACC}" font-size="11" font-weight="700" font-family="var(--font-sans)">Open raw SVG ↗</text>'
            f'<line x1="36" y1="86.5" x2="120" y2="86.5" stroke="{ACC}" stroke-width="1.5" stroke-dasharray="3 2"/>'
        ),
    },
    {
        "name": "Megamenu",
        "zh": "多列大型导航",
        "cat": "Navigation",
        "cls": ".menu-horizontal",
        "desc": "多栏展开式图型索引面板，同时呈现分类入口与推荐图卡。",
        "snippet": '<div class="dropdown-content grid grid-cols-2 p-4 shadow-lg">...</div>',
        "svg": _svg(
            f'<rect x="18" y="14" width="184" height="20" rx="6" {CARD}/>'
            f'<rect x="28" y="21" width="28" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="64" y="21" width="28" height="6" rx="3" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="18" y="40" width="184" height="72" rx="9" {CARD}/>'
            f'<rect x="28" y="50" width="36" height="5" rx="2.5" fill="{ACC}"/>'
            f'<rect x="28" y="61" width="48" height="5" rx="2.5" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="28" y="72" width="42" height="5" rx="2.5" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="28" y="83" width="52" height="5" rx="2.5" fill="{MUTED}" opacity="0.45"/>'
            f'<line x1="90" y1="48" x2="90" y2="104" stroke="{RULE}"/>'
            f'<rect x="100" y="50" width="38" height="5" rx="2.5" fill="{C1}"/>'
            f'<rect x="100" y="61" width="44" height="5" rx="2.5" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="100" y="73" width="90" height="28" rx="6" fill="{ACCT}"/>'
            f'<rect x="108" y="81" width="44" height="5" rx="2.5" fill="{ACC}"/>'
            f'<rect x="108" y="90" width="66" height="4" rx="2" fill="{ACC}" opacity="0.45"/>'
        ),
    },
    {
        "name": "Menu",
        "zh": "垂直导航菜单",
        "cat": "Navigation",
        "cls": ".menu",
        "desc": "侧边分组菜单，支持嵌套子菜单与高亮激活项。",
        "snippet": '<ul class="menu bg-base-200 rounded-box w-56"><li class="menu-active"><a>01 Architecture</a></li></ul>',
        "svg": _svg(
            f'<rect x="44" y="14" width="132" height="96" rx="10" {CARD}/>'
            f'<text x="56" y="29" fill="{MUTED}" font-size="8" font-weight="700" font-family="var(--font-mono)">DIAGRAMS</text>'
            f'<rect x="52" y="36" width="116" height="20" rx="6" fill="{ACC}"/>'
            f'<rect x="62" y="43.5" width="66" height="5.5" rx="2.7" fill="var(--well-on-accent)"/>'
            f'<rect x="62" y="64" width="76" height="5.5" rx="2.7" fill="{INK}" opacity="0.7"/>'
            f'<line x1="66" y1="76" x2="66" y2="98" stroke="{RULE}" stroke-width="1.3"/>'
            f'<rect x="74" y="79" width="56" height="5" rx="2.5" fill="{MUTED}" opacity="0.6"/>'
            f'<rect x="74" y="91" width="64" height="5" rx="2.5" fill="{MUTED}" opacity="0.45"/>'
        ),
    },
    {
        "name": "Navbar",
        "zh": "顶部导航栏",
        "cat": "Navigation",
        "cls": ".navbar",
        "desc": "单行轻盈顶栏：左侧品牌、中部模式切换、右侧主题与导出。",
        "snippet": '<div class="navbar bg-base-100 shadow-sm"><a class="btn btn-ghost">Diagram</a></div>',
        "svg": _svg(
            f'<rect x="16" y="38" width="188" height="44" rx="10" {CARD}/>'
            f'<rect x="26" y="50" width="20" height="20" rx="6" fill="{ACC}"/>'
            f'<rect x="52" y="56" width="34" height="7" rx="3.5" fill="{INK}"/>'
            f'<rect x="98" y="57" width="20" height="5" rx="2.5" fill="{MUTED}" opacity="0.6"/>'
            f'<rect x="124" y="57" width="20" height="5" rx="2.5" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="156" y="50" width="38" height="20" rx="6" fill="{C1}"/>'
            f'<text x="175" y="63" text-anchor="middle" fill="var(--well-on-accent)" font-size="8.5" font-weight="700" font-family="var(--font-sans)">Go</text>'
        ),
    },
    {
        "name": "Pagination",
        "zh": "分页导航条",
        "cat": "Navigation",
        "cls": ".join",
        "desc": "紧密拼接的页码按钮组，适合 68 图型或 68 组件分页浏览。",
        "snippet": '<div class="join"><button class="join-item btn">1</button><button class="join-item btn btn-active">2</button></div>',
        "svg": _svg(
            f'<rect x="22" y="44" width="176" height="36" rx="9" {CARD}/>'
            f'<line x1="56" y1="44" x2="56" y2="80" stroke="{RULE}"/>'
            f'<line x1="90" y1="44" x2="90" y2="80" stroke="{RULE}"/>'
            f'<rect x="90" y="44" width="36" height="36" fill="{ACC}"/>'
            f'<line x1="126" y1="44" x2="126" y2="80" stroke="{RULE}"/>'
            f'<line x1="162" y1="44" x2="162" y2="80" stroke="{RULE}"/>'
            f'<text x="39" y="66" text-anchor="middle" fill="{MUTED}" font-size="11" font-weight="700" font-family="var(--font-mono)">«</text>'
            f'<text x="73" y="66" text-anchor="middle" fill="{INK}" font-size="11" font-weight="600" font-family="var(--font-mono)">1</text>'
            f'<text x="108" y="66" text-anchor="middle" fill="var(--well-on-accent)" font-size="11" font-weight="800" font-family="var(--font-mono)">2</text>'
            f'<text x="144" y="66" text-anchor="middle" fill="{INK}" font-size="11" font-weight="600" font-family="var(--font-mono)">3</text>'
            f'<text x="180" y="66" text-anchor="middle" fill="{MUTED}" font-size="11" font-weight="700" font-family="var(--font-mono)">»</text>'
        ),
    },
    {
        "name": "Steps",
        "zh": "流程步骤条",
        "cat": "Navigation",
        "cls": ".steps",
        "desc": "直观标示多步向导完成度与当前焦点步骤。",
        "snippet": '<ul class="steps"><li class="step step-primary">Plan</li><li class="step step-primary">Build</li></ul>',
        "svg": _svg(
            f'<line x1="42" y1="54" x2="132" y2="54" stroke="{ACC}" stroke-width="3"/>'
            f'<line x1="132" y1="54" x2="178" y2="54" stroke="{RULE}" stroke-width="3"/>'
            f'<circle cx="42" cy="54" r="11" fill="{ACC}"/><text x="42" y="57.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="10" font-weight="700" font-family="var(--font-mono)">1</text>'
            f'<circle cx="88" cy="54" r="11" fill="{ACC}"/><text x="88" y="57.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="10" font-weight="700" font-family="var(--font-mono)">2</text>'
            f'<circle cx="134" cy="54" r="11" fill="{ACCT}" stroke="{ACC}" stroke-width="2"/><text x="134" y="57.5" text-anchor="middle" fill="{ACC}" font-size="10" font-weight="800" font-family="var(--font-mono)">3</text>'
            f'<circle cx="178" cy="54" r="11" {CARD}/><text x="178" y="57.5" text-anchor="middle" fill="{MUTED}" font-size="10" font-weight="600" font-family="var(--font-mono)">4</text>'
            f'<text x="42" y="80" text-anchor="middle" fill="{INK}" font-size="8.5" font-weight="600" font-family="var(--font-sans)">Spec</text>'
            f'<text x="88" y="80" text-anchor="middle" fill="{INK}" font-size="8.5" font-weight="600" font-family="var(--font-sans)">Theme</text>'
            f'<text x="134" y="80" text-anchor="middle" fill="{ACC}" font-size="8.5" font-weight="700" font-family="var(--font-sans)">Verify</text>'
            f'<text x="178" y="80" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-weight="600" font-family="var(--font-sans)">Ship</text>'
        ),
    },
    {
        "name": "Tab",
        "zh": "标签页切换",
        "cat": "Navigation",
        "cls": ".tabs",
        "desc": "卡片/下划线/胶囊三种标签页形态，切换画廊与工作台视图。",
        "snippet": '<div role="tablist" class="tabs tabs-lift"><a class="tab tab-active">Gallery</a><a class="tab">Motion</a></div>',
        "svg": _svg(
            f'<path d="M22 44 H76 V26 A7 7 0 0 1 83 19 H135 A7 7 0 0 1 142 26 V44 H198 V98 A8 8 0 0 1 190 106 H30 A8 8 0 0 1 22 98 Z" {CARD}/>'
            f'<text x="49" y="36" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Light</text>'
            f'<text x="109" y="36" text-anchor="middle" fill="{ACC}" font-size="9.5" font-weight="800" font-family="var(--font-sans)">Active</text>'
            f'<rect x="88" y="42" width="42" height="2.5" rx="1.2" fill="{ACC}"/>'
            f'<text x="170" y="36" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Full</text>'
            f'<rect x="38" y="58" width="96" height="7" rx="3.5" fill="{INK}" opacity="0.72"/>'
            f'<rect x="38" y="72" width="138" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="38" y="84" width="108" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.32"/>'
        ),
    },
    # ===================== FEEDBACK (7) =====================
    {
        "name": "Alert",
        "zh": "语义提示横幅",
        "cat": "Feedback",
        "cls": ".alert",
        "desc": "带语义色条、图标与撤销按钮的内联状态横幅。",
        "snippet": '<div role="alert" class="alert alert-info"><span>1,024 WCAG pairs verified.</span></div>',
        "svg": _svg(
            f'<rect x="18" y="24" width="184" height="34" rx="8" fill="{C1T}" stroke="{C1}" stroke-width="1.2"/>'
            f'<circle cx="34" cy="41" r="7" fill="{C1}"/><text x="34" y="44.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="800" font-family="var(--font-mono)">i</text>'
            f'<rect x="48" y="38" width="92" height="6" rx="3" fill="{C1}"/>'
            f'<rect x="158" y="33" width="34" height="16" rx="5" fill="var(--well-card)"/>'
            f'<text x="175" y="43.5" text-anchor="middle" fill="{C1}" font-size="8" font-weight="700" font-family="var(--font-sans)">Undo</text>'
            f'<rect x="18" y="66" width="184" height="34" rx="8" fill="{C5T}" stroke="{C5}" stroke-width="1.2"/>'
            f'<circle cx="34" cy="83" r="7" fill="{C5}"/><path d="M31 83l2 2 4-4" stroke="var(--well-on-accent)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="48" y="80" width="110" height="6" rx="3" fill="{C5}"/>'
        ),
    },
    {
        "name": "Loading",
        "zh": "加载指示动画",
        "cat": "Feedback",
        "cls": ".loading",
        "desc": "旋转弧、弹跳圆点与柱形频谱三种轻量加载态。",
        "snippet": '<span class="loading loading-spinner text-primary"></span>',
        "svg": _svg(
            f'<circle cx="52" cy="62" r="15" stroke="{RULE}" stroke-width="3.5"/>'
            f'<path d="M52 47 A15 15 0 0 1 67 62" stroke="{ACC}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="96" cy="66" r="4.5" fill="{C1}" opacity="0.45"/>'
            f'<circle cx="110" cy="56" r="5" fill="{C1}"/>'
            f'<circle cx="124" cy="66" r="4.5" fill="{C1}" opacity="0.7"/>'
            f'<rect x="150" y="54" width="6" height="18" rx="3" fill="{C4}" opacity="0.5"/>'
            f'<rect x="160" y="44" width="6" height="28" rx="3" fill="{C4}"/>'
            f'<rect x="170" y="50" width="6" height="22" rx="3" fill="{C4}" opacity="0.75"/>'
            f'<rect x="180" y="58" width="6" height="14" rx="3" fill="{C4}" opacity="0.45"/>'
        ),
    },
    {
        "name": "Progress",
        "zh": "线性进度条",
        "cat": "Feedback",
        "cls": ".progress",
        "desc": "多色语义线性进度条，直观展示构建或校验完成度。",
        "snippet": '<progress class="progress progress-primary w-56" value="78" max="100"></progress>',
        "svg": _svg(
            f'<rect x="24" y="28" width="140" height="12" rx="6" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="24" y="28" width="108" height="12" rx="6" fill="{ACC}"/>'
            f'<text x="196" y="38" text-anchor="end" fill="{ACC}" font-size="10" font-weight="700" font-family="var(--font-mono)">78%</text>'
            f'<rect x="24" y="56" width="140" height="12" rx="6" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="24" y="56" width="76" height="12" rx="6" fill="{C1}"/>'
            f'<text x="196" y="66" text-anchor="end" fill="{C1}" font-size="10" font-weight="700" font-family="var(--font-mono)">54%</text>'
            f'<rect x="24" y="84" width="140" height="12" rx="6" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="24" y="84" width="128" height="12" rx="6" fill="{C5}"/>'
            f'<text x="196" y="94" text-anchor="end" fill="{C5}" font-size="10" font-weight="700" font-family="var(--font-mono)">92%</text>'
        ),
    },
    {
        "name": "Radial progress",
        "zh": "环形进度环",
        "cat": "Feedback",
        "cls": ".radial-progress",
        "desc": "仪表盘风格的环形百分比进度指示器。",
        "snippet": '<div class="radial-progress text-primary" style="--value:84;">84%</div>',
        "svg": _svg(
            f'<circle cx="74" cy="62" r="28" stroke="{RULE}" stroke-width="7"/>'
            f'<circle cx="74" cy="62" r="28" stroke="{ACC}" stroke-width="7" stroke-linecap="round" stroke-dasharray="148 176" transform="rotate(-90 74 62)"/>'
            f'<text x="74" y="66.5" text-anchor="middle" fill="{ACC}" font-size="13" font-weight="800" font-family="var(--font-mono)">84%</text>'
            f'<circle cx="152" cy="62" r="22" stroke="{RULE}" stroke-width="6"/>'
            f'<circle cx="152" cy="62" r="22" stroke="{C4}" stroke-width="6" stroke-linecap="round" stroke-dasharray="92 138" transform="rotate(-90 152 62)"/>'
            f'<text x="152" y="66" text-anchor="middle" fill="{C4}" font-size="11" font-weight="700" font-family="var(--font-mono)">66%</text>'
        ),
    },
    {
        "name": "Skeleton",
        "zh": "骨架屏占位",
        "cat": "Feedback",
        "cls": ".skeleton",
        "desc": "图表与卡片异步加载前的低干扰几何占位轮廓。",
        "snippet": '<div class="skeleton h-32 w-full"></div>',
        "svg": _svg(
            f'<rect x="24" y="14" width="172" height="96" rx="10" {CARD}/>'
            f'<circle cx="48" cy="36" r="12" fill="{MUTED}" opacity="0.24"/>'
            f'<rect x="68" y="28" width="84" height="7" rx="3.5" fill="{MUTED}" opacity="0.28"/>'
            f'<rect x="68" y="40" width="54" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.2"/>'
            f'<rect x="36" y="56" width="148" height="42" rx="8" fill="{MUTED}" opacity="0.18"/>'
            f'<path d="M54 88 L82 68 L106 82 L134 64 L164 88" stroke="{MUTED}" stroke-opacity="0.32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "name": "Toast",
        "zh": "堆叠通知气泡",
        "cat": "Feedback",
        "cls": ".toast",
        "desc": "角落自动堆叠的弹簧通知条，新消息压栈并将旧通知推入景深。",
        "snippet": '<div class="toast toast-end"><div class="alert alert-success">Saved</div></div>',
        "svg": _svg(
            f'<rect x="52" y="24" width="136" height="30" rx="8" {CARD} opacity="0.55"/>'
            f'<rect x="44" y="40" width="148" height="34" rx="9" {CARD} opacity="0.82"/>'
            f'<rect x="34" y="58" width="160" height="42" rx="10" fill="var(--well-card)" stroke="{ACC}" stroke-width="1.4"/>'
            f'<circle cx="52" cy="79" r="9" fill="{C5}"/>'
            f'<path d="M48.5 79l2.4 2.4 4.6-4.8" stroke="var(--well-on-accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="68" y="72" width="82" height="6" rx="3" fill="{INK}"/>'
            f'<rect x="68" y="83" width="58" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.55"/>'
        ),
    },
    {
        "name": "Tooltip",
        "zh": "悬浮提示气泡",
        "cat": "Feedback",
        "cls": ".tooltip",
        "desc": "高对比度悬浮气泡，用于展示色块 Hex 与 WCAG 对比度数值。",
        "snippet": '<div class="tooltip tooltip-open" data-tip="CR 5.8:1"><button class="btn">Hover</button></div>',
        "svg": _svg(
            f'<rect x="58" y="24" width="104" height="28" rx="7" fill="{INK}"/>'
            f'<polygon points="104,52 116,52 110,59" fill="{INK}"/>'
            f'<text x="110" y="42" text-anchor="middle" fill="var(--well-card)" font-size="10" font-weight="700" font-family="var(--font-mono)">WCAG 5.8:1</text>'
            f'<rect x="68" y="68" width="84" height="28" rx="8" fill="{ACCT}" stroke="{ACC}" stroke-width="1.3"/>'
            f'<text x="110" y="86" text-anchor="middle" fill="{ACC}" font-size="10.5" font-weight="700" font-family="var(--font-sans)">Inspect S1</text>'
        ),
    },
    # ===================== DATA INPUT (15) =====================
    {
        "name": "Calendar",
        "zh": "日历选择器",
        "cat": "Data Input",
        "cls": ".cally",
        "desc": "月历网格与日期区间高亮，适合甘特与版本时间线筛选。",
        "snippet": '<calendar-date class="cally bg-base-100 border rounded-box"></calendar-date>',
        "svg": _svg(
            f'<rect x="36" y="12" width="148" height="100" rx="10" {CARD}/>'
            f'<text x="110" y="28" text-anchor="middle" fill="{INK}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">DEC 2026</text>'
            f'<path d="M52 25l-4 3 4 3M168 25l4 3-4 3" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="46" y1="36" x2="174" y2="36" stroke="{RULE}"/>'
            f'<rect x="86" y="61" width="54" height="15" rx="7.5" fill="{ACCT}"/>'
            + "".join(
                f'<circle cx="{54 + col*18.5:.1f}" cy="{48 + row*18.5:.1f}" r="{"7" if (row==1 and col in (2,5)) else "3.2"}" '
                f'fill="{ACC if (row==1 and col in (2,5)) else (MUTED if (row+col)%3 else C1)}" '
                f'opacity="{"1" if (row==1 and col in (2,5)) else "0.45"}"/>'
                for row in range(3)
                for col in range(7)
            )
        ),
    },
    {
        "name": "Checkbox",
        "zh": "多选框组",
        "cat": "Data Input",
        "cls": ".checkbox",
        "desc": "带清晰勾选对钩的多选控件，用于模块组合与图层开关。",
        "snippet": '<input type="checkbox" checked class="checkbox checkbox-primary"/>',
        "svg": _svg(
            f'<rect x="34" y="20" width="152" height="84" rx="10" {CARD}/>'
            f'<rect x="48" y="31" width="16" height="16" rx="4.5" fill="{ACC}"/>'
            f'<path d="M52 39l3 3 5.5-6" stroke="var(--well-on-accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="72" y="36" width="84" height="6" rx="3" fill="{INK}"/>'
            f'<rect x="48" y="54" width="16" height="16" rx="4.5" fill="{C1}"/>'
            f'<path d="M52 62l3 3 5.5-6" stroke="var(--well-on-accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="72" y="59" width="66" height="6" rx="3" fill="{INK}" opacity="0.8"/>'
            f'<rect x="48" y="77" width="16" height="16" rx="4.5" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
            f'<rect x="72" y="82" width="76" height="6" rx="3" fill="{MUTED}" opacity="0.5"/>'
        ),
    },
    {
        "name": "Fieldset",
        "zh": "表单分组容器",
        "cat": "Data Input",
        "cls": ".fieldset",
        "desc": "带标题图例的语义分组框，将配色/字体/动效参数归组管理。",
        "snippet": '<fieldset class="fieldset border rounded-box p-4"><legend class="fieldset-legend">Export</legend></fieldset>',
        "svg": _svg(
            f'<rect x="26" y="24" width="168" height="84" rx="10" fill="none" stroke="{RULE}" stroke-width="1.6"/>'
            f'<rect x="40" y="15" width="74" height="16" rx="5" fill="{BG}"/>'
            f'<text x="77" y="26" text-anchor="middle" fill="{ACC}" font-size="9" font-weight="700" font-family="var(--font-mono)">CONFIG</text>'
            f'<rect x="40" y="42" width="140" height="22" rx="6" {CARD}/>'
            f'<rect x="48" y="50" width="66" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="40" y="72" width="140" height="22" rx="6" {CARD}/>'
            f'<rect x="48" y="80" width="90" height="5.5" rx="2.7" fill="{C1}" opacity="0.7"/>'
        ),
    },
    {
        "name": "File Input",
        "zh": "文件选择上传",
        "cat": "Data Input",
        "cls": ".file-input",
        "desc": "用于导入 draw.io / Mermaid / Excalidraw 源文件的拼接上传栏。",
        "snippet": '<input type="file" class="file-input file-input-primary"/>',
        "svg": _svg(
            f'<rect x="18" y="44" width="184" height="36" rx="9" {CARD}/>'
            f'<path d="M18 53 A9 9 0 0 1 27 44 H92 V80 H27 A9 9 0 0 1 18 71 Z" fill="{ACC}"/>'
            f'<text x="55" y="65.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="700" font-family="var(--font-sans)">Choose</text>'
            f'<text x="104" y="65.5" fill="{INK}" font-size="9.5" font-weight="600" font-family="var(--font-mono)">flow.drawio</text>'
            f'<text x="110" y="96" text-anchor="middle" fill="{MUTED}" font-size="8.5" font-family="var(--font-mono)">.svg · .mmd · .drawio</text>'
        ),
    },
    {
        "name": "Filter",
        "zh": "单选重置筛选",
        "cat": "Data Input",
        "cls": ".filter",
        "desc": "选中后自动显示清除 × 按钮的轻量胶囊筛选条。",
        "snippet": '<div class="filter"><input class="btn filter-reset" type="radio"/><input class="btn" type="radio" aria-label="Cards"/></div>',
        "svg": _svg(
            f'<circle cx="34" cy="62" r="13" {CARD}/>'
            f'<path d="M30.5 58.5l7 7M37.5 58.5l-7 7" stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<rect x="54" y="48" width="54" height="28" rx="14" fill="{ACC}"/>'
            f'<text x="81" y="65.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="10" font-weight="700" font-family="var(--font-sans)">Cards</text>'
            f'<rect x="114" y="48" width="44" height="28" rx="14" {CARD}/>'
            f'<text x="136" y="65.5" text-anchor="middle" fill="{MUTED}" font-size="10" font-weight="600" font-family="var(--font-sans)">Flow</text>'
            f'<rect x="164" y="48" width="40" height="28" rx="14" {CARD}/>'
            f'<text x="184" y="65.5" text-anchor="middle" fill="{MUTED}" font-size="10" font-weight="600" font-family="var(--font-sans)">3D</text>'
        ),
    },
    {
        "name": "Label",
        "zh": "输入框前后缀",
        "cat": "Data Input",
        "cls": ".input",
        "desc": "带固定前缀与后缀单位的内联输入槽（如 URL 或文件路径）。",
        "snippet": '<label class="input"><span class="label">https://</span><input type="text"/><span class="label">.svg</span></label>',
        "svg": _svg(
            f'<rect x="18" y="44" width="184" height="36" rx="9" {CARD}/>'
            f'<path d="M18 53 A9 9 0 0 1 27 44 H70 V80 H27 A9 9 0 0 1 18 71 Z" fill="{BG}"/>'
            f'<line x1="70" y1="44" x2="70" y2="80" stroke="{RULE}"/>'
            f'<text x="44" y="65" text-anchor="middle" fill="{MUTED}" font-size="9" font-weight="700" font-family="var(--font-mono)">https://</text>'
            f'<text x="80" y="65" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">diagram</text>'
            f'<rect x="158" y="51" width="36" height="22" rx="6" fill="{ACCT}"/>'
            f'<text x="176" y="65" text-anchor="middle" fill="{ACC}" font-size="9" font-weight="700" font-family="var(--font-mono)">.svg</text>'
        ),
    },
    {
        "name": "OTP",
        "zh": "分格验证码输入",
        "cat": "Data Input",
        "cls": ".input",
        "desc": "离散等宽单字输入格，带焦点色高亮框与光标提示。",
        "snippet": '<div class="flex gap-2"><input class="input w-12 text-center" maxlength="1"/></div>',
        "svg": _svg(
            f'<rect x="20" y="42" width="30" height="40" rx="8" {CARD}/>'
            f'<text x="35" y="67" text-anchor="middle" fill="{INK}" font-size="15" font-weight="700" font-family="var(--font-mono)">4</text>'
            f'<rect x="58" y="42" width="30" height="40" rx="8" {CARD}/>'
            f'<text x="73" y="67" text-anchor="middle" fill="{INK}" font-size="15" font-weight="700" font-family="var(--font-mono)">8</text>'
            f'<rect x="96" y="42" width="30" height="40" rx="8" {CARD}/>'
            f'<text x="111" y="67" text-anchor="middle" fill="{INK}" font-size="15" font-weight="700" font-family="var(--font-mono)">2</text>'
            f'<rect x="134" y="42" width="30" height="40" rx="8" fill="{ACCT}" stroke="{ACC}" stroke-width="1.8"/>'
            f'<line x1="149" y1="52" x2="149" y2="72" stroke="{ACC}" stroke-width="2" stroke-linecap="round"/>'
            f'<rect x="172" y="42" width="30" height="40" rx="8" {CARD} opacity="0.65"/>'
        ),
    },
    {
        "name": "Radio",
        "zh": "单选圆钮组",
        "cat": "Data Input",
        "cls": ".radio",
        "desc": "互斥选项圆环，适合切换连线线型、流向或画布尺寸预设。",
        "snippet": '<input type="radio" name="flow" class="radio radio-primary" checked/>',
        "svg": _svg(
            f'<rect x="34" y="20" width="152" height="84" rx="10" {CARD}/>'
            f'<circle cx="56" cy="39" r="8" fill="none" stroke="{ACC}" stroke-width="2"/>'
            f'<circle cx="56" cy="39" r="4" fill="{ACC}"/>'
            f'<rect x="72" y="36" width="84" height="6" rx="3" fill="{INK}"/>'
            f'<circle cx="56" cy="62" r="8" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
            f'<rect x="72" y="59" width="68" height="6" rx="3" fill="{MUTED}" opacity="0.55"/>'
            f'<circle cx="56" cy="85" r="8" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
            f'<rect x="72" y="82" width="76" height="6" rx="3" fill="{MUTED}" opacity="0.45"/>'
        ),
    },
    {
        "name": "Range",
        "zh": "区间调节滑块",
        "cat": "Data Input",
        "cls": ".range",
        "desc": "带刻度的连续滑块，适合调节动效速度倍率、阻尼或字号。",
        "snippet": '<input type="range" min="0" max="100" value="65" class="range range-primary"/>',
        "svg": _svg(
            f'<rect x="24" y="52" width="172" height="8" rx="4" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="24" y="52" width="114" height="8" rx="4" fill="{ACC}"/>'
            f'<circle cx="138" cy="56" r="11" fill="var(--well-card)" stroke="{ACC}" stroke-width="3"/>'
            + "".join(
                f'<line x1="{28 + i*41}" y1="74" x2="{28 + i*41}" y2="82" stroke="{ACC if i <= 2 else RULE}" stroke-width="1.6" stroke-linecap="round"/>'
                for i in range(5)
            )
            + f'<text x="138" y="36" text-anchor="middle" fill="{ACC}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">65%</text>'
        ),
    },
    {
        "name": "Rating",
        "zh": "星级评分条",
        "cat": "Data Input",
        "cls": ".rating",
        "desc": "5 星可视化评分控件，支持半星与自定义语义强调色。",
        "snippet": '<div class="rating"><input type="radio" class="mask mask-star-2 bg-orange-400" checked/></div>',
        "svg": _svg(
            "".join(
                f'<polygon points="{36+i*36},46 {40+i*36},55 {50+i*36},56 {42.5+i*36},63 {44.5+i*36},73 {36+i*36},68 {27.5+i*36},73 {29.5+i*36},63 {22+i*36},56 {32+i*36},55" '
                f'fill="{ACC if i < 4 else "none"}" stroke="{ACC if i < 4 else MUTED}" stroke-width="1.5" stroke-linejoin="round"/>'
                for i in range(5)
            )
            + f'<text x="110" y="96" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="600" font-family="var(--font-mono)">4.0 / 5.0</text>'
        ),
    },
    {
        "name": "Select",
        "zh": "下拉选择框",
        "cat": "Data Input",
        "cls": ".select",
        "desc": "标准表单下拉选择器，用于挑选 16 套皮肤或 8 套数据色板。",
        "snippet": '<select class="select"><option>Nord Light</option><option>Dracula</option></select>',
        "svg": _svg(
            f'<rect x="26" y="28" width="168" height="32" rx="8" fill="var(--well-card)" stroke="{ACC}" stroke-width="1.4"/>'
            f'<circle cx="42" cy="44" r="5" fill="{ACC}"/>'
            f'<text x="54" y="47.5" fill="{INK}" font-size="10.5" font-weight="700" font-family="var(--font-sans)">Nord Light</text>'
            f'<path d="M174 42l4 4 4-4" stroke="{ACC}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="26" y="65" width="168" height="38" rx="8" {CARD}/>'
            f'<rect x="36" y="74" width="74" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.55"/>'
            f'<rect x="36" y="87" width="96" height="5.5" rx="2.7" fill="{C1}" opacity="0.65"/>'
        ),
    },
    {
        "name": "Input field",
        "zh": "单行文本输入",
        "cat": "Data Input",
        "cls": ".input",
        "desc": "带图标与焦点外环的单行输入框，驱动图型实时检索。",
        "snippet": '<input type="search" placeholder="Search 68 diagrams…" class="input input-bordered"/>',
        "svg": _svg(
            f'<text x="26" y="38" fill="{MUTED}" font-size="9" font-weight="700" font-family="var(--font-mono)">SEARCH DIAGRAMS</text>'
            f'<rect x="24" y="45" width="172" height="36" rx="9" fill="var(--well-card)" stroke="{ACC}" stroke-width="1.6"/>'
            f'<circle cx="42" cy="62" r="5.5" stroke="{MUTED}" stroke-width="1.6"/><line x1="46" y1="66" x2="50" y2="70" stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<text x="58" y="66.5" fill="{INK}" font-size="10.5" font-weight="600" font-family="var(--font-sans)">architecture</text>'
            f'<line x1="126" y1="54" x2="126" y2="72" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round"/>'
        ),
    },
    {
        "name": "Textarea",
        "zh": "多行文本域",
        "cat": "Data Input",
        "cls": ".textarea",
        "desc": "可拖拽缩放的多行文本编辑器，用于粘贴架构描述或导出 Profile。",
        "snippet": '<textarea class="textarea textarea-bordered" placeholder="Paste spec…"></textarea>',
        "svg": _svg(
            f'<rect x="24" y="18" width="172" height="88" rx="10" {CARD}/>'
            f'<rect x="36" y="32" width="128" height="6" rx="3" fill="{INK}" opacity="0.72"/>'
            f'<rect x="36" y="46" width="144" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="36" y="59" width="96" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="36" y="72" width="60" height="5.5" rx="2.7" fill="{ACC}" opacity="0.75"/>'
            f'<line x1="184" y1="98" x2="190" y2="92" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round"/>'
            f'<line x1="178" y1="98" x2="190" y2="86" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round"/>'
        ),
    },
    {
        "name": "Toggle",
        "zh": "开关切换器",
        "cat": "Data Input",
        "cls": ".toggle",
        "desc": "明晰的开关药丸控件，用于循环流动、重排模式或深浅主题开关。",
        "snippet": '<input type="checkbox" checked class="toggle toggle-primary"/>',
        "svg": _svg(
            f'<rect x="44" y="28" width="52" height="28" rx="14" fill="{ACC}"/>'
            f'<circle cx="82" cy="42" r="10.5" fill="var(--well-on-accent)"/>'
            f'<path d="M78.5 42l2.3 2.3 4.5-4.6" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="110" y="46" fill="{INK}" font-size="10.5" font-weight="700" font-family="var(--font-sans)">Flow ON</text>'
            f'<rect x="44" y="68" width="52" height="28" rx="14" fill="{BG}" stroke="{RULE}" stroke-width="1.5"/>'
            f'<circle cx="58" cy="82" r="10.5" fill="{MUTED}" opacity="0.55"/>'
            f'<text x="110" y="86" fill="{MUTED}" font-size="10.5" font-weight="600" font-family="var(--font-sans)">Reduced</text>'
        ),
    },
    {
        "name": "Validator",
        "zh": "实时校验反馈",
        "cat": "Data Input",
        "cls": ".validator",
        "desc": "基于原生 HTML 约束的即时绿/红校验状态提示。",
        "snippet": '<input class="input validator" required pattern="^#[0-9a-fA-F]{6}$"/>',
        "svg": _svg(
            f'<rect x="24" y="18" width="172" height="28" rx="8" fill="var(--well-card)" stroke="{C5}" stroke-width="1.5"/>'
            f'<text x="36" y="35.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">#2c53b8</text>'
            f'<circle cx="180" cy="32" r="7" fill="{C5}"/><path d="M177 32l2 2 4-4" stroke="var(--well-on-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="28" y="57" fill="{C5}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">✓ WCAG 6.42:1 PASS</text>'
            f'<rect x="24" y="68" width="172" height="28" rx="8" fill="var(--well-card)" stroke="{C3}" stroke-width="1.5"/>'
            f'<text x="36" y="85.5" fill="{INK}" font-size="10" font-weight="600" font-family="var(--font-mono)">#dcdcdc</text>'
            f'<circle cx="180" cy="82" r="7" fill="{C3}"/><text x="180" y="85.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="800">!</text>'
            f'<text x="28" y="108" fill="{C3}" font-size="8.5" font-weight="700" font-family="var(--font-mono)">✕ Contrast &lt; 4.5:1</text>'
        ),
    },
    # ===================== LAYOUT (8) =====================
    {
        "name": "Divider",
        "zh": "带标题分割线",
        "cat": "Layout",
        "cls": ".divider",
        "desc": "清晰分隔内容区块并支持居中短词标签。",
        "snippet": '<div class="divider">OR</div>',
        "svg": _svg(
            f'<rect x="24" y="18" width="172" height="28" rx="8" {CARD}/>'
            f'<rect x="38" y="29" width="84" height="6" rx="3" fill="{MUTED}" opacity="0.45"/>'
            f'<line x1="24" y1="62" x2="88" y2="62" stroke="{RULE}" stroke-width="1.5"/>'
            f'<rect x="92" y="53" width="36" height="18" rx="9" fill="{ACCT}"/>'
            f'<text x="110" y="65" text-anchor="middle" fill="{ACC}" font-size="8.5" font-weight="800" font-family="var(--font-mono)">OR</text>'
            f'<line x1="132" y1="62" x2="196" y2="62" stroke="{RULE}" stroke-width="1.5"/>'
            f'<rect x="24" y="78" width="172" height="28" rx="8" {CARD}/>'
            f'<rect x="38" y="89" width="110" height="6" rx="3" fill="{C1}" opacity="0.5"/>'
        ),
    },
    {
        "name": "Drawer sidebar",
        "zh": "侧边抽屉布局",
        "cat": "Layout",
        "cls": ".drawer",
        "desc": "响应式侧栏抽屉容器，大屏常驻、小屏点击滑入。",
        "snippet": '<div class="drawer lg:drawer-open"><div class="drawer-side">...</div></div>',
        "svg": _svg(
            f'<rect x="18" y="16" width="184" height="92" rx="10" {CARD}/>'
            f'<path d="M18 26 A10 10 0 0 1 28 16 H78 V108 H28 A10 10 0 0 1 18 98 Z" fill="{ACCT}"/>'
            f'<line x1="78" y1="16" x2="78" y2="108" stroke="{ACC}" stroke-opacity="0.4" stroke-width="1.3"/>'
            f'<rect x="28" y="28" width="40" height="8" rx="4" fill="{ACC}"/>'
            f'<rect x="28" y="45" width="34" height="5" rx="2.5" fill="{INK}" opacity="0.6"/>'
            f'<rect x="28" y="57" width="42" height="5" rx="2.5" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="28" y="69" width="30" height="5" rx="2.5" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="90" y="28" width="98" height="26" rx="7" fill="{BG}"/>'
            f'<rect x="90" y="62" width="46" height="34" rx="7" fill="{BG}"/>'
            f'<rect x="142" y="62" width="46" height="34" rx="7" fill="{C1T}"/>'
        ),
    },
    {
        "name": "Footer",
        "zh": "多列页脚区",
        "cat": "Layout",
        "cls": ".footer",
        "desc": "底部多栏信息索引、协议声明与快捷链接区块。",
        "snippet": '<footer class="footer sm:footer-horizontal bg-neutral p-6">...</footer>',
        "svg": _svg(
            f'<rect x="16" y="22" width="188" height="82" rx="10" {CARD}/>'
            f'<rect x="28" y="34" width="22" height="22" rx="6" fill="{ACC}"/>'
            f'<rect x="28" y="62" width="42" height="5" rx="2.5" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="82" y="34" width="28" height="5.5" rx="2.7" fill="{INK}"/>'
            f'<rect x="82" y="46" width="32" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="82" y="56" width="26" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="126" y="34" width="28" height="5.5" rx="2.7" fill="{INK}"/>'
            f'<rect x="126" y="46" width="30" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="126" y="56" width="34" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="168" y="34" width="24" height="5.5" rx="2.7" fill="{ACC}"/>'
            f'<rect x="168" y="46" width="22" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.5"/>'
            f'<line x1="28" y1="80" x2="192" y2="80" stroke="{RULE}"/>'
            f'<rect x="28" y="88" width="70" height="4.5" rx="2.2" fill="{MUTED}" opacity="0.35"/>'
        ),
    },
    {
        "name": "Hero",
        "zh": "首屏英雄区",
        "cat": "Layout",
        "cls": ".hero",
        "desc": "居中大标题、副标与双按钮 CTA，用于专题画廊首屏导入。",
        "snippet": '<div class="hero bg-base-200"><div class="hero-content text-center">...</div></div>',
        "svg": _svg(
            f'<rect x="18" y="14" width="184" height="96" rx="10" {CARD}/>'
            f'<rect x="78" y="25" width="64" height="13" rx="6.5" fill="{ACCT}"/>'
            f'<text x="110" y="34.5" text-anchor="middle" fill="{ACC}" font-size="7.5" font-weight="800" font-family="var(--font-mono)">68 TYPES</text>'
            f'<rect x="46" y="46" width="128" height="10" rx="5" fill="{INK}"/>'
            f'<rect x="64" y="62" width="92" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="54" y="78" width="54" height="20" rx="6" fill="{ACC}"/>'
            f'<text x="81" y="91" text-anchor="middle" fill="var(--well-on-accent)" font-size="8.5" font-weight="700" font-family="var(--font-sans)">Start</text>'
            f'<rect x="114" y="78" width="52" height="20" rx="6" fill="{BG}" stroke="{RULE}"/>'
            f'<text x="140" y="91" text-anchor="middle" fill="{INK}" font-size="8.5" font-weight="600" font-family="var(--font-sans)">Docs</text>'
        ),
    },
    {
        "name": "Indicator",
        "zh": "角标定位器",
        "cat": "Layout",
        "cls": ".indicator",
        "desc": "将数字徽章或状态点精准锚定在任意卡片或按钮四角。",
        "snippet": '<div class="indicator"><span class="indicator-item badge badge-primary">9+</span><button class="btn">Inbox</button></div>',
        "svg": _svg(
            f'<rect x="58" y="34" width="104" height="60" rx="12" {CARD}/>'
            f'<rect x="74" y="52" width="54" height="7" rx="3.5" fill="{INK}" opacity="0.75"/>'
            f'<rect x="74" y="65" width="72" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.45"/>'
            f'<rect x="144" y="22" width="32" height="22" rx="11" fill="{ACC}" stroke="var(--well-card)" stroke-width="2.5"/>'
            f'<text x="160" y="36.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="10" font-weight="800" font-family="var(--font-mono)">9+</text>'
        ),
    },
    {
        "name": "Join",
        "zh": "无缝拼接组",
        "cat": "Layout",
        "cls": ".join",
        "desc": "将按钮、下拉或输入框横向拼接为共享外圆角的分段控件。",
        "snippet": '<div class="join"><button class="btn join-item">Dashed</button><button class="btn join-item btn-primary">Solid</button></div>',
        "svg": _svg(
            f'<rect x="20" y="42" width="180" height="40" rx="10" {CARD}/>'
            f'<rect x="80" y="42" width="60" height="40" fill="{ACC}"/>'
            f'<line x1="80" y1="42" x2="80" y2="82" stroke="{RULE}"/>'
            f'<line x1="140" y1="42" x2="140" y2="82" stroke="{RULE}"/>'
            f'<text x="50" y="65.5" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Dashed</text>'
            f'<text x="110" y="65.5" text-anchor="middle" fill="var(--well-on-accent)" font-size="9.5" font-weight="800" font-family="var(--font-sans)">Solid</text>'
            f'<text x="170" y="65.5" text-anchor="middle" fill="{MUTED}" font-size="9.5" font-weight="600" font-family="var(--font-sans)">Dotted</text>'
        ),
    },
    {
        "name": "Mask",
        "zh": "几何遮罩裁切",
        "cat": "Layout",
        "cls": ".mask",
        "desc": "将头像或缩略图裁切为超椭圆、六边形、星形或菱形。",
        "snippet": '<img class="mask mask-squircle" src="preview.png"/>',
        "svg": _svg(
            f'<rect x="26" y="36" width="48" height="48" rx="18" fill="{ACC}"/>'
            f'<circle cx="50" cy="60" r="10" fill="var(--well-on-accent)" opacity="0.35"/>'
            f'<polygon points="110,34 134,47 134,73 110,86 86,73 86,47" fill="{C1}"/>'
            f'<polygon points="110,48 122,55 122,67 110,74 98,67 98,55" fill="var(--well-on-accent)" opacity="0.3"/>'
            f'<polygon points="170,34 194,60 170,86 146,60" fill="{C4}"/>'
            f'<circle cx="170" cy="60" r="8" fill="var(--well-on-accent)" opacity="0.35"/>'
        ),
    },
    {
        "name": "Stack",
        "zh": "三维层叠栈",
        "cat": "Layout",
        "cls": ".stack",
        "desc": "多张卡片沿 Z 轴景深缩放叠放，配合手势即可升级为叠卡滑走。",
        "snippet": '<div class="stack"><div class="card">1</div><div class="card">2</div><div class="card">3</div></div>',
        "svg": _svg(
            f'<rect x="52" y="18" width="116" height="58" rx="10" {CARD} opacity="0.5"/>'
            f'<rect x="42" y="30" width="136" height="62" rx="10" {CARD} opacity="0.8"/>'
            f'<rect x="30" y="44" width="160" height="66" rx="11" fill="var(--well-card)" stroke="{ACC}" stroke-width="1.6"/>'
            f'<rect x="44" y="58" width="54" height="7" rx="3.5" fill="{ACC}"/>'
            f'<rect x="44" y="72" width="124" height="5.5" rx="2.7" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="44" y="84" width="88" height="5.5" rx="2.7" fill="{C1}" opacity="0.55"/>'
        ),
    },
    # ===================== MOCKUP (4) =====================
    {
        "name": "Browser mockup",
        "zh": "浏览器窗口框",
        "cat": "Mockup",
        "cls": ".mockup-browser",
        "desc": "带地址栏与交通灯圆点的浏览器展示壳，包裹在线图表预览。",
        "snippet": '<div class="mockup-browser border"><div class="mockup-browser-toolbar"><div class="input">diagram.design</div></div></div>',
        "svg": _svg(
            f'<rect x="18" y="14" width="184" height="96" rx="10" {CARD}/>'
            f'<line x1="18" y1="36" x2="202" y2="36" stroke="{RULE}"/>'
            f'<circle cx="31" cy="25" r="3" fill="{C3}"/><circle cx="41" cy="25" r="3" fill="{C2}"/><circle cx="51" cy="25" r="3" fill="{C5}"/>'
            f'<rect x="64" y="19" width="124" height="12" rx="6" fill="{BG}"/>'
            f'<text x="126" y="27.5" text-anchor="middle" fill="{MUTED}" font-size="7.5" font-weight="600" font-family="var(--font-mono)">diagram.design/gallery</text>'
            f'<rect x="32" y="52" width="44" height="24" rx="5" fill="{C1T}" stroke="{C1}" stroke-width="1.2"/>'
            f'<line x1="76" y1="64" x2="94" y2="64" stroke="{ACC}" stroke-width="1.6"/>'
            f'<rect x="94" y="50" width="46" height="28" rx="6" fill="{ACCT}" stroke="{ACC}" stroke-width="1.4"/>'
            f'<line x1="140" y1="64" x2="156" y2="64" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="3 2"/>'
            f'<rect x="156" y="52" width="34" height="24" rx="5" fill="{BG}" stroke="{RULE}"/>'
        ),
    },
    {
        "name": "Code mockup",
        "zh": "终端代码展示框",
        "cat": "Mockup",
        "cls": ".mockup-code",
        "desc": "带行号与命令提示符的深色终端窗，用于展示导出命令与 CLI。",
        "snippet": '<div class="mockup-code"><pre data-prefix="$"><code>python3 scripts/build_studio.py --check</code></pre></div>',
        "svg": _svg(
            f'<rect x="18" y="14" width="184" height="96" rx="10" fill="{INK}"/>'
            f'<circle cx="32" cy="26" r="3" fill="{C3}"/><circle cx="42" cy="26" r="3" fill="{C2}"/><circle cx="52" cy="26" r="3" fill="{C5}"/>'
            f'<text x="30" y="50" fill="var(--well-card)" opacity="0.55" font-size="9.5" font-family="var(--font-mono)">$</text>'
            f'<rect x="42" y="43" width="96" height="6" rx="3" fill="var(--well-card)" opacity="0.88"/>'
            f'<text x="30" y="68" fill="{ACC}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">&gt;</text>'
            f'<rect x="42" y="61" width="128" height="6" rx="3" fill="{ACC}" opacity="0.9"/>'
            f'<text x="30" y="86" fill="{C5}" font-size="9.5" font-weight="700" font-family="var(--font-mono)">✓</text>'
            f'<rect x="42" y="79" width="76" height="6" rx="3" fill="{C5}" opacity="0.85"/>'
        ),
    },
    {
        "name": "Phone mockup",
        "zh": "移动端手机外框",
        "cat": "Mockup",
        "cls": ".mockup-phone",
        "desc": "带灵动岛槽位与窄屏视口的手机壳，展示响应式卡片效果。",
        "snippet": '<div class="mockup-phone"><div class="mockup-phone-camera"></div><div class="mockup-phone-display">...</div></div>',
        "svg": _svg(
            f'<rect x="74" y="8" width="72" height="108" rx="16" fill="{INK}"/>'
            f'<rect x="79" y="13" width="62" height="98" rx="12" fill="var(--well-card)"/>'
            f'<rect x="98" y="17" width="24" height="5" rx="2.5" fill="{INK}"/>'
            f'<rect x="86" y="29" width="48" height="26" rx="6" fill="{ACCT}" stroke="{ACC}" stroke-width="1.2"/>'
            f'<rect x="92" y="37" width="26" height="5" rx="2.5" fill="{ACC}"/>'
            f'<rect x="86" y="61" width="48" height="16" rx="5" fill="{BG}"/>'
            f'<rect x="86" y="81" width="48" height="16" rx="5" fill="{C1T}"/>'
            f'<rect x="98" y="103" width="24" height="3" rx="1.5" fill="{MUTED}" opacity="0.5"/>'
        ),
    },
    {
        "name": "Window mockup",
        "zh": "桌面应用窗框",
        "cat": "Mockup",
        "cls": ".mockup-window",
        "desc": "带标题栏圆点的桌面工作台窗框，承载双栏画布与检视面板。",
        "snippet": '<div class="mockup-window border"><div class="grid place-content-center h-40">Canvas</div></div>',
        "svg": _svg(
            f'<rect x="18" y="14" width="184" height="96" rx="10" {CARD}/>'
            f'<line x1="18" y1="34" x2="202" y2="34" stroke="{RULE}"/>'
            f'<circle cx="32" cy="24" r="3" fill="{C3}"/><circle cx="42" cy="24" r="3" fill="{C2}"/><circle cx="52" cy="24" r="3" fill="{C5}"/>'
            f'<line x1="68" y1="34" x2="68" y2="110" stroke="{RULE}"/>'
            f'<rect x="28" y="44" width="30" height="6" rx="3" fill="{ACC}"/>'
            f'<rect x="28" y="56" width="24" height="5" rx="2.5" fill="{MUTED}" opacity="0.5"/>'
            f'<rect x="28" y="67" width="28" height="5" rx="2.5" fill="{MUTED}" opacity="0.4"/>'
            f'<rect x="82" y="46" width="106" height="50" rx="8" fill="{BG}" stroke="{RULE}"/>'
            f'<rect x="108" y="59" width="54" height="24" rx="6" fill="{ACCT}" stroke="{ACC}" stroke-width="1.3"/>'
            f'<text x="135" y="74" text-anchor="middle" fill="{ACC}" font-size="9" font-weight="700" font-family="var(--font-mono)">CANVAS</text>'
        ),
    },
]


def validate_catalog() -> dict[str, int]:
    counts: dict[str, int] = {}
    seen_names: set[str] = set()
    seen_ids: set[str] = set()
    for item in DAISY_68_ITEMS:
        for field in ("name", "zh", "cat", "cls", "desc", "snippet", "svg"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"Missing component field: {field}")
        name = item["name"]
        if name in seen_names:
            raise ValueError(f"Duplicate name: {name}")
        seen_names.add(name)
        counts[item["cat"]] = counts.get(item["cat"], 0) + 1
        try:
            root = ET.fromstring(item["svg"])
        except ET.ParseError as exc:
            raise ValueError(f"Invalid SVG in {name}: {exc}") from exc
        if (root.tag != "svg" or root.get("viewBox") != "0 0 220 124"
                or root.get("aria-hidden") != "true" or len(root) == 0):
            raise ValueError(f"Invalid preview root in {name}")
        ids = set()
        for node in root.iter():
            if "data-type" in node.attrib:
                raise ValueError(f"Forbidden data-type in {name}")
            if "id" in node.attrib:
                ident = node.attrib["id"]
                if not ident or ident in seen_ids:
                    raise ValueError(f"Empty or duplicate SVG id {ident!r} in {name}")
                seen_ids.add(ident)
                ids.add(ident)
        for ref in re.findall(r"""url\(\s*['"]?#([^'")\s]+)""", item["svg"]):
            if ref not in ids:
                raise ValueError(f"Unresolved #{ref} in {name}")
    expected = {
        "Actions": 6,
        "Data Display": 19,
        "Navigation": 9,
        "Feedback": 7,
        "Data Input": 15,
        "Layout": 8,
        "Mockup": 4,
    }
    if counts != expected:
        raise ValueError(f"Category mismatch: {counts} vs {expected}")
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate DaisyUI preview metadata and SVGs")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        counts = validate_catalog()
        report = {"status": "OK", "categories": counts, "components": sum(counts.values())}
    except ValueError as exc:
        report = {"status": "FAIL", "error": str(exc)}
    if args.json:
        print(json.dumps(report))
    elif "error" in report:
        print(report["error"])
    else:
        print(f"OK DaisyUI catalog: {report['components']} components in {len(counts)} categories")
    return int(report["status"] != "OK")


if __name__ == "__main__":
    raise SystemExit(main())
