# Directive: Generate Daily Work Summary

**Version:** 2.3.0
**Last Updated:** 2026-11-16
**Owner:** Kerry Kriger

---

## Goal

Generate a smart daily summary of all GitHub commits across every zero2webmaster and personal repository for **the calendar day of the send slot being delivered** (see "Which day a summary covers" below). Deliver via email, Slack, and/or Discord, and save a Markdown archive. (Airtable delivery was removed in v2.0.0, 2026-10-31, at Kerry's request: nothing read it, and the archive in `summaries/` already holds every day.)

## Trigger

- **Automated (v2.2.0):** three scheduled starts a night: the 23:10 and 23:25 ET slots plus a 00:40/01:40 ET safety net (`40 5 * * *` UTC). Cron is UTC with no daylight-saving rule, so the slot lines are split by month: `10,25 3 * 4-10 *` (EDT), `10,25 4 * 12,1,2 *` (EST), `10,25 3,4 * 3,11 *` (changeover months, both hours; the guard skips the one that lands at 22:xx). The hourly `5 * * * *` line and the 23:40 slot were removed on 2026-11-25: every start bills at least one Actions minute even when the guard skips it, and ~30 starts a day were ~900 billed minutes a month (a third of the account's allowance; raised by `audit-engine` 2026-11-24). Since 2026-10-17 every email was sent by the 23:10 slot, so the hourly line delivered nothing. `execution/test_workflow.py` walks every night of a year through these lines in America/New_York and fails if any night lacks a 23:xx start or has more than 5 starts. A workflow `concurrency: daily-work-summary` group serializes runs so two near-simultaneous runs can't both pass the idempotency check before the archive file is committed. The slot entries are tuned to Kerry's `EMAIL_SEND_HOUR=23` ET; change them if the send time moves. The Python script's `should_run_now()` time-of-day guard reads `EMAIL_TIMEZONE` + `EMAIL_SEND_HOUR` + `EMAIL_SEND_MINUTE` + `EMAIL_SEND_WINDOW_MIN` Action variables and skips runs outside the configured local send window. This replaces the previous "edit-the-cron-line-in-YAML" approach so admins never touch UTC math or daylight-saving offsets.
  - *(History, pre-v2.2.0)* **GitHub did NOT honor the hourly schedule for this repo.** Its free scheduler is heavily throttled — actual runs land every 2–5 hours (re-measured 2026-09-28: 434 scheduled runs over 44 days ≈ 10/day across all schedule entries; the hourly line alone ~5–6/day, and the send time ranged 23:14–05:28 ET over the month before v1.13.1 — the reason Kerry asked on 2026-09-17 why send time varies so much), and there is a reliable dead zone from roughly **00:30–04:30 ET (≈04:30–08:30 UTC)** where it fires nothing. The runs it *does* fire most consistently are early morning ET (~00:40–02:00 ET). The guard is built around this reality (wide window + most-recent-past anchoring), not around the cron firing on time. **Do not narrow `EMAIL_SEND_WINDOW_MIN` back toward 60** expecting an on-the-minute send — that is what broke v1.5.0→1.5.1 (no summary June 5–17, fixed in v1.5.2).
- **Manual:** GitHub Actions → "Run workflow" button. `workflow_dispatch` runs bypass the time-of-day guard (so a one-off send always fires).
- **Backfill (recovery):** the separate `Backfill Summaries` workflow (`workflow_dispatch` with `start_date`/`end_date`) regenerates summaries for a past range from git history. Sets `BACKFILL_DATE=YYYY-MM-DD` per day → the script summarizes that whole local calendar day (`[00:00, 23:59:59]` in `EMAIL_TIMEZONE`, a closed window). Forces `DELIVERY_METHOD=none` (archive file only — never email/Slack/Discord) and sends no heartbeat ping. Re-runs are safe: a regenerated file either matches what's committed (no diff) or replaces it. Use after an outage where the cron skipped days.
- **Timezone:** `EMAIL_TIMEZONE` variable (Settings → Actions → Variables). IANA format (e.g. `America/New_York`, `Europe/London`). [Full list](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). Default: `America/New_York`. Now controls ALL date labels: subject date, markdown heading, filename in `summaries/`, "Generated at" footer timestamp, commit message, AND the scheduling guard. Previously controlled only subject + footer.
- **Send time:** `EMAIL_SEND_HOUR` (0–23, default `22`) and `EMAIL_SEND_MINUTE` (0–59, default `30`) — local target in `EMAIL_TIMEZONE`. Default = 10:30 PM in `America/New_York`.
- **Window:** `EMAIL_SEND_WINDOW_MIN` (default `480` = 8h) — minutes AFTER the target during which a delayed cron still counts. One-sided: never fires earlier than the target, and the target is anchored to the most recent PAST occurrence of HH:MM (so a run after midnight measures its lateness against last night's target, not tonight's). The 8h default is deliberately wide to survive GitHub's throttled scheduler and its 00:30–04:30 ET dead zone. **Idempotency:** at most one scheduled summary per COVERED day — if `summaries/daily-summary-<covered-date>.md` exists on checkout (the workflow checks out the branch TIP via `ref: ${{ github.ref }}`, v1.15.1 — the default, the commit the run was QUEUED on, hid the previous run's just-pushed file from a run waiting in the concurrency queue, so it regenerated and failed on push every night Oct 28–31 2026) AND carries the matching `<!-- daily-summary/v2 covers="..." -->` stamp, a later run in the same window bows out instead of double-sending. An unstamped (pre-v1.11.0, misdated) file does NOT count as already-sent and is regenerated in place — that is what let v1.11.0 deploy over a misdated archive without swallowing a day's email. Manual `workflow_dispatch` runs bypass both the window and the idempotency check.

## Which day a summary covers (v1.11.0)

**A summary is labeled — and populated — with the calendar day of the send slot it delivers, never the wall-clock date at run time.**

`_target_local()` is the single source of truth: the most recent PAST occurrence of `EMAIL_SEND_HOUR:EMAIL_SEND_MINUTE` in `EMAIL_TIMEZONE`. Both `should_run_now()` (the guard) and `_resolve_window()` (the label + window) read it, so they cannot disagree.

Worked example with `EMAIL_SEND_HOUR=23`, `America/New_York`:

| | |
|---|---|
| Slot being delivered | 23:00 Thu Jul 30 |
| Cron actually fired | 00:31 Fri Jul 31 (GitHub throttling) |
| `_target_local()` | 2026-07-30 |
| Commits fetched | 2026-07-30 00:00:00 → 23:59:59 ET |
| Subject / heading / filename / commit message | **2026-07-30** |

**Why this matters and how it broke.** Before v1.11.0 the guard already anchored correctly (v1.5.2) but `_resolve_window()` independently used `_now_local()` plus a rolling 24h window. Since GitHub reliably delivers the 23:00 slot after midnight, every nightly summary from 2026-06-18 to 2026-07-31 was named one day later than its contents. The failing run's log shows both halves at once: `target 23:00 America/New_York (Jul 30)` then `Local date label: 2026-07-31`. **If you change scheduling logic, change `_target_local()` — never re-derive a date from `_now_local()` for labeling.**

**Archive provenance.** Every summary starts with an inert `<!-- daily-summary/v2 covers="YYYY-MM-DD" -->` comment (constant `SUMMARY_SCHEMA` + `summary_stamp()`). Invisible in email clients and renderers. It is the idempotency guard's input, and it means a filename is never the only record of what a file contains. If you change the archive format, bump the schema string and tell `z2w-agent-command-center` (it renders these files).

**Known archive debt:** files dated 2026-06-18 → 2026-07-31 are off by one day. June 6–16 came from the backfill path and are correct. Realigning the rest requires a `Backfill Summaries` run over that range (costs one AI call per repo per day).

**Regression test:** `execution/test_summary_date.py` (25 clock-frozen checks). Run before touching any scheduling or labeling code.

## Collapsed coordination repos (v1.12.0, theme line added v1.13.0)

Repos listed in `COLLAPSE_REPOS` (default: `z2w-agent-coordination`) render as a **single line plus a one-sentence theme, no per-commit bullets**:

```
z2w-agent-coordination: 32 coordination commits
*Sessions across the portfolio recorded handoffs and cross-project questions*
```

**Why:** every Z2W agent writes its session notes into the coordination repo, and the digest sorts purely by commit count — so bookkeeping out-ranked product work (64 commits on 2026-06-22, roughly a third of that email). Kerry's call, 2026-07-31: keep the "agents were active" signal, drop the detail.

**Why the theme line came back (v1.13.0).** Kerry, 2026-08-14: *"daily work summaries no longer show details on agent-coordination agent commits"* — the bullet-less line told him agents had been active but not what about. The theme sentence restores the *what* at one line instead of N, so it costs one AI call and does not undo the collapse. If he ever wants the full bullets back, that is `COLLAPSE_REPOS=none`, not a code change.

**What is NOT changed:** collapsed repos still count in the headline `N commits across M repos`. Only the email/archive body is condensed.

Set `COLLAPSE_REPOS` to a comma-separated list to override, or to `none` / `off` / `false` to disable. Implemented by `get_collapsed_repos()`; covered by `execution/test_summary_date.py` §8.

## Cross-repo repetition rollup (v1.13.0)

When one action is propagated across many repos, every repo lands the **same commit subject** and the digest gives each its own heading, AI sentence, and bullet. Those repos are folded into a single line at the end of their owner's section:

```
**Across 39 repos** — cursor-project-templates: update the capture-learnings block to v1.2.0
*audit-engine, backup-engine, commerce-engine, …*
```

**Why:** Kerry, 2026-08-14, on the Aug 13 email — *"ideally, repetition would be summarized into something like X action took place on Y repos (repo a, repo b, repo c)"*. He named three repos; replaying that day's archive showed **39**. The rollup took it from 52 repo sections to 13, and saved 39 AI calls that were each paraphrasing the same commit.

**The safety rule — read before widening this.** A repo is rolled up ONLY when the shared commit is its **only** commit in the window. That is the real mass-propagation shape (one push per repo), and it guarantees no section is ever left showing a commit count larger than the bullets beneath it. A repo that landed the shared commit *and* did its own work keeps its normal section, shared bullet included.

Matching is exact after whitespace/case normalization on the **subject line only** (`normalize_subject()`) — never fuzzy, so two genuinely different commits cannot be merged into one claim. Bodies are ignored because trailers differ per repo.

**What is NOT changed:** rolled-up repos still count in the headline `N commits across M repos`.

Set `ROLLUP_MIN_REPOS` to change the threshold (default `2`), or to `0` / `none` / `off` to disable. Implemented by `find_rollup_groups()`; covered by `execution/test_rollup.py` (30 checks).

## Inputs

| Input | Source | Notes |
|-------|--------|-------|
| GitHub PAT | `PAT_GITHUB` secret | Scopes: `repo`, `read:user` |
| Email credentials | `EMAIL_USERNAME`, `EMAIL_PASSWORD` secrets | Gmail App Password |
| Time window | The covered day, `[00:00, 23:59:59]` in `EMAIL_TIMEZONE` | `_resolve_window()`; day comes from `_target_local()`, NOT run time. Clamped to now on a pre-midnight run |
| Scheduling target | `EMAIL_TIMEZONE` + `EMAIL_SEND_HOUR` + `EMAIL_SEND_MINUTE` + `EMAIL_SEND_WINDOW_MIN` variables | All four have defaults — see Trigger section |
| Delivery method | `DELIVERY_METHOD` variable | Comma-separated: `email` (default), `slack`, `discord`; or `none` (archive only). A leftover `airtable` is ignored and `both` means `email`, so an old value never silences the email |
| Collapsed repos | `COLLAPSE_REPOS` variable (default `z2w-agent-coordination`) | One line + a theme sentence, no per-commit bullets. `none` disables. See Collapsed coordination repos |
| Repetition rollup | `ROLLUP_MIN_REPOS` variable (default `2`) | Folds single-commit repos sharing one commit subject into one line. `0` / `none` disables. See Cross-repo repetition rollup |
| Skill Vault tally | `SKILL_VAULT_TALLY` variable (default on) | Set `false` to hide the headline Skill Vault line. Reads `stats/skill-vault.json` from the coordination repo via `PAT_GITHUB` — no extra secret. See Step 3a |
| Slack webhook | `SLACK_WEBHOOK_URL` secret | Required when delivery includes `slack` |
| Discord webhook | `DISCORD_WEBHOOK_URL` secret | Required when delivery includes `discord` |

## Process

### Step 1: Authenticate & Fetch Repos
- Authenticate with PyGithub using `PAT_GITHUB`
- Fetch ALL repos the authenticated user owns (including private)
- Skip forks (optional — currently included)

### Step 2: Collect Commits
- For each repo, query commits inside the covered day's closed window (`since`/`until` from `_resolve_window()`)
- Filter to commits authored by the authenticated user **plus each identity in `EXTRA_COMMIT_AUTHORS`** (default `noreply@anthropic.com`), one query per identity, merged by sha and sorted newest-first (`fetch_work_commits()`)
- **Why (v2.1.0):** Claude Code cloud sessions, the ones Kerry runs from his phone, commit as `Claude <noreply@anthropic.com>`. GitHub can't link that to his login, so `author=<login>` dropped all of it: 27 commits on 2026-11-07 (21 commerce-engine, 6 z2w-agent-command-center). Reported by `commerce-engine` on the bulletin 2026-11-08. The author filter is kept, not dropped, so this workflow's own `Daily Summary Bot` archive commits stay out. Caveat: collaborators' cloud commits in a shared org repo use the same identity and are counted too; `EXTRA_COMMIT_AUTHORS=none` reverts. Covered by `execution/test_cloud_commits.py`.
- Collect: repo name, commit message (first line), SHA, timestamp

### Step 0: Time-of-Day Guard (cron only)
- `main()` reads `GITHUB_EVENT_NAME`. If `workflow_dispatch` (manual) or `FORCE_RUN=true`, skip the guard.
- Otherwise call `should_run_now()`: returns `(allowed, reason)` based on `EMAIL_TIMEZONE` + `EMAIL_SEND_HOUR` + `EMAIL_SEND_MINUTE` + `EMAIL_SEND_WINDOW_MIN`. Target is anchored to the most recent PAST occurrence of HH:MM (steps back a day when now < today's target) so early-morning throttled runs measure lateness correctly.
- If allowed, then a per-day idempotency check: if `summaries/daily-summary-<local-date>.md` already exists, skip too (prevents the wide window from double-sending on a second same-day run).
- If not allowed (or already sent today): write `should_run=false`, `send_email=false`, `has_summary=false` to `$GITHUB_OUTPUT` and exit cleanly. Workflow's downstream steps (subject-date, commit, email) all gate on `steps.summary.outputs.should_run == 'true'`.

### Step 3: Generate Smart Summary
- Group commits by repository owner (account)
- Account header: `## owner` (e.g., `## zero2webmaster`)
- Repo header: `### repo-name` (repo name only, not full owner/repo)
- Sort repos by commit count (most active first)
- Optional AI summary: If any AI key set (OPENROUTER_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY, GOOGLE_API_KEY), generate one-sentence description per repo. Use AI_PROVIDER variable to choose: openrouter, anthropic, gemini, openai. Auto-detects from first available key if unset.
- Format each repo section:
  ```
  ### repo-name
  *AI summary sentence* (if OPENAI_API_KEY set)
  **N commits**
  * commit message 1
  * commit message 2
  ...
  ```
- One bullet per commit; show all commits (no truncation)
- Truncate individual commit messages to 85 characters (was 80; Kerry, 2026-10-08)
- **Every bullet starts with its version when one can be found** (v1.15.0, `bullet_text()`):
  1. A subject that already names a version anywhere is left as-is (no duplicate prefix).
  2. A redundant `repo-name:` prefix is dropped first, so `event-engine: v0.118.0 — …` renders as `v0.118.0 — …`.
  3. Otherwise a `Version: X.Y.Z` trailer in the commit body is used.
  4. Otherwise the repo's `VERSION` file is read at that commit (`VersionFileReader`; one API call per commit, and a repo with no `VERSION` file costs one 404 per run). Non-release commits therefore show the version they landed on.
  5. No version found → bullet unchanged. A lookup error never drops a bullet.
  The 85-character budget applies to the commit's own text; a version the digest adds sits in front of it.
- **AI theme sentence:** the model reads whole subject lines (up to 200 chars), not the truncated bullets. Fed `...`, it decided it had partial data and asked Kerry for the full commits (Oct 7–9). The prompt now says the subjects are all there is and to reply `NOT_ENOUGH_INFO` if they say too little. `clean_ai_summary()` flattens the reply to one line and replaces the sentinel, or any request-shaped reply ("I don't have…", "Could you…"), with **"More info needed for a summary"**. It never asks the reader anything.
- If zero commits across all repos: "No commits today — well rested! ✅"

### Step 3a: Skill Vault tally (headline stat) — added v1.8.0
- After the date is resolved, read the pre-computed `stats/skill-vault.json` artifact (schema `skill-vault-stats/v1`) from the `zero2webmaster/z2w-agent-coordination` repo using the existing `PAT_GITHUB` client (`fetch_skill_vault_tally()`). No new secret — `PAT_GITHUB`'s org read already covers it.
- Emit a one-line headline near the top of the email (both the has-commits and no-commits paths): `🧠 **Skill Vault:** {created} created, {improved} improved today · {total} skills total`, taken from `by_day[today]` (`created`/`improved`) + `totals.skills`.
- **Staleness:** the artifact only refreshes at a Vault session-end, so when `by_day` has no entry for today the line shows just the running total + `*(Vault stats as of {as_of})*`, never an implied "0 created today".
- **Must never break the email.** `fetch_skill_vault_tally()` is fully exception-wrapped — a missing/unreadable/malformed artifact (or a fork that has none) silently drops the line and the digest sends normally.
- **Toggle:** optional `SKILL_VAULT_TALLY` Action variable (default on); set to `false` to hide the line without a code change.
- Formatting is isolated in the pure `format_skill_vault_tally(stats, today)` and covered by `.tmp/test_skill_vault_tally.py` (9/9).

### Step 4: Save Markdown Archive
- Write to `summaries/daily-summary-YYYY-MM-DD.md`
- Git add + commit + push from within the workflow

### Step 5: Deliver Summary
Based on `DELIVERY_METHOD` variable (comma-separated list, e.g. `email,slack`):

**Email** (when `email` is in the list):
- Use `dawidd6/action-send-mail` GitHub Action
- To: kerry@zero2webmaster.com
- Subject: `Daily Work Summary — Day Mon DD`
- Body: HTML-formatted summary
- `generate_summary.py` outputs `send_email=true/false` to `$GITHUB_OUTPUT`; workflow email step is conditional on that value

**Slack** (when `slack` is in the list):
- POST to `SLACK_WEBHOOK_URL` secret
- Slack Block Kit message: header, stats bar, per-repo sections with linked names, AI summaries in italics, footer
- Message length capped at 3000 chars/block; max 50 blocks; overflows noted as "...and N more repos"

**Discord** (when `discord` is in the list):
- POST to `DISCORD_WEBHOOK_URL` secret
- Discord embed: green (has commits) or grey (no commits) accent, inline commit/repo stats, per-repo breakdown with hyperlinks
- Description capped at 4000 chars; overflows truncated with `...`

### Step 6: Heartbeat (dead-man's-switch) — added v1.6.0
- Final workflow step pings an Uptime Kuma **Push** monitor via `curl` to the `UPTIME_KUMA_PUSH_URL` secret. This is the prevention companion to the v1.5.2 outage fix — it makes a silent non-delivery VISIBLE. See Skill Vault `scheduled-job-liveness` ("monitor the outcome, not the schedule").
- **Fires only on the day's real run AND only if every prior step succeeded** (`if: success() && steps.summary.outputs.should_run == 'true'`). So a silent skip (guard never fires), a crash, or a failed email send all WITHHOLD the ping → the monitor alerts in hours, not a week. No-op skipped runs and quiet/no-commit days (`should_run=false`) correctly do not ping.
- **Safe before setup:** if `UPTIME_KUMA_PUSH_URL` is unset, the step no-ops (`exit 0`) — ships dark until Kerry creates the Push monitor and adds the secret.
- **Setup (one-time):** Uptime Kuma → add a **Push** monitor (heartbeat interval ~36h to tolerate GitHub's fire-time drift while still catching a missed day) → copy its push URL → save as repo secret `UPTIME_KUMA_PUSH_URL`. The job appends `?status=up&msg=daily-summary-<date>` to the base `…/api/push/<token>` URL.

### Step 7: Weekly and monthly summaries — added v2.3.0
- Kerry, 2026-12-10: weekly on Sunday night, monthly on the last day of the month; how many repos got commits, total commits, skills created and improved, and every repo with a commit, most commits first.
- **Runs as extra steps at the end of the nightly job** (after the email, commit and heartbeat), with `ROLLUP_PERIOD=auto` and `ROLLUP_END_DATE` = the covered day (`steps.summary.outputs.local_date`). A Sunday adds the weekly summary (Mon–Sun), the month's last day adds the monthly one (1st–last); both on the same night when a month ends on a Sunday. Other nights print "nothing due". **Do not give it its own cron:** each scheduled start bills an Actions minute (v2.2.0), cron cannot say "last day of the month", and running here guarantees that night's daily file exists.
- **Source = the daily archive** in `summaries/`, parsed by `.github/scripts/rollup_summary.py`: `<h3>repo (N commits)</h3>` sections, the collapsed `**repo:** N coordination commits` line, and names in "Across N repos" rollups (one commit each). Each file's headline ("97 commits across 22 repos") checks the parse; a mismatch is flagged in red in the email. **If you change how the daily HTML renders a repo, update `_TOKEN_RE` in the same commit**; `execution/test_period_summary.py` parses every real archive file and fails on any mismatch.
- **Skills** come from `stats/skill-vault.json` in the coordination repo: `skill_created_on` in the period = created (named in the email); `skill_last_touch` in the period and not new = improved, one per skill. Summing the daily "N improved" would count a skill edited on three days three times. If the stats are newer than the period (a manual run for an old week) the improved count is shown as "at least N"; if older, "(Vault stats as of …)".
- **Files:** `rollups/weekly-summary-<Sunday>.md`, `rollups/monthly-summary-YYYY-MM.md`, stamped `<!-- work-rollup/v1 period=… covers=start..end -->`. A stamped file is never rebuilt or resent unless `ROLLUP_FORCE=true`. Kept out of `summaries/` because the command center lists that folder.
- **Settings:** `WEEKLY_SUMMARY=false` / `MONTHLY_SUMMARY=false` (Action variables) turn either off. Emails follow `DELIVERY_METHOD` (email only; Slack/Discord are not sent the rollups).
- **By hand:** the "Weekly and Monthly Summary" workflow (`rollup-summary.yml`): choose weekly or monthly, an optional end date (blank = last complete week or month), and whether to email it. Shares the `daily-work-summary` concurrency group.

## Outputs

| Output | Location | Format |
|--------|----------|--------|
| Email | kerry@zero2webmaster.com | HTML (when `email` in DELIVERY_METHOD) |
| Archive | `summaries/daily-summary-YYYY-MM-DD.md` | Markdown (always) |
| Weekly / monthly | `rollups/weekly-summary-YYYY-MM-DD.md`, `rollups/monthly-summary-YYYY-MM.md` + email | HTML (Sundays, month ends) |
| Slack | Slack channel | Block Kit message (when `slack` in DELIVERY_METHOD) |
| Discord | Discord channel | Rich embed (when `discord` in DELIVERY_METHOD) |
| Logs | GitHub Actions run logs | Plaintext |

## Edge Cases

| Scenario | Handling |
|----------|----------|
| No commits on the covered day | "No commits today — well rested! ✅" |
| Long commit message | Truncate to 85 chars with `...` |
| AI can't summarize, or asks a question | Theme line reads "More info needed for a summary" |
| 403 PAT error | Log clear error + link to token settings |
| Empty repo (no commits ever) | Skip silently |
| API rate limit (5000/hr) | Exponential backoff, max 3 retries |
| Archived repo | Skip (no recent commits) |
| Fork repos | Include (may want to filter later) |

## Tools/Scripts

| Script | Purpose |
|--------|---------|
| `.github/scripts/generate_summary.py` | Main summary generator + delivery routing (Layer 3) |
| `.github/scripts/rollup_summary.py` | Weekly and monthly summaries from the daily archive (Layer 3) |
| `.github/workflows/rollup-summary.yml` | Build a weekly or monthly summary by hand |
| `.github/scripts/webhook_client.py` | Slack + Discord webhook delivery (Layer 3) |
| `.github/workflows/daily-summary.yml` | Workflow orchestration |
| `docs/CAPABILITIES.md` | Plain-English list of every feature. **Update it in the same commit as any feature you add, change or remove** (status: live / built, off / built, waiting / planned). `execution/test_capabilities.py` fails if a setting or workflow the code uses is missing from it. |

## Performance

- Typical run: 30-60 seconds (depending on repo count)
- API calls: ~1 per repo + 1 auth call
- Rate limit budget: 5000 calls/hour (PAT), should use <100

## Monitoring

- Check GitHub Actions → "Daily Work Summary" for run history
- Failed runs trigger GitHub's built-in email notifications
- Summary archive in `summaries/` provides historical record

## Lessons Learned

*(Update this section as issues are discovered)*

- Gmail App Passwords must NOT include spaces (Google displays them formatted with spaces)
- GitHub cron schedules may be delayed up to 15-30 min during peak times
- `workflow_dispatch` is essential for testing without waiting for cron
