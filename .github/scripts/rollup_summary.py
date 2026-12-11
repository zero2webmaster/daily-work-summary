#!/usr/bin/env python3
"""
Weekly and Monthly Work Summary (v2.3.0)

Adds up the daily archive (`summaries/daily-summary-YYYY-MM-DD.md`) over a
week or a month and writes one short email: how many repos got commits, how
many commits in total, how many skills were created and improved, and every
repo that got a commit, most commits first.

Kerry, 2026-12-10: "Weekly gets sent on a sunday night. Monthly on the last
day of month."

Why it reads the archive instead of asking GitHub again:
  * the archive is exactly what the daily emails said, so the week can never
    disagree with the seven emails it adds up;
  * it costs no GitHub API calls and no AI calls;
  * each daily file states its own total ("97 commits across 22 repos"), so
    every day's parse is checked against that headline and a mismatch is
    reported in the email rather than silently miscounted.

Skills come from the Skill Vault stats file in the coordination repo
(`skill_created_on` and `skill_last_touch`), NOT from adding up each day's
"N improved", which would count a skill edited on three days three times.

How it runs:
  * Nightly: the Daily Work Summary workflow calls this with ROLLUP_PERIOD=auto
    and ROLLUP_END_DATE=<the day the daily summary covers>. A Sunday builds
    the weekly summary (Mon-Sun); the last day of a month builds the monthly
    one (1st-last). Both can happen on the same night.
  * By hand: the "Weekly and Monthly Summary" workflow, ROLLUP_PERIOD=weekly
    or monthly, optional ROLLUP_END_DATE, ROLLUP_SEND_EMAIL to choose whether
    to email the result.

Output files go to `rollups/`, NOT `summaries/`: the command center lists
`summaries/` and expects only daily files there.

Settings read:
  ROLLUP_PERIOD      auto | weekly | monthly   (default auto)
  ROLLUP_END_DATE    YYYY-MM-DD, last day covered (default: see below)
  ROLLUP_SEND_EMAIL  true/false, manual runs only (default false)
  ROLLUP_FORCE       true to rebuild a file that already exists
  WEEKLY_SUMMARY     set to false to turn the weekly summary off
  MONTHLY_SUMMARY    set to false to turn the monthly summary off
  DELIVERY_METHOD    nightly runs email only when it includes "email"
"""

from __future__ import annotations

import calendar
import html
import json
import os
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_summary import (  # noqa: E402
    COORDINATION_REPO,
    HTML_FONT_SIZE,
    SKILL_VAULT_STATS_PATH,
    SUMMARY_DIR,
    _get_email_timezone,
    get_github_client,
    parse_delivery_methods,
)

ROLLUP_DIR = "rollups"
ROLLUP_SCHEMA = "work-rollup/v1"
REPO_LINK_COLOR = "#f5821f"

# Document-order tokens in a daily archive file. Each repo with commits shows
# up as exactly one of: a section heading, the collapsed coordination line, or
# a name inside an "Across N repos" rollup (those repos have one commit each,
# by construction: see find_rollup_groups in generate_summary.py).
_TOKEN_RE = re.compile(
    r"<h2>(?P<owner>[^<]+)</h2>"
    r"|<h3>(?P<repo>[^<]+?) \((?P<count>\d+) commits?\)</h3>"
    r"|<strong>(?P<crepo>[^<:]+):</strong> (?P<ccount>\d+) coordination commits?"
    r"|<strong>Across (?P<n>\d+) repos</strong>.*?<em>(?P<names>[^<]+)</em>",
    re.S,
)
_HEADLINE_RE = re.compile(
    r"<strong>(\d+) commits?</strong> across <strong>(\d+) repos?</strong>"
)


# ------------------------------------------------------------------
# Periods
# ------------------------------------------------------------------

def is_last_day_of_month(d: date) -> bool:
    return d.day == calendar.monthrange(d.year, d.month)[1]


def period_start(period: str, end: date) -> date:
    if period == "weekly":
        return end - timedelta(days=6)
    if period == "monthly":
        return end.replace(day=1)
    raise ValueError(f"unknown period {period!r}")


def due_periods(end: date) -> list[str]:
    """Which summaries are due on the night that covers `end`."""
    due = []
    if end.weekday() == 6:  # Sunday
        due.append("weekly")
    if is_last_day_of_month(end):
        due.append("monthly")
    return due


def default_end(period: str, today: date) -> date:
    """Last COMPLETE period before today, for a manual run with no date."""
    if period == "weekly":
        # Most recent Sunday strictly before today.
        back = (today.weekday() + 1) % 7 or 7
        return today - timedelta(days=back)
    return today.replace(day=1) - timedelta(days=1)


