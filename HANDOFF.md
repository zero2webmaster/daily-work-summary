# Handoff — Daily Work Summary

**Last session:** 2026-12-10 | **Version:** 2.3.0

## What this project is

A GitHub Actions cron that emails Kerry a daily digest of his commits across all
Z2W repos (target 23:00 ET). 3-layer architecture: directives (SOPs) →
orchestration → deterministic Python in `.github/scripts/`. Delivery: email
(Gmail SMTP) plus optional Slack/Discord. An Uptime Kuma Push heartbeat
guards against silent outages. A separate monthly **Portfolio Stats** workflow
writes `stats/portfolio-YYYY-MM.json` into the `z2w-agent-coordination` repo for
https://agents.z2w.us/portfolio

## 2026-12-10 (v2.3.0, Kerry's Mac): weekly and monthly summaries

- Sunday night: weekly email (Mon–Sun). Last day of the month: monthly email. Built from `summaries/` by `.github/scripts/rollup_summary.py`, run as extra steps at the end of the nightly job; saved in `rollups/`. Manual workflow: "Weekly and Monthly Summary". SOP: directive Step 7.
- First real ones: Sun 2026-12-13 (weekly), Thu 2026-12-31 (monthly). Check they arrived.
- Kerry set the `PAT_GITHUB` token's expiry to 2027-12-10.

## 2026-12-10 (v2.2.1, Kerry's Mac): verification only, no code change

- **v2.2.0 confirmed:** Nov 25 – Dec 9 emails sent 23:20–23:26 ET. December: 3 runs a day. November: 5 a day, by design (both clock hours run in March and November).
- **v1.15.1 confirmed:** 0 failed runs out of 198 since Nov 1; correct send times across the Nov 1 clock change.
- **GitHub token OK** after Kerry's Dec 7 token clean-up (`videomigrator-dashboard`'s bulletin FYI): `PAT_GITHUB` last set 2026-03-11; Dec 8–9 emails include private repos.
- **Tags v2.1.0, v2.1.1, v2.2.0 pushed** (cloud sessions cannot push tags; a laptop session has to).
- 11/11 test suites pass.

## Outstanding

Nothing urgent. The core is stable; every remaining item is optional or waits on Kerry:

1. **Post-Core Improvements** in ROADMAP (repo-pattern filters, commit impact, editor widget). Weekly/monthly rollups done in v2.3.0. None requested by Kerry yet; ask before building.
2. Slack and Discord delivery are built but never tested live (needs webhook secrets set and `DELIVERY_METHOD` changed).
3. Session-metrics hook is OFF at Kerry's request (2026-09-23). Do not re-add it.
4. **If a cloud session ships a version**, the next laptop session pushes its tag: `git tag -a vX.Y.Z COMMIT -m "vX.Y.Z" && git push origin vX.Y.Z`
5. Re-open the outside timer (ROADMAP "Send Time: External Trigger") only if delivery drifts past ~00:30 ET for several nights.

## Read first

`STATUS.md` → `ROADMAP.md` → `directives/generate_daily_summary.md` /
`directives/generate_portfolio_stats.md`.

## Starting prompt

> Review the bulletin and proceed with roadmap priorities. Read HANDOFF.md,
> STATUS.md and ROADMAP.md first.
