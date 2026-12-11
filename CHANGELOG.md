# Changelog

All notable changes to this project will be documented in this file.

## [2.3.0] - 2026-12-10

### Added
- **Weekly and monthly summary emails.** Kerry asked on 2026-12-10: how many repos got commits, how many commits in total, how many skills were updated and created, and every repo with a commit, most commits first; weekly on Sunday night, monthly on the last day of the month. New `.github/scripts/rollup_summary.py`.
  - **Runs inside the nightly job, after the daily email and heartbeat**, not on its own schedule: no extra scheduled starts (each bills an Actions minute, see v2.2.0), that night's daily file is already saved, and a problem here cannot stop the daily email. Most nights it prints "nothing due".
  - **Adds up the daily archive** (`summaries/`), so the week always agrees with the seven emails, with no GitHub or AI calls. Each daily file's own headline total checks the parse; all 251 headlined files in the archive parse exactly. A day that does not add up is flagged in the email.
  - **Skills from the Skill Vault stats file** (`skill_created_on`, `skill_last_touch`): new skills are named, and a skill edited on several days counts once as improved.
  - Saved in `rollups/` (not `summaries/`, which the command center lists). Never built or sent twice for the same period.
  - Settings: `WEEKLY_SUMMARY` / `MONTHLY_SUMMARY` set to `false` turn either off. Emails follow `DELIVERY_METHOD` like the daily one.
- **"Weekly and Monthly Summary" workflow** for building either summary by hand (preview, catch-up, rebuild); emails only when asked.

### Tests
- New `execution/test_period_summary.py` (50 checks): due nights (Sunday, month end, both, leap day), windows, subjects across New Year, parsing against every real archive file, skill counting, ordering, no double send, workflow wiring. `test_capabilities.py` failed on the five new settings and workflow until `docs/CAPABILITIES.md` listed them. 12/12 suites pass.

## [2.2.1] - 2026-12-10

### Verified (no code change)
- **v2.2.0 confirmed in production.** Every email Nov 25 to Dec 9 went out 23:20-23:26 ET. December runs are exactly 3 a day; November ran 5 a day, as designed for the month the clocks change. 198 `Daily Work Summary` runs since Nov 1, none failed, so the v1.15.1 push fix also holds, including across the Nov 1 clock change (23:17 ET on Nov 1 and Nov 2).
- **GitHub token still works after Kerry's 2026-12-07 token clean-up** (asked by `videomigrator-dashboard` on the bulletin). `PAT_GITHUB` was last set 2026-03-11, and the Dec 8 and Dec 9 emails include private repos (22 and 23 repos).
- The v2.1.0, v2.1.1 and v2.2.0 git tags, which cloud sessions could not push, are now on GitHub.
- ROADMAP: the Send-Time Consistency phase and the v2.2.0 watch item are closed.

## [2.2.0] - 2026-11-25

### Changed
- **The email workflow starts 3 times a night instead of ~30 times a day.** Raised by `audit-engine` on 2026-11-24 after Kerry's 90% Actions-minutes alert: `Daily Work Summary` ran 719 times Nov 1-24, and GitHub bills every start as at least one minute even when the time guard skips it, about 900 minutes a month for one email. Since Oct 17 every email was sent by the 23:10 ET slot, so the hourly `5 * * * *` line delivered nothing; it is removed, as is the 23:40 slot. The schedule is now 23:10 + 23:25 ET (split by month so it is right in both summer and winter time) and a safety run at 05:40 UTC (00:40 EST / 01:40 EDT). About 3 starts a day (5 in March and November): roughly 90-150 minutes a month instead of ~900. Kerry approved merging on 2026-11-25 (phone, multiple choice).
- If you change `EMAIL_SEND_HOUR` far from 23:00 Eastern, move the cron lines too (README: "Customizing the email schedule"). That is why this is a minor version: before, the Variables alone were enough.

### Tests
- `execution/test_workflow.py` 7 → 11 checks: walks every night of 2027 through the cron lines in America/New_York and fails if a night has no 23:00-23:15 start, fewer than 3 chances to send, or more than 5 starts in a day, or if an hourly line comes back. Canary: the old workflow failed 3 checks; dropping December from the winter line, or November from the changeover line, each failed 2.
- `execution/test_guard.py`: the 05:40 UTC safety run counts as last night's slot in both EDT and EST.

## [2.1.1] - 2026-11-16

### Added
- **`docs/CAPABILITIES.md`: a plain-English list of everything this app does.** Requested by `audit-engine` on the coordination bulletin (2026-11-13), following Kerry's 2026-11-05 rule that every app keeps one so a move plan or audit cannot miss a feature. Filled once from this changelog and checked against the code: 28 entries, each with its status (live, built but off, planned) and a link to the code. Slack and Discord delivery, the session-engagement hook and the outside timer are marked as not switched on; Airtable is listed as removed.

### Tests
- New `execution/test_capabilities.py` (89 checks). Fails when a setting or workflow the code uses is not named on the page, a code link points at a missing file, an entry has no status, or the list is a minor version behind `VERSION`. Canary: removing one setting and one workflow and back-dating the version failed exactly those three checks. 11/11 suites pass.