def _flag(name: str, default: bool) -> bool:
    raw = (os.environ.get(name) or "").strip().lower()
    if not raw:
        return default
    return raw in {"1", "true", "yes", "on"}


# ------------------------------------------------------------------
# Reading the daily archive
# ------------------------------------------------------------------

@dataclass
class DayCounts:
    day: date
    repos: dict[str, int] = field(default_factory=dict)  # "owner/repo" -> commits
    headline_commits: int | None = None
    headline_repos: int | None = None

    @property
    def commits(self) -> int:
        return sum(self.repos.values())

    @property
    def mismatch(self) -> bool:
        """True when the parsed numbers disagree with the file's own headline."""
        if self.headline_commits is None:
            return False
        return (self.commits != self.headline_commits
                or len(self.repos) != self.headline_repos)


def parse_daily_html(text: str, day: date) -> DayCounts:
    out = DayCounts(day=day)
    m = _HEADLINE_RE.search(text)
    if m:
        out.headline_commits, out.headline_repos = int(m.group(1)), int(m.group(2))

    owner = "unknown"
    for tok in _TOKEN_RE.finditer(text):
        if tok.group("owner"):
            owner = html.unescape(tok.group("owner")).strip()
        elif tok.group("repo"):
            name = html.unescape(tok.group("repo")).strip()
            out.repos[f"{owner}/{name}"] = out.repos.get(f"{owner}/{name}", 0) + int(tok.group("count"))
        elif tok.group("crepo"):
            name = html.unescape(tok.group("crepo")).strip()
            out.repos[f"{owner}/{name}"] = out.repos.get(f"{owner}/{name}", 0) + int(tok.group("ccount"))
        elif tok.group("names"):
            for name in html.unescape(tok.group("names")).split(","):
                name = name.strip()
                if name:
                    out.repos[f"{owner}/{name}"] = out.repos.get(f"{owner}/{name}", 0) + 1
    return out


def read_days(start: date, end: date, summary_dir: Path) -> list[DayCounts]:
    """One DayCounts per day that has an archive file. A missing file means a
    day with no commits (those are never committed) or a missed nightly run."""
    days = []
    d = start
    while d <= end:
        path = summary_dir / f"daily-summary-{d.isoformat()}.md"
        if path.exists():
            days.append(parse_daily_html(path.read_text(encoding="utf-8"), d))
        d += timedelta(days=1)
    return days


# ------------------------------------------------------------------
# Skill Vault
# ------------------------------------------------------------------

@dataclass
class SkillCounts:
    created: list[str]
    improved: list[str]
    total: int | None
    as_of: str | None
    improved_is_floor: bool  # stats are newer than the period: count may be low
    stale: bool              # stats are older than the period's last day


def skill_counts(stats: dict, start: date, end: date) -> SkillCounts | None:
    if not isinstance(stats, dict):
        return None
    created_on = stats.get("skill_created_on") or {}
    last_touch = stats.get("skill_last_touch") or {}
    if not isinstance(created_on, dict) or not isinstance(last_touch, dict):
        return None
    s, e = start.isoformat(), end.isoformat()

    created = sorted(k for k, v in created_on.items() if isinstance(v, str) and s <= v <= e)
    # A skill whose LAST edit falls in the period was edited in the period.
    # If the stats were produced after the period ended, a skill edited both
    # in the period and afterwards is missed, so the number is a floor.
    improved = sorted(
        k for k, v in last_touch.items()
        if isinstance(v, str) and s <= v <= e and k not in set(created)
    )
    as_of = stats.get("as_of")
    total = (stats.get("totals") or {}).get("skills")
    return SkillCounts(
        created=created,
        improved=improved,
        total=total,
        as_of=as_of,
        improved_is_floor=bool(as_of and as_of > e),
        stale=bool(as_of and as_of < e),
    )


def fetch_skill_stats() -> dict | None:
    """Never raises: the skill line is optional, the repo list is the point."""
    try:
        g = get_github_client()
        content = g.get_repo(COORDINATION_REPO).get_contents(SKILL_VAULT_STATS_PATH)
        return json.loads(content.decoded_content.decode("utf-8"))
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        print(f"  Skill Vault stats: skipped ({type(e).__name__}: {e})")
        return None


# ------------------------------------------------------------------
# Building the email
# ------------------------------------------------------------------

def rollup_stamp(period: str, start: date, end: date) -> str:
    return f'<!-- {ROLLUP_SCHEMA} period="{period}" covers="{start}..{end}" -->'


def rollup_path(period: str, start: date, end: date) -> Path:
    if period == "weekly":
        return Path(ROLLUP_DIR) / f"weekly-summary-{end.isoformat()}.md"
    return Path(ROLLUP_DIR) / f"monthly-summary-{start.strftime('%Y-%m')}.md"


