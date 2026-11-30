#!/usr/bin/env python3
"""Fetch live GitHub, LeetCode, and WakaTime telemetry and render iOS Glassmorphism SVGs."""

from __future__ import annotations

import base64
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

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
METRICS_DIR = ROOT / "assets" / "metrics"
TZ_WIB = ZoneInfo("Asia/Jakarta")
GITHUB_USER = os.environ.get("GITHUB_USER", "npcmaul")


def get_github_token() -> str:
    """Resolve GitHub token from environment or local gh CLI without printing it."""
    for key in ("METRICS_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(key, "").strip()
        if val:
            return val
    try:
        out = subprocess.check_output(
            ["gh", "auth", "token"],
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5,
        ).strip()
        return out
    except Exception:
        return ""


def http_json(
    url: str,
    headers: dict[str, str] | None = None,
    method: str = "GET",
    body: dict | None = None,
    timeout: int = 15,
) -> dict | list:
    req_headers = {"User-Agent": "npcmaul-profile-telemetry/1.0"}
    if headers:
        req_headers.update(headers)
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def gh_headers(token: str) -> dict[str, str]:
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def fetch_graphql(token: str, login: str) -> dict:
    query = """
    query($login: String!) {
      user(login: $login) {
        name
        login
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
                contributionLevel
              }
            }
          }
        }
        repositories(
          first: 50
          ownerAffiliations: OWNER
          isFork: false
          orderBy: { field: PUSHED_AT, direction: DESC }
        ) {
          nodes {
            name
            nameWithOwner
            isPrivate
            pushedAt
            primaryLanguage { name color }
            languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
      }
    }
    """
    res = http_json(
        "https://api.github.com/graphql",
        headers=gh_headers(token),
        method="POST",
        body={"query": query, "variables": {"login": login}},
    )
    if not isinstance(res, dict) or "data" not in res or not res["data"].get("user"):
        raise RuntimeError(f"Unexpected GraphQL response: {res}")
    return res["data"]["user"]


def format_bytes(num: int) -> str:
    if num >= 1_000_000:
        return f"{num / 1_000_000:.2f} MB"
    if num >= 1_000:
        return f"{num / 1_000:.1f} KB"
    return f"{num} B"


def truncate(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 3].rstrip() + "..."


def relative_time(iso_ts: str, now_wib: datetime) -> str:
    dt = datetime.fromisoformat(iso_ts.replace("Z", "+00:00")).astimezone(TZ_WIB)
    diff = max(0, int((now_wib - dt).total_seconds()))
    if diff < 3600:
        return f"{max(1, diff // 60)}m ago"
    if diff < 86400:
        return f"{diff // 3600}h ago"
    days = diff // 86400
    if days < 30:
        return f"{days}d ago"
    return dt.strftime("%b %d")


def compute_calendar_stats(weeks: list[dict]) -> tuple[list[dict], dict]:
    days = [d for w in weeks for d in w.get("contributionDays", [])]
    days.sort(key=lambda d: d["date"])

    best_streak = 0
    running = 0
    for d in days:
        if d["contributionCount"] > 0:
            running += 1
            best_streak = max(best_streak, running)
        else:
            running = 0

    current_streak = 0
    for idx, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            current_streak += 1
        elif idx == 0:
            # Allow today to still be 0 without breaking yesterday's streak
            continue
        else:
            break

    max_day = max((d["contributionCount"] for d in days), default=0)
    total = sum(d["contributionCount"] for d in days)
    avg = total / len(days) if days else 0.0
    return days, {
        "total": total,
        "current_streak": current_streak,
        "best_streak": best_streak,
        "max_day": max_day,
        "avg": avg,
    }


def render_calendar(mode: str, calendar: dict, contrib_meta: dict) -> str:
    t = THEMES[mode]
    p = f"cal-{mode}"
    w, h = 880, 266
    weeks = calendar.get("weeks", [])[-53:]
    days_flat, stats = compute_calendar_stats(weeks)
    total = calendar.get("totalContributions", stats["total"])

    level_map = {
        "NONE": t["cal_0"],
        "FIRST_QUARTILE": t["cal_1"],
        "SECOND_QUARTILE": t["cal_2"],
        "THIRD_QUARTILE": t["cal_3"],
        "FOURTH_QUARTILE": t["cal_4"],
    }

    start_x = 46
    start_y = 92
    cell = 11.5
    gap = 3.5
    step = cell + gap

    month_labels: list[str] = []
    cells_svg: list[str] = []
    last_month = ""
    last_label_wi = -4
    for wi, week in enumerate(weeks):
        wdays = week.get("contributionDays", [])
        if wdays:
            m = datetime.strptime(wdays[0]["date"], "%Y-%m-%d").strftime("%b")
            if m != last_month and wi - last_label_wi >= 3:
                month_labels.append(
                    f'  <text x="{start_x + wi * step:.1f}" y="{start_y - 8}" class="mono" font-size="9.5" fill="{t["ink_muted"]}">{m}</text>'
                )
                last_label_wi = wi
            last_month = m
        for di, day in enumerate(wdays):
            fill = level_map.get(day.get("contributionLevel", "NONE"), t["cal_0"])
            x = start_x + wi * step
            y = start_y + di * step
            cells_svg.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.8" fill="{fill}"/>'
            )

    day_labels = [(1, "Mon"), (3, "Wed"), (5, "Fri")]
    day_svg = [
        f'  <text x="38" y="{start_y + idx * step + 9.5:.1f}" text-anchor="end" class="mono" font-size="8.8" fill="{t["ink_muted"]}">{lbl}</text>'
        for idx, lbl in day_labels
    ]

    # Legend
    legend_x = 730
    legend_svg = [f'  <text x="{legend_x - 8}" y="206" text-anchor="end" class="mono" font-size="9" fill="{t["ink_muted"]}">Less</text>']
    for i, lv in enumerate(("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")):
        legend_svg.append(
            f'  <rect x="{legend_x + i * 14}" y="197" width="10.5" height="10.5" rx="2.4" fill="{level_map[lv]}"/>'
        )
    legend_svg.append(
        f'  <text x="{legend_x + 76}" y="206" class="mono" font-size="9" fill="{t["ink_muted"]}">More</text>'
    )

    pills = [
        ("TOTAL (1Y)", f"{total} contributions"),
        ("CURRENT STREAK", f"{stats['current_streak']} days"),
        ("BEST STREAK", f"{stats['best_streak']} days"),
        ("PEAK / AVG", f"{stats['max_day']} max · {stats['avg']:.2f}/day"),
    ]
    pills_svg = []
    px = 42
    pw = 192
    for title_p, val_p in pills:
        pills_svg.append(f"""  <g transform="translate({px}, 212)">
    <rect x="0" y="0" width="{pw}" height="34" rx="11" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="0.9"/>
    <text x="12" y="13" class="mono" font-size="8.4" letter-spacing="0.8" fill="{t['ink_muted']}">{escape(title_p)}</text>
    <text x="12" y="27" class="sans" font-size="11.5" font-weight="600" fill="{t['ink_primary']}">{escape(val_p)}</text>
  </g>""")
        px += pw + 9

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="Full-Year Contribution Calendar">
  <title>Full-Year Contribution Calendar - {GITHUB_USER}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=44)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "FULL-YEAR CALENDAR", "52-week contribution cadence & streak telemetry", f"{total} contributions", w=w)}
{chr(10).join(month_labels)}
{chr(10).join(day_svg)}
{chr(10).join(cells_svg)}
{chr(10).join(legend_svg)}
{chr(10).join(pills_svg)}
</svg>
"""


def render_languages(mode: str, repos: list[dict], recent_langs: Counter) -> str:
    t = THEMES[mode]
    p = f"lang-{mode}"
    w, h = 880, 290

    totals: Counter[str] = Counter()
    colors: dict[str, str] = {}
    repo_counts: Counter[str] = Counter()

    for r in repos:
        edges = (r.get("languages") or {}).get("edges") or []
        seen = set()
        for edge in edges:
            name = edge["node"]["name"]
            size = int(edge["size"])
            totals[name] += size
            if edge["node"].get("color"):
                colors[name] = edge["node"]["color"]
            if name not in seen:
                repo_counts[name] += 1
                seen.add(name)

    total_bytes = sum(totals.values()) or 1
    top = totals.most_common(8)

    # Segmented bar (width 796 at x=42, y=82)
    bar_x = 42
    bar_y = 80
    bar_w = 796
    bar_h = 12
    bar_clip = f"{p}-bar-clip"
    segments = []
    cur_x = float(bar_x)
    for name, sz in top:
        seg_w = max(4.0, (sz / total_bytes) * bar_w)
        col = colors.get(name, t["accent"])
        segments.append(
            f'    <rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{col}"/>'
        )
        cur_x += seg_w

    # 2 columns x 4 rows of language breakdown
    rows_svg = []
    for idx, (name, sz) in enumerate(top):
        col_idx = idx % 2
        row_idx = idx // 2
        rx = 42 + col_idx * 404
        ry = 110 + row_idx * 34
        pct = (sz / total_bytes) * 100
        dot = colors.get(name, t["accent"])
        rcount = repo_counts[name]
        rows_svg.append(f"""  <g transform="translate({rx}, {ry})">
    <rect x="0" y="0" width="390" height="28" rx="9" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="0.8"/>
    <circle cx="15" cy="14" r="4.5" fill="{dot}"/>
    <text x="27" y="18" class="sans" font-size="12" font-weight="600" fill="{t['ink_primary']}">{escape(name)}</text>
    <text x="198" y="17.5" class="mono" font-size="10" fill="{t['ink_muted']}">{rcount} repo{'s' if rcount != 1 else ''}</text>
    <text x="378" y="18" text-anchor="end" class="mono" font-size="10.5" fill="{t['ink_secondary']}">{format_bytes(sz)} · {pct:.1f}%</text>
  </g>""")

    recent_summary = ", ".join(f"{k} ({v})" for k, v in recent_langs.most_common(3)) or "Python, Nix"
    footer_text = f"Analyzed {len(repos)} owned repositories ({format_bytes(total_bytes)}) · Recent active: {recent_summary}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="In-Depth Languages Analysis">
  <title>In-Depth Languages Analysis - {GITHUB_USER}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=44)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "IN-DEPTH LANGUAGES", "Byte-weighted breakdown across owned repositories", f"{len(totals)} languages", w=w)}
  <clipPath id="{bar_clip}">
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6"/>
  </clipPath>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" fill="{t['track_bg']}" fill-opacity="{t['track_op']}"/>
  <g clip-path="url(#{bar_clip})">
{chr(10).join(segments)}
  </g>
{chr(10).join(rows_svg)}
  <text x="42" y="262" class="mono" font-size="10.2" fill="{t['ink_muted']}">{escape(footer_text)}</text>
</svg>
"""


