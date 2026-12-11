"""Tests for the weekly and monthly summaries (.github/scripts/rollup_summary.py).

Covers:
  * which nights are due (Sunday -> weekly, month end -> monthly, both at once);
  * the period windows and the "last complete period" default for manual runs;
  * parsing a daily archive file: section headings, the collapsed coordination
    line and "Across N repos" rollups, checked against EVERY real archive
    file's own headline total;
  * skill counting from the Skill Vault stats (no double counting, floor and
    stale flags);
  * the email: totals, most-commits-first order, owner shown only on a clash;
  * never building or sending the same period twice;
  * the nightly workflow runs it after the daily email and passes the
    covered date.

Run:  python3 execution/test_period_summary.py
"""

import os
import sys
import tempfile
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github" / "scripts"))

import rollup_summary as rs  # noqa: E402

failures: list[str] = []
checks = 0


def check(ok: bool, label: str) -> None:
    global checks
    checks += 1
    print(f"  {'✅' if ok else '❌'} {label}")
    if not ok:
        failures.append(label)


print("\nWhich nights are due")
check(rs.due_periods(date(2026, 12, 13)) == ["weekly"], "Sun 2026-12-13 -> weekly")
check(rs.due_periods(date(2026, 12, 31)) == ["monthly"], "Thu 2026-12-31 -> monthly")
check(rs.due_periods(date(2027, 1, 31)) == ["weekly", "monthly"], "Sun 2027-01-31 -> both")
check(rs.due_periods(date(2026, 12, 9)) == [], "Wed 2026-12-09 -> nothing")
check(rs.due_periods(date(2028, 2, 29)) == ["monthly"], "leap day 2028-02-29 -> monthly")
check(rs.due_periods(date(2027, 2, 28)) == ["weekly", "monthly"], "Sun 2027-02-28 -> both")

print("\nPeriod windows")
check(rs.period_start("weekly", date(2026, 12, 13)) == date(2026, 12, 7), "week is Mon-Sun")
check(rs.period_start("monthly", date(2026, 12, 31)) == date(2026, 12, 1), "month starts on the 1st")
check(rs.default_end("weekly", date(2026, 12, 10)) == date(2026, 12, 6), "manual weekly on Thu -> last Sunday")
check(rs.default_end("weekly", date(2026, 12, 13)) == date(2026, 12, 6), "manual weekly on a Sunday -> the Sunday before")
check(rs.default_end("weekly", date(2026, 12, 14)) == date(2026, 12, 13), "manual weekly on Mon -> yesterday")
check(rs.default_end("monthly", date(2026, 12, 10)) == date(2026, 11, 30), "manual monthly -> last month")
check(rs.default_end("monthly", date(2027, 1, 1)) == date(2026, 12, 31), "manual monthly on Jan 1 -> December")

print("\nSubjects")
check(rs.email_subject("weekly", date(2026, 12, 7), date(2026, 12, 13))
      == "Weekly Work Summary — Mon Dec 07 – Sun Dec 13, 2026", "weekly subject")
check(rs.email_subject("weekly", date(2026, 12, 28), date(2027, 1, 3))
      == "Weekly Work Summary — Mon Dec 28, 2026 – Sun Jan 03, 2027", "week across New Year names both years")
check(rs.email_subject("monthly", date(2026, 11, 1), date(2026, 11, 30))
      == "Monthly Work Summary — November 2026", "monthly subject")

