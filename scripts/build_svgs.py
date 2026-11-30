#!/usr/bin/env python3
"""Generate adaptive Light & Dark iOS Glassmorphism SVGs for npcmaul GitHub Profile."""

from __future__ import annotations

from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
METRICS_DIR = ASSETS / "metrics"

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', "
    "'Inter', 'Segoe UI', system-ui, sans-serif"
)
FONT_MONO = (
    "'SF Mono', ui-monospace, 'JetBrains Mono', 'Fira Code', Menlo, monospace"
)

THEMES = {
    "light": {
        "surface_top": "#FFFFFF",
        "surface_top_op": "0.82",
        "surface_bot": "#F1F5F9",
        "surface_bot_op": "0.66",
        "base_tint": "#F8FAFC",
        "base_tint_op": "0.52",
        "border_top": "#CBD5E1",
        "border_top_op": "0.68",
        "border_bot": "#94A3B8",
        "border_bot_op": "0.42",
        "sheen": "#FFFFFF",
        "sheen_op": "0.85",
        "shadow_color": "#0F172A",
        "shadow_op": "0.08",
        "orb1": "#38BDF8",
        "orb1_op": "0.22",
        "orb2": "#818CF8",
        "orb2_op": "0.18",
        "orb3": "#2DD4BF",
        "orb3_op": "0.14",
        "ink_primary": "#0F172A",
        "ink_secondary": "#475569",
        "ink_muted": "#64748B",
        "accent": "#007AFF",
        "accent_soft": "#007AFF",
        "accent_soft_op": "0.10",
        "accent_border": "#007AFF",
        "accent_border_op": "0.22",
        "live": "#10B981",
        "pill_bg": "#FFFFFF",
        "pill_bg_op": "0.76",
        "pill_border": "#CBD5E1",
        "pill_border_op": "0.65",
        "ring_stroke": "#64748B",
        "ring_op": "0.20",
        "ring_dash_op": "0.34",
        "connector_op": "0.24",
        "node_bg": "#FFFFFF",
        "node_bg_op": "0.86",
        "node_border": "#CBD5E1",
        "node_border_op": "0.78",
        "icon_bg": "#007AFF",
        "icon_bg_op": "0.10",
        "icon_stroke": "#007AFF",
    },
    "dark": {
        "surface_top": "#FFFFFF",
        "surface_top_op": "0.10",
        "surface_bot": "#FFFFFF",
        "surface_bot_op": "0.035",
        "base_tint": "#0F172A",
        "base_tint_op": "0.46",
        "border_top": "#FFFFFF",
        "border_top_op": "0.28",
        "border_bot": "#FFFFFF",
        "border_bot_op": "0.06",
        "sheen": "#FFFFFF",
        "sheen_op": "0.24",
        "shadow_color": "#000000",
        "shadow_op": "0.38",
        "orb1": "#38BDF8",
        "orb1_op": "0.22",
        "orb2": "#6366F1",
        "orb2_op": "0.20",
        "orb3": "#2DD4BF",
        "orb3_op": "0.14",
        "ink_primary": "#F8FAFC",
        "ink_secondary": "#CBD5E1",
        "ink_muted": "#94A3B8",
        "accent": "#38BDF8",
        "accent_soft": "#38BDF8",
        "accent_soft_op": "0.14",
        "accent_border": "#38BDF8",
        "accent_border_op": "0.28",
        "live": "#34D399",
        "pill_bg": "#FFFFFF",
        "pill_bg_op": "0.08",
        "pill_border": "#FFFFFF",
        "pill_border_op": "0.18",
        "ring_stroke": "#94A3B8",
        "ring_op": "0.20",
        "ring_dash_op": "0.38",
        "connector_op": "0.26",
        "node_bg": "#0F172A",
        "node_bg_op": "0.74",
        "node_border": "#FFFFFF",
        "node_border_op": "0.20",
        "icon_bg": "#38BDF8",
        "icon_bg_op": "0.14",
        "icon_stroke": "#38BDF8",
    },
}