def render_habits(mode: str, commit_times_wib: list[datetime]) -> str:
    t = THEMES[mode]
    p = f"hab-{mode}"
    w, h = 880, 272

    hours = Counter(dt.hour for dt in commit_times_wib)
    days = Counter(dt.weekday() for dt in commit_times_wib)  # 0=Mon..6=Sun

    peak_hour = max(range(24), key=lambda hr: hours[hr]) if commit_times_wib else 15
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    peak_day = max(range(7), key=lambda d: days[d]) if commit_times_wib else 0

    weekday_cnt = sum(days[d] for d in range(5))
    weekend_cnt = days[5] + days[6]
    total_cnt = len(commit_times_wib)
    wd_pct = int(round((weekday_cnt / total_cnt) * 100)) if total_cnt else 0

    # Left chart: 24-hour rhythm (x=42..530)
    max_h = max(hours.values(), default=1) or 1
    hour_bars = []
    bx0 = 46
    bstep = 20.5
    max_bh = 94
    base_y = 196
    for hr in range(24):
        cnt = hours[hr]
        bh = max(4.0, (cnt / max_h) * max_bh) if cnt else 3.0
        col = t["accent"] if hr == peak_hour and cnt else (t["live"] if cnt else t["track_bg"])
        op = "0.95" if hr == peak_hour and cnt else ("0.72" if cnt else "0.55")
        x = bx0 + hr * bstep
        y = base_y - bh
        hour_bars.append(
            f'  <rect x="{x:.1f}" y="{y:.1f}" width="13.5" height="{bh:.1f}" rx="4" fill="{col}" fill-opacity="{op}"/>'
        )
        if hr % 3 == 0:
            hour_bars.append(
                f'  <text x="{x + 6.7:.1f}" y="{base_y + 14}" text-anchor="middle" class="mono" font-size="8.8" fill="{t["ink_muted"]}">{hr:02d}</text>'
            )

    # Right chart: 7-day cadence (x=572..836)
    max_d = max(days.values(), default=1) or 1
    day_bars = []
    for di, dname in enumerate(day_names):
        dy = 98 + di * 16.5
        cnt = days[di]
        bw = max(6.0, (cnt / max_d) * 175.0) if cnt else 4.0
        col = t["accent"] if di == peak_day and cnt else t["purple"]
        op = "0.95" if di == peak_day and cnt else ("0.65" if cnt else "0.28")
        day_bars.append(
            f'  <text x="572" y="{dy + 9}" class="mono" font-size="9.5" fill="{t["ink_secondary"]}">{dname}</text>'
        )
        day_bars.append(
            f'  <rect x="606" y="{dy}" width="175" height="9.5" rx="4.75" fill="{t["track_bg"]}" fill-opacity="{t["track_op"]}"/>'
        )
        day_bars.append(
            f'  <rect x="606" y="{dy}" width="{bw:.1f}" height="9.5" rx="4.75" fill="{col}" fill-opacity="{op}"/>'
        )
        day_bars.append(
            f'  <text x="832" y="{dy + 9}" text-anchor="end" class="mono" font-size="9.5" fill="{t["ink_muted"]}">{cnt}</text>'
        )

    summary_pills = [
        f"Peak: {peak_hour:02d}:00 WIB",
        f"Top Day: {day_names[peak_day]}",
        f"Weekday: {wd_pct}% · Weekend: {100 - wd_pct}%",
    ]
    pills_svg = []
    px = 46
    for sp in summary_pills:
        pw = len(sp) * 6.8 + 24
        pills_svg.append(
            f'  <rect x="{px}" y="224" width="{pw:.0f}" height="24" rx="12" fill="{t["pill_bg"]}" fill-opacity="{t["pill_bg_op"]}" stroke="{t["pill_border"]}" stroke-opacity="{t["pill_border_op"]}" stroke-width="0.8"/>'
        )
        pills_svg.append(
            f'  <text x="{px + pw / 2:.1f}" y="239.5" text-anchor="middle" class="mono" font-size="10" fill="{t["ink_secondary"]}">{escape(sp)}</text>'
        )
        px += int(pw) + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="Coding Habits and Activity Charts">
  <title>Coding Habits &amp; Activity Charts - {GITHUB_USER}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=44)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "CODING HABITS", "Hourly & weekday commit rhythm (Asia/Jakarta · WIB)", f"{total_cnt} commits sampled", w=w)}
  <text x="46" y="88" class="mono" font-size="9.5" fill="{t['ink_muted']}">HOURLY DISTRIBUTION (00-23 WIB)</text>
  <text x="572" y="88" class="mono" font-size="9.5" fill="{t['ink_muted']}">WEEKDAY DISTRIBUTION</text>
{chr(10).join(hour_bars)}
{chr(10).join(day_bars)}
{chr(10).join(pills_svg)}
</svg>
"""


def render_recent_activity(mode: str, items: list[dict]) -> str:
    t = THEMES[mode]
    p = f"act-{mode}"
    w, h = 880, 294

    rows_svg = []
    if not items:
        items = [{"dot": t["accent"], "title": "Synced profile telemetry", "repo": f"{GITHUB_USER}/{GITHUB_USER}", "when": "now"}]

    for idx, item in enumerate(items[:5]):
        ry = 82 + idx * 38
        rows_svg.append(f"""  <g transform="translate(42, {ry})">
    <rect x="0" y="0" width="796" height="32" rx="10" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="0.8"/>
    <circle cx="16" cy="16" r="3.8" fill="{item['dot']}"/>
    <text x="29" y="20" class="sans" font-size="12" font-weight="500" fill="{t['ink_primary']}">{escape(truncate(item['title'], 62))}</text>
    <text x="708" y="19.5" text-anchor="end" class="mono" font-size="10" fill="{t['accent']}">{escape(truncate(item['repo'], 30))}</text>
    <text x="782" y="19.5" text-anchor="end" class="mono" font-size="10" fill="{t['ink_muted']}">{escape(item['when'])}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="Recent Engineering Activity">
  <title>Recent Engineering Activity - {GITHUB_USER}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=44)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "RECENT ACTIVITY", "Latest commits, branches & repository events", "Public feed · Live", w=w)}
{chr(10).join(rows_svg)}
</svg>
"""


def render_leetcode(mode: str, lc_user: str, data: dict | None) -> str:
    t = THEMES[mode]
    p = f"lc-{mode}"
    w = 880

    if not data:
        h = 128
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="LeetCode Telemetry">
  <title>LeetCode Telemetry</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=38)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=22)}
{card_header(t, "LEETCODE TELEMETRY", "Algorithmic practice & problem-solving stats", "Ready to link", w=w, dot_color=t['warn'])}
  <text x="42" y="92" class="mono" font-size="11" fill="{t['ink_secondary']}">Set repository variable LEETCODE_USER (Settings -&gt; Variables -&gt; Actions) to stream live solved counts.</text>
</svg>
"""

    h = 216
    ac_map = {x["difficulty"]: x["count"] for x in data["submitStatsGlobal"]["acSubmissionNum"]}
    all_cnt = ac_map.get("All", 0)
    easy = ac_map.get("Easy", 0)
    med = ac_map.get("Medium", 0)
    hard = ac_map.get("Hard", 0)
    ranking = data.get("profile", {}).get("ranking", 0)

    bars = [
        ("Easy", easy, max(1, all_cnt), t["live"]),
        ("Medium", med, max(1, all_cnt), t["warn"]),
        ("Hard", hard, max(1, all_cnt), t["purple"]),
    ]
    bars_svg = []
    for i, (lbl, cnt, denom, col) in enumerate(bars):
        bx = 42 + i * 268
        ratio = min(1.0, cnt / denom)
        fw = max(6.0, ratio * 236.0) if cnt else 0.0
        bars_svg.append(f"""  <g transform="translate({bx}, 88)">
    <rect x="0" y="0" width="256" height="58" rx="14" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="0.8"/>
    <text x="14" y="21" class="mono" font-size="10" fill="{t['ink_muted']}">{lbl.upper()}</text>
    <text x="242" y="22" text-anchor="end" class="sans" font-size="15" font-weight="700" fill="{t['ink_primary']}">{cnt}</text>
    <rect x="14" y="36" width="228" height="8" rx="4" fill="{t['track_bg']}" fill-opacity="{t['track_op']}"/>
    <rect x="14" y="36" width="{fw * 228 / 236:.1f}" height="8" rx="4" fill="{col}"/>
  </g>""")

    recent = data.get("recentAc") or []
    recent_txt = " · ".join(r["title"] for r in recent[:3]) or "Active problem solver"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="LeetCode Telemetry">
  <title>LeetCode Telemetry - {escape(lc_user)}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=42)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "LEETCODE TELEMETRY", f"@{lc_user} · {all_cnt} solved · Global rank #{ranking:,}", f"{all_cnt} solved", w=w)}
{chr(10).join(bars_svg)}
  <text x="42" y="182" class="mono" font-size="10.2" fill="{t['ink_muted']}">Recent accepted: {escape(recent_txt[:95])}</text>
