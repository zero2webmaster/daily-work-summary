<!-- daily-summary/v2 covers="2026-12-13" --><div style="font-size: 18px; line-height: 1.6;"><h1>Daily Work Summary — Sun Dec 13, 2026</h1>
<p><strong>110 commits</strong> across <strong>21 repos</strong></p>
<p>🧠 <strong>Skill Vault:</strong> 234 skills total <em>(Vault stats as of 2026-12-10)</em></p>
<hr />
<h2>zero2webmaster</h2>
<h3>contest-management (22 commits)</h3>
<p><em>Certificates for a photo contest were redesigned to display vertically on Instagram with each entrant's own photo, alongside updates to contest messaging and results display</em></p>
<ul>
<li>Docs: v1.180.0 handoff; photo-2026 files renamed, send waits for the page</li>
<li>v1.180.0 - Lower-case certificate file names; Publish page in photo words; caption...</li>
<li>v1.179.0 - Docs: photo-2026 certificate wording saved on production</li>
<li>Docs: v1.179.0 session handoff; photo-2026 fundraiser SQL</li>
<li>v1.179.0 - Photo Contest email wording and photo captions in the results feed</li>
<li>v1.178.1 - Docs: TROUBLESHOOTING note on queued certificate runs</li>
<li>Docs: photo-2026 vertical Instagram certificates all generated; v1.178.1 deployed</li>
<li>v1.178.1 - Certificates page lists extra placings; Generate counts owed files</li>
<li>v1.178.0 - Docs: photo-2026 Instagram certificate layout set in production (audit 14465)</li>
<li>v1.178.0 - Vertical Instagram certificate (1080x1350) for every certificate (26dh)</li>
<li>v1.177.0 - Docs: photo-2026 certificate trial generated, entries judged; Instagram certificat...</li>
<li>v1.177.0 - Docs: ROADMAP 26dh vertical 4:5 Instagram certificate (Kerry's reminder)</li>
<li>v1.177.0 - Docs: photo-2026 certificate background (design B) uploaded and set, ROADMAP 26dg</li>
<li>v1.177.0 - Each entrant's own photo on their certificate, never cropped (26dg)</li>
<li>v1.176.0 - Docs: Kerry chose photo-2026 certificate design B (own photo, uncropped), ROADMAP ...</li>
<li>v1.176.0 - Docs: photo-2026 certificate mockups v2 generator; .tmp paths refiled</li>
<li>v1.176.0 - Docs: photo-2026 certificate background source (Kerry's Eastern Sedge Frog in a ci...</li>
<li>Docs: session 20261213a handoff (v1.176.0 per-piece results)</li>
<li>v1.176.0 - Each piece's own result; a certificate per placing</li>
<li>v1.175.1 - Instagram captions quote the artist's words</li>
<li>Docs: photo-2026 placings set, v1.175.0 handoff</li>
<li>v1.175.0 - One entry can win several placings; Instagram captions in Kerry's format</li>
</ul>
<h3>videomigrator-engine (17 commits)</h3>
<p><em>Summit talks were prepared for and added to the dashboard through bulk processes, video uploads were improved, and infrastructure was expanded to support event processing</em></p>
<ul>
<li>v10.85.1 - Six 2022 summit talks added to the dashboard; event-engine asked to fix a talk-tit...</li>
<li>v10.85.1 - A batch of uploads keeps going when the database connection drops partw...</li>
<li>v10.85.0 - Handoff: all nine 2021 summit talks in the dashboard, first five waiting for approval</li>
<li>v10.85.0 - Approved summit talks can reach their event page by themselves</li>
<li>v10.84.0 - Long summit talk names are shortened to the dashboard's 100-character title limit</li>
<li>v10.84.0 - Summit talk batch follows the dashboard's rules, so every talk row is accepted</li>
<li>v10.84.0 - Handoff: the Hetzner box runner is installed and online</li>
<li>v10.84.0 - Handoff: 2021 summit talks ready to batch, waiting on the dashboard and the box ru...</li>
<li>v10.84.0 - Old summit talks can go onto their event pages in bulk, and lesson jobs...</li>
<li>v10.83.2 - Handoff: Kaphle video deleted; plan for the other 16 summit talks</li>
<li>v10.83.2 - Handoff: Rob Grasso's 2021 summit talk is on Bunny, one click from its event page</li>
<li>v10.83.2 - Handoff: silent-video upload fixed and waiting for approval</li>
<li>v10.83.2 - A video with no sound can now be uploaded on the dashboard</li>
<li>v10.83.1 - Handoff: card fee confirmed; Rob Grasso's talk needs no trim but waits on File Ser...</li>
<li>v10.83.1 - Quotes now use the confirmed card fee, with about 1% more for internati...</li>
<li>v10.83.0 - Transcripts can now be made for customers with no Airtable base, and ev...</li>
<li>v10.82.1 - Video chapters now come from the current Claude model, and quotes use o...</li>
</ul>
<h3>courses-engine (8 commits)</h3>
<p><em>Re-engagement email functionality was implemented and refined, alongside updates to course content delivery and student activity tracking</em></p>
<ul>
<li>v0.131.0 - Re-engagement emails approved by Kerry; new course link, no trailing slashes</li>
<li>v0.131.0 - Re-engagement emails plan with Kerry's decisions and Airtable wording</li>
<li>v0.131.0 - Active-student counting live (migration 0026 applied); re-engagement emails roadma...</li>
<li>Active students counted per academy per month (v0.131.0)</li>
<li>Publish changes lands on its result; license price recorded (v0.130.2)</li>
<li>Shorter parent email; last 7 Bansuri Bliss PDFs on File Server (v0.130.1)</li>
<li>Bansuri Bliss terms switched on, Amrit Varshni link fixed, lesson PDFs up to 50 MB...</li>
<li>v0.129.1 - Handoff: Publish pressed; Kerry finding the Amrit Varshni PDF</li>
</ul>
<h3>z2w-ai-engine (8 commits)</h3>
<p><em>Safety and content moderation capabilities were expanded to cover images, and monitoring was added for model deprecations and billing thresholds</em></p>
<ul>
<li>v0.47.1 / service v0.45.1 - Moderation retries an unreadable reply once</li>
<li>HANDOFF + STATUS: 0.47.0 / service 0.45.0 published and live</li>
<li>v0.47.0 / service v0.45.0 - Moderation for images (photos and video key frames)</li>
<li>service v0.44.1 - Key-limit warning at $10 left of $25</li>
<li>v0.46.2 - ROADMAP: z2w-ai-suite audit items, 7 confirmed as demand-gated, 1 already built</li>
<li>v0.46.2 - HANDOFF + STATUS: deprecations alert live on Kuma monitor 118</li>
<li>STATUS: service 0.44.0 verified live</li>
<li>service v0.44.0 - Daily check of Anthropic's model deprecations page</li>
</ul>
<h3>event-engine (7 commits)</h3>
<p><em>Event data was imported from an external source into production, with preparatory work including archive procedures and import rehearsals</em></p>
<ul>
<li>v0.230.1 - HANDOFF — 3 follow-up events created on production, Ahmed Junaid lead on his Karac...</li>
<li>v0.230.1 - importer writes plain letters for decorative Unicode; HANDOFF for Kerry's follow-ups</li>
<li>v0.230.1 — <a href="https://…">https://…</a> links show without angle brackets; Kerry's answers on held ...</li>
<li>v0.230.0 - GENERAL-base Airtable import run on production (83 events, 129 dates; data only)</li>
<li>v0.230.0 - STATUS, HANDOFF — import rehearsed, production run waiting; Alejandro speaker page</li>
<li>v0.230.0 — series-aware Airtable import for the GENERAL base, rehearsed on a copy ...</li>
<li>v0.229.0 — archive records (historical status) before the Airtable import</li>
</ul>
<h3>videomigrator-dashboard (6 commits)</h3>
<p><em>Video playback and account access features were improved, including automatic navigation for event videos, enhanced audio player design, and better handling of account mismatches and app switching</em></p>
<ul>
<li>v1.73.0 - A video linked to an event page now goes there by itself once it is ready</li>
<li>v1.72.2 - The audio player's Play button is big and centred again, on a new deep-p...</li>
<li>Handoff: v1.72.1, silent-video failure asked of the engine, Kerry's deferred lapto...</li>
<li>v1.72.1 - A class upload link opened while signed in to the wrong account now warn...</li>
<li>Handoff: v1.72.0 (profile circle, whole-video load resumes after switching apps)</li>
<li>v1.72.0 - Profile circle in the header holds your email, Account settings and Sign...</li>
</ul>
<h3>z2w-member-match (6 commits)</h3>
<p><em>Email reminders and contact data synchronization were improved, including fixes to audience targeting and updates to messaging and registry integration</em></p>
<ul>
<li>v0.43.1 - Fix: reminder audience was always empty in production</li>
<li>v0.43.0 - Program name in the add-your-times email links to the Gurubhais page</li>
<li>v0.42.1 - "Add your times" wording: Namaste greeting, Kerry's edits</li>
<li>v0.42.0 - One-time reminder for the "add your times" email</li>
<li>v0.41.0 - Docs: five older matching answers backfilled into Contact Registry (17(f))</li>
<li>v0.41.0 - Matching choices written back to Contact Registry (ROADMAP 17(f))</li>
</ul>
<h3>z2w-skill-vault (6 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>github-actions-minute-budget: the user billing API now answers on Kerry's laptop</li>
<li>uptime-kuma-monitor: monitor map is LF now and line endings no longer matter; file...</li>
<li>scheduled-job-liveness mode 7: head-of-line pinning (a miss that writes nothing + ...</li>
<li>raw-sql-types-are-not-parsers: third §6a(d) occurrence; a hand-written SQL twin is...</li>
<li>uptime-kuma-monitor §3b: report a new monitor's map row as an ACTION, not an FYI (...</li>
<li>New skill: how to price an app and position it against competitors (from the cours...</li>
</ul>
<h3>audit-engine (3 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v2.89.0 - Directive: GitHub's user billing API now answers per repo; usage-pace check section</li>
<li>v2.89.0 - Warn when a paid service will cross its monthly cap before the reset</li>
<li>v2.88.0 - Successor draft: Part D answers Kerry's mirror and board-member questions</li>
</ul>
<h3>femperium-lead-gen (3 commits)</h3>
<p><em>The crawl system was fixed to process the entire queue instead of repeatedly processing the oldest items, and email formatting was improved with additional line breaks</em></p>
<ul>
<li>docs: session 51 — crawl starvation fixed (v1.36.0), email 3 line breaks (v1.35.2)...</li>
<li>fix: v1.36.0 — daily crawl moves through the whole queue instead of re-crawling th...</li>
<li>feat: v1.35.2 — Kerry's line breaks for email 3</li>
</ul>
<h3>file-server (3 commits)</h3>
<p><em>Location data was removed from archived photos, and the file size limit for lesson handouts was increased</em></p>
<ul>
<li>Session 210: v1.161.0 and v1.162.0 live, 34 app photos cleaned of location</li>
<li>v1.162.0 - A tool removes the location from photos apps stored in /files before v1...</li>
<li>v1.161.0 - Lesson handouts can be up to 50 MB (#131)</li>
</ul>
<h3>kuma-watchdog (3 commits)</h3>
<p><em>The monitoring system was improved to automatically detect newly added monitors and prevent configuration errors from disrupting daily reports</em></p>
<ul>
<li>v1.18.0 — unmapped-monitor check reads Kuma's live config, so a new monitor is cau...</li>
<li>v1.17.1 - map monitor 116 to volunteer-engine (found by the unmapped check)</li>
<li>v1.17.1 — a mis-ended map row can no longer stop the daily rollup; rows 114, 115, 118</li>
</ul>
<h3>leaderboard (3 commits)</h3>
<p><em>The Teach home page now surfaces packs requiring attention, and email notifications were added for expired lesson packs with a grace period</em></p>
<ul>
<li>v2.104.0 - Packs needing attention on the Teach home page</li>
<li>v2.103.0 - CAPABILITIES checked against v2.103.0 (CI version guard)</li>
<li>v2.103.0 - Expired lesson packs: Scholarship Fund email and a 14-day grace</li>
</ul>
<h3>org-hq (3 commits)</h3>
<p><em>The social posting system was upgraded to use an updated service and now supports creating short links for a specific website</em></p>
<ul>
<li>v0.198.0 - Short links are connected for SAVE THE FROGS!</li>
<li>v0.198.0 - Social composer can make savethefrogs.com short links</li>
<li>v0.197.2 - Social posting switched to Zernio v2 on the live site</li>
</ul>
<h3>crawler (2 commits)</h3>
<p><em>Infrastructure and data collection reliability were improved, including fixes to weekly usage reporting and a hosting cost analysis review</em></p>
<ul>
<li>v0.17.1 - tools - weekly usage pull no longer skips days after a late pull; missing week bac...</li>
<li>v0.17.1 - docs - Crawl4AI hosting review: stay on Cloud Run ($0 today vs ~$26 on Cloudflare ...</li>
</ul>
<h3>legal-matters (2 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.54.0 - Brand kit: build/README.md matches brand/README.md, so a rebuild keeps the current...</li>
<li>v0.54.0 - Brand kit: small "Z2W" above "Legal Matters" in the logos; guide updated</li>
</ul>
<h3>pharmies (2 commits)</h3>
<p><em>Medicine addresses were simplified and dosage units are now standardized across the system</em></p>
<ul>
<li>v0.1.0 - short numbers in addresses — /medicines/3 instead of a long id</li>
<li>v0.1.0 - choose a medicine's unit from a list, and "250 mg" is understood wherever it is typed</li>
</ul>
<h3>vps-ops (2 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.7.3 - Record that the Actions-job reboot check is installed and proven on the box</li>
<li>v0.7.3 - Nightly reboot now waits for GitHub Actions jobs on the box</li>
</ul>
<h3>z2w-crowdcommerce (2 commits)</h3>
<p><em>The Art Sale feature was updated to implement a 15-minute hold period on the Buy and Sold pages</em></p>
<ul>
<li>v0.111.0 — Art Sale 15-minute hold on Buy and Sold page (migration 0040, applied t...</li>
<li>v0.110.1 - Roadmap: Kerry's Art Sale decisions — 15-minute hold on Buy, Sold page stays up, a...</li>
</ul>
<h3>email-engine (1 commit)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.170.0 - Colombia Ecotour announcement staged as a draft (status note)</li>
</ul>
<h3>sales (1 commit)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.9.0 - A privacy notice in Spanish for restaurant owners, and the Terms name who...</li>
</ul>
<hr />
<p>Daily Work Summary initially created by <a href="https://zero2webmaster.com/kerry-kriger">Zero2Webmaster Founder Dr. Kerry Kriger</a></p>
<p>Contribute to the public repository at: https://github.com/zero2webmaster/daily-work-summary</p>
<p>Need to change the timing or timezone of these emails? <a href="https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule">Click here</a> for instructions.</p>
<p><em>Covers Sun Dec 13, 2026 · generated 2026-12-13 23:25 EST</em></p></div>