print("\nParsing a daily file")
SAMPLE = (
    '<!-- daily-summary/v2 covers="2026-12-09" --><div>'
    "<p><strong>9 commits</strong> across <strong>6 repos</strong></p>"
    "<h2>zero2webmaster</h2>"
    "<h3>event-engine (3 commits)</h3><ul><li>x</li></ul>"
    "<h3>accounts (1 commit)</h3>"
    "<p><strong>z2w-agent-coordination:</strong> 2 coordination commits<br />"
    "<em>theme</em></p>"
    "<p><strong>Across 2 repos</strong> — Coordination block: replace<br />\n"
    "<em>ai-studio, backup-engine</em></p>"
    "<h2>kerrykriger</h2>"
    "<h3>event-engine (1 commit)</h3>"
    "</div>"
)
day = rs.parse_daily_html(SAMPLE, date(2026, 12, 9))
check(day.repos == {
    "zero2webmaster/event-engine": 3,
    "zero2webmaster/accounts": 1,
    "zero2webmaster/z2w-agent-coordination": 2,
    "zero2webmaster/ai-studio": 1,
    "zero2webmaster/backup-engine": 1,
    "kerrykriger/event-engine": 1,
}, "headings, collapsed line, rollup and second owner all counted")
check(day.commits == 9 and not day.mismatch, "parse agrees with the headline")
broken = rs.parse_daily_html(SAMPLE.replace("(3 commits)", "(3 commitz)"), date(2026, 12, 9))
check(broken.mismatch, "a section the parser cannot read is reported as a mismatch")

archive = sorted((ROOT / "summaries").glob("daily-summary-*.md"))
headlined = bad = 0
for p in archive:
    d = rs.parse_daily_html(p.read_text(encoding="utf-8"), date.fromisoformat(p.stem[-10:]))
    if d.headline_commits is None:
        continue
    headlined += 1
    if d.mismatch:
        bad += 1
        print(f"     mismatch: {p.name} parsed {d.commits}/{len(d.repos)}, "
              f"headline {d.headline_commits}/{d.headline_repos}")
check(headlined >= 200, f"real archive has headlined files to test against ({headlined})")
check(bad == 0, f"every real archive file parses to its own headline total ({headlined - bad}/{headlined})")

print("\nSkill counting")
STATS = {
    "as_of": "2026-12-13",
    "totals": {"skills": 50},
    "skill_created_on": {"new-a": "2026-12-08", "new-b": "2026-12-13", "old": "2026-06-12"},
    "skill_last_touch": {"new-a": "2026-12-10", "new-b": "2026-12-13", "old": "2026-12-09",
                         "older": "2026-12-01", "edge": "2026-12-07"},
}
sk = rs.skill_counts(STATS, date(2026, 12, 7), date(2026, 12, 13))
check(sk.created == ["new-a", "new-b"], "created = skills first made in the week")
check(sk.improved == ["edge", "old"], "improved = edited in the week, not new, counted once each")
check(not sk.improved_is_floor and not sk.stale, "stats dated the last day: exact, not stale")
sk2 = rs.skill_counts({**STATS, "as_of": "2026-12-20"}, date(2026, 12, 7), date(2026, 12, 13))
check(sk2.improved_is_floor, "stats newer than the week: improved count marked 'at least'")
sk3 = rs.skill_counts({**STATS, "as_of": "2026-12-11"}, date(2026, 12, 7), date(2026, 12, 13))
check(sk3.stale, "stats older than the week's end: marked with an as-of date")
check(rs.skill_counts({"as_of": "x"}, date(2026, 12, 7), date(2026, 12, 13)) is not None,
      "missing skill maps do not crash")

print("\nThe email")
d1 = rs.DayCounts(date(2026, 12, 7), {"z/b": 2, "z/a": 2, "z/c": 5})
d2 = rs.DayCounts(date(2026, 12, 8), {"z/a": 3, "k/c": 1})
out = rs.build_rollup("weekly", date(2026, 12, 7), date(2026, 12, 13), [d1, d2], sk)
check(out["total_commits"] == 13 and out["total_repos"] == 4, "totals across days")
check([r for r, _ in out["ranked"]] == ["z/a", "z/c", "z/b", "k/c"], "most commits first, ties by name")
check(">z/c<" in out["html"] and ">k/c<" in out["html"], "owner shown when two owners share a repo name")
check(">a<" in out["html"], "bare repo name otherwise")
check("2 new skills" in out["html"] and "2 skills improved" in out["html"], "skill line")
check("new-a, new-b" in out["html"], "new skills named")
check("Commits on 2 of 7 days" in out["html"], "active days")
check('font-size: 18px' in out["html"], "large readable text")
check(out["html"].startswith(rs.rollup_stamp("weekly", date(2026, 12, 7), date(2026, 12, 13))),
      "file starts with its period stamp")
