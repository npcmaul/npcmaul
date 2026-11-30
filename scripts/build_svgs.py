#!/usr/bin/env python3
"""Generate Bloomberg Terminal finance-themed header, typing tagline, 3D galaxy, and footer SVGs."""

from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Monaco, Consolas, monospace"


def build_header_finance() -> str:
    # Realistic OHLC-style candlestick geometry across the right/bottom canvas
    # (x, wick_top, wick_bot, body_top, body_h, is_bull)
    candles = [
        (430, 148, 188, 158, 22, True),
        (452, 138, 178, 146, 20, True),
        (474, 142, 182, 150, 18, False),
        (496, 128, 172, 138, 24, True),
        (518, 118, 162, 126, 22, True),
        (540, 124, 168, 132, 20, False),
        (562, 108, 154, 116, 26, True),
        (584, 96, 144, 106, 24, True),
        (606, 102, 146, 110, 18, False),
        (628, 86, 134, 94, 28, True),
        (650, 74, 122, 84, 24, True),
        (672, 82, 126, 90, 20, False),
        (694, 66, 114, 74, 26, True),
        (716, 56, 104, 64, 24, True),
        (738, 62, 108, 70, 18, False),
        (760, 48, 96, 56, 26, True),
        (782, 42, 88, 48, 24, True),
        (804, 34, 82, 42, 22, True),
    ]

    candle_elems = []
    for x, wt, wb, bt, bh, bull in candles:
        col = "#00D084" if bull else "#F43F5E"
        op = "0.78" if bull else "0.66"
        candle_elems.append(
            f'    <line x1="{x + 5}" y1="{wt}" x2="{x + 5}" y2="{wb}" stroke="{col}" stroke-width="1.3" stroke-opacity="0.55"/>\n'
            f'    <rect x="{x}" y="{bt}" width="10" height="{bh}" rx="1.5" fill="{col}" fill-opacity="{op}"/>'
        )

    grid_lines = []
    for gy in (52, 92, 132, 172):
        grid_lines.append(
            f'    <line x1="0" y1="{gy}" x2="854" y2="{gy}" stroke="#1E293B" stroke-width="0.7" stroke-dasharray="3 6" opacity="0.65"/>'
        )
    for gx in (180, 360, 540, 720):
        grid_lines.append(
            f'    <line x1="{gx}" y1="30" x2="{gx}" y2="220" stroke="#1E293B" stroke-width="0.7" stroke-dasharray="3 6" opacity="0.5"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 854 220" width="100%">
  <defs>
    <linearGradient id="bbgBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070B"/>
      <stop offset="55%" stop-color="#0B111A"/>
      <stop offset="100%" stop-color="#070B12"/>
    </linearGradient>
    <linearGradient id="candleArea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00D084" stop-opacity="0.28"/>
      <stop offset="55%" stop-color="#FF9E00" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#05070B" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="trendLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FF9E00" stop-opacity="0.35"/>
      <stop offset="55%" stop-color="#FF9E00" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#00D084" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#05070B" stop-opacity="0.96"/>
      <stop offset="56%" stop-color="#070B12" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#070B12" stop-opacity="0.18"/>
    </linearGradient>
    <clipPath id="termClip">
      <rect x="1" y="1" width="852" height="218" rx="10"/>
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0.2; }}
    }}
    .live-dot {{ animation: blink 1.6s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#termClip)">
    <rect width="854" height="220" fill="url(#bbgBg)"/>

    <!-- Terminal Grid -->
{chr(10).join(grid_lines)}

    <!-- Gradient Candlestick Area & Trendline -->
    <path d="M 380,196 L 435,172 L 457,158 L 479,162 L 501,148 L 523,136 L 545,144 L 567,126 L 589,114 L 611,120 L 633,102 L 655,92 L 677,98 L 699,82 L 721,72 L 743,78 L 765,64 L 787,56 L 809,48 L 854,40 L 854,220 L 380,220 Z" fill="url(#candleArea)"/>

    <!-- Candlesticks -->
{chr(10).join(candle_elems)}

    <!-- Glowing Moving Average Curve -->
    <path d="M 360,188 C 440,178 495,150 565,132 C 640,112 710,74 845,42" fill="none" stroke="url(#trendLine)" stroke-width="2.2" stroke-linecap="round"/>

    <!-- Readability Scrim on Left -->
    <rect x="0" y="30" width="854" height="190" fill="url(#leftScrim)"/>

    <!-- Bloomberg Coding Terminal Top Bar -->
    <rect x="0" y="0" width="854" height="30" fill="#0D131D"/>
    <line x1="0" y1="30" x2="854" y2="30" stroke="#1E293B" stroke-width="1"/>
    <circle cx="18" cy="15" r="4" fill="#F43F5E"/>
    <circle cx="33" cy="15" r="4" fill="#FF9E00"/>
    <circle cx="48" cy="15" r="4" fill="#00D084"/>
    <text x="68" y="19" class="mono" font-size="11" font-weight="700" fill="#FF9E00">BBG://NPCMAUL.SYS</text>
    <text x="225" y="19" class="mono" font-size="10.5" fill="#64748B">|  TRILLIONZ · ID  |  AGENTIC SYSTEMS</text>

    <circle cx="722" cy="15" r="3.5" fill="#00D084" class="live-dot"/>
    <text x="732" y="19" class="mono" font-size="10.5" font-weight="700" fill="#00D084">LEVERAGE ▲ LIVE</text>

    <!-- Main Identity & Terminal Command -->
    <text x="28" y="92" class="sans" font-size="44" font-weight="800" letter-spacing="-1" fill="#F8FAFC">npcmaul</text>
    <rect x="218" y="64" width="128" height="22" rx="4" fill="#FF9E00" fill-opacity="0.14" stroke="#FF9E00" stroke-opacity="0.45" stroke-width="0.9"/>
    <text x="282" y="79" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="#FF9E00">maulanabdulaziz</text>

    <text x="28" y="124" class="mono" font-size="14.5" font-weight="700" fill="#FF9E00">AI Solution Architect &amp; Leverage Strategist</text>
    <text x="28" y="156" class="mono" font-size="12.5" fill="#CBD5E1"><tspan fill="#00D084">$ </tspan>architect --systems autonomous --scale capability</text>
    <text x="28" y="188" class="mono" font-size="10.5" fill="#64748B">INDEX: AI_ARCHITECTURE +94.2%   AGENTIC_WORKFLOWS +88.7%   SYSTEM_LEVERAGE ▲</text>
  </g>

  <rect x="1" y="1" width="852" height="218" rx="10" fill="none" stroke="#1E293B" stroke-width="1.2"/>
</svg>
"""


def build_typing_tagline() -> str:
    # Smooth typing clip + synchronized cursor tracking text width
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 34" width="540" height="34">
  <style>
    .tagline {{
      font-family: {FONT_MONO};
      font-size: 13px;
      font-weight: 600;
      fill: #FF9E00;
    }}
    .prompt {{
      font-family: {FONT_MONO};
      font-size: 13px;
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

  <text x="14" y="22" class="prompt">&gt;_</text>

  <clipPath id="type-clip">
    <rect x="38" y="0" width="0" height="34">
      <animate attributeName="width"
        values="0;456;456;0;0;360;360;0;0;468;468;0"
        keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
        dur="13.5s" repeatCount="indefinite"/>
    </rect>
  </clipPath>

  <text x="38" y="22" class="tagline" clip-path="url(#type-clip)">
    Building autonomous systems that scale human capability.
    <animate attributeName="opacity" values="1;1;0;0;0;0;0;0;0;0;0;0" keyTimes="0;0.32;0.33;0.34;0.65;0.66;0.67;0.98;0.99;0.995;0.998;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="38" y="22" class="tagline" clip-path="url(#type-clip)" opacity="0">
    AI Solution Architect &amp; Leverage Strategist.
    <animate attributeName="opacity" values="0;0;1;1;0;0;0;0" keyTimes="0;0.33;0.34;0.66;0.67;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <text x="38" y="22" class="tagline" clip-path="url(#type-clip)" opacity="0">
    Turning engineering complexity into compounding leverage.
    <animate attributeName="opacity" values="0;0;0;0;1;1;0;0" keyTimes="0;0.33;0.66;0.67;0.68;0.98;0.99;1" dur="13.5s" calcMode="discrete" repeatCount="indefinite"/>
  </text>

  <rect x="38" y="9" width="7" height="16" rx="1" class="cursor">
    <animate attributeName="x"
      values="38;494;494;38;38;398;398;38;38;506;506;38"
      keyTimes="0;0.14;0.29;0.33;0.34;0.48;0.63;0.67;0.68;0.82;0.96;1"
      dur="13.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def build_galaxy_bloomberg() -> str:
    # Adapted directly from morgan-mordata/galaxy.svg 3D whirling galaxy with Bloomberg Terminal palette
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

    <!-- Subtle Terminal Grid -->
    <g stroke="#1E293B" stroke-width="0.5" opacity="0.35">
      <line x1="0" y1="110" x2="900" y2="110" />
      <line x1="0" y1="220" x2="900" y2="220" />
      <line x1="0" y1="330" x2="900" y2="330" />
      <line x1="225" y1="0" x2="225" y2="440" />
      <line x1="450" y1="0" x2="450" y2="440" />
      <line x1="675" y1="0" x2="675" y2="440" />
    </g>

    <!-- Twinkling Background Stars -->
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

    <!-- Shooting Ticker Pulses -->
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

    <!-- 3D Tilted Whirling Galaxy Disk -->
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

    <!-- Orbiting Repositories & Systems -->
    <g transform="translate(450, 224)" font-family="{FONT_MONO}" font-size="11" font-weight="700">
      <!-- Core Hub -->
      <g>
        <circle r="18" fill="none" stroke="#FF9E00" stroke-width="1.2">
          <animate attributeName="r" values="12;24;12" dur="2.8s" repeatCount="indefinite" />
          <animate attributeName="stroke-opacity" values="0.85;0.05;0.85" dur="2.8s" repeatCount="indefinite" />
        </circle>
        <circle r="4.5" fill="#FFFFFF" filter="url(#starGlow)" />
        <rect x="-44" y="-29" width="88" height="17" rx="3" fill="#070A10" fill-opacity="0.92" stroke="#FF9E00" stroke-width="1" />
        <text x="0" y="-17" text-anchor="middle" fill="#FF9E00">@npcmaul</text>
      </g>

      <!-- Inner Orbit 1 -->
      <g>
        <animateMotion path="M 140,0 A 140,67 0 1,1 -140,0 A 140,67 0 1,1 140,0" dur="20s" repeatCount="indefinite" />
        <circle r="11" fill="#00D084" fill-opacity="0.25" />
        <circle r="4" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-62" y="-23" width="124" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-12" text-anchor="middle" fill="#6EE7B7">thesis-companion</text>
      </g>

      <!-- Inner Orbit 2 -->
      <g>
        <animateMotion path="M -140,0 A 140,67 0 1,1 140,0 A 140,67 0 1,1 -140,0" dur="20s" repeatCount="indefinite" />
        <circle r="11" fill="#FF9E00" fill-opacity="0.25" />
        <circle r="4" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-34" y="-23" width="68" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-12" text-anchor="middle" fill="#FDE68A">dotfiles</text>
      </g>

      <!-- Mid Orbit 3 -->
      <g>
        <animateMotion path="M 0,-108 A 225,108 0 1,1 0,108 A 225,108 0 1,1 0,-108" dur="28s" repeatCount="indefinite" />
        <circle r="10" fill="#38BDF8" fill-opacity="0.25" />
        <circle r="3.8" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-66" y="-22" width="132" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#BAE6FD">AI_Powered_Resume</text>
      </g>

      <!-- Mid Orbit 4 -->
      <g>
        <animateMotion path="M 0,108 A 225,108 0 1,1 0,-108 A 225,108 0 1,1 0,108" dur="28s" repeatCount="indefinite" />
        <circle r="10" fill="#00D084" fill-opacity="0.25" />
        <circle r="3.8" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-56" y="-22" width="112" height="15" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#A7F3D0">Agentic-Systems</text>
      </g>

      <!-- Outer Orbit 5 -->
      <g>
        <animateMotion path="M 223,-107 A 315,151 0 1,1 -223,107 A 315,151 0 1,1 223,-107" dur="38s" repeatCount="indefinite" />
        <circle r="9" fill="#FF9E00" fill-opacity="0.22" />
        <circle r="3.5" fill="#FF9E00" filter="url(#starGlow)" />
        <rect x="-58" y="-21" width="116" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#FDE68A">Simple_Porto_Web</text>
      </g>

      <!-- Outer Orbit 6 -->
      <g>
        <animateMotion path="M -223,107 A 315,151 0 1,1 223,-107 A 315,151 0 1,1 -223,107" dur="38s" repeatCount="indefinite" />
        <circle r="9" fill="#38BDF8" fill-opacity="0.22" />
        <circle r="3.5" fill="#38BDF8" filter="url(#starGlow)" />
        <rect x="-56" y="-21" width="112" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#BAE6FD">College_Workshop</text>
      </g>

      <!-- Outer Orbit 7 -->
      <g>
        <animateMotion path="M -223,-107 A 315,151 0 1,1 223,107 A 315,151 0 1,1 -223,-107" dur="38s" repeatCount="indefinite" />
        <circle r="8.5" fill="#00D084" fill-opacity="0.22" />
        <circle r="3.3" fill="#00D084" filter="url(#starGlow)" />
        <rect x="-46" y="-21" width="92" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#6EE7B7">Nix-Omarchy</text>
      </g>

      <!-- Outer Orbit 8 -->
      <g>
        <animateMotion path="M 223,107 A 315,151 0 1,1 -223,-107 A 315,151 0 1,1 223,107" dur="38s" repeatCount="indefinite" />
        <circle r="8.5" fill="#FBBF24" fill-opacity="0.22" />
        <circle r="3.3" fill="#FBBF24" filter="url(#starGlow)" />
        <rect x="-52" y="-21" width="104" height="14" rx="3" fill="#070A10" fill-opacity="0.88" />
        <text x="0" y="-11" text-anchor="middle" fill="#FEF3C7">LeetCode-Craft</text>
      </g>
    </g>

    <!-- Bloomberg Terminal HUD -->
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


def build_footer_terminal() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 854 72" width="100%">
  <defs>
    <linearGradient id="footBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#05070B"/>
      <stop offset="50%" stop-color="#0B111A"/>
      <stop offset="100%" stop-color="#05070B"/>
    </linearGradient>
    <linearGradient id="footLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FF9E00" stop-opacity="0.1"/>
      <stop offset="50%" stop-color="#FF9E00" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#00D084" stop-opacity="0.85"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="852" height="70" rx="8" fill="url(#footBg)" stroke="#1E293B" stroke-width="1"/>
  <path d="M 18,46 C 160,44 280,26 420,34 C 560,42 680,20 836,16" fill="none" stroke="url(#footLine)" stroke-width="1.8" stroke-linecap="round"/>
  <text x="24" y="28" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="#FF9E00">EOF // NPCMAUL.TERMINAL</text>
  <text x="830" y="56" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="#64748B">TRILLIONZ · INDONESIA · AUTOMATED DAILY</text>
</svg>
"""


def write_svg(path: Path, content: str) -> None:
    ET.fromstring(content)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    write_svg(ASSETS / "header-finance.svg", build_header_finance())
    write_svg(ASSETS / "typing-tagline.svg", build_typing_tagline())
    write_svg(ROOT / "galaxy.svg", build_galaxy_bloomberg())
    write_svg(ASSETS / "footer-terminal.svg", build_footer_terminal())
    print("Generated Bloomberg Terminal finance header, typing tagline, 3D galaxy, and footer.")


if __name__ == "__main__":
    main()
