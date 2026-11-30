#!/usr/bin/env python3
"""Generate adaptive Light & Dark iOS Glassmorphism static SVGs for npcmaul."""

from __future__ import annotations

from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from glass_theme import (
    FONT_MONO,
    FONT_SANS,
    THEMES,
    card_backdrop,
    card_header,
    glass_defs,
    write_and_validate,
)

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    p = f"hero-{mode}"
    w, h = 880, 244

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="npcmaul - AI Solution Architect and Leverage Strategist">
  <title>npcmaul - AI Solution Architect &amp; Leverage Strategist</title>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.45; transform: scale(0.86); }}
    }}
    @keyframes drift {{
      0% {{ transform: translate(0px, 0px); }}
      100% {{ transform: translate(14px, -10px); }}
    }}
    @keyframes slowspin {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    .dot-pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 3.2s ease-in-out infinite; }}
    .orb-drift {{ animation: drift 14s ease-in-out infinite alternate; }}
    .emblem-spin {{ transform-box: fill-box; transform-origin: center; animation: slowspin 52s linear infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .dot-pulse, .orb-drift, .emblem-spin {{ animation: none; }}
    }}
  </style>
{glass_defs(p, t, blur_std=48)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}

  <g transform="translate(46, 36)">
    <rect x="0" y="0" width="218" height="28" rx="14" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="1"/>
    <circle cx="16" cy="14" r="4.2" fill="{t['live']}" class="dot-pulse"/>
    <text x="29" y="18.2" class="sans" font-size="11.5" font-weight="600" letter-spacing="0.2" fill="{t['ink_secondary']}">Building Autonomous Systems</text>
  </g>

  <g transform="translate(656, 36)">
    <rect x="0" y="0" width="178" height="28" rx="14" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="1"/>
    <text x="89" y="18.2" text-anchor="middle" class="mono" font-size="11" font-weight="500" fill="{t['ink_muted']}">Trillionz · Indonesia</text>
  </g>

  <text x="46" y="114" class="sans" font-size="38" font-weight="700" letter-spacing="-1.1" fill="{t['ink_primary']}">npcmaul</text>

  <g transform="translate(216, 89)">
    <rect x="0" y="0" width="136" height="24" rx="12" fill="{t['accent_soft']}" fill-opacity="{t['accent_soft_op']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1"/>
    <text x="68" y="15.8" text-anchor="middle" class="mono" font-size="11" font-weight="500" fill="{t['accent']}">maulanabdulaziz</text>
  </g>

  <text x="46" y="148" class="sans" font-size="16.5" font-weight="600" letter-spacing="-0.2" fill="{t['accent']}">AI Solution Architect &amp; Leverage Strategist</text>
  <text x="46" y="176" class="sans" font-size="14.5" font-weight="400" fill="{t['ink_secondary']}">Building autonomous systems that scale human capability.</text>

  <g transform="translate(46, 194)">
    <rect x="0" y="0" width="118" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="59" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">Agentic Systems</text>

    <rect x="128" y="0" width="122" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="189" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">AI Architecture</text>

    <rect x="260" y="0" width="128" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="324" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">Leverage Tooling</text>
  </g>

  <g transform="translate(756, 140)">
    <circle cx="0" cy="0" r="54" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1"/>
    <circle cx="0" cy="0" r="39" stroke="{t['accent']}" stroke-opacity="{t['ring_dash_op']}" stroke-width="1" stroke-dasharray="5 6" class="emblem-spin"/>
    <rect x="-22" y="-22" width="44" height="44" rx="14" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="1"/>
    <path d="M0 -10 L11 -4 L0 2 L-11 -4 Z" stroke="{t['accent']}" stroke-width="1.6" stroke-linejoin="round" fill="{t['accent']}" fill-opacity="0.16"/>
    <path d="M-11 2 L0 8 L11 2" stroke="{t['ink_secondary']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M-11 7 L0 13 L11 7" stroke="{t['ink_muted']}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>
