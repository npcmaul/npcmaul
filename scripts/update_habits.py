#!/usr/bin/env python3
"""Generate raw lowlighter/metrics-compatible habits.svg via GitHub Commits API."""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from html import escape
import json
import math
import os
from pathlib import Path
import subprocess
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
METRICS_DIR = ROOT / "assets" / "metrics"
TZ_WIB = ZoneInfo("Asia/Jakarta")
GITHUB_USER = os.environ.get("GITHUB_USER", "npcmaul")


def get_github_token() -> str:
    for key in ("METRICS_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(key, "").strip()
        if val:
            return val
    try:
        return subprocess.check_output(
            ["gh", "auth", "token"], stderr=subprocess.DEVNULL, text=True, timeout=5
        ).strip()
    except Exception:
        return ""


def http_json(url: str, token: str, method: str = "GET", body: dict | None = None) -> dict | list:
    headers = {
        "User-Agent": "npcmaul-habits-sync/1.0",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_commit_timestamps(token: str, login: str) -> list[datetime]:
    query = """
    query($login: String!) {
      user(login: $login) {
        repositories(first: 20, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
          nodes { nameWithOwner }
        }
      }
    }
    """
    res = http_json(
        "https://api.github.com/graphql",
        token,
        method="POST",
        body={"query": query, "variables": {"login": login}},
    )
    repos = (((res.get("data") or {}).get("user") or {}).get("repositories") or {}).get("nodes") or []

    seen: set[str] = set()
    timestamps: list[datetime] = []
    for r in repos[:12]:
        full = r["nameWithOwner"]
        try:
            commits = http_json(
                f"https://api.github.com/repos/{full}/commits?author={urllib.parse.quote(login)}&per_page=30",
                token,
            )
        except Exception:
            continue
        if not isinstance(commits, list):
            continue
        for c in commits:
            sha = c.get("sha")
            if not sha or sha in seen:
                continue
            seen.add(sha)
            date_str = ((c.get("commit") or {}).get("author") or {}).get("date")
            if date_str:
                dt = datetime.fromisoformat(date_str.replace("Z", "+00:00")).astimezone(TZ_WIB)
                timestamps.append(dt)
    return timestamps


def level_bg(ratio: float) -> str:
    if ratio <= 0:
        return "var(--color-calendar-graph-day-bg)"
    lvl = max(1, min(4, math.ceil(ratio / 0.25)))
    return f"var(--color-calendar-graph-day-L{lvl}-bg)"


def render_raw_habits_svg(timestamps: list[datetime]) -> str:
    hours = Counter(dt.hour for dt in timestamps)
    # 0=Sun..6=Sat matching lowlighter/metrics habits.ejs order
    days = Counter((dt.weekday() + 1) % 7 for dt in timestamps)
    fetched = len(timestamps)

    max_h = max(hours.values(), default=1) or 1
    max_d = max(days.values(), default=1) or 1
    peak_hour = max(range(24), key=lambda h: hours[h]) if fetched else 0
    day_names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    short_days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    peak_day = max(range(7), key=lambda d: days[d]) if fetched else 0

    hour_entries = []
    for h in range(24):
        cnt = hours[h]
        ratio = cnt / max_h if fetched else 0.0
        bh = max(2, round(ratio * 50, 1)) if cnt else 2
        hour_entries.append(
            f'<div class="entry">'
            f'<span class="value">{cnt if cnt else ""}</span>'
            f'<div class="bar" style="height: {bh}px; background-color: {level_bg(ratio)}"></div>'
            f'{h:02d}'
            f'</div>'
        )

    day_entries = []
    for d in range(7):
        cnt = days[d]
        ratio = cnt / max_d if fetched else 0.0
        bh = max(2, round(ratio * 50, 1)) if cnt else 2
        day_entries.append(
            f'<div class="entry">'
            f'<span class="value">{cnt if cnt else ""}</span>'
            f'<div class="bar" style="height: {bh}px; background-color: {level_bg(ratio)}"></div>'
            f'{short_days[d]}'
            f'</div>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="318" class="">
    <defs>
        <style/>
    </defs>
    <style>
      svg{{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif,Apple Color Emoji,Segoe UI Emoji;font-size:18.5px;color:#777}}
      h2,h3{{margin:8px 0 4px;padding:0;color:#0366d6;font-weight:400}}
      h2 svg,h3 svg{{fill:currentColor}}
      h2{{font-size:21px}}
      h3{{font-size:18.5px}}
      .h-details{{margin:0 4px;padding-top:4px;font-size:14px}}
      section&gt;.field{{margin-left:5px;margin-right:5px}}
      .field{{display:flex;align-items:center;margin-bottom:2px;white-space:nowrap}}
      .field.wrap,.row{{flex-wrap:wrap}}
      .field svg{{margin:0 8px;fill:#959da5;flex-shrink:0}}
      .row{{display:flex}}
      .row section{{flex:1 1 0}}
      .column{{display:flex;flex-direction:column;align-items:center}}
      .habits .facts{{margin:0;list-style-type:none;padding-left:37px}}
      .chart{{padding:0 8px}}
      .chart-bars{{display:flex;justify-content:space-between;align-items:flex-end;width:100%;margin:8px 0 4px;flex-grow:1;min-height:74px}}
      .chart-bars .entry{{flex-grow:1;display:flex;flex-direction:column;align-items:center;font-size:12.5px;color:#666}}
      .chart-bars .entry .value{{font-size:8.5px}}
      .chart-bars .bar{{width:7px;background-color:var(--color-calendar-graph-day-bg);border:1px solid var(--color-calendar-graph-day-border);border-radius:5px}}
      :root{{--color-calendar-graph-day-bg:#ebedf0;--color-calendar-graph-day-border:rgba(27,31,35,0.06);--color-calendar-graph-day-L1-bg:#9be9a8;--color-calendar-graph-day-L2-bg:#40c463;--color-calendar-graph-day-L3-bg:#30a14e;--color-calendar-graph-day-L4-bg:#216e39}}
      #metrics-end{{width:100%}}
    </style>
    <foreignObject x="0" y="0" width="100%" height="100%">
        <div xmlns="http://www.w3.org/1999/xhtml" class="items-wrapper">
            <section class="habits">
                <h2 class="field wrap">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">
                        <path fill-rule="evenodd" d="M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.537.896.621 1.49a.75.75 0 01-1.484.211c-.04-.282-.163-.547-.37-.847a8.695 8.695 0 00-.542-.68c-.084-.1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-.701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.75.75 0 01-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-.253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75zM6 15.25a.75.75 0 01.75-.75h2.5a.75.75 0 010 1.5h-2.5a.75.75 0 01-.75-.75zM5.75 12a.75.75 0 000 1.5h4.5a.75.75 0 000-1.5h-4.5z"/>
                    </svg>
                    Recent coding habits
                    <small class="h-details">(computed from last {fetched} commits · WIB)</small>
                </h2>
                <div class="row">
                    <ul class="facts">
                        <li>Mostly pushes code around {peak_hour:02d}:00 WIB</li>
                        <li>Mostly active on {escape(day_names[peak_day])}</li>
                    </ul>
                </div>
            </section>
            <section class="habits">
                <div class="column chart">
                    <h3>Commit activity per hour of day</h3>
                    <div class="chart-bars">
                        {"".join(hour_entries)}
                    </div>
                </div>
                <div class="row">
                    <section class="column chart">
                        <h3>Commit activity per day of week</h3>
                        <div class="chart-bars">
                            {"".join(day_entries)}
                        </div>
                    </section>
                </div>
            </section>
        </div>
        <div xmlns="http://www.w3.org/1999/xhtml" id="metrics-end"></div>
    </foreignObject>
</svg>
"""
    ET.fromstring(svg)
    return svg


def render_wakatime_pending_svg() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="480" height="58" class="">
    <style>
      svg{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif;font-size:14px;color:#777}
      h2{margin:8px 0 2px;padding:0;color:#0366d6;font-weight:400;font-size:16px}
      h2 svg{fill:currentColor}
      section&gt;.field{margin-left:5px;margin-right:5px}
      .field{display:flex;align-items:center;margin-bottom:2px;white-space:nowrap}
      .field svg{margin:0 8px;fill:#959da5;flex-shrink:0}
    </style>
    <foreignObject x="0" y="0" width="100%" height="100%">
        <div xmlns="http://www.w3.org/1999/xhtml" class="items-wrapper">
            <section>
                <h2 class="field">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">
                        <path fill-rule="evenodd" d="M1.643 3.143L.427 1.927A.25.25 0 000 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 00.177-.427L2.715 4.215a6.5 6.5 0 11-1.18 4.458.75.75 0 10-1.493.154 8.001 8.001 0 101.6-5.684zM7.75 4a.75.75 0 01.75.75v2.992l2.028.812a.75.75 0 01-.557 1.392l-2.5-1A.75.75 0 017 8.25v-3.5A.75.75 0 017.75 4z"/>
                    </svg>
                    WakaTime
                </h2>
                <div class="field">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">
                        <path fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm6.5-.25A.75.75 0 017.25 7h1a.75.75 0 01.75.75v2.75h.25a.75.75 0 010 1.5h-2a.75.75 0 010-1.5h.25v-2h-.25a.75.75 0 01-.75-.75zM8 6a1 1 0 100-2 1 1 0 000 2z"/>
                    </svg>
                    Add WAKATIME_API_KEY in repo Secrets to display live editor stats
                </div>
            </section>
        </div>
    </foreignObject>
</svg>
"""
    ET.fromstring(svg)
    return svg


def normalize_leetcode_fonts(path: Path) -> None:
    """Scale lowlighter/metrics leetcode.svg fonts to match GitHub default 16px when displayed at 49% width."""
    if not path.exists():
        return
    import re

    text = path.read_text(encoding="utf-8")
    text = text.replace("font-size:14px", "font-size:18.5px")
    text = text.replace("font-size:16px", "font-size:21px")
    text = re.sub(r'height="(\d+)"', lambda m: f'height="{int(round(int(m.group(1)) * 1.24))}"', text, count=1)
    ET.fromstring(text)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    token = get_github_token()
    if not token:
        raise RuntimeError("No GitHub token available.")
    timestamps = fetch_commit_timestamps(token, GITHUB_USER)
    (METRICS_DIR / "habits.svg").write_text(render_raw_habits_svg(timestamps), encoding="utf-8")
    normalize_leetcode_fonts(METRICS_DIR / "leetcode.svg")
    print(f"Generated raw lowlighter/metrics habits.svg from {len(timestamps)} commits and normalized leetcode.svg.")


if __name__ == "__main__":
    main()