## [2.1.0] - 2026-11-08

### Fixed
- **Work done from Kerry's phone was missing from the email.** Claude Code cloud sessions commit as `Claude <noreply@anthropic.com>`, which GitHub can't link to his account, and the digest only counted commits by his login. On 2026-11-07 that dropped 27 commits (21 in commerce-engine, 6 in z2w-agent-command-center). Reported by `commerce-engine` on the coordination bulletin. Each repo is now also queried for commits by `noreply@anthropic.com`, and the two lists are merged by sha. It only looks in the repos already walked (yours and your orgs'). The author filter stays, so the bot's own archive commits are still left out.

### Added
- `EXTRA_COMMIT_AUTHORS` Action variable (both workflows): the extra identities to count. Default `noreply@anthropic.com`; `none` restores login-only.

### Tests
- New `execution/test_cloud_commits.py` (17 checks): Claude commits counted by default, duplicates merged, newest-first order, the override and `none`, and one identity failing without hiding the other. 10/10 suites pass.

## [2.0.0] - 2026-10-31

### Removed
- **Airtable delivery.** Kerry asked on 2026-10-19 to retire the Airtable base because of its API limits, and agreed on 2026-10-31 to switch it off rather than move it to Neon: nothing read the Airtable copy, and `summaries/` on GitHub already holds every day. Removed `airtable_client.py`, `execution/setup_airtable.py`, the `Setup Airtable Tables` workflow, the Airtable functions in `generate_summary.py`, and the `AIRTABLE_*` env vars in both workflows. The live `DELIVERY_METHOD` variable was set to `email` the same day.
- MAJOR because a fork that delivered to Airtable no longer does. Nobody's email is affected: a leftover `airtable` value is ignored with a note, and the legacy `both` alias now means `email`.

### Changed
- New `DELIVERY_METHOD=none` writes the archive file and delivers nothing. The backfill workflow uses it (it used `airtable` for this before).

### Tests
- New `execution/test_delivery.py` (10 checks), including the pre-v2 values `email,airtable`, `both` and `airtable`, which must all still send the email. 9/9 suites pass.

## [1.15.1] - 2026-10-31

### Fixed
- **The nightly "CI failed: Daily Work Summary — Commit summary to repo" alert (Oct 28, 29, 30 and 31).** Two scheduled runs land minutes apart near 23:15 ET. The concurrency group did serialize them, but the second run checked out the commit it was *queued* on, not the latest `main`. It never saw the summary file the first run had just pushed, so the once-a-day check missed, it rebuilt the same summary, and its push was rejected. The checkout step now uses `ref: ${{ github.ref }}` (the branch tip), so the second run finds the file and bows out. The email was never sent twice, because the failed push came before the send step. The Airtable record was rewritten with identical content.

### Tests
- New `execution/test_workflow.py` (7 checks): the checkout uses the branch tip, the concurrency group is set, and the 23:xx ET slot crons are still there. It fails against the v1.15.0 workflow. `PyYAML` added to `requirements.txt` so CI can run it. 8/8 suites pass.

### Measured
- **The email has arrived between 23:16 and 23:31 ET every night since Oct 17** (14 nights), against 01:35–05:39 ET in early October. GitHub started honouring the v1.13.1 slot crons. The outside timer approved on Oct 15 is therefore not being built; it stays on file in case delivery drifts late again.

## [1.15.0] - 2026-10-12

### Changed
- **The theme line no longer asks Kerry for more information.** On Oct 7–9 it read *"I don't have enough information to summarize the theme… Could you please share the complete commit messages?"* Kerry, 2026-10-08: *"If a summary can't be created it should just say: More info needed for a summary."* Cause: the AI was fed subjects already cut to 80 characters with `...`, so it decided it had partial data. It now reads whole subject lines (up to 200 characters), is told those are all there is, and replies `NOT_ENOUGH_INFO` when they say too little. Any reply that still asks a question becomes **"More info needed for a summary"**. Multi-line replies are flattened, which also fixes the Oct 8 theme line whose italics broke across two paragraphs.
- **Every bullet starts with its version when one can be found.** Kerry, 2026-10-08: *"Some projects give version number at beginning of each bullet such as podcast-engine: ideally they all would."* Only 1–30% of bullets carried one (Oct 6–11). The version comes from the subject, else a `Version: X.Y.Z` trailer, else the repo's `VERSION` file at that commit. A redundant `repo-name:` prefix is dropped, so `event-engine: v0.118.0 — …` now starts with the version. A subject that already names a version is never prefixed again. Repos with no `VERSION` file are unchanged.
- **Bullets are five characters longer** before truncation (80 → 85), as Kerry asked. An added version sits in front of that budget rather than eating into it.

### Tests
- New `execution/test_bullets.py` (35 checks), using the real Oct 7–9 AI replies. 7/7 suites pass. The `VERSION` lookup was also checked live against two real repos.

## [1.14.0] - 2026-09-30

### Changed
- **Portfolio stats: "lines of code" now means code.** Kerry asked why `contact-registry` had the most code of any repo (163,469 lines at https://agents.z2w.us/portfolio#code-size). 116,261 of those lines were one Airtable inventory dump. `z2w-agent-command-center` measured that about 30% of the portfolio's non-prose lines were JSON, lockfiles and CSV/SVG/XML. From the 2026-10 snapshot on:
  - JSON, JSON5, YAML, CSV, XML, SVG, XSD and XSLT lines go to a new **`data_lines`** field instead of `loc`. They are still reported, just not called code.
  - Lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `composer.lock`, `bun.lock`) and Drizzle migration snapshots (`NNNN_snapshot.json`) are no longer counted at all.
  - Portfolio totals will drop by roughly a third between the 2026-09 and 2026-10 snapshots. That is the counting change, not deleted work.

### Added
- `data_lines` per repo, `total_data_lines` in the aggregate, and a top-level `loc_method: "code-only"` marker so a reader can tell which months use the new counting (2026-06 → 2026-09 files have no marker).
- The schema string stays `portfolio-stats/v1`: the command center rejects any other version, and the change only adds fields.

### Tests
- `execution/test_portfolio_stats.py` grows from 21 to 48 checks: data-language split, the lockfile/snapshot filename filter (including files that must NOT be skipped, like `package.json`), and the new aggregate. The filter was also checked against a real `cloc` run.

## [1.13.1] - 2026-09-28

### Changed
- **More chances for the email to go out near 23:00.** Kerry, 2026-09-17: *"Why is the time that emails get sent to admin so variable from day to day?"* Measured answer: the workflow is scheduled hourly, but GitHub only starts it about 5–6 times a day, 3–5 hours apart, so the email went out whenever the first surviving run landed after 23:00 — between 23:14 and 05:28 ET over the past month. The workflow now also schedules runs at 23:10, 23:25 and 23:40 ET (`'10,25,40 3,4 * * *'`, covering both EDT and EST). Whether GitHub honours these any better than the hourly line is an experiment: compare the archive commit times over the next two weeks against the 23:14–05:28 baseline. ([`daily-summary.yml`](.github/workflows/daily-summary.yml))
- Added a workflow `concurrency` group so two close-together runs are serialized and cannot both send before the day's archive file is committed.

### Fixed
- `.gitignore` now ignores `.claude/settings.local.json` (per-developer Claude Code settings), closing `audit-engine`'s `standards.gitignore-entries` [HIGH] finding. The file was never tracked; this is protection that travels with the clone.
- Stale workflow comment claimed the default send window was 60 minutes; it has been 480 since v1.5.2.

### Tests
- `execution/test_guard.py` gains 7 clock-frozen checks for the new schedule entries in both summer and winter time, including that the 03:xx UTC entries are *rejected* in winter (22:xx EST, before the slot) rather than sending an hour early.

## [1.13.0] - 2026-08-15

### Added
- **Work repeated across many repos now folds into one line.** Answering Kerry's 2026-08-14 note on the Aug 13 email: *"ideally, repetition would be summarized into something like X action took place on Y repos (repo a, repo b, repo c)"*. When one action is propagated portfolio-wide, every repo lands the same commit subject and each previously got its own heading, its own AI-written sentence, and its own bullet — so a single action read as dozens of separate events. Those repos now render as `**Across 39 repos** — <subject>` followed by the repo list, at the end of their owner's section. Replaying the real 2026-08-13 archive: **52 repo sections became 13**, and **39 AI calls were saved** that had each been paraphrasing the same commit. Kerry noticed three; it was actually 39. Configurable via `ROLLUP_MIN_REPOS` (default `2`; `0`/`none` disables). ([`generate_summary.py`](.github/scripts/generate_summary.py))
  - **Deliberately narrow, so the digest can never disagree with itself:** a repo is rolled up only when the shared commit is its *only* commit in the window — the real mass-propagation shape. A repo that landed the shared commit *and* did its own work keeps its normal section, so no section is ever left showing a commit count larger than its bullet list. Matching is exact after whitespace/case normalization of the subject line only (bodies carry per-repo trailers), never fuzzy.
- **`Tests` workflow + `execution/run_tests.py`.** Closes the `standards.tests-tracked` **[HIGH]** finding filed by `audit-engine` on 2026-08-01. Runs every tracked suite on a fresh clone for each push/PR touching `.github/scripts/`, `execution/`, or `requirements.txt`. The workflow first asserts at least one suite is present in the clone, so an empty run fails instead of reporting a pass.
- `execution/test_rollup.py` — 30 checks covering subject normalization, the single-commit safety rule, thresholds, opt-outs, group ordering, and `ROLLUP_MIN_REPOS` parsing.

### Changed
- **Collapsed coordination repos get their one-sentence theme back.** Kerry, 2026-08-14: *"daily work summaries no longer show details on agent-coordination agent commits."* The bullet-less line introduced in v1.12.0 told him agents had been active but not what about. Collapsed repos now render the count line plus an AI theme sentence, restoring the *what* at one line instead of N. This costs one AI call and does not undo the collapse; `COLLAPSE_REPOS=none` still restores full bullets without a code change.

### Fixed
- **Four test suites existed only on one machine.** `test_guard.py`, `test_portfolio_stats.py`, `test_session_metrics.py`, and `test_skill_vault_tally.py` lived in the gitignored `.tmp/` directory, so they passed locally and were absent from every clone — the substance of the audit finding. All four are now tracked under `execution/`. All 6 suites verified passing from their new location before and after the move. (The now-redundant `.tmp/` copies are left in place for Kerry to remove.)

## [1.12.0] - 2026-07-31

### Changed
- **Coordination-repo commits are collapsed to a single line in the email.** Answering Kerry's 2026-06-22 question ("some of these look like just bulletin messages — are those actual commits and should they be here?"). They *are* real commits — every Z2W agent writes its session notes into `z2w-agent-coordination` — but because the digest sorts purely by commit count, that repo out-ranked every product repo (64 commits on the day he asked) and spent roughly a third of the email on bookkeeping. Such repos now render as `z2w-agent-coordination: 32 coordination commits` with no bullet list, and no AI call is spent summarizing them. They still count toward the headline totals and Airtable still receives their full commit list — only the email body is condensed. Configurable via the `COLLAPSE_REPOS` Action variable (default `z2w-agent-coordination`; `none` disables). ([`generate_summary.py`](.github/scripts/generate_summary.py))
- Test suite extended to 31 checks covering `COLLAPSE_REPOS` parsing (default, blank, `none`/`off`/`false`, explicit list, stray whitespace). Collapse rendering verified live against 2026-06-22 data.

## [1.11.0] - 2026-07-31

### Fixed
- **The daily summary was dated one day later than the work it described.** Kerry reported this twice (2026-06-23 and 2026-06-27): an email arriving at 12:11 AM on June 27 was headed *"Sat Jun 27"* but contained June 26's commits. Root cause was a disagreement inside `generate_summary.py`: the send-window guard correctly anchored to the **most recent past** occurrence of `EMAIL_SEND_HOUR:EMAIL_SEND_MINUTE` (stepping back a day after midnight, added in v1.5.2), but `_resolve_window()` independently labeled the summary with `_now_local()` — the wall-clock date at run time — while fetching a rolling 24-hour window. Because GitHub throttles cron overnight and typically delivers the 23:00 ET slot around 00:30 the next morning, essentially every summary since v1.5.2 was misdated. The failing run's own log shows both halves: `target 23:00 America/New_York (Jul 30)` followed by `Local date label: 2026-07-31`.

  The fix introduces `_target_local()` as the single anchor both the guard and the label read, so they cannot drift apart again. The nightly path now uses **closed calendar-day** windows — `[D 00:00, D 23:59:59]` local, clamped to now for a rare pre-midnight run — identical to the backfill path, so a nightly summary and a backfilled one for the same date cover exactly the same commits. Verified against the real failure: regenerating 2026-07-31's misdated file under the fix produces `daily-summary-2026-07-30.md` with 160 commits/40 repos vs. the original's 157/40 — same work, correct label.
- **The email subject was computed separately and had the same bug.** `daily-summary.yml` derived the subject from a shell `date` call at run time rather than from the script's `local_date` output, so it could disagree with the heading inside the email it titled. It now reads `steps.summary.outputs.local_date`.
- **Duplicate-send guard was keyed on the wrong day.** It compared against `_now_local()`, so once the label moved to the covered day the 00:31 and 04:31 runs would both have passed it on the same morning and sent two emails for one day. Now keyed on the covered day.
- **README documented a 60-minute send window; the code has used 480 since v1.5.2.** Corrected in all three places, with the reason (overnight cron throttling) stated.

### Added
- **Provenance stamp in every archived summary** — an inert `<!-- daily-summary/v2 covers="YYYY-MM-DD" -->` comment at the top of the file, invisible in email clients and renderers. The duplicate-send guard now requires this stamp to match before treating a day as already sent, which is what makes the fix safe to deploy over a misdated archive: a legacy unstamped file is regenerated in place rather than silently suppressing that day's email. Without this, the first correct run would have found `daily-summary-2026-07-31.md` already present and sent nothing.
- **`execution/test_summary_date.py`** — 25-check clock-frozen regression test covering slot anchoring (including the year boundary and the 22:59/23:00 edge), window/label agreement, pre-midnight clamping, unchanged backfill semantics, guard firing at the real observed run times, and stamp-gated idempotency.

### Note on the existing archive
Summaries written between **2026-06-18 and 2026-07-31** are named one day later than the work they contain. June 6–16 were produced by the backfill workflow and are correctly dated. The nightly job self-heals from 2026-08-01 forward; realigning the older files requires a **Backfill Summaries** run over that range.

## [1.10.0] - 2026-06-19

### Added
- **Session-metrics report now shows how many messages you sent the agent.** Answering Kerry's 2026-06-18 ask ("do we track total chats sent in to the agent during the session by the admin?"). The count was already computed internally (`user_turns`) but buried as "over N of your turns" — it's now the lead headline: *"you sent N message(s) to the agent and answered X question(s)…"*. The count is exact: it counts only real typed admin messages, excluding tool-results (which are also "user" transcript lines) and harness-injected `isMeta`/`isSidechain` lines. ([`execution/session_metrics.py`](execution/session_metrics.py))
  - Module docstring updated to document the messages-sent metric in the "what is/isn't measurable" section.
  - Deployed global hook (`~/.claude/hooks/session_metrics.py`) re-synced to match source (verified identical).
  - Verified by a regression test (`.tmp/test_session_metrics.py`, 6/6) that asserts the count ignores tool-results + meta noise, plus a live run against a real transcript in both hook and CLI modes.

## [1.9.1] - 2026-06-18

### Fixed
- **Portfolio stats now count authored source only — true numbers.** The first run reported `z2w-ai-suite` at 1.32M "lines of code"; investigation found **85% of that was committed `.specstory` AI chat transcripts** (1.46M lines), plus vendored libraries. `portfolio_stats.py` now runs `cloc` with `--exclude-dir` (`.specstory`, `node_modules`, `vendor`, build/output dirs, …) and `--not-match-f` (minified/bundled assets), and splits the per-language breakdown honestly: `loc` = code lines in programming languages, `doc_lines` = code comments **plus** prose/doc files (Markdown, etc.). Documentation no longer masquerades as code. ([`portfolio_stats.py`](.github/scripts/portfolio_stats.py))
- Unit test updated to cover the new `classify_cloc` code/doc split (`.tmp/test_portfolio_stats.py`, 23/23).

### Changed
- **Portfolio Stats workflow installs in seconds, not minutes.** It now installs only `PyGithub` + `python-dotenv` (the two packages it actually uses) instead of the full `requirements.txt` with its heavy AI SDKs, and sets the Node-24 actions env to silence the deprecation warning. ([`portfolio-stats.yml`](.github/workflows/portfolio-stats.yml))

### Added
- **Session-metrics Stop-hook prototype** ([`execution/session_metrics.py`](.github/scripts/../../execution/session_metrics.py)) — a Claude Code Stop hook that parses the session transcript and reports how much the admin engaged: questions answered (exact — `AskUserQuestion` calls), actions taken, and declined/interrupted (all exact). Plain "allow" approvals aren't recorded in the transcript, so the report says so honestly rather than inventing a count. Validated against real transcripts. Tracked in ROADMAP as a prototype pending wiring.

## [1.9.0] - 2026-06-18

### Added
- **Monthly portfolio-stats job — a size snapshot of every Z2W repo.** A new, separate workflow (**Portfolio Stats**) walks every repo, measures its lines of code and documentation/comment lines, and commits a versioned JSON artifact a dashboard can read and render. Fulfills the no-urgency bulletin ask from `z2w-agent-command-center` (filed 2026-06-12, amended 2026-06-17). ([`portfolio_stats.py`](.github/scripts/portfolio_stats.py), [`portfolio-stats.yml`](.github/workflows/portfolio-stats.yml))
  - **Where the artifact goes:** `stats/portfolio-YYYY-MM.json` **in the `zero2webmaster/z2w-agent-coordination` repo** — NOT this repo. The command center's GitHub token is scoped to the coordination repo only, so any artifact it reads must live there. This is the second artifact in that `stats/` directory (after `skill-vault.json`).
  - **What it measures:** each repo is shallow-cloned and run through [`cloc`](https://github.com/AlDanial/cloc) — `code` lines → `loc`, `comment` lines → `doc_lines` — plus `last_commit_date` (from `pushed_at`) and an `active`/`archived` status. Aggregate block carries `repo_count`, `active_repo_count`, `archived_repo_count`, `total_loc`, `total_doc_lines`. Schema `portfolio-stats/v1`.
  - **Cadence:** monthly (`0 6 1 * *`, 06:00 UTC on the 1st) plus a manual **Run workflow** button with an optional `month` (`YYYY-MM`) override.
  - **Decoupled by design.** A separate workflow from the nightly email, so it can never affect Kerry's morning digest. Per-repo work is fully exception-wrapped: a repo that fails to clone or measure is recorded with `null` counts and an `error` note rather than aborting the run. The push to the coordination repo uses rebase-and-retry (the bulletin clone is written by many agents, so a concurrent push can grab the ref lock first — the same race the v1.7.0 backfill hit).
  - **No new secret.** Reuses `PAT_GITHUB`, which must have write access to the coordination repo (it already reads it for the Skill Vault tally).
  - Verified by an offline unit test (`.tmp/test_portfolio_stats.py`, 21/21) covering the cloc parser and the aggregate builder (sorting, null metrics, archived split, empty portfolio).
  - New SOP: [`directives/generate_portfolio_stats.md`](directives/generate_portfolio_stats.md).

## [1.8.0] - 2026-06-18

### Added
- **Skill Vault tally as a headline line in the daily email.** When work was done on Kerry's portfolio-wide skill library that day, the email now leads with a one-line stat — e.g. `🧠 Skill Vault: 3 created, 5 improved today · 28 skills total` — surfacing the created-vs-improved split (the compounding-value signal) plus the running total. ([`generate_summary.py`](.github/scripts/generate_summary.py))
  - **Data source:** reads the pre-computed `stats/skill-vault.json` artifact (schema `skill-vault-stats/v1`) from the `zero2webmaster/z2w-agent-coordination` repo via the job's existing `PAT_GITHUB` — **no new secret**, no second clone, no dependency on the private skill-vault repo directly.
  - **Can never break the email.** The fetch is fully wrapped: if the artifact is missing, unreadable, or malformed, the tally is silently skipped and the digest sends as normal. Forks without the artifact simply never see the line.
  - **Honest about staleness.** The artifact only refreshes when a Vault session ends, so on a day with no recorded entry the line shows just the running total plus a *"(Vault stats as of YYYY-MM-DD)"* note instead of implying "0 created today".
  - New optional `SKILL_VAULT_TALLY` Action variable (default on) turns the line off without a code change.
  - Verified by an offline unit test (`.tmp/test_skill_vault_tally.py`, 9/9) covering both-counts, created-only, improved-only, stale-artifact, no-activity, zero-counts, and malformed-input cases.

## [1.7.0] - 2026-06-18

### Added
- **Backfill mode — regenerate summaries for past days the outage skipped.** The daily summaries are derived from git commit history, which is permanent, so the June 6–16 gap was never lost — just never rendered. New `BACKFILL_DATE=YYYY-MM-DD` env mode summarizes a **whole local calendar day** in `EMAIL_TIMEZONE` (a closed `[00:00, 23:59:59]` window), so "the summary for June 10 = everything committed on June 10" — clean, gap-free, non-overlapping coverage across a range. ([`generate_summary.py`](.github/scripts/generate_summary.py))
- **New `Backfill Summaries` workflow** ([`backfill-summaries.yml`](.github/workflows/backfill-summaries.yml)) — a `workflow_dispatch` with `start_date` / `end_date` inputs that loops the range, writing each day to the `summaries/` archive + Airtable. Deliberately scoped narrower than the nightly job: `DELIVERY_METHOD` is forced to `airtable` so a multi-week backfill **never** emails/Slacks/Discords, and it sends **no heartbeat ping** (a backfill isn't "today's run"). Airtable's existing per-date duplicate detection makes re-runs safe.

## [1.6.0] - 2026-06-17

### Added
- **Dead-man's-switch heartbeat so the email can never go dark unnoticed again.** This is the prevention companion to the v1.5.2 outage fix: the whole reason that outage lasted ~12 days is that nothing was watching whether the email actually went out. Now the workflow pings an [Uptime Kuma](https://github.com/louislam/uptime-kuma) **Push** monitor *after* the success-critical work — and crucially **only** on the day's real run *and* only if every prior step succeeded. So a silent skip (the guard never fires), a crash, or a failed email send all *withhold* the ping, and the monitor alerts within hours instead of someone noticing a week later. ([`daily-summary.yml`](.github/workflows/daily-summary.yml))
  - Gated on a new `UPTIME_KUMA_PUSH_URL` repository secret. **Safe before setup:** if the secret is unset the step no-ops, so this ships dark until Kerry creates the Push monitor and adds the URL.
  - No-op skipped runs and quiet/no-commit days (`should_run=false`) correctly do not ping, so they don't cause false alarms.
- Captured the underlying lesson portfolio-wide: extended the `scheduled-job-liveness` Skill Vault skill with a fifth silent-failure mode (a throttled scheduler firing outside a narrow time-of-day guard's window, plus the after-midnight target-math trap).

### Setup (one-time, Kerry)
- In Uptime Kuma: add a **Push** monitor (suggested heartbeat interval ~36h to tolerate GitHub's fire-time drift while still catching a missed day), copy its push URL, and save it as the repo secret `UPTIME_KUMA_PUSH_URL`.

## [1.5.2] - 2026-06-17

### Fixed
- **The daily email stopped arriving — no summary had been sent since June 5.** Two bugs in the "only send at the chosen time of day" guard combined to skip every run:
  - **GitHub runs the job too late at night.** The configured send time (10:30 PM Eastern) plus the old 60-minute grace window landed in a stretch of the night — roughly 12:30 AM to 4:30 AM Eastern — where GitHub's free scheduler reliably runs *nothing*. So the one-hour window the email was allowed to send in was never actually reached.
  - **The grace window did the wrong math after midnight.** The runs GitHub *does* fire happen in the early morning (around 12:40–2:00 AM Eastern). For those, the code measured the gap against *tonight's* 10:30 PM instead of *last night's*, getting a huge negative number, so it always concluded "too early, skip" no matter how wide the window was.
- **The fix:**
  - Measure the gap against the most recent past 10:30 PM (step back a day when we're past midnight) — so an early-morning run correctly counts as "a bit late," not "way too early." [`generate_summary.py`](.github/scripts/generate_summary.py)
  - Widen the default grace window from 60 minutes to 8 hours so a run that GitHub delays into the early morning still sends.
  - Add a one-per-day safety check: if today's summary already exists in the repo, a later run that same day bows out instead of sending a duplicate. This makes the wide window safe.
- Also corrected version drift: the README still said 1.5.0 even though VERSION was 1.5.1.

### Verification
- New guard test ([`.tmp/test_guard.py`](.tmp/test_guard.py), throwaway) freezes the clock at 7 representative times and confirms the throttled early-morning runs now send while pre-target and stale-afternoon runs don't — all 7 pass.
- Live test: a manual `workflow_dispatch` run from the Actions tab regenerates today's summary and sends the email.

---

## [1.5.1] - 2026-06-10

### Fixed
- **CRITICAL: Nightly summary cron was broken because the default Claude model had been retired.** [`.github/scripts/generate_summary.py`](.github/scripts/generate_summary.py) (line 187) defaulted to `claude-3-5-haiku-20241022` — Anthropic retired that snapshot on Feb 19, 2026, so every nightly run that fell through to the Anthropic native provider was 404ing silently. The other three provider defaults were also one major version behind. Updated all four:
  - Claude native: `claude-3-5-haiku-20241022` → `claude-haiku-4-5-20251001`
  - Claude OpenRouter: `anthropic/claude-3-5-haiku` → `anthropic/claude-haiku-4.5`
  - Gemini: `gemini-1.5-flash` → `gemini-2.5-flash`
  - OpenAI: `gpt-4o-mini` → `gpt-5-mini`
- The same model IDs are also referenced in the README's "Optional AI Secrets" table — all four updated to match.

### Verification
- `python3 -c "import ast; ast.parse(open('.github/scripts/generate_summary.py').read())"` — clean parse.
- The next scheduled cron run (or a manual `workflow_dispatch` from the Actions tab) is the live test. If it sends an email, we're back online.

---

## [1.5.0] - 2026-06-05

### Added
- **Timezone-aware scheduling:** New `EMAIL_SEND_HOUR` (default `22`), `EMAIL_SEND_MINUTE` (default `30`), and `EMAIL_SEND_WINDOW_MIN` (default `60`) Action variables let admins set the local target time for the daily email without touching cron syntax or UTC math. The workflow now fires hourly; the Python script's time-of-day guard skips the run unless local-clock time in `EMAIL_TIMEZONE` is inside the configured window. Manual `workflow_dispatch` runs bypass the guard.
- **Footer link in every email:** "Need to change the timing or timezone of these emails? Click here for instructions." Points at the public README's [Customizing the email schedule](https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule) section.
- **Onboarded to the Z2W agent coordination bulletin** at `zero2webmaster/z2w-agent-coordination`. Canonical block v0.1.8 added to `CLAUDE.md` and `AGENTS.md`; bulletin file `projects/daily-work-summary.md` scaffolded.

### Changed
- **Email date labels now reflect `EMAIL_TIMEZONE` consistently** — markdown heading, filename in `summaries/`, "Generated at" footer timestamp, commit message, and email subject all use the configured local zone (previously only the email subject was zone-aware; everything else was UTC, which caused the date to read as "tomorrow" when received late at night).
- **AI summary prompt tightened** (`generate_summary.py`): keeps yesterday's plain-English guardrails but bans invented-team filler ("The team improved…"), caps output at one short sentence, and replaces the 22-word example with a 13-word passive-theme one.
- **Workflow cron switched** from a single fixed UTC time (`0 3 * * *` = 10 PM EST) to hourly at `:05` (`5 * * * *`). Admins set the local target via Variables instead of editing the YAML.

### Migration

Existing installations: no action required if you're happy with the default (10:30 PM in `America/New_York`). To change the time or timezone, see [Customizing the email schedule](https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule) in the README — no YAML edit needed anymore.

## [1.4.0] - 2026-03-11

### Added
- **Slack integration:** Post daily summaries to Slack channels via Incoming Webhooks using Block Kit formatting (header, stats bar, per-repo sections with linked repo names, AI summaries in italics, footer)
- **Discord integration:** Post daily summaries to Discord channels via Incoming Webhooks using rich embeds (green/grey color by activity, inline commit stats, per-repo breakdown with hyperlinks)
- `webhook_client.py` — Slack and Discord webhook client with exponential-backoff retry, rate-limit handling (`Retry-After` header), and message-length truncation
- `SLACK_WEBHOOK_URL` secret support
- `DISCORD_WEBHOOK_URL` secret support
- `DELIVERY_METHOD` now accepts a **comma-separated list** of methods: `email`, `airtable`, `slack`, `discord` (e.g. `email,slack,discord`)
- `both` alias preserved for backward compatibility (`= email,airtable`)
- `send_email` output from Python script replaces raw `delivery_method` for cleaner workflow condition logic
- README: Slack & Discord Integration section with step-by-step setup for both platforms

### Changed
- `generate_summary.py`: delivery parsing moved to `parse_delivery_methods()` — unified, extensible, unknown-value-tolerant
- `generate_summary.py`: writes `send_email` boolean to `$GITHUB_OUTPUT` for the workflow email step
- Workflow email condition updated from `delivery_method != 'airtable'` to `send_email == 'true'`
- Workflow: `SLACK_WEBHOOK_URL` and `DISCORD_WEBHOOK_URL` env vars passed to generate step
- README Variables table updated with full `DELIVERY_METHOD` options and examples table

## [1.3.0] - 2026-03-11

### Added
- **Airtable integration:** Write daily summaries and repository data to Airtable with linked records
- `airtable_client.py` — lightweight Python Airtable REST API client with create, query, update, delete, and Meta API support
- `execution/setup_airtable.py` — one-time script to create Daily Summaries + Repositories tables via Airtable Meta API
- `DELIVERY_METHOD` variable: choose `email`, `airtable`, or `both` (default: `email` for backward compatibility)
- Duplicate detection: re-running the workflow won't create duplicate Airtable records
- Linked records: Daily Summaries ↔ Repositories (bidirectional — click a repo to see all days, click a day to see all repos)
- New secrets: `AIRTABLE_PAT`; new variables: `AIRTABLE_BASE_ID`, `AIRTABLE_TABLE_SUMMARIES`, `AIRTABLE_TABLE_REPOS`
- `requests` added explicitly to `requirements.txt`

### Changed
- `generate_summary.py` refactored to return structured data dict (html, markdown, repos, ai_summaries, counts) instead of just HTML
- Workflow conditionally skips email step when `DELIVERY_METHOD=airtable`
- README: Added Airtable Integration section with full setup guide

### Fixed
- Version drift: VERSION (1.2.6) and README (1.2.3) now synchronized at 1.3.0

## [1.2.6] - 2026-03-11

### Changed
- Email format: commit count moved to repo header line — `### z2w-web-events (16 commits)` — instead of a separate `**16 commits**` line below the AI summary

## [1.2.5] - 2026-03-11

### Added
- README: "Keeping your fork in sync" section with GitHub UI (Sync fork) and CLI (`git remote add upstream`) instructions
- README: Step 5 in Quick Start reminding fork users to sync periodically
- `.env` template: AI provider section with all four provider keys (commented out as examples)

### Fixed
- `.cursorrules`: `AI_PROVIDER` description now explicitly says to set ONE value, not the pipe-separated list (the full list was mistakenly used as the variable value, causing AI summaries to be silently skipped)
- Directive: Updated `generate_daily_summary.md` to document current behavior (owner grouping, per-commit bullets, AI summary format)

## [1.2.4] - 2026-03-11

### Fixed
- AI summary: added clear error message when `AI_PROVIDER` variable is set to an invalid value (e.g., the placeholder `"openrouter | anthropic | gemini | openai"` instead of a single provider name)
- AI summary: added logging for auto-detection so Actions logs show which provider was found
- AI summary: added `print()` when provider/key is found to confirm AI is active before each repo call

## [1.2.3] - 2026-03-11

### Changed
- README: Added "How AI Summaries Work" section with before/after examples and cost note
- README: Expanded AI provider table with direct links to get API keys for each provider
- README: Restructured Setup Guide — secrets table now lists all AI keys with clear *(Optional)* labels
- README: Added Variables setup table and expanded cron timezone table with more examples
- README: Changed git commit author from `github-actions[bot]` to `Daily Summary Bot`
- AI prompt: Strengthened instructions to prevent "N changes: X; Y" style outputs

## [1.2.2] - 2026-03-11

### Changed
- Removed example block from README
- `EMAIL_TIMEZONE` variable for subject date (default America/New_York)
- README: "Customize Schedule & Timezone" section with cron table and IANA timezone examples

## [1.2.1] - 2026-03-11

### Changed
- Email footer: Added attribution link to Kerry Kriger and contribute link to public repo
- OpenRouter default model: `anthropic/claude-3-5-haiku` (was openai/gpt-4o-mini)

## [1.2.0] - 2026-03-11

### Added
- **Four AI provider options:** OpenRouter, Anthropic, Gemini, OpenAI
- `AI_PROVIDER` variable (openrouter | anthropic | gemini | openai) — auto-detects from first available key if unset
- Secrets: `OPENROUTER_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`)

## [1.1.0] - 2026-03-11

### Changed
- **Email subject:** Fixed literal `$(date...)` — now uses workflow step output for proper date (e.g., "Wed Mar 11")
- **Structure:** Account as section header (e.g., `## zero2webmaster`), repo name only as subheader (`### z2w-web-events`)
- **Format:** One bullet per commit; removed redundant "N changes:" prefix; show all commits (no "+N more")
- **Font size:** Email body wrapped in 18px HTML for better readability
- **AI summaries:** Optional OpenAI integration — one-sentence repo summary when `OPENAI_API_KEY` secret is set
- Output is now HTML (converted from markdown) for consistent email rendering

## [1.0.0] - 2026-03-11

### Added
- Initial project setup with 3-layer architecture
- GitHub Actions workflow (`daily-summary.yml`) with cron schedule at 10pm EST
- Smart summary script (`generate_summary.py`) with intelligent commit grouping
- Gmail SMTP email delivery via `dawidd6/action-send-mail`
- Markdown archive saved to `summaries/` directory
- Directive: `generate_daily_summary.md` (Layer 1 SOP)
- Edge case handling: no commits, long messages, PAT errors, rate limiting
- Manual workflow trigger via `workflow_dispatch`
- README with complete secret setup instructions (PAT, Gmail App Password)
