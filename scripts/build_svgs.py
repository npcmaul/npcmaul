#!/usr/bin/env python3
"""Generate monospace header, restored terminal typing tagline, transparent grouped stack icons, and 4:3 Bloomberg galaxy."""

from __future__ import annotations

from html import escape
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS_PATH = Path(__file__).resolve().parent / "icons_data.json"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Monaco, Consolas, monospace"


def build_header_title(mode: str) -> str:
    """Transparent monospace profile name + gray handle matching Cosmic Telemetry typography."""
    primary = "#1f2328" if mode == "light" else "#e6edf3"
    secondary = "#656d76" if mode == "light" else "#8b949e"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 70" width="480" height="70" fill="none" role="img" aria-label="npcmaul - maulanabdulaziz">
  <title>npcmaul - maulanabdulaziz</title>
  <text x="2" y="34" font-family="{FONT_MONO}" font-size="34" font-weight="700" letter-spacing="-0.6" fill="{primary}">npcmaul</text>
  <text x="3" y="56" font-family="{FONT_MONO}" font-size="14" font-weight="500" fill="{secondary}">maulanabdulaziz</text>
</svg>
"""


def build_typing_tagline() -> str:
    """Original Bloomberg Terminal typing tagline (unchanged theme)."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 30" width="480" height="30">
  <style>
    .tagline {{
      font-family: {FONT_MONO};
      font-size: 12.5px;
      font-weight: 600;
      fill: #FF9E00;
    }}
    .prompt {{
      font-family: {FONT_MONO};
      font-size: 12.5px;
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

  <text x="2" y="20" class="prompt">&gt;_</text>

  <clipPath id="type-clip">
    <rect x="24" y="0" width="0" height="30">
      <animate attributeName="width"
        values="0;438;438;0;0;348;348;0;0;448;448;0"
        keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
        dur="13.5s" repeatCount="indefinite"/>
    </rect>
  </clipPath>

  <text x="24" y="20" class="tagline" clip-path="url(#type-clip)">
    Building autonomous systems that scale human capability.
    <animate attributeName="opacity" values="1;1;0;0;0;0;0;0;0;0;0;0" keyTimes="0;0.32;0.33;0.34;0.65;0.66;0.67;0.98;0.99;0.995;0.998;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="24" y="20" class="tagline" clip-path="url(#type-clip)" opacity="0">
    AI Solution Architect &amp; Leverage Strategist.
    <animate attributeName="opacity" values="0;0;1;1;0;0;0;0" keyTimes="0;0.33;0.34;0.66;0.67;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="24" y="20" class="tagline" clip-path="url(#type-clip)" opacity="0">
    Turning engineering complexity into compounding leverage.
    <animate attributeName="opacity" values="0;0;0;0;1;1;0;0" keyTimes="0;0.33;0.66;0.67;0.68;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <rect x="24" y="8" width="6.5" height="15" rx="1" class="cursor">
    <animate attributeName="x"
      values="24;462;462;24;24;372;372;24;24;472;472;24"
      keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
      dur="13.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def build_stack_icons(mode: str) -> str:
    """Transparent grouped tech stack logos (zero borders/cards, aligned to 480px width)."""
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

    w = 480
    max_cols = 12
    icon_size = 24
    col_step = 39
    row_step = 34

    svg_parts: list[str] = []
    cur_y = 14
    for title, items in groups:
        svg_parts.append(
            f'  <text x="2" y="{cur_y}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{label_color}">{escape(title)}</text>'
        )
        cur_y += 12
        for idx, (label, slug, col_l, col_d) in enumerate(items):
            r = idx // max_cols
            c = idx % max_cols
            x = 2 + c * col_step
            y = cur_y + r * row_step
            color = col_l if mode == "light" else col_d
            inner = (
                f'<path d="{paths[slug]}" fill="{color}"/>'
                if slug in paths
                else custom_marks[slug].replace("CURRENT", color)
            )
            svg_parts.append(
                f'  <g transform="translate({x}, {y})">'
                f'<title>{escape(label)}</title>'
                f'<rect x="0" y="0" width="{icon_size}" height="{icon_size}" fill="transparent"/>'
                f'{inner}</g>'
            )
        rows = (len(items) + max_cols - 1) // max_cols
        cur_y += rows * row_step + 14

    total_h = cur_y - 4
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {total_h}" width="{w}" height="{total_h}" fill="none" role="img" aria-label="Tech Stack">\n'
        f'  <title>Tech Stack</title>\n'
        + "\n".join(svg_parts)
        + "\n</svg>\n"
    )


def build_galaxy_bloomberg() -> str:
    """4:3 (480x360) 3D whirling galaxy with Bloomberg Terminal palette and 1:1 readable typography."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="480" height="360">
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
      <feGaussianBlur stdDeviation="2.2" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <filter id="softNebula" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="14" />
    </filter>

    <clipPath id="cardClip">
      <rect x="1.5" y="1.5" width="477" height="357" rx="10" ry="10" />
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="480" height="360" fill="url(#spaceBg)" />

    <g stroke="#1E293B" stroke-width="0.5" opacity="0.35">
      <line x1="0" y1="90" x2="480" y2="90" />
      <line x1="0" y1="180" x2="480" y2="180" />
      <line x1="0" y1="270" x2="480" y2="270" />
      <line x1="120" y1="0" x2="120" y2="360" />
      <line x1="240" y1="0" x2="240" y2="360" />
      <line x1="360" y1="0" x2="360" y2="360" />
    </g>

    <g fill="#E2E8F0">
      <circle cx="42" cy="48" r="1.1" opacity="0.7"><animate attributeName="opacity" values="0.2;0.9;0.2" dur="3.1s" repeatCount="indefinite" /></circle>
      <circle cx="115" cy="70" r="0.9" opacity="0.5" />
      <circle cx="195" cy="42" r="1.2" opacity="0.8"><animate attributeName="opacity" values="0.8;0.2;0.8" dur="4.2s" repeatCount="indefinite" /></circle>
      <circle cx="315" cy="52" r="1.1" opacity="0.7"><animate attributeName="opacity" values="0.3;0.95;0.3" dur="2.8s" repeatCount="indefinite" /></circle>
      <circle cx="426" cy="58" r="1.2" opacity="0.85"><animate attributeName="opacity" values="0.9;0.25;0.9" dur="3.7s" repeatCount="indefinite" /></circle>
      <circle cx="36" cy="175" r="1" opacity="0.6" />
      <circle cx="62" cy="292" r="1.1" opacity="0.75"><animate attributeName="opacity" values="0.25;0.85;0.25" dur="3.5s" repeatCount="indefinite" /></circle>
      <circle cx="385" cy="306" r="1.1" opacity="0.7"><animate attributeName="opacity" values="0.8;0.2;0.8" dur="4s" repeatCount="indefinite" /></circle>
      <circle cx="442" cy="245" r="1.2" opacity="0.8"><animate attributeName="opacity" values="0.2;0.9;0.2" dur="2.9s" repeatCount="indefinite" /></circle>
    </g>

    <g stroke-linecap="round">
      <line x1="0" y1="0" x2="34" y2="12" stroke="#00D084" stroke-width="1.3" opacity="0">
        <animateMotion path="M 48,46 L 235,145" dur="5.5s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;0.9;0.9;0;0" keyTimes="0;0.08;0.22;0.32;1" dur="5.5s" repeatCount="indefinite" />
      </line>
      <line x1="0" y1="0" x2="-30" y2="14" stroke="#FF9E00" stroke-width="1.3" opacity="0">
        <animateMotion path="M 440,72 L 275,175" dur="7s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;0;0.85;0.85;0;0" keyTimes="0;0.45;0.52;0.66;0.75;1" dur="7s" repeatCount="indefinite" />
      </line>
    </g>

    <!-- 3D Tilted Whirling Galaxy scaled cleanly for 4:3 (480x360) -->
    <g transform="translate(240, 184) scale(1, 0.58)">
      <ellipse cx="0" cy="0" rx="190" ry="175" fill="url(#nebulaAmber)" filter="url(#softNebula)" />
      <ellipse cx="16" cy="-10" rx="150" ry="138" fill="url(#nebulaEmerald)" filter="url(#softNebula)" />

      <circle cx="0" cy="0" r="76" fill="none" stroke="#FF9E00" stroke-opacity="0.32" stroke-width="1.1" stroke-dasharray="4 6" />
      <circle cx="0" cy="0" r="126" fill="none" stroke="#00D084" stroke-opacity="0.26" stroke-width="1.1" stroke-dasharray="4 8" />
      <circle cx="0" cy="0" r="176" fill="none" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="1.1" stroke-dasharray="3 9" />

      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite" />
        <path d="M 0,0 C 31,-9 62,11 76,48 C 92,92 53,148 -11,165 C -81,182 -154,137 -176,64" fill="none" stroke="url(#armGradEmerald)" stroke-width="10" stroke-linecap="round" opacity="0.48" />
        <path d="M 0,0 C -31,9 -62,-11 -76,-48 C -92,-92 -53,-148 11,-165 C 81,-182 154,-137 176,-64" fill="none" stroke="url(#armGradAmber)" stroke-width="10" stroke-linecap="round" opacity="0.48" />
        <path d="M 0,0 C 9,31 -11,62 -48,76 C -92,92 -148,53 -165,-11 C -182,-81 -137,-154 -64,-176" fill="none" stroke="url(#armGradEmerald)" stroke-width="7" stroke-linecap="round" opacity="0.34" />
        <path d="M 0,0 C -9,-31 11,-62 48,-76 C 92,-92 148,-53 165,11 C 182,81 137,154 64,176" fill="none" stroke="url(#armGradAmber)" stroke-width="7" stroke-linecap="round" opacity="0.34" />
        <g fill="#6EE7B7" filter="url(#starGlow)">
          <circle cx="29" cy="8" r="2.2" /><circle cx="50" cy="27" r="2" /><circle cx="66" cy="54" r="2.4" /><circle cx="68" cy="86" r="1.9" /><circle cx="49" cy="119" r="2.3" /><circle cx="13" cy="148" r="2" /><circle cx="-32" cy="164" r="2.2" /><circle cx="-83" cy="160" r="1.8" /><circle cx="-128" cy="133" r="2.1" />
        </g>
        <g transform="rotate(180)" fill="#FCD34D" filter="url(#starGlow)">
          <circle cx="29" cy="8" r="2.2" /><circle cx="50" cy="27" r="2" /><circle cx="66" cy="54" r="2.4" /><circle cx="68" cy="86" r="1.9" /><circle cx="49" cy="119" r="2.3" /><circle cx="13" cy="148" r="2" /><circle cx="-32" cy="164" r="2.2" /><circle cx="-83" cy="160" r="1.8" /><circle cx="-128" cy="133" r="2.1" />
        </g>
      </g>

      <circle cx="0" cy="0" r="46" fill="url(#coreGlow)">
        <animate attributeName="r" values="40;52;40" dur="3.4s" repeatCount="indefinite" />
      </circle>
      <circle cx="0" cy="0" r="10" fill="#FFFFFF" filter="url(#starGlow)" />
    </g>

    <!-- Orbiting Repositories & Systems (10px crisp monospace with dark pill backdrops) -->
    <g transform="translate(240, 184)" font-family="{FONT_MONO}" font-size="10" font-weight="700">
      <g>
        <circle r="13" fill="none" stroke="#FF9E00" stroke-width="1.1">
          <animate attributeName="r" values="9;18;9" dur="2.8s" repeatCount="indefinite" />
          <animate attributeName="stroke-opacity" values="0.85;0.05;0.85" dur="2.8s" repeatCount="indefinite" />
        </circle>
        <circle r="3.8" fill="#FFFFFF" filter="url(#starGlow)" />
        <rect x="-34" y="-28" width="68" height="16" rx="3" fill="#070A10" fill-opacity="0.94" stroke="#FF9E00" stroke-width="0.9" />
        <text x="0" y="-16.5" text-anchor="middle" fill="#FF9E00">@npcmaul</text>
      </g>

      <g>
        <animateMotion path="M 96,12 A 96,52 0 1,1 -96,-12 A 96,52 0 1,1 96,12" dur="20s" repeatCount="indefinite" />
        <circle r="8.5" fill="#00D084" fill-opacity="0.25" />
        <circle r="3.4" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-56" y="-21" width="112" height="15" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-10" text-anchor="middle" fill="#6EE7B7">thesis-companion</text>
      </g>

      <g>
        <animateMotion path="M -96,-12 A 96,52 0 1,1 96,12 A 96,52 0 1,1 -96,-12" dur="20s" repeatCount="indefinite" />
        <circle r="8.5" fill="#FF9E00" fill-opacity="0.25" />
        <circle r="3.4" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-31" y="-21" width="62" height="15" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-10" text-anchor="middle" fill="#FDE68A">dotfiles</text>
      </g>

      <g>
        <animateMotion path="M 0,-73 A 126,73 0 1,1 0,73 A 126,73 0 1,1 0,-73" dur="28s" repeatCount="indefinite" />
        <circle r="8" fill="#38BDF8" fill-opacity="0.25" />
        <circle r="3.2" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-58" y="-20" width="116" height="15" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#BAE6FD">AI_Powered_Resume</text>
      </g>

      <g>
        <animateMotion path="M 0,73 A 126,73 0 1,1 0,-73 A 126,73 0 1,1 0,73" dur="28s" repeatCount="indefinite" />
        <circle r="8" fill="#00D084" fill-opacity="0.25" />
        <circle r="3.2" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-50" y="-20" width="100" height="15" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#A7F3D0">Agentic-Systems</text>
      </g>

      <g>
        <animateMotion path="M 124,-72 A 176,102 0 1,1 -124,72 A 176,102 0 1,1 124,-72" dur="38s" repeatCount="indefinite" />
        <circle r="7.5" fill="#FF9E00" fill-opacity="0.22" />
        <circle r="3" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-52" y="-19" width="104" height="14" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#FDE68A">Simple_Porto_Web</text>
      </g>

      <g>
        <animateMotion path="M -124,72 A 176,102 0 1,1 124,-72 A 176,102 0 1,1 -124,72" dur="38s" repeatCount="indefinite" />
        <circle r="7.5" fill="#38BDF8" fill-opacity="0.22" />
        <circle r="3" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-52" y="-19" width="104" height="14" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#BAE6FD">College_Workshop</text>
      </g>

      <g>
        <animateMotion path="M -124,-72 A 176,102 0 1,1 124,72 A 176,102 0 1,1 -124,-72" dur="38s" repeatCount="indefinite" />
        <circle r="7.5" fill="#00D084" fill-opacity="0.22" />
        <circle r="3" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-42" y="-19" width="84" height="14" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#6EE7B7">Nix-Omarchy</text>
      </g>

      <g>
        <animateMotion path="M 124,72 A 176,102 0 1,1 -124,-72 A 176,102 0 1,1 124,72" dur="38s" repeatCount="indefinite" />
        <circle r="7.5" fill="#FBBF24" fill-opacity="0.22" />
        <circle r="3" fill="#FBBF24" filter="url(#starGlow)" />
        <rect x="-46" y="-19" width="92" height="14" rx="3" fill="#070A10" fill-opacity="0.92" />
        <text x="0" y="-9" text-anchor="middle" fill="#FEF3C7">LeetCode-Craft</text>
      </g>
    </g>

    <!-- High-Readability Bloomberg HUD -->
    <g font-family="{FONT_MONO}" font-size="9.8" letter-spacing="0.7">
      <circle cx="16" cy="20" r="3.2" fill="#00D084">
        <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite" />
      </circle>
      <text x="26" y="23.5" fill="#FF9E00" font-weight="700">COSMIC TELEMETRY // NPCMAUL</text>
      <text x="464" y="23.5" text-anchor="end" fill="#00D084" font-weight="700">REPOS: 09 • LIVE</text>
      <text x="16" y="344" fill="#94A3B8">AI ARCHITECTURE • AGENTIC SYSTEMS</text>
      <text x="464" y="344" text-anchor="end" fill="#38BDF8">EXPLORE REPOS ↗</text>
    </g>

    <rect x="1.5" y="1.5" width="477" height="357" rx="10" ry="10" fill="none" stroke="#1E293B" stroke-width="1.2" />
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
    print("Generated monospace header, terminal typing tagline, transparent 4-group stack icons, and 4:3 galaxy.")


if __name__ == "__main__":
    main()
