#!/usr/bin/env python3
"""Generate full-width (900px) monospace header, larger typing tagline, 1-row-per-group stack icons, and 900x440 galaxy."""

from __future__ import annotations

from html import escape
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS_PATH = Path(__file__).resolve().parent / "icons_data.json"

FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Monaco, Consolas, monospace"


def build_header_title(mode: str) -> str:
    """Transparent monospace profile name + gray handle matching Cosmic Telemetry typography."""
    primary = "#1f2328" if mode == "light" else "#e6edf3"
    secondary = "#656d76" if mode == "light" else "#8b949e"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 76" width="900" height="76" fill="none" role="img" aria-label="npcmaul - maulanabdulaziz">
  <title>npcmaul - maulanabdulaziz</title>
  <text x="2" y="38" font-family="{FONT_MONO}" font-size="38" font-weight="700" letter-spacing="-0.6" fill="{primary}">npcmaul</text>
  <text x="3" y="63" font-family="{FONT_MONO}" font-size="15" font-weight="500" fill="{secondary}">maulanabdulaziz</text>
</svg>
"""


def build_typing_tagline() -> str:
    """Larger (17px) Bloomberg Terminal typing tagline on 900px canvas."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 38" width="900" height="38">
  <style>
    .tagline {{
      font-family: {FONT_MONO};
      font-size: 17px;
      font-weight: 600;
      fill: #FF9E00;
    }}
    .prompt {{
      font-family: {FONT_MONO};
      font-size: 17px;
      font-weight: 700;
      fill: #00D084;
    }}
    .cursor {{
      fill: #00D084;
      animation: blink 0.9s step-end infinite;
    }}
    @keyframes blink {{
      0%, 50% {{ opacity: 1; }}
      50.01%, 100% {{ opacity: 0; }}
    }}
  </style>

  <text x="2" y="25" class="prompt">&gt;_</text>

  <clipPath id="type-clip">
    <rect x="30" y="0" width="0" height="38">
      <animate attributeName="width"
        values="0;580;580;0;0;456;456;0;0;590;590;0"
        keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
        dur="13.5s" repeatCount="indefinite"/>
    </rect>
  </clipPath>

  <text x="30" y="25" class="tagline" clip-path="url(#type-clip)">
    Building autonomous systems that scale human capability.
    <animate attributeName="opacity" values="1;1;0;0;0;0;0;0;0;0;0;0" keyTimes="0;0.32;0.33;0.34;0.65;0.66;0.67;0.98;0.99;0.995;0.998;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="30" y="25" class="tagline" clip-path="url(#type-clip)" opacity="0">
    AI Solution Architect &amp; Leverage Strategist.
    <animate attributeName="opacity" values="0;0;1;1;0;0;0;0" keyTimes="0;0.33;0.34;0.66;0.67;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="30" y="25" class="tagline" clip-path="url(#type-clip)" opacity="0">
    Turning engineering complexity into compounding leverage.
    <animate attributeName="opacity" values="0;0;0;0;1;1;0;0" keyTimes="0;0.33;0.66;0.67;0.68;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <rect x="30" y="10" width="8" height="19" rx="1" class="cursor">
    <animate attributeName="x"
      values="30;612;612;30;30;488;488;30;30;622;622;30"
      keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
      dur="13.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def build_stack_icons(mode: str) -> str:
    """Transparent grouped tech stack logos across full 900px width (1 row per group)."""
    paths = json.loads(ICONS_PATH.read_text(encoding="utf-8"))
    label_color = "#656d76" if mode == "light" else "#8b949e"

    custom_marks: dict[str, str] = {
        "matplotlib": (
            '<circle cx="12" cy="12" r="9" fill="none" stroke="CURRENT" stroke-width="1.6"/>'
            '<circle cx="12" cy="12" r="4.5" fill="none" stroke="CURRENT" stroke-width="1.2" opacity="0.65"/>'
            '<path d="M12 12 L19 7 A9 9 0 0 1 20 15 Z" fill="CURRENT" opacity="0.85"/>'
            '<path d="M12 12 L6 18 A9 9 0 0 1 4 9 Z" fill="CURRENT" opacity="0.5"/>'
        ),
        "seaborn": (
            '<circle cx="7" cy="15" r="3.5" fill="CURRENT" opacity="0.45"/>'
            '<circle cx="12" cy="11" r="4.2" fill="CURRENT" opacity="0.72"/>'
            '<circle cx="17" cy="8" r="3" fill="CURRENT"/>'
        ),
        "zustand": (
            '<circle cx="7.5" cy="7.5" r="2.6" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<circle cx="16.5" cy="7.5" r="2.6" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<circle cx="12" cy="13.5" r="6" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<circle cx="10" cy="12.5" r="0.9" fill="CURRENT"/>'
            '<circle cx="14" cy="12.5" r="0.9" fill="CURRENT"/>'
            '<path d="M10.5 15.5 Q12 16.8 13.5 15.5" fill="none" stroke="CURRENT" stroke-width="1.5" stroke-linecap="round"/>'
        ),
        "antigravity": (
            '<path d="M12 3 L19 19 L15 19 L12 12 L9 19 L5 19 Z" fill="CURRENT"/>'
            '<ellipse cx="12" cy="14" rx="8.5" ry="2.6" fill="none" stroke="CURRENT" stroke-width="1.5" transform="rotate(-14 12 14)"/>'
        ),
        "opencode": (
            '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<path d="M9 9.5 L6.5 12 L9 14.5 M15 9.5 L17.5 12 L15 14.5 M13 8.5 L11 15.5" fill="none" stroke="CURRENT" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
        "omarchy": (
            '<polygon points="12,3 20,7.5 20,16.5 12,21 4,16.5 4,7.5" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<circle cx="12" cy="12" r="3.4" fill="CURRENT"/>'
        ),
        "mypy": (
            '<rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<path d="M6.5 15 V9.5 L9.5 13 L12.5 9.5 V15 M15 10.5 L17.5 15 M17.5 10.5 L15 15" fill="none" stroke="CURRENT" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
        "hypothesis": (
            '<path d="M12 4 V20 M12 10 C8 6 4 7 5 11 C6 13 10 12 12 11 M12 10 C16 6 20 7 19 11 C18 13 14 12 12 11 M12 14 C9 12 6 14 7 16.5 C8 18 10.5 16.5 12 15 M12 14 C15 12 18 14 17 16.5 C16 18 13.5 16.5 12 15" fill="none" stroke="CURRENT" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
        "gitleaks": (
            '<path d="M12 3 L19 6 V11.5 C19 16 16 19.2 12 21 C8 19.2 5 16 5 11.5 V6 Z" fill="none" stroke="CURRENT" stroke-width="1.8"/>'
            '<circle cx="12" cy="10.5" r="2.2" fill="CURRENT"/>'
            '<path d="M12 12.7 V16" stroke="CURRENT" stroke-width="1.8" stroke-linecap="round"/>'
        ),
    }

    groups = [
        (
            "Software Engineering",
            [
                ("TypeScript", "typescript", "#3178C6", "#3B82F6"),
                ("JavaScript", "javascript", "#CA8A04", "#F7DF1E"),
                ("C++", "cplusplus", "#00599C", "#38BDF8"),
                ("C", "c", "#5C6BC0", "#93C5FD"),
                ("Java", "openjdk", "#EA580C", "#FB923C"),
                ("HTML5", "html5", "#E34F26", "#F97316"),
                ("CSS3", "css", "#1572B6", "#38BDF8"),
                ("React", "react", "#0284C7", "#61DAFB"),
                ("React Router", "reactrouter", "#CA4245", "#F43F5E"),
                ("Vite", "vite", "#646CFF", "#818CF8"),
                ("Tailwind CSS", "tailwindcss", "#0891B2", "#38BDF8"),
                ("Zustand", "zustand", "#B45309", "#F59E0B"),
                ("Node.js", "nodedotjs", "#4D8B3E", "#5FA04E"),
                ("Flask", "flask", "#1F2328", "#E6EDF3"),
            ],
        ),
        (
            "AI Agent",
            [
                ("OpenAI / Codex", "openai", "#10A37F", "#34D399"),
                ("Google Gemini", "googlegemini", "#4285F4", "#60A5FA"),
                ("Claude / Anthropic", "anthropic", "#C26040", "#D97757"),
                ("Antigravity", "antigravity", "#2563EB", "#60A5FA"),
                ("OpenCode", "opencode", "#059669", "#34D399"),
                ("GitHub Copilot", "githubcopilot", "#1F2328", "#E6EDF3"),
            ],
        ),
        (
            "Data Science",
            [
                ("Python", "python", "#3776AB", "#4B8BBE"),
                ("Jupyter Notebook", "jupyter", "#F37626", "#FB923C"),
                ("Google Colab", "googlecolab", "#D97706", "#F9AB00"),
                ("NumPy", "numpy", "#0284C7", "#4DABCF"),
                ("Pandas", "pandas", "#150458", "#818CF8"),
                ("scikit-learn", "scikitlearn", "#EA580C", "#F7931E"),
                ("Matplotlib", "matplotlib", "#11557C", "#38BDF8"),
                ("Seaborn", "seaborn", "#4C72B0", "#60A5FA"),
                ("DuckDB", "duckdb", "#CA8A04", "#FFF000"),
                ("Polars", "polars", "#CD792C", "#F59E0B"),
                ("SQLite", "sqlite", "#003B57", "#38BDF8"),
                ("Hugging Face", "huggingface", "#D97706", "#FFD21E"),
            ],
        ),
        (
            "Development Environment",
            [
                ("Git", "git", "#F05032", "#F87171"),
                ("GitHub Actions", "githubactions", "#2088FF", "#60A5FA"),
                ("Docker", "docker", "#2496ED", "#38BDF8"),
                ("Arch Linux", "archlinux", "#1793D1", "#38BDF8"),
                ("Omarchy", "omarchy", "#0284C7", "#38BDF8"),
                ("Nix", "nixos", "#5277C3", "#7EBAAE"),
                ("tmux", "tmux", "#15803D", "#22C55E"),
                ("Bash", "gnubash", "#3F8E1E", "#4EAA25"),
                ("Arduino / ESP32", "arduino", "#00878F", "#2DD4BF"),
                ("Ruff", "ruff", "#65A30D", "#D7FF64"),
                ("Mypy", "mypy", "#2B7BBA", "#60A5FA"),
                ("Pytest", "pytest", "#0A9EDC", "#38BDF8"),
                ("Hypothesis", "hypothesis", "#DB2777", "#F472B6"),
                ("Gitleaks", "gitleaks", "#DC2626", "#F87171"),
                ("Excalidraw", "excalidraw", "#6965DB", "#818CF8"),
                ("Obsidian", "obsidian", "#7C3AED", "#A78BFA"),
            ],
        ),
    ]

    w = 900
    icon_scale = 28 / 24
    col_step = 54
    svg_parts: list[str] = []
    cur_y = 15

    for title, items in groups:
        svg_parts.append(
            f'  <text x="2" y="{cur_y}" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" fill="{label_color}">{escape(title)}</text>'
        )
        cur_y += 12
        for idx, (label, slug, col_l, col_d) in enumerate(items):
            x = 2 + idx * col_step
            y = cur_y
            color = col_l if mode == "light" else col_d
            inner = (
                f'<path d="{paths[slug]}" fill="{color}"/>'
                if slug in paths
                else custom_marks[slug].replace("CURRENT", color)
            )
            svg_parts.append(
                f'  <g transform="translate({x}, {y}) scale({icon_scale:.6f})">'
                f'<title>{escape(label)}</title>'
                f'<rect x="0" y="0" width="24" height="24" fill="transparent"/>'
                f'{inner}</g>'
            )
        cur_y += 50

    total_h = cur_y - 4
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {total_h}" width="{w}" height="{total_h}" fill="none" role="img" aria-label="Tech Stack">\n'
        f'  <title>Tech Stack</title>\n'
        + "\n".join(svg_parts)
        + "\n</svg>\n"
    )


def build_galaxy_bloomberg() -> str:
    """Normal wide (900x440) 3D whirling galaxy with Bloomberg Terminal palette."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 440" width="100%" height="100%">
  <defs>
    <radialGradient id="spaceBg" cx="50%" cy="50%" r="72%">
      <stop offset="0%" stop-color="#141C2B" />
      <stop offset="48%" stop-color="#0A0F17" />
      <stop offset="100%" stop-color="#05070B" />
    </radialGradient>

    <radialGradient id="nebulaAmber" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FF9E00" stop-opacity="0.34" />
      <stop offset="55%" stop-color="#D97706" stop-opacity="0.12" />
      <stop offset="100%" stop-color="#05070B" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="nebulaEmerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00D084" stop-opacity="0.28" />
      <stop offset="60%" stop-color="#059669" stop-opacity="0.09" />
      <stop offset="100%" stop-color="#05070B" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="1" />
      <stop offset="24%" stop-color="#FDE68A" stop-opacity="0.88" />
      <stop offset="52%" stop-color="#FF9E00" stop-opacity="0.42" />
      <stop offset="100%" stop-color="#00D084" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="armGradEmerald" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.85" />
      <stop offset="35%" stop-color="#00D084" stop-opacity="0.48" />
      <stop offset="100%" stop-color="#00D084" stop-opacity="0" />
    </linearGradient>

    <linearGradient id="armGradAmber" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FEF3C7" stop-opacity="0.85" />
      <stop offset="35%" stop-color="#FF9E00" stop-opacity="0.48" />
      <stop offset="100%" stop-color="#FF9E00" stop-opacity="0" />
    </linearGradient>

    <filter id="starGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.6" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <filter id="softNebula" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="16" />
    </filter>

    <clipPath id="cardClip">
      <rect x="2" y="2" width="896" height="436" rx="12" ry="12" />
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="900" height="440" fill="url(#spaceBg)" />

    <g stroke="#1E293B" stroke-width="0.5" opacity="0.35">
      <line x1="0" y1="110" x2="900" y2="110" />
      <line x1="0" y1="220" x2="900" y2="220" />
      <line x1="0" y1="330" x2="900" y2="330" />
      <line x1="225" y1="0" x2="225" y2="440" />
      <line x1="450" y1="0" x2="450" y2="440" />
      <line x1="675" y1="0" x2="675" y2="440" />
    </g>

    <g fill="#E2E8F0">
      <circle cx="68" cy="56" r="1.2" opacity="0.7"><animate attributeName="opacity" values="0.2;0.9;0.2" dur="3.1s" repeatCount="indefinite" /></circle>
      <circle cx="155" cy="84" r="1" opacity="0.5" />
      <circle cx="235" cy="46" r="1.4" opacity="0.8"><animate attributeName="opacity" values="0.8;0.2;0.8" dur="4.2s" repeatCount="indefinite" /></circle>
      <circle cx="345" cy="62" r="0.9" opacity="0.5" />
      <circle cx="525" cy="48" r="1.3" opacity="0.75"><animate attributeName="opacity" values="0.3;0.95;0.3" dur="2.8s" repeatCount="indefinite" /></circle>
      <circle cx="655" cy="70" r="1" opacity="0.5" />
      <circle cx="790" cy="58" r="1.4" opacity="0.85"><animate attributeName="opacity" values="0.9;0.25;0.9" dur="3.7s" repeatCount="indefinite" /></circle>
      <circle cx="842" cy="116" r="1.1" opacity="0.55" />
      <circle cx="52" cy="175" r="1.2" opacity="0.6" />
      <circle cx="86" cy="318" r="1.1" opacity="0.5" />
      <circle cx="142" cy="382" r="1.3" opacity="0.75"><animate attributeName="opacity" values="0.25;0.85;0.25" dur="3.5s" repeatCount="indefinite" /></circle>
      <circle cx="280" cy="394" r="1" opacity="0.5" />
      <circle cx="615" cy="390" r="1.3" opacity="0.7"><animate attributeName="opacity" values="0.8;0.2;0.8" dur="4s" repeatCount="indefinite" /></circle>
      <circle cx="768" cy="374" r="1" opacity="0.55" />
      <circle cx="836" cy="322" r="1.4" opacity="0.8"><animate attributeName="opacity" values="0.2;0.9;0.2" dur="2.9s" repeatCount="indefinite" /></circle>
    </g>

    <g stroke-linecap="round">
      <line x1="0" y1="0" x2="48" y2="16" stroke="#00D084" stroke-width="1.5" opacity="0">
        <animateMotion path="M 90,55 L 440,175" dur="5.5s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;0.9;0.9;0;0" keyTimes="0;0.08;0.22;0.32;1" dur="5.5s" repeatCount="indefinite" />
      </line>
      <line x1="0" y1="0" x2="-44" y2="18" stroke="#FF9E00" stroke-width="1.5" opacity="0">
        <animateMotion path="M 830,85 L 510,215" dur="7s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;0;0.85;0.85;0;0" keyTimes="0;0.45;0.52;0.66;0.75;1" dur="7s" repeatCount="indefinite" />
      </line>
    </g>

    <g transform="translate(450, 224) scale(1, 0.48)">
      <ellipse cx="0" cy="0" rx="340" ry="310" fill="url(#nebulaAmber)" filter="url(#softNebula)" />
      <ellipse cx="30" cy="-15" rx="270" ry="245" fill="url(#nebulaEmerald)" filter="url(#softNebula)" />

      <circle cx="0" cy="0" r="140" fill="none" stroke="#FF9E00" stroke-opacity="0.30" stroke-width="1.2" stroke-dasharray="5 7" />
      <circle cx="0" cy="0" r="225" fill="none" stroke="#00D084" stroke-opacity="0.25" stroke-width="1.2" stroke-dasharray="4 9" />
      <circle cx="0" cy="0" r="315" fill="none" stroke="#38BDF8" stroke-opacity="0.20" stroke-width="1.2" stroke-dasharray="3 11" />

      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite" />
        <path d="M 0,0 C 55,-15 110,20 135,85 C 165,165 95,265 -20,295 C -145,325 -275,245 -315,115" fill="none" stroke="url(#armGradEmerald)" stroke-width="14" stroke-linecap="round" opacity="0.48" />
        <path d="M 0,0 C -55,15 -110,-20 -135,-85 C -165,-165 -95,-265 20,-295 C 145,-325 275,-245 315,-115" fill="none" stroke="url(#armGradAmber)" stroke-width="14" stroke-linecap="round" opacity="0.48" />
        <path d="M 0,0 C 15,55 -20,110 -85,135 C -165,165 -265,95 -295,-20 C -325,-145 -245,-275 -115,-315" fill="none" stroke="url(#armGradEmerald)" stroke-width="10" stroke-linecap="round" opacity="0.34" />
        <path d="M 0,0 C -15,-55 20,-110 85,-135 C 165,-165 265,-95 295,20 C 325,145 245,275 115,315" fill="none" stroke="url(#armGradAmber)" stroke-width="10" stroke-linecap="round" opacity="0.34" />
        <g fill="#6EE7B7" filter="url(#starGlow)">
          <circle cx="52" cy="14" r="3" /><circle cx="88" cy="48" r="2.6" /><circle cx="118" cy="96" r="3.4" /><circle cx="122" cy="154" r="2.5" /><circle cx="88" cy="212" r="3.2" /><circle cx="24" cy="264" r="2.6" /><circle cx="-58" cy="292" r="3" /><circle cx="-148" cy="285" r="2.4" /><circle cx="-228" cy="238" r="2.8" /><circle cx="-286" cy="164" r="2.2" />
        </g>
        <g transform="rotate(180)" fill="#FCD34D" filter="url(#starGlow)">
          <circle cx="52" cy="14" r="3" /><circle cx="88" cy="48" r="2.6" /><circle cx="118" cy="96" r="3.4" /><circle cx="122" cy="154" r="2.5" /><circle cx="88" cy="212" r="3.2" /><circle cx="24" cy="264" r="2.6" /><circle cx="-58" cy="292" r="3" /><circle cx="-148" cy="285" r="2.4" /><circle cx="-228" cy="238" r="2.8" /><circle cx="-286" cy="164" r="2.2" />
        </g>
      </g>

      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite" />
        <g fill="#FFFFFF" opacity="0.88">
          <circle cx="38" cy="-22" r="2.2" /><circle cx="68" cy="-54" r="2" /><circle cx="96" cy="-92" r="2.4" /><circle cx="-38" cy="22" r="2.2" /><circle cx="-68" cy="54" r="2" /><circle cx="-96" cy="92" r="2.4" /><circle cx="28" cy="44" r="2" /><circle cx="-28" cy="-44" r="2" /><circle cx="72" cy="84" r="2.1" /><circle cx="-72" cy="-84" r="2.1" />
        </g>
      </g>

      <circle cx="0" cy="0" r="76" fill="url(#coreGlow)">
        <animate attributeName="r" values="68;86;68" dur="3.4s" repeatCount="indefinite" />
      </circle>
      <circle cx="0" cy="0" r="16" fill="#FFFFFF" filter="url(#starGlow)" />
    </g>

    <g transform="translate(450, 224)" font-family="{FONT_MONO}" font-size="11" font-weight="700">
      <g>
        <circle r="18" fill="none" stroke="#FF9E00" stroke-width="1.2">
          <animate attributeName="r" values="12;24;12" dur="2.8s" repeatCount="indefinite" />
          <animate attributeName="stroke-opacity" values="0.85;0.05;0.85" dur="2.8s" repeatCount="indefinite" />
        </circle>
        <circle r="4.5" fill="#FFFFFF" filter="url(#starGlow)" />
        <rect x="-44" y="-29" width="88" height="17" rx="3" fill="#070A10" fill-opacity="0.92" stroke="#FF9E00" stroke-width="1" />
        <text x="0" y="-17" text-anchor="middle" fill="#FF9E00">@npcmaul</text>
      </g>

      <g>
        <animateMotion path="M 140,0 A 140,67 0 1,1 -140,0 A 140,67 0 1,1 140,0" dur="20s" repeatCount="indefinite" />
        <circle r="11" fill="#00D084" fill-opacity="0.25" />
        <circle r="4" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-62" y="-23" width="124" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-12" text-anchor="middle" fill="#6EE7B7">thesis-companion</text>
      </g>

      <g>
        <animateMotion path="M -140,0 A 140,67 0 1,1 140,0 A 140,67 0 1,1 -140,0" dur="20s" repeatCount="indefinite" />
        <circle r="11" fill="#FF9E00" fill-opacity="0.25" />
        <circle r="4" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-34" y="-23" width="68" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-12" text-anchor="middle" fill="#FDE68A">dotfiles</text>
      </g>

      <g>
        <animateMotion path="M 0,-108 A 225,108 0 1,1 0,108 A 225,108 0 1,1 0,-108" dur="28s" repeatCount="indefinite" />
        <circle r="10" fill="#38BDF8" fill-opacity="0.25" />
        <circle r="3.8" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-66" y="-22" width="132" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#BAE6FD">AI_Powered_Resume</text>
      </g>

      <g>
        <animateMotion path="M 0,108 A 225,108 0 1,1 0,-108 A 225,108 0 1,1 0,108" dur="28s" repeatCount="indefinite" />
        <circle r="10" fill="#00D084" fill-opacity="0.25" />
        <circle r="3.8" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-56" y="-22" width="112" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#A7F3D0">Agentic-Systems</text>
      </g>

      <g>
        <animateMotion path="M 223,-107 A 315,151 0 1,1 -223,107 A 315,151 0 1,1 223,-107" dur="38s" repeatCount="indefinite" />
        <circle r="9" fill="#FF9E00" fill-opacity="0.22" />
        <circle r="3.5" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-58" y="-21" width="116" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#FDE68A">Simple_Porto_Web</text>
      </g>

      <g>
        <animateMotion path="M -223,107 A 315,151 0 1,1 223,-107 A 315,151 0 1,1 -223,107" dur="38s" repeatCount="indefinite" />
        <circle r="9" fill="#38BDF8" fill-opacity="0.22" />
        <circle r="3.5" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-56" y="-21" width="112" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#BAE6FD">College_Workshop</text>
      </g>

      <g>
        <animateMotion path="M -223,-107 A 315,151 0 1,1 223,107 A 315,151 0 1,1 -223,-107" dur="38s" repeatCount="indefinite" />
        <circle r="8.5" fill="#00D084" fill-opacity="0.22" />
        <circle r="3.3" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-46" y="-21" width="92" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#6EE7B7">Nix-Omarchy</text>
      </g>

      <g>
        <animateMotion path="M 223,107 A 315,151 0 1,1 -223,-107 A 315,151 0 1,1 223,107" dur="38s" repeatCount="indefinite" />
        <circle r="8.5" fill="#FBBF24" fill-opacity="0.22" />
        <circle r="3.3" fill="#FBBF24" filter="url(#starGlow)" />
        <rect x="-52" y="-21" width="104" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#FEF3C7">LeetCode-Craft</text>
      </g>
    </g>

    <g font-family="{FONT_MONO}" font-size="11" letter-spacing="1.2">
      <circle cx="24" cy="26" r="4" fill="#00D084">
        <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite" />
      </circle>
      <text x="36" y="30" fill="#FF9E00" font-weight="700">COSMIC TELEMETRY // NPCMAUL.TERMINAL</text>
      <text x="876" y="30" text-anchor="end" fill="#00D084" font-weight="700">REPOSITORIES: 09 • ORBIT: LIVE</text>
      <text x="22" y="418" fill="#64748B">FOCUS: AI ARCHITECTURE • AGENTIC SYSTEMS • LEVERAGE</text>
      <text x="876" y="418" text-anchor="end" fill="#38BDF8">TAP TO EXPLORE REPOSITORIES ↗</text>
    </g>

    <rect x="2" y="2" width="896" height="436" rx="12" ry="12" fill="none" stroke="#1E293B" stroke-width="1.4" />
  </g>
</svg>
"""


def write_svg(path: Path, content: str) -> None:
    ET.fromstring(content)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for mode in ("light", "dark"):
        write_svg(ASSETS / f"header-title-{mode}.svg", build_header_title(mode))
        write_svg(ASSETS / f"stack-{mode}.svg", build_stack_icons(mode))
    write_svg(ASSETS / "typing-tagline.svg", build_typing_tagline())
    write_svg(ROOT / "galaxy.svg", build_galaxy_bloomberg())
    print("Generated full-width 900px header, larger typing tagline, 1-row-per-group stack icons, and 900x440 galaxy.")


if __name__ == "__main__":
    main()