def glass_defs(prefix: str, t: dict[str, str], blur_std: int = 44) -> str:
    return f"""
  <defs>
    <linearGradient id="{prefix}-surface" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['surface_top']}" stop-opacity="{t['surface_top_op']}"/>
      <stop offset="100%" stop-color="{t['surface_bot']}" stop-opacity="{t['surface_bot_op']}"/>
    </linearGradient>
    <linearGradient id="{prefix}-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['border_top']}" stop-opacity="{t['border_top_op']}"/>
      <stop offset="55%" stop-color="{t['border_bot']}" stop-opacity="{t['border_bot_op']}"/>
      <stop offset="100%" stop-color="{t['border_top']}" stop-opacity="{t['border_bot_op']}"/>
    </linearGradient>
    <linearGradient id="{prefix}-sheen" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['sheen']}" stop-opacity="0"/>
      <stop offset="35%" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
      <stop offset="65%" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
      <stop offset="100%" stop-color="{t['sheen']}" stop-opacity="0"/>
    </linearGradient>
    <filter id="{prefix}-blur" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="{blur_std}"/>
    </filter>
    <filter id="{prefix}-shadow" x="-8%" y="-12%" width="116%" height="132%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="{t['shadow_color']}" flood-opacity="{t['shadow_op']}"/>
    </filter>
  </defs>
"""


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    p = f"hero-{mode}"
    w, h = 880, 244
    pad_x, pad_y = 14, 12
    cw, ch = w - pad_x * 2, h - pad_y * 2
    rx = 24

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
  <clipPath id="{p}-clip">
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}"/>
  </clipPath>

  <!-- Outer subtle elevation -->
  <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="{t['base_tint']}" fill-opacity="{t['base_tint_op']}" filter="url(#{p}-shadow)"/>

  <!-- Ambient glass refraction orbs clipped inside card -->
  <g clip-path="url(#{p}-clip)">
    <g class="orb-drift">
      <circle cx="155" cy="48" r="130" fill="{t['orb1']}" fill-opacity="{t['orb1_op']}" filter="url(#{p}-blur)"/>
      <circle cx="725" cy="186" r="145" fill="{t['orb2']}" fill-opacity="{t['orb2_op']}" filter="url(#{p}-blur)"/>
      <circle cx="520" cy="30" r="105" fill="{t['orb3']}" fill-opacity="{t['orb3_op']}" filter="url(#{p}-blur)"/>
    </g>
    <!-- Frosted glass surface -->
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="url(#{p}-surface)"/>
    <!-- Top specular glass reflection -->
    <line x1="{pad_x + 28}" y1="{pad_y + 1}" x2="{pad_x + cw - 28}" y2="{pad_y + 1}" stroke="url(#{p}-sheen)" stroke-width="1.2"/>
  </g>

  <!-- Specular hairline border -->
  <rect x="{pad_x + 0.5}" y="{pad_y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="{rx}" stroke="url(#{p}-border)" stroke-width="1"/>

  <!-- Top Row: iOS Status Pill & Location Pill -->
  <g transform="translate(46, 36)">
    <rect x="0" y="0" width="218" height="28" rx="14" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="1"/>
    <circle cx="16" cy="14" r="4.2" fill="{t['live']}" class="dot-pulse"/>
    <text x="29" y="18.2" class="sans" font-size="11.5" font-weight="600" letter-spacing="0.2" fill="{t['ink_secondary']}">Building Autonomous Systems</text>
  </g>

  <g transform="translate(656, 36)">
    <rect x="0" y="0" width="178" height="28" rx="14" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="1"/>
    <text x="89" y="18.2" text-anchor="middle" class="mono" font-size="11" font-weight="500" fill="{t['ink_muted']}">Trillionz · Indonesia</text>
  </g>

  <!-- Identity & Positioning (Option 3) -->
  <text x="46" y="114" class="sans" font-size="38" font-weight="700" letter-spacing="-1.1" fill="{t['ink_primary']}">npcmaul</text>

  <g transform="translate(216, 89)">
    <rect x="0" y="0" width="136" height="24" rx="12" fill="{t['accent_soft']}" fill-opacity="{t['accent_soft_op']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1"/>
    <text x="68" y="15.8" text-anchor="middle" class="mono" font-size="11" font-weight="500" fill="{t['accent']}">maulanabdulaziz</text>
  </g>

  <text x="46" y="148" class="sans" font-size="16.5" font-weight="600" letter-spacing="-0.2" fill="{t['accent']}">AI Solution Architect &amp; Leverage Strategist</text>
  <text x="46" y="176" class="sans" font-size="14.5" font-weight="400" fill="{t['ink_secondary']}">Building autonomous systems that scale human capability.</text>

  <!-- Subtle Focus Chips -->
  <g transform="translate(46, 194)">
    <rect x="0" y="0" width="118" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="59" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">Agentic Systems</text>

    <rect x="128" y="0" width="122" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="189" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">AI Architecture</text>

    <rect x="260" y="0" width="128" height="22" rx="11" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <text x="324" y="14.5" text-anchor="middle" class="mono" font-size="10.2" fill="{t['ink_muted']}">Leverage Tooling</text>
  </g>

  <!-- Right-side Architectural Glass Emblem -->
  <g transform="translate(756, 140)">
    <circle cx="0" cy="0" r="54" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1"/>
    <circle cx="0" cy="0" r="39" stroke="{t['accent']}" stroke-opacity="{t['ring_dash_op']}" stroke-width="1" stroke-dasharray="5 6" class="emblem-spin"/>
    <rect x="-22" y="-22" width="44" height="44" rx="14" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="1"/>
    <!-- Minimal layered architecture glyph -->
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
    pad_x, pad_y = 14, 12
    cw, ch = w - pad_x * 2, h - pad_y * 2
    rx = 24
    cx, cy = 440, 192

    # 5 balanced glass pill nodes placed cleanly around the central hub
    # (x_center, y_center, width, title, subtitle, dot_color)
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
  <clipPath id="{p}-clip">
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}"/>
  </clipPath>

  <!-- Elevated base -->
  <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="{t['base_tint']}" fill-opacity="{t['base_tint_op']}" filter="url(#{p}-shadow)"/>

  <!-- Ambient glass refraction -->
  <g clip-path="url(#{p}-clip)">
    <circle cx="{cx}" cy="{cy}" r="155" fill="{t['orb1']}" fill-opacity="{t['orb1_op']}" filter="url(#{p}-blur)"/>
    <circle cx="195" cy="105" r="115" fill="{t['orb2']}" fill-opacity="{t['orb2_op']}" filter="url(#{p}-blur)"/>
    <circle cx="690" cy="275" r="120" fill="{t['orb3']}" fill-opacity="{t['orb3_op']}" filter="url(#{p}-blur)"/>
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="url(#{p}-surface)"/>
    <line x1="{pad_x + 28}" y1="{pad_y + 1}" x2="{pad_x + cw - 28}" y2="{pad_y + 1}" stroke="url(#{p}-sheen)" stroke-width="1.2"/>
  </g>

  <!-- Specular border -->
  <rect x="{pad_x + 0.5}" y="{pad_y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="{rx}" stroke="url(#{p}-border)" stroke-width="1"/>

  <!-- Panel Header -->
  <text x="42" y="42" class="mono" font-size="11" font-weight="600" letter-spacing="1.4" fill="{t['accent']}">ORBITAL TELEMETRY</text>
  <text x="42" y="59" class="sans" font-size="12" fill="{t['ink_muted']}">Active system &amp; repository constellation</text>

  <g transform="translate(658, 28)">
    <rect x="0" y="0" width="180" height="24" rx="12" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <circle cx="14" cy="12" r="3" fill="{t['live']}"/>
    <text x="24" y="15.5" class="mono" font-size="10.2" fill="{t['ink_muted']}">Click to browse repos ↗</text>
  </g>

  <!-- Concentric Hairline Orbits -->
  <ellipse cx="{cx}" cy="{cy}" rx="126" ry="64" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1"/>
  <ellipse cx="{cx}" cy="{cy}" rx="236" ry="104" stroke="{t['accent']}" stroke-opacity="{t['ring_dash_op']}" stroke-width="1" stroke-dasharray="4 7" class="ring-cw"/>
  <ellipse cx="{cx}" cy="{cy}" rx="344" ry="126" stroke="{t['ring_stroke']}" stroke-opacity="{t['ring_op']}" stroke-width="1" stroke-dasharray="2 8" class="ring-ccw"/>

  <!-- Subtle Radial Connectors -->
{chr(10).join(connectors_svg)}

  <!-- Center Hub -->
  <g transform="translate({cx}, {cy})">
    <circle cx="0" cy="0" r="54" fill="{t['accent']}" fill-opacity="0.08" class="core-glow"/>
    <circle cx="0" cy="0" r="44" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['accent']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1.2"/>
    <text x="0" y="-2" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="{t['ink_primary']}">@npcmaul</text>
    <text x="0" y="14" text-anchor="middle" class="mono" font-size="9.2" fill="{t['accent']}">SYSTEM CORE</text>
  </g>

  <!-- Orbital Glass Nodes -->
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
    pad_x, pad_y = 8, 8
    cw, ch = w - pad_x * 2, h - pad_y * 2
    rx = 20

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)} - {escape(desc)}">
  <title>{escape(title)}</title>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  {glass_defs(p, t, blur_std=36)}
  <clipPath id="{p}-clip">
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}"/>
  </clipPath>

  <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="{t['base_tint']}" fill-opacity="{t['base_tint_op']}" filter="url(#{p}-shadow)"/>

  <g clip-path="url(#{p}-clip)">
    <circle cx="64" cy="24" r="76" fill="{t['orb1']}" fill-opacity="{t['orb1_op']}" filter="url(#{p}-blur)"/>
    <circle cx="380" cy="130" r="80" fill="{t['orb2']}" fill-opacity="{t['orb2_op']}" filter="url(#{p}-blur)"/>
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="url(#{p}-surface)"/>
    <line x1="{pad_x + 22}" y1="{pad_y + 1}" x2="{pad_x + cw - 22}" y2="{pad_y + 1}" stroke="url(#{p}-sheen)" stroke-width="1.1"/>
  </g>

  <rect x="{pad_x + 0.5}" y="{pad_y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="{rx}" stroke="url(#{p}-border)" stroke-width="1"/>

  <!-- iOS Squircle Icon -->
  <g transform="translate(28, 28)">
    <rect x="0" y="0" width="38" height="38" rx="11" fill="{t['icon_bg']}" fill-opacity="{t['icon_bg_op']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_op']}" stroke-width="1"/>
    <g transform="translate(19, 19)" stroke="{t['icon_stroke']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none">
      {icon_paths}
    </g>
  </g>

  <!-- Click indicator arrow -->
  <text x="394" y="43" text-anchor="end" class="sans" font-size="14" font-weight="600" fill="{t['ink_muted']}">↗</text>

  <!-- Title & Description -->
  <text x="78" y="45" class="sans" font-size="15.5" font-weight="650" letter-spacing="-0.2" fill="{t['ink_primary']}">{escape(title)}</text>
  <text x="78" y="64" class="mono" font-size="10.5" fill="{t['accent']}">{escape(tag)}</text>

  <text x="28" y="99" class="sans" font-size="12.5" fill="{t['ink_secondary']}">{escape(desc)}</text>

  <!-- Bottom subtle hairline pill -->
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


def build_metric_placeholder(slug: str, title: str, detail: str) -> str:
    """Neutral translucent glass placeholder overwritten by lowlighter/metrics workflow."""
    w, h = 760, 94
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)}">
  <title>{escape(title)}</title>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="18" fill="#64748B" fill-opacity="0.08" stroke="#94A3B8" stroke-opacity="0.28" stroke-width="1"/>
  <circle cx="32" cy="36" r="4.2" fill="#38BDF8"/>
  <text x="46" y="40.5" class="sans" font-size="14" font-weight="600" fill="#64748B">{escape(title)}</text>
  <text x="46" y="64" class="mono" font-size="11.5" fill="#94A3B8">{escape(detail)}</text>