empty = rs.build_rollup("weekly", date(2026, 12, 7), date(2026, 12, 13), [], None)
check("No commits this period" in empty["html"], "an empty week still builds")

print("\nNever built or sent twice")
with tempfile.TemporaryDirectory() as tmp:
    cwd = os.getcwd()
    os.chdir(tmp)
    saved_env = dict(os.environ)
    saved_fetch = rs.fetch_skill_stats
    try:
        Path("summaries").mkdir()
        Path("summaries/daily-summary-2026-12-13.md").write_text(SAMPLE, encoding="utf-8")
        rs.fetch_skill_stats = lambda: STATS
        out_file = Path(tmp) / "out.txt"
        os.environ.update({"ROLLUP_PERIOD": "auto", "ROLLUP_END_DATE": "2026-12-13",
                           "DELIVERY_METHOD": "email", "GITHUB_OUTPUT": str(out_file)})
        rs.main()
        first = out_file.read_text()
        check("weekly_file=rollups/weekly-summary-2026-12-13.md" in first, "Sunday night writes the weekly file")
        check("send_email=true" in first and "monthly_file" not in first, "emails weekly only")
        out_file.write_text("")
        rs.main()
        second = out_file.read_text()
        check("wrote=false" in second and "weekly_file" not in second, "second run the same night does nothing")
        out_file.write_text("")
        os.environ["ROLLUP_END_DATE"] = "2026-12-09"
        rs.main()
        check(out_file.read_text() == "", "a Wednesday does nothing")
        out_file.write_text("")
        os.environ.update({"ROLLUP_END_DATE": "2026-12-13", "WEEKLY_SUMMARY": "false"})
        rs.main()
        check("weekly_file" not in out_file.read_text(), "WEEKLY_SUMMARY=false turns it off")
        out_file.write_text("")
        os.environ.update({"ROLLUP_PERIOD": "weekly", "ROLLUP_FORCE": "true",
                           "WEEKLY_SUMMARY": "", "DELIVERY_METHOD": "none"})
        rs.main()
        got = out_file.read_text()
        check("weekly_file=" in got and "send_email=false" in got,
              "manual run rebuilds with force and does not email unless asked")
    finally:
        rs.fetch_skill_stats = saved_fetch
        os.environ.clear()
        os.environ.update(saved_env)
        os.chdir(cwd)

print("\nNightly workflow wiring")
wf = yaml.safe_load((ROOT / ".github/workflows/daily-summary.yml").read_text())
steps = wf["jobs"]["generate-and-send"]["steps"]
names = [s.get("name", "") for s in steps]
idx = {n: i for i, n in enumerate(names)}
roll = next((s for s in steps if s.get("id") == "rollup"), None)
check(roll is not None, "nightly job has the weekly/monthly step")
if roll:
    ri = steps.index(roll)
    check(ri > idx.get("Send email", 99) and ri > max(i for n, i in idx.items() if n.startswith("Heartbeat")),
          "it runs after the daily email and the heartbeat")
    check(roll["env"].get("ROLLUP_PERIOD") == "auto", "period chosen from the date")
    check("steps.summary.outputs.local_date" in roll["env"].get("ROLLUP_END_DATE", ""),
          "end date is the day the daily summary covers")
    check("should_run == 'true'" in roll.get("if", ""), "only on the night's real run")
sends = [s for s in steps if s.get("name") in {"Send weekly email", "Send monthly email"}]
check(len(sends) == 2 and all("send_email == 'true'" in s["if"] for s in sends),
      "weekly and monthly emails respect DELIVERY_METHOD")
manual = yaml.safe_load((ROOT / ".github/workflows/rollup-summary.yml").read_text())
check(manual.get("concurrency", {}).get("group") == "daily-work-summary",
      "manual workflow queues behind the nightly job")

print(f"\n{checks - len(failures)}/{checks} checks passed")
sys.exit(1 if failures else 0)
