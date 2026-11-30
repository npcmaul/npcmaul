#!/usr/bin/env python3
"""Shared iOS Glassmorphism Light/Dark theme tokens and SVG helpers."""

from __future__ import annotations

from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', "
    "'Inter', 'Segoe UI', system-ui, sans-serif"
)
FONT_MONO = (
    "'SF Mono', ui-monospace, 'JetBrains Mono', 'Fira Code', Menlo, monospace"
)

THEMES: dict[str, dict[str, str]] = {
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
        "orb1_op": "0.20",
        "orb2": "#818CF8",
        "orb2_op": "0.16",
        "orb3": "#2DD4BF",
        "orb3_op": "0.13",
        "ink_primary": "#0F172A",
        "ink_secondary": "#475569",
        "ink_muted": "#64748B",
        "accent": "#007AFF",
        "accent_soft": "#007AFF",
        "accent_soft_op": "0.10",
        "accent_border": "#007AFF",
        "accent_border_op": "0.22",
        "live": "#10B981",
        "warn": "#F59E0B",
        "purple": "#6366F1",
        "pill_bg": "#FFFFFF",
        "pill_bg_op": "0.78",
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
        "track_bg": "#E2E8F0",
        "track_op": "0.75",
        "cal_0": "#E2E8F0",
        "cal_1": "#93C5FD",
        "cal_2": "#38BDF8",
        "cal_3": "#0284C7",
        "cal_4": "#1D4ED8",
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
        "warn": "#FBBF24",
        "purple": "#818CF8",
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
        "track_bg": "#334155",
        "track_op": "0.55",
        "cal_0": "#1E293B",
        "cal_1": "#0C4A6E",
        "cal_2": "#0284C7",
        "cal_3": "#38BDF8",
        "cal_4": "#7DD3FC",
    },
}


def glass_defs(prefix: str, t: dict[str, str], blur_std: int = 44) -> str:
    """Return SVG gradient and filter definitions for an iOS glass surface."""
    return f"""  <defs>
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
  </defs>"""


def card_backdrop(
    prefix: str,
    t: dict[str, str],
    w: int,
    h: int,
    pad_x: int = 14,
    pad_y: int = 12,
    rx: int = 24,
) -> str:
    """Render shared clipped frosted glass container with ambient orbs and specular border."""
    cw, ch = w - pad_x * 2, h - pad_y * 2
    return f"""  <clipPath id="{prefix}-clip">
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}"/>
  </clipPath>
  <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="{t['base_tint']}" fill-opacity="{t['base_tint_op']}" filter="url(#{prefix}-shadow)"/>
  <g clip-path="url(#{prefix}-clip)">
    <circle cx="{int(w * 0.18)}" cy="{int(h * 0.22)}" r="{int(min(w, h) * 0.45)}" fill="{t['orb1']}" fill-opacity="{t['orb1_op']}" filter="url(#{prefix}-blur)"/>
    <circle cx="{int(w * 0.82)}" cy="{int(h * 0.78)}" r="{int(min(w, h) * 0.48)}" fill="{t['orb2']}" fill-opacity="{t['orb2_op']}" filter="url(#{prefix}-blur)"/>
    <circle cx="{int(w * 0.56)}" cy="{int(h * 0.14)}" r="{int(min(w, h) * 0.34)}" fill="{t['orb3']}" fill-opacity="{t['orb3_op']}" filter="url(#{prefix}-blur)"/>
    <rect x="{pad_x}" y="{pad_y}" width="{cw}" height="{ch}" rx="{rx}" fill="url(#{prefix}-surface)"/>
    <line x1="{pad_x + 28}" y1="{pad_y + 1}" x2="{pad_x + cw - 28}" y2="{pad_y + 1}" stroke="url(#{prefix}-sheen)" stroke-width="1.2"/>
  </g>
  <rect x="{pad_x + 0.5}" y="{pad_y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="{rx}" stroke="url(#{prefix}-border)" stroke-width="1"/>"""


def card_header(
    t: dict[str, str],
    kicker: str,
    subtitle: str,
    pill_text: str,
    w: int = 880,
    dot_color: str | None = None,
) -> str:
    """Render consistent left kicker/subtitle and right status pill."""
    pill_w = max(136, len(pill_text) * 7 + 34)
    pill_x = w - 42 - pill_w
    dot = dot_color or t["live"]
    return f"""  <text x="42" y="42" class="mono" font-size="11" font-weight="600" letter-spacing="1.4" fill="{t['accent']}">{escape(kicker)}</text>
  <text x="42" y="60" class="sans" font-size="12.5" fill="{t['ink_muted']}">{escape(subtitle)}</text>
  <g transform="translate({pill_x}, 28)">
    <rect x="0" y="0" width="{pill_w}" height="24" rx="12" fill="{t['pill_bg']}" fill-opacity="{t['pill_bg_op']}" stroke="{t['pill_border']}" stroke-opacity="{t['pill_border_op']}" stroke-width="0.9"/>
    <circle cx="14" cy="12" r="3.2" fill="{dot}"/>
    <text x="24" y="15.5" class="mono" font-size="10.2" fill="{t['ink_muted']}">{escape(pill_text)}</text>
  </g>"""


def write_and_validate(path: Path, svg: str) -> None:
    """Validate XML well-formedness and write SVG to disk."""
    ET.fromstring(svg)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")