def _fmt_day(d: date) -> str:
    return d.strftime("%a %b %d")


def period_label(period: str, start: date, end: date) -> str:
    if period == "monthly":
        label = start.strftime("%B %Y")
        if not is_last_day_of_month(end):
            label += f" (through {end.strftime('%b %d')})"
        return label
    if start.year == end.year:
        return f"{_fmt_day(start)} – {_fmt_day(end)}, {end.year}"
    return f"{_fmt_day(start)}, {start.year} – {_fmt_day(end)}, {end.year}"


def email_subject(period: str, start: date, end: date) -> str:
    title = "Weekly" if period == "weekly" else "Monthly"
    return f"{title} Work Summary — {period_label(period, start, end)}"


def _plural(n: int, word: str) -> str:
    return f"{n:,} {word}{'' if n == 1 else 's'}"


def _display_names(keys: list[str]) -> dict[str, str]:
    """Show bare repo names; add the owner only when two owners share a name."""
    by_name = defaultdict(set)
    for k in keys:
        owner, name = k.split("/", 1)
        by_name[name].add(owner)
    return {k: (k if len(by_name[k.split("/", 1)[1]]) > 1 else k.split("/", 1)[1]) for k in keys}


def build_rollup(period: str, start: date, end: date, days: list[DayCounts],
                 skills: SkillCounts | None) -> dict[str, Any]:
    totals: dict[str, int] = defaultdict(int)
    for d in days:
        for repo, n in d.repos.items():
            totals[repo] += n
    total_commits = sum(totals.values())
    ranked = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0].split("/", 1)[1].lower()))
    names = _display_names([k for k, _ in ranked])
    period_days = (end - start).days + 1
    active_days = [d for d in days if d.commits > 0]
    title = "Weekly" if period == "weekly" else "Monthly"
    label = period_label(period, start, end)

    p = []
    p.append(f"<h1>{title} Work Summary — {html.escape(label)}</h1>")
    p.append(
        f"<p><strong>{_plural(total_commits, 'commit')}</strong> across "
        f"<strong>{_plural(len(totals), 'repo')}</strong></p>"
    )

    if skills is not None:
        improved = f"{len(skills.improved):,}"
        if skills.improved_is_floor:
            improved = f"at least {improved}"
        line = (
            f"🧠 <strong>Skill Vault:</strong> {_plural(len(skills.created), 'new skill')}, "
            f"{improved} skill{'' if len(skills.improved) == 1 else 's'} improved"
        )
        if skills.total is not None:
            line += f" · {skills.total:,} skills total"
        if skills.stale and skills.as_of:
            line += f" <em>(Vault stats as of {html.escape(skills.as_of)})</em>"
        p.append(f"<p>{line}</p>")
        if skills.created:
            p.append(
                "<p><strong>New skills:</strong> "
                + ", ".join(html.escape(s) for s in skills.created) + "</p>"
            )

    p.append(f"<p>Commits on {len(active_days)} of {period_days} days")
    if active_days:
        busiest = max(active_days, key=lambda d: d.commits)
        p[-1] += f" · busiest day {_fmt_day(busiest.day)} ({_plural(busiest.commits, 'commit')})"
    p[-1] += "</p>"

    p.append("<hr />")
    if ranked:
        p.append("<h2>Every repo with a commit</h2>")
        rows = []
        for i, (repo, n) in enumerate(ranked, 1):
            url = f"https://github.com/{repo}"
            rows.append(
                "<tr>"
                f'<td style="padding: 4px 12px 4px 0; color: #666; text-align: right;">{i}</td>'
                f'<td style="padding: 4px 16px 4px 0;"><a href="{url}" style="color: {REPO_LINK_COLOR};">'
                f"{html.escape(names[repo])}</a></td>"
                f'<td style="padding: 4px 0; text-align: right;"><strong>{n:,}</strong></td>'
                "</tr>"
            )
        p.append(
            f'<table style="border-collapse: collapse; font-size: {HTML_FONT_SIZE};">'
            '<tr><th style="text-align: right; padding: 4px 12px 4px 0;">#</th>'
            '<th style="text-align: left; padding: 4px 16px 4px 0;">Repo</th>'
            '<th style="text-align: right; padding: 4px 0;">Commits</th></tr>'
            + "".join(rows) + "</table>"
        )
    else:
        p.append("<p>No commits this period.</p>")

    notes = []
    bad = [d for d in days if d.mismatch]
    if bad:
        notes.append(
            "The repo list for "
            + ", ".join(_fmt_day(d.day) for d in bad)
            + " did not add up to that day's email total, so those days may be miscounted."
        )
    p.append("<hr />")
    for n in notes:
        p.append(f'<p style="color: #b00;">{html.escape(n)}</p>')
    p.append(
        "<p>Added up from the daily summaries at "
        '<a href="https://github.com/zero2webmaster/daily-work-summary/tree/main/summaries" '
        f'style="color: {REPO_LINK_COLOR};">github.com/zero2webmaster/daily-work-summary</a>. '
        "Days with no file had no commits, or the nightly email was missed.</p>"
    )
    now = datetime.now(_get_email_timezone())
    p.append(f"<p><em>Covers {html.escape(label)} · generated {now.strftime('%Y-%m-%d %H:%M %Z')}</em></p>")

    body = "\n".join(p)
    doc = (
        f"{rollup_stamp(period, start, end)}"
        f'<div style="font-size: {HTML_FONT_SIZE}; line-height: 1.6;">\n{body}\n</div>\n'
    )
    return {
        "html": doc,
        "subject": email_subject(period, start, end),
        "total_commits": total_commits,
        "total_repos": len(totals),
        "ranked": ranked,
        "mismatched_days": [d.day.isoformat() for d in bad],
    }