</svg>
"""


def write_and_validate(path: Path, svg: str) -> None:
    # Validate XML strictly before writing
    ET.fromstring(svg)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    METRICS_DIR.mkdir(parents=True, exist_ok=True)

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
            "9 Public Repos · Active",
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

    placeholders = [
        (
            "calendar.svg",
            "Full-Year Contribution Calendar",
            "Auto-synced daily via GitHub Actions (lowlighter/metrics).",
        ),
        (
            "languages-indepth.svg",
            "In-Depth Languages Analysis",
            "Auto-synced daily via GitHub Actions (languages indepth plugin).",
        ),
        (
            "habits.svg",
            "Coding Habits & Activity Charts",
            "Auto-synced daily via GitHub Actions (habits facts + charts).",
        ),
        (
            "recent-activity.svg",
            "Recent Engineering Activity",
            "Auto-synced daily via GitHub Actions (activity timeline).",
        ),
        (
            "leetcode.svg",
            "LeetCode Problem Solving Telemetry",
            "Set repo variable LEETCODE_USER in Settings -> Variables to activate.",
        ),
        (
            "wakatime.svg",
            "WakaTime Coding Telemetry",
            "Set repo secret WAKATIME_API_KEY in Settings -> Secrets to activate.",
        ),
    ]
    for filename, title, detail in placeholders:
        target = METRICS_DIR / filename
        if not target.exists():
            write_and_validate(target, build_metric_placeholder(filename, title, detail))

    print("Generated and XML-validated all iOS Glassmorphism SVGs successfully.")


if __name__ == "__main__":
    main()