</svg>
"""


def render_wakatime(mode: str, data: dict | None) -> str:
    t = THEMES[mode]
    p = f"waka-{mode}"
    w = 880

    if not data:
        h = 128
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="WakaTime Telemetry">
  <title>WakaTime Telemetry</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=38)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=22)}
{card_header(t, "WAKATIME TELEMETRY", "7-day editor & deep-work coding duration", "Ready to link", w=w, dot_color=t['warn'])}
  <text x="42" y="92" class="mono" font-size="11" fill="{t['ink_secondary']}">Set repository secret WAKATIME_API_KEY (Settings -&gt; Secrets -&gt; Actions) to stream editor hours.</text>
</svg>
"""

    h = 216
    total_text = data.get("human_readable_total", "0 hrs")
    daily_text = data.get("human_readable_daily_average", "0 hrs")
    langs = (data.get("languages") or [])[:4]
    editors = ", ".join(e["name"] for e in (data.get("editors") or [])[:3]) or "Neovim / VS Code"

    cards_svg = []
    for i, lang in enumerate(langs):
        lx = 42 + i * 201
        pct = float(lang.get("percent", 0))
        bw = max(6.0, (pct / 100.0) * 165.0)
        cards_svg.append(f"""  <g transform="translate({lx}, 88)">
    <rect x="0" y="0" width="191" height="58" rx="14" fill="{t['node_bg']}" fill-opacity="{t['node_bg_op']}" stroke="{t['node_border']}" stroke-opacity="{t['node_border_op']}" stroke-width="0.8"/>
    <text x="13" y="21" class="sans" font-size="12" font-weight="600" fill="{t['ink_primary']}">{escape(lang['name'][:14])}</text>
    <text x="178" y="21" text-anchor="end" class="mono" font-size="10" fill="{t['accent']}">{pct:.1f}%</text>
    <rect x="13" y="36" width="165" height="7.5" rx="3.75" fill="{t['track_bg']}" fill-opacity="{t['track_op']}"/>
    <rect x="13" y="36" width="{bw:.1f}" height="7.5" rx="3.75" fill="{t['accent']}"/>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="WakaTime Telemetry">
  <title>WakaTime Telemetry - {GITHUB_USER}</title>
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
{glass_defs(p, t, blur_std=42)}
{card_backdrop(p, t, w, h, pad_x=14, pad_y=12, rx=24)}
{card_header(t, "WAKATIME TELEMETRY", f"Last 7 days: {total_text} · Daily avg: {daily_text}", total_text, w=w)}
{chr(10).join(cards_svg)}
  <text x="42" y="182" class="mono" font-size="10.2" fill="{t['ink_muted']}">Editors: {escape(editors)}</text>
</svg>
"""


def fetch_commit_times_and_recent_langs(
    token: str, login: str, repos: list[dict]
) -> tuple[list[datetime], Counter[str]]:
    seen_shas: set[str] = set()
    commit_times: list[datetime] = []
    recent_langs: Counter[str] = Counter()
    cutoff = datetime.now(timezone.utc) - timedelta(days=30)

    for r in repos[:10]:
        full = r["nameWithOwner"]
        primary = (r.get("primaryLanguage") or {}).get("name")
        try:
            commits = http_json(
                f"https://api.github.com/repos/{full}/commits?author={urllib.parse.quote(login)}&per_page=30",
                headers=gh_headers(token),
            )
        except Exception:
            continue
        if not isinstance(commits, list):
            continue
        for c in commits:
            sha = c.get("sha")
            if not sha or sha in seen_shas:
                continue
            seen_shas.add(sha)
            date_str = ((c.get("commit") or {}).get("author") or {}).get("date")
            if not date_str:
                continue
            dt_utc = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            commit_times.append(dt_utc.astimezone(TZ_WIB))
            if dt_utc >= cutoff and primary:
                recent_langs[primary] += 1
    return commit_times, recent_langs


def fetch_recent_activity(token: str, login: str) -> list[dict]:
    now_wib = datetime.now(TZ_WIB)
    endpoint = (
        f"https://api.github.com/users/{login}/events?per_page=25"
        if token
        else f"https://api.github.com/users/{login}/events/public?per_page=25"
    )
    events = http_json(endpoint, headers=gh_headers(token))
    if not isinstance(events, list):
        return []
    events.sort(key=lambda e: e.get("created_at", ""), reverse=True)

    items: list[dict] = []
    for ev in events:
        etype = ev.get("type", "")
        repo = (ev.get("repo") or {}).get("name", "")
        payload = ev.get("payload") or {}
        when = relative_time(ev.get("created_at", now_wib.isoformat()), now_wib)

        if etype == "PushEvent":
            branch = (payload.get("ref") or "").replace("refs/heads/", "") or "main"
            commits = payload.get("commits")
            msg = ""
            count = len(commits) if isinstance(commits, list) else 0
            if isinstance(commits, list) and commits:
                msg = (commits[-1].get("message") or "").splitlines()[0]
            elif payload.get("before") and payload.get("head") and repo:
                try:
                    cmp_data = http_json(
                        f"https://api.github.com/repos/{repo}/compare/{payload['before']}...{payload['head']}",
                        headers=gh_headers(token),
                        timeout=8,
                    )
                    cmp_commits = cmp_data.get("commits") if isinstance(cmp_data, dict) else None
                    if isinstance(cmp_commits, list) and cmp_commits:
                        count = len(cmp_commits)
                        msg = ((cmp_commits[-1].get("commit") or {}).get("message") or "").splitlines()[0]
                except Exception:
                    pass
            if msg:
                title = f"Pushed {count or 1} commit{'s' if count > 1 else ''} to {branch}: {msg}"
            else:
                title = f"Pushed updates to {branch} ({(payload.get('head') or '')[:7]})"
            items.append({"dot": "#34D399", "title": title, "repo": repo, "when": when})
        elif etype == "CreateEvent":
            ref_type = payload.get("ref_type", "repository")
            ref = payload.get("ref") or ""
            label = f"Created {ref_type} {ref}".strip()
            items.append({"dot": "#38BDF8", "title": label, "repo": repo, "when": when})
        elif etype == "PullRequestEvent":
            action = payload.get("action", "updated").capitalize()
            pr_title = (payload.get("pull_request") or {}).get("title") or "Pull request"
            items.append({"dot": "#818CF8", "title": f"{action} PR: {pr_title}", "repo": repo, "when": when})
        elif etype == "IssuesEvent":
            action = payload.get("action", "updated").capitalize()
            ititle = (payload.get("issue") or {}).get("title") or "Issue"
            items.append({"dot": "#FBBF24", "title": f"{action} issue: {ititle}", "repo": repo, "when": when})
        elif etype == "WatchEvent":
            items.append({"dot": "#94A3B8", "title": f"Starred {repo}", "repo": repo, "when": when})

        if len(items) >= 5:
            break
    return items


def fetch_leetcode(lc_user: str) -> dict | None:
    if not lc_user:
        return None
    query = """
    query($username: String!) {
      matchedUser(username: $username) {
        username
        profile { ranking }
        submitStatsGlobal {
          acSubmissionNum { difficulty count }
        }
      }
      recentAcSubmissionList(username: $username, limit: 5) {
        title
      }
    }
    """
    try:
        res = http_json(
            "https://leetcode.com/graphql",
            method="POST",
            body={"query": query, "variables": {"username": lc_user}},
        )
        mu = (res.get("data") or {}).get("matchedUser")
        if not mu:
            return None
        mu["recentAc"] = (res.get("data") or {}).get("recentAcSubmissionList") or []
        return mu
    except Exception:
        return None


def fetch_wakatime(api_key: str) -> dict | None:
    if not api_key:
        return None
    encoded = base64.b64encode(f"{api_key}:".encode("utf-8")).decode("ascii")
    try:
        res = http_json(
            "https://wakatime.com/api/v1/users/current/stats/last_7_days",
            headers={"Authorization": f"Basic {encoded}"},
        )
        return res.get("data") if isinstance(res, dict) else None
    except Exception:
        return None


def main() -> None:
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    token = get_github_token()
    if not token:
        raise RuntimeError("No GitHub token available (set GITHUB_TOKEN or sign in with gh).")

    user_data = fetch_graphql(token, GITHUB_USER)
    contrib = user_data["contributionsCollection"]
    calendar = contrib["contributionCalendar"]
    repos = (user_data.get("repositories") or {}).get("nodes") or []

    commit_times, recent_langs = fetch_commit_times_and_recent_langs(token, GITHUB_USER, repos)
    activity_items = fetch_recent_activity(token, GITHUB_USER)

    lc_user = os.environ.get("LEETCODE_USER", "").strip()
    lc_data = fetch_leetcode(lc_user)
    waka_data = fetch_wakatime(os.environ.get("WAKATIME_API_KEY", "").strip())

    for mode in ("light", "dark"):
        write_and_validate(METRICS_DIR / f"calendar-{mode}.svg", render_calendar(mode, calendar, contrib))
        write_and_validate(METRICS_DIR / f"languages-indepth-{mode}.svg", render_languages(mode, repos, recent_langs))
        write_and_validate(METRICS_DIR / f"habits-{mode}.svg", render_habits(mode, commit_times))
        write_and_validate(METRICS_DIR / f"recent-activity-{mode}.svg", render_recent_activity(mode, activity_items))
        write_and_validate(METRICS_DIR / f"leetcode-{mode}.svg", render_leetcode(mode, lc_user, lc_data))
        write_and_validate(METRICS_DIR / f"wakatime-{mode}.svg", render_wakatime(mode, waka_data))

    print("Updated all live Light & Dark iOS Glassmorphism telemetry SVGs.")


if __name__ == "__main__":
    main()