# ------------------------------------------------------------------
# Main
# ------------------------------------------------------------------

def _write_outputs(values: dict[str, str]) -> None:
    path = os.environ.get("GITHUB_OUTPUT")
    if not path:
        return
    with open(path, "a") as fh:
        for k, v in values.items():
            fh.write(f"{k}={v}\n")


def main() -> int:
    print("=" * 50)
    print("Weekly / Monthly Work Summary")
    print("=" * 50)

    period_raw = (os.environ.get("ROLLUP_PERIOD") or "auto").strip().lower()
    end_raw = (os.environ.get("ROLLUP_END_DATE") or "").strip()
    force = _flag("ROLLUP_FORCE", False)
    today = datetime.now(_get_email_timezone()).date()

    if period_raw == "auto":
        if not end_raw:
            print("ROLLUP_PERIOD=auto needs ROLLUP_END_DATE (the day the daily summary covers).")
            return 1
        end = date.fromisoformat(end_raw)
        periods = due_periods(end)
        # The nightly run emails exactly when the daily email would.
        send_email = "email" in parse_delivery_methods(os.environ.get("DELIVERY_METHOD"))
    elif period_raw in {"weekly", "monthly"}:
        end = date.fromisoformat(end_raw) if end_raw else default_end(period_raw, today)
        periods = [period_raw]
        send_email = _flag("ROLLUP_SEND_EMAIL", False)
    else:
        print(f"Unknown ROLLUP_PERIOD {period_raw!r}: use auto, weekly or monthly.")
        return 1

    if not _flag("WEEKLY_SUMMARY", True) and "weekly" in periods:
        print("Weekly summary turned off (WEEKLY_SUMMARY=false).")
        periods.remove("weekly")
    if not _flag("MONTHLY_SUMMARY", True) and "monthly" in periods:
        print("Monthly summary turned off (MONTHLY_SUMMARY=false).")
        periods.remove("monthly")

    if not periods:
        print(f"Nothing due for {end} ({end.strftime('%A')}).")
        return 0

    stats = fetch_skill_stats()
    outputs: dict[str, str] = {}
    for period in periods:
        start = period_start(period, end)
        path = rollup_path(period, start, end)
        stamp = rollup_stamp(period, start, end)
        if path.exists() and not force and stamp in path.read_text(encoding="utf-8"):
            print(f"{path} already exists for {start}..{end}: not rebuilding or resending.")
            continue

        days = read_days(start, end, Path(SUMMARY_DIR))
        skills = skill_counts(stats, start, end) if stats else None
        result = build_rollup(period, start, end, days, skills)

        path.parent.mkdir(exist_ok=True)
        path.write_text(result["html"], encoding="utf-8")
        print(f"\n{result['subject']}")
        print(f"  {result['total_commits']} commits across {result['total_repos']} repos "
              f"({len(days)} daily files read)")
        if skills:
            print(f"  skills: {len(skills.created)} created, {len(skills.improved)} improved "
                  f"(stats as of {skills.as_of})")
        for repo, n in result["ranked"]:
            print(f"    {n:>5}  {repo}")
        if result["mismatched_days"]:
            print(f"  WARNING: headline mismatch on {', '.join(result['mismatched_days'])}")
        print(f"  written to {path}")

        outputs[f"{period}_file"] = path.as_posix()
        outputs[f"{period}_subject"] = result["subject"]

    outputs["send_email"] = "true" if send_email else "false"
    outputs["wrote"] = "true" if any(k.endswith("_file") for k in outputs) else "false"
    _write_outputs(outputs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