"""


def build_orbital(mode: str) -> str:
    t = THEMES[mode]
    p = f"orb-{mode}"
    w, h = 880, 356
    cx, cy = 440, 192

    nodes = [
        (206, 118, 224, "thesis-companion", "Autonomous Research Agent", t["live"]),
        (674, 118, 224, "dotfiles", "Nix · Omarchy Workstation", t["accent"]),
        (178, 266, 232, "AI_Powered_Resume_App", "AI Career Utility · JS", t["accent"]),
        (702, 266, 232, "Agentic Workflows", "System Design · Trillionz", t["live"]),
        (440, 304, 212, "LeetCode & Craft", "Algorithms · Problem Solving", t["ink_muted"]),
    ]

    connectors_svg = []
    nodes_svg = []
    for nx, ny, nw, title, sub, dot in nodes:
        nh = 50
        x0 = nx - nw / 2
        y0 = ny - nh / 2
        connectors_svg.append(
            f'  <line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" '
            f'stroke="{t["ring_stroke"]}" stroke-opacity="{t["connector_op"]}" '
            f'stroke-width="1" stroke-dasharray="3 4"/>'
        )
        nodes_svg.append(f"""  <g transform="translate({x0:.1f}, {y0:.1f})">
    <rect x="0" y="0" width="{nw}" height="{nh}" rx="15" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="1"/>
    <circle cx="17" cy="19" r="3.8" fill="{dot}"/>
    <text x="29" y="22.5" class="sans" font-size="12.5" font-weight="600" fill="{t['ink_primary']}">{escape(title)}</text>
    <text x="29" y="38.5" class="sans" font-size="10.5" font-weight="400" fill="{t['ink_muted']}">{escape(sub)}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="Glass Orbital Telemetry - Active Ecosystem Map">
  <title>Glass Orbital Telemetry - npcmaul Active Ecosystem Map</title>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes orbitspin {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes orbitrev {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes breathe {{
      0%, 100% {{ opacity: 0.95; }}
      50% {{ opacity: 0.55; }}
    }}
    .ring-cw {{ transform-box: fill-box; transform-origin: center; animation: orbitspin 72s linear infinite; }}
    .ring-ccw {{ transform-box: fill-box; transform-origin: center; animation: orbitrev 96s linear infinite; }}
    .core-glow {{ animation: breathe 5s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .ring-cw, .ring-ccw, .core-glow {{ animation: none; }}
    }}
  </style>
{glass_defs(p, t, blur_std=52)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "ORBITAL TELEMETRY", "Active system & repository constellation", "Click to browse repos ↗", w=w)}

  <ellipse cx="{cx}" cy="{cy}" rx="126" ry="64" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1"/>
  <ellipse cx="{cx}" cy="{cy}" rx="236" ry="104" stroke="{t['accent']}" stroke-opacity="{t['ring_dash_op']}" stroke-width="1" stroke-dasharray="4 7" class="ring-cw"/>
  <ellipse cx="{cx}" cy="{cy}" rx="344" ry="126" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1" stroke-dasharray="2 8" class="ring-ccw"/>

{chr(10).join(connectors_svg)}

  <g transform="translate({cx}, {cy})">
    <circle cx="0" cy="0" r="54" fill="{t['accent']}" fill-opacity="0.08" class="core-glow"/>
    <circle cx="0" cy="0" r="44" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['accent']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1.2"/>
    <text x="0" y="-2" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="{t['ink_primary']}">@npcmaul</text>
    <text x="0" y="14" text-anchor="middle" class="mono" font-size="9.2" fill="{t['accent']}">SYSTEM CORE</text>
  </g>

{chr(10).join(nodes_svg)}
</svg>
"""


def build_featured_card(
    mode: str,
    slug: str,
    title: str,
    desc: str,
    tag: str,
    icon_paths: str,
) -> str:
    t = THEMES[mode]
    p = f"card-{slug}-{mode}"
    w, h = 430, 146

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)} - {escape(desc)}">
  <title>{escape(title)}</title>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
{glass_defs(p, t, blur_std=36)}
{card_backdrop(p, t, w, h, pad_x=8, pad_y=8, rx=20)}

  <g transform="translate(28, 28)">
    <rect x="0" y="0" width="38" height="38" rx="11" fill="{t['icon_bg']}" fill-opacity="{t['icon_bg_op']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1"/>
    <g transform="translate(19, 19)" stroke="{t['icon_stroke']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none">
      {icon_paths}
    </g>
  </g>

  <text x="394" y="43" text-anchor="end" class="sans" font-size="14" font-weight="600" fill="{t['ink_muted']}">↗</text>

  <text x="78" y="45" class="sans" font-size="15.5" font-weight="650" letter-spacing="-0.2" fill="{t['ink_primary']}">{escape(title)}</text>
  <text x="78" y="64" class="mono" font-size="10.5" fill="{t['accent']}">{escape(tag)}</text>

  <text x="28" y="99" class="sans" font-size="12.5" fill="{t['ink_secondary']}">{escape(desc)}</text>

  <line x1="28" y1="116" x2="402" y2="116" stroke="{t['ring_stroke']}" stroke-opacity="0.14" stroke-width="1"/>
  <text x="28" y="130" class="mono" font-size="10" fill="{t['ink_muted']}">github.com/npcmaul</text>
</svg>
"""


def build_dock_pill(mode: str, slug: str, label: str, width: int = 166) -> str:
    t = THEMES[mode]
    p = f"dock-{slug}-{mode}"
    h = 40
    px, py = 4, 4
    cw, ch = width - px * 2, h - py * 2
    rx = 16
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" fill="none" role="img" aria-label="{escape(label)}">
  <title>{escape(label)}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }}</style>
{glass_defs(p, t, blur_std=20)}
  <rect x="{px}" y="{py}" width="{cw}" height="{ch}" rx="{rx}" fill="{t['base_tint']}" fill-opacity="{t['base_tint_op']}"/>
  <rect x="{px}" y="{py}" width="{cw}" height="{ch}" rx="{rx}" fill="url(#{p}-surface)" stroke="url(#{p}-border)" stroke-width="1"/>
  <text x="{width / 2:.1f}" y="24.2" text-anchor="middle" class="sans" font-size="12.5" font-weight="600" fill="{t['ink_primary']}">{escape(label)}</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    featured_specs = [
        (
            "thesis",
            "thesis-companion",
            "Autonomous, evidence-grounded research library agent.",
            "AI Agent · Research",
            '<circle cx="0" cy="-2" r="6"/><path d="M-9 9 C-6 5 6 5 9 9"/><path d="M0 -8 L0 -11"/>',
        ),
        (
            "dotfiles",
            "dotfiles",
            "Declarative Omarchy setup with Nix & Home Manager.",
            "Nix · Systems · Python",
            '<rect x="-8" y="-7" width="16" height="14" rx="3"/><path d="M-4 -1 L-1 2 L-4 5"/><path d="M1 5 L5 5"/>',
        ),
        (
            "resume",
            "AI_Powered_Resume_App",
            "AI-assisted resume authoring & career workflow tool.",
            "JavaScript · AI Tooling",
            '<rect x="-7" y="-9" width="14" height="18" rx="2.5"/><path d="M-4 -3 L4 -3"/><path d="M-4 1 L4 1"/><path d="M-4 5 L1 5"/>',
        ),
        (
            "explore",
            "All Repositories & Lab",
            "Browse public builds, experiments, and agent tooling.",
            "Active Lab · Public Builds",
            '<circle cx="-5" cy="-5" r="3"/><circle cx="5" cy="-5" r="3"/><circle cx="0" cy="6" r="3"/><path d="M-3 -3 L0 3 L3 -3"/>',
        ),
    ]

    dock_specs = [
        ("github", "GitHub Profile", 156),
        ("repos", "Repositories", 148),
        ("thesis", "Thesis Companion", 172),
    ]

    for mode in ("light", "dark"):
        write_and_validate(ASSETS / f"hero-{mode}.svg", build_hero(mode))
        write_and_validate(ASSETS / f"orbital-{mode}.svg", build_orbital(mode))
        for slug, title, desc, tag, icon in featured_specs:
            write_and_validate(
                ASSETS / f"card-{slug}-{mode}.svg",
                build_featured_card(mode, slug, title, desc, tag, icon),
            )
        for slug, label, width in dock_specs:
            write_and_validate(
                ASSETS / f"dock-{slug}-{mode}.svg",
                build_dock_pill(mode, slug, label, width),
            )

    print("Generated and XML-validated all static iOS Glassmorphism SVGs.")


if __name__ == "__main__":
    main()
