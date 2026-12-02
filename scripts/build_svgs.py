#!/usr/bin/env python3
"""Generate header title, typing tagline, 900x440 galaxy, and individual fallback icons not on Simple Icons/Devicon CDN."""

from __future__ import annotations

from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS_DIR = ASSETS / "icons"

FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Monaco, Consolas, monospace"


def build_header_title(mode: str) -> str:
    """Transparent monospace profile name + gray handle."""
    primary = "#1f2328" if mode == "light" else "#e6edf3"
    secondary = "#656d76" if mode == "light" else "#8b949e"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 92" width="900" height="92" fill="none" role="img" aria-label="npcmaul - maulanabdulaziz">
  <title>npcmaul - maulanabdulaziz</title>
  <text x="2" y="48" font-family="{FONT_MONO}" font-size="52" font-weight="700" letter-spacing="-0.8" fill="{primary}">npcmaul</text>
  <text x="4" y="78" font-family="{FONT_MONO}" font-size="20" font-weight="500" fill="{secondary}">maulanabdulaziz</text>
</svg>
"""


def build_typing_tagline() -> str:
    """Larger (22px) Bloomberg Terminal typing tagline on 900px canvas."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 46" width="900" height="46">
  <style>
    .tagline {{
      font-family: {FONT_MONO};
      font-size: 22px;
      font-weight: 600;
      fill: #FF9E00;
    }}
    .prompt {{
      font-family: {FONT_MONO};
      font-size: 22px;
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

  <text x="2" y="30" class="prompt">&gt;_</text>

  <clipPath id="type-clip">
    <rect x="38" y="0" width="0" height="46">
      <animate attributeName="width"
        values="0;746;746;0;0;588;588;0;0;760;760;0"
        keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
        dur="13.5s" repeatCount="indefinite"/>
    </rect>
  </clipPath>

  <text x="38" y="30" class="tagline" clip-path="url(#type-clip)">
    Building autonomous systems that scale human capability.
    <animate attributeName="opacity" values="1;1;0;0;0;0;0;0;0;0;0;0" keyTimes="0;0.32;0.33;0.34;0.65;0.66;0.67;0.98;0.99;0.995;0.998;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="38" y="30" class="tagline" clip-path="url(#type-clip)" opacity="0">
    AI Solution Architect &amp; Leverage Strategist.
    <animate attributeName="opacity" values="0;0;1;1;0;0;0;0" keyTimes="0;0.33;0.34;0.66;0.67;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="38" y="30" class="tagline" clip-path="url(#type-clip)" opacity="0">
    Turning engineering complexity into compounding leverage.
    <animate attributeName="opacity" values="0;0;0;0;1;1;0;0" keyTimes="0;0.33;0.66;0.67;0.68;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <rect x="38" y="12" width="10" height="23" rx="1" class="cursor">
    <animate attributeName="x"
      values="38;786;786;38;38;628;628;38;38;800;800;38"
      keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
      dur="13.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def build_individual_icons() -> dict[str, str]:
    """Individual 24x24 transparent icon SVGs for tools not hosted as colored SVGs on Simple Icons/Devicon."""
    openai_path = (
        "M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9"
        "A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966"
        " 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24"
        "a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729z"
        "m-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813"
        "v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944z"
        "m-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0"
        "l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464z"
        "M2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543"
        "-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872z"
        "m16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913"
        "a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667z"
        "m2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974"
        "a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66z"
        "M8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537"
        "l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998"
        "v2.9994l-2.5974 1.4997-2.6067-1.4997Z"
    )
    specs = {
        "openai": ("OpenAI / Codex", f'<path d="{openai_path}" fill="#10A37F"/>'),
        "seaborn": (
            "Seaborn",
            '<circle cx="7" cy="15" r="3.5" fill="#4C72B0" opacity="0.5"/>'
            '<circle cx="12" cy="11" r="4.2" fill="#4C72B0" opacity="0.78"/>'
            '<circle cx="17" cy="8" r="3" fill="#4C72B0"/>',
        ),
        "zustand": (
            "Zustand",
            '<circle cx="7.5" cy="7.5" r="2.6" fill="none" stroke="#D97706" stroke-width="1.8"/>'
            '<circle cx="16.5" cy="7.5" r="2.6" fill="none" stroke="#D97706" stroke-width="1.8"/>'
            '<circle cx="12" cy="13.5" r="6" fill="none" stroke="#D97706" stroke-width="1.8"/>'
            '<circle cx="10" cy="12.5" r="0.9" fill="#D97706"/>'
            '<circle cx="14" cy="12.5" r="0.9" fill="#D97706"/>'
            '<path d="M10.5 15.5 Q12 16.8 13.5 15.5" fill="none" stroke="#D97706" stroke-width="1.5" stroke-linecap="round"/>',
        ),
        "antigravity": (
            "Antigravity",
            '<path d="M12 3 L19 19 L15 19 L12 12 L9 19 L5 19 Z" fill="#4285F4"/>'
            '<ellipse cx="12" cy="14" rx="8.5" ry="2.6" fill="none" stroke="#4285F4" stroke-width="1.5" transform="rotate(-14 12 14)"/>',
        ),
        "opencode": (
            "OpenCode",
            '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="#10B981" stroke-width="1.8"/>'
            '<path d="M9 9.5 L6.5 12 L9 14.5 M15 9.5 L17.5 12 L15 14.5 M13 8.5 L11 15.5" fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
        ),
        "omarchy": (
            "Omarchy",
            '<polygon points="12,3 20,7.5 20,16.5 12,21 4,16.5 4,7.5" fill="none" stroke="#38BDF8" stroke-width="1.8"/>'
            '<circle cx="12" cy="12" r="3.4" fill="#38BDF8"/>',
        ),
        "mypy": (
            "Mypy",
            '<rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="#2B7BBA" stroke-width="1.8"/>'
            '<path d="M6.5 15 V9.5 L9.5 13 L12.5 9.5 V15 M15 10.5 L17.5 15 M17.5 10.5 L15 15" fill="none" stroke="#2B7BBA" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        ),
        "hypothesis": (
            "Hypothesis",
            '<path d="M12 4 V20 M12 10 C8 6 4 7 5 11 C6 13 10 12 12 11 M12 10 C16 6 20 7 19 11 C18 13 14 12 12 11 M12 14 C9 12 6 14 7 16.5 C8 18 10.5 16.5 12 15 M12 14 C15 12 18 14 17 16.5 C16 18 13.5 16.5 12 15" fill="none" stroke="#EC4899" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        ),
        "gitleaks": (
            "Gitleaks",
            '<path d="M12 3 L19 6 V11.5 C19 16 16 19.2 12 21 C8 19.2 5 16 5 11.5 V6 Z" fill="none" stroke="#EF4444" stroke-width="1.8"/>'
            '<circle cx="12" cy="10.5" r="2.2" fill="#EF4444"/>'
            '<path d="M12 12.7 V16" stroke="#EF4444" stroke-width="1.8" stroke-linecap="round"/>',
        ),
    }

    return {
        slug: (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="38" height="38" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title>{inner}</svg>\n'
        )
        for slug, (title, inner) in specs.items()
    }


def write_svg(path: Path, content: str) -> None:
    ET.fromstring(content)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for mode in ("light", "dark"):
        write_svg(ASSETS / f"header-title-{mode}.svg", build_header_title(mode))
    write_svg(ASSETS / "typing-tagline.svg", build_typing_tagline())
    for slug, svg in build_individual_icons().items():
        write_svg(ICONS_DIR / f"{slug}.svg", svg)
    print("Generated header, typing tagline, and 9 individual fallback icon SVGs.")


if __name__ == "__main__":
    main()
