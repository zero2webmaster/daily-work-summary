<!-- daily-summary/v2 covers="2026-12-10" --><div style="font-size: 18px; line-height: 1.6;"><h1>Daily Work Summary — Thu Dec 10, 2026</h1>
<p><strong>101 commits</strong> across <strong>16 repos</strong></p>
<p>🧠 <strong>Skill Vault:</strong> 6 improved today · 234 skills total</p>
<hr />
<h2>zero2webmaster</h2>
<h3>financial-engine (17 commits)</h3>
<p><em>Financial accounting infrastructure was updated to integrate Stripe transactions, establish the technology cost tracking page, and prepare for migrating to a new accounting system in 2027</em></p>
<ul>
<li>v0.80.0 - STATUS/HANDOFF: Stripe accounts connected, Make canceled, tech-costs totals updated</li>
<li>v0.80.0 - Tech-costs page: Kerry's figures (hosting paid, ends 2027; Anthropic, SES, Backbla...</li>
<li>STATUS/HANDOFF: tech-costs page delivered, v0.80.0, Make scenarios that can go</li>
<li>v0.80.0 - Stripe backfills are Neon-only; the $100 WooCommerce refund is booked</li>
<li>v0.79.0 - Technology costs outside the software license: one page for Treasurer Nick Rosati</li>
<li>v0.79.0 - Kerry ruled: Airtable frozen for STF now; Neon is the record for 2026</li>
<li>STATUS/HANDOFF: v0.79.0 deployed; Eva's answers; held Airtable backlog measured</li>
<li>v0.79.0 - Fees on sponsored money book to 9100 Fiscal Sponsor's Expenses (Eva's an...</li>
<li>v0.78.0 - STATUS/ROADMAP/HANDOFF: Airtable cutover at 2027-01-01 approved; Stripe since Sept...</li>
<li>v0.78.0 - STF's Stripe money since September booked; the WooCommerce account reads...</li>
<li>v0.77.0 - ROADMAP: proposed Airtable cutover for SAVE THE FROGS! at 2027-01-01, awaiting Kerry</li>
<li>v0.77.0 - Sponsored money books to 8900 Fiscal Sponsor's Income and 9100 Fiscal Sp...</li>
<li>STATUS: v0.76.0 not deployed yet (Wrangler login expired)</li>
<li>v0.76.0 - Eva's new chart of accounts: fiscal sponsorship accounts 8900, 9100 and ...</li>
<li>v0.75.1 - Software license Draft 8: the 5% overall cap counts only the license fee, not usag...</li>
<li>v0.75.1 - Software license Draft 7: self-serve export first (14 days only as fallback), what...</li>
<li>v0.75.1 - Software license Draft 6: Nick Rosati's changes (25% yearly cap on fee increases, ...</li>
</ul>
<h3>marketing-engine (13 commits)</h3>
<p><em>The marketing administration interface was redesigned with new visual elements, gained capabilities for exporting data and managing content, and multiple informational pages were updated with current details</em></p>
<ul>
<li>v0.1.0 - STF export zip now named date first, dated in Los Angeles time, and the button sho...</li>
<li>v0.1.0 - Colombia Ecotour guide bio now from Alejo's own text</li>
<li>v0.1.0 - profile-circle request recorded; Stitch design accepted, no Fable pass needed</li>
<li>v0.1.0 - plan for moving the admin to marketing.savethefrogs.com recorded (later, not sched...</li>
<li>v0.1.0 - admin pages build again on Vercel (fonts now ship with the site instead of downloa...</li>
<li>v0.1.0 - SAVE THE FROGS! admin pages get a new look (logo header, cards, signposts) from a ...</li>
<li>v0.1.0 - the SAVE THE FROGS! voice guide is now a PDF on the page, with full screen and dow...</li>
<li>v0.1.0 - SAVE THE FROGS! administrators get a home page and the voice guide (read on screen...</li>
<li>v0.1.0 - SAVE THE FROGS! administrators can download everything from a page (switched on on...</li>
<li>v0.1.0 - SAVE THE FROGS! can get all its Marketing Engine data as one zip (command line now...</li>
<li>v0.1.0 - conversion ledger takes email-engine's mailing id (eeid) and email-engine can read...</li>
<li>v0.1.0 - Colombia ecotour page says guests can land any time (6 p.m. suggested) and include...</li>
<li>v0.1.0 - Colombia ecotour page now has Andrea's answers (flights from Pereira at 5 p.m. or ...</li>
</ul>
<h3>backup-engine (11 commits)</h3>
<p><em>Security credentials were rotated and automated backup processes were updated to work with new authentication methods, while file copy jobs were optimized to skip unchanged data</em></p>
<ul>
<li>v0.48.0 - Weekly file copy fails when a File Server tenant has files but no manifest</li>
<li>v0.47.1 - Old Fly token for the Kuma backup revoked; dry run still green</li>
<li>v0.47.1 - Weekly Uptime Kuma backup runs on the current Fly tool with a new narrow...</li>
<li>v0.47.0 - Make the new skip-unchanged tests self-contained so CI can import them</li>
<li>v0.47.0 - Monthly Airtable copy stops re-storing bases that did not change</li>
<li>v0.46.0 - Handoff: Kuma backup fixed, expired Airtable links re-fetched, next is skipping un...</li>
<li>v0.46.0 - LoomInUs Shop's final Airtable copy is kept forever; base retired from the monthly...</li>
<li>v0.46.0 - Drop an unneeded lint suppression</li>
<li>v0.46.0 - Kuma backup works again; Airtable copies re-fetch expired image links</li>
<li>v0.45.1 - Kuma backup: let a manual test run try another Fly tool version</li>
<li>v0.45.1 - Uptime Kuma weekly backup: pin Fly's tool to the last version our key works with</li>
</ul>
<h3>org-hq (10 commits)</h3>
<p><em>Users can now download their organization's complete data including apps, vendor accounts, and financial records as organized files</em></p>
<ul>
<li>v0.196.0 - Plan the Zernio API v1 to v2 move (roadmap Z.1)</li>
<li>v0.196.0 - Each organization's vendor accounts are written down in one place</li>
<li>v0.195.0 - Download everything: apps listed A to Z, each with when it was last used</li>
<li>v0.194.0 - The Org HQ download works on the live site, shows it is working, and is...</li>
<li>v0.193.0 - Letters are in the Org HQ zip as PDFs, and the zip is dated in Pacific ...</li>
<li>v0.192.1 - The Org HQ zip now holds the real files, with readable names</li>
<li>v0.192.0 - Download all of Org HQ's data as one .zip</li>
<li>v0.191.0 - "Download everything" page: links to each app's own export</li>
<li>v0.190.0 - Roadmap: Bequests imported; "Download everything" links page (K.7)</li>
<li>v0.190.0 - Bequests in Finances</li>
</ul>
<h3>z2w-skill-vault (8 commits)</h3>
<p><em>Multiple areas of the application were refined to fix production issues, improve data export handling, correct third-party integrations, and resolve rendering and browser automation quirks</em></p>
<ul>
<li>file-server-service-api: a site's whole library under one id hits the 50 MB lifeti...</li>
<li>Data exports: name the zip date-first (YYYY-MM-DD-app-export-org) and show a worki...</li>
<li>portable-stack: a data export must hold the real files under readable names, dated...</li>
<li>stripe-restricted-keys: charge.refunded is not refund.created; re-check an endpoin...</li>
<li>google-stitch: fonts a Stitch design names must be self-hosted, not loaded with ne...</li>
<li>driving-a-real-browser: a caret-color hydration warning comes from Playwright scre...</li>
<li>html-to-pdf-print-fidelity: STF pattern no longer prescribes a left-border bar on ...</li>
<li>nextjs-vercel-prod-only-failures §26: a route that serves repo files needs them tr...</li>
</ul>
<h3>commerce-engine (7 commits)</h3>
<p><em>The Bansuri Bliss shop was launched with product listings and payment processing, refund handling, and checkout improvements</em></p>
<ul>
<li>v0.182.2 - Bansuri Bliss's Stripe now reports refunds to the shop; next session builds the st...</li>
<li>v0.182.2 - After a buyer cancels or asks for a refund, the page shows only the ans...</li>
<li>v0.182.1 - Bansuri Bliss: old WooCommerce shop addresses now forward to the new shop, and a o...</li>
<li>v0.182.1 - Bansuri Bliss's shop can take cards: its public Stripe key is saved and the live c...</li>
<li>v0.182.1 - Why Bansuri Bliss's checkout says card payments are not set up: the shop's public ...</li>
<li>v0.182.1 - Bansuri Bliss's shop is open: its four products are on sale at shop.bansuribliss.c...</li>
<li>v0.182.1 - Laptop catch-up: phone branch merged and checked; Bansuri Bliss shop ready for its...</li>
</ul>
<h3>volunteer-engine (6 commits)</h3>
<p><em>Task due dates are now live for staff to set and volunteers to view, with daily reminders, and data downloads have been enhanced with progress indication and machine-readable manifests</em></p>
<ul>
<li>v0.27.0 - task due dates live (migration 0011 on production, deployed); test database copy d...</li>
<li>staff set task due dates, volunteers see them, and a daily reminder job (v0.27.0)</li>
<li>v0.26.0 - test database copy deleted on Kerry's yes</li>
<li>v0.26.0 - the data download checked on a copy of the database and in Chrome; capability list...</li>
<li>the data download is named date first, and its button shows progress at once (v0.2...</li>
<li>the data download now carries a manifest.json for programs to read (v0.26.0)</li>
</ul>
<h3>z2w-board-suite (6 commits)</h3>
<p><em>The application now captures reasons for vote abstentions through a selection interface and supports abstentions on online votes with updated rules</em></p>
<ul>
<li>v0.103.0 - Merge pull request #31 from zero2webmaster/session-53-recusal-reasons</li>
<li>v0.103.0 - Takes No Part reasons from a dropdown, and no statute quoted</li>
<li>v0.102.0 - Merge pull request #30 from zero2webmaster/session-51-vote-recusals</li>
<li>v0.102.0 - ROADMAP: Session 52, STF data export (due 2027-03-31)</li>
<li>v0.102.0 - Takes No Part on online votes, and the §5233 pass rule (run migration 0...</li>
<li>v0.101.0 - Merge pull request #28 from zero2webmaster/session-49-announcements-seen</li>
</ul>
<h3>audit-engine (5 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v2.86.0 - STF license notes: Draft 8, the 5% cap counts the license fee only (Kerry)</li>
<li>v2.86.0 - STF export: shared manifest.json format and export-pages list (org-hq's links page...</li>
<li>STF license notes: Kerry keeps 8.9.4 (STF pays successor work done), no reimbursem...</li>
<li>v2.86.0 - STF license notes: Draft 7 recorded</li>
<li>v2.86.0 - STF license notes: Draft 6 (Nick's changes) recorded</li>
</ul>
<h3>daily-work-summary (4 commits)</h3>
<p><em>Automated email summaries and GitHub authentication credentials were configured and validated</em></p>
<ul>
<li>v2.3.0 - STATUS: new PAT_GITHUB works; previews resent with skills</li>
<li>v2.3.0 - STATUS: PAT_GITHUB secret needs the regenerated token</li>
<li>v2.3.0 - Weekly and monthly summary emails</li>
<li>v2.2.1 - Confirm v2.2.0 schedule and GitHub token; close send-time watch items</li>
</ul>
<h3>estate-planning (4 commits)</h3>
<p><em>Login security was strengthened with passkey verification, offline page storage was removed, and configuration updates were made to reflect current branding and approvals</em></p>
<ul>
<li>v0.5.0 - Logging in now needs a passkey after the emailed link, with an Ente code ...</li>
<li>v0.4.3 - Record Kerry's rulings: Step 4 approved, STF! pays the technical successor, Neon m...</li>
<li>v0.4.3 - Footer reads "© 2026 Zero2Webmaster LLC", as Kerry asked on 2026-10-18</li>
<li>v0.4.3 - Pages are no longer stored for offline use; local dev pages work again</li>
</ul>
<h3>site-control (4 commits)</h3>
<p><em>Content management and publishing features were refined to handle storage limitations more gracefully and to improve article discovery</em></p>
<ul>
<li>a picture import stops when the site's storage is full, instead of refusing every ...</li>
<li>v0.153.0 - record Kerry's approval to finish Indonesian and Japanese after Friday's new credit</li>
<li>v0.153.0 - record Kerry's approval of the Save The Frogs Day redo, to run after Friday's new ...</li>
<li>every article ends with "More articles you may enjoy" (v0.153.0)</li>
</ul>
<h3>multi-lingual-api (2 commits)</h3>
<p><em>Echoed reminder text was removed from translated content</em></p>
<ul>
<li>v1.33.3 - Merge pull request #14 from zero2webmaster/claude-strip-echoed-reminder</li>
<li>v1.33.3 - Cut Claude's echoed <ip_reminder> off translations</li>
</ul>
<h3>project-chat (2 commits)</h3>
<p><em>Users can now navigate directly to conversations that require their attention, with improved prioritization logic for organizing chat lists</em></p>
<ul>
<li>project-chat 1.16.0: go straight to the chat that needs you, and hear about it</li>
<li>project-chat 1.15.0: Arrange puts Needs you furthest left, then Stopped, Finished,...</li>
</ul>
<h3>investing (1 commit)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v1.23.0 - SAVE THE FROGS! report files itself in org-hq's Financial documents</li>
</ul>
<h3>z2w-crowdcommerce (1 commit)</h3>
<p><em>Artists submitting work to Art Sale now receive a confirmation email containing their private application link</em></p>
<ul>
<li>v0.100.0 — Art Sale artists get a "we received your application" email with their ...</li>
</ul>
<hr />
<p>Daily Work Summary initially created by <a href="https://zero2webmaster.com/kerry-kriger">Zero2Webmaster Founder Dr. Kerry Kriger</a></p>
<p>Contribute to the public repository at: https://github.com/zero2webmaster/daily-work-summary</p>
<p>Need to change the timing or timezone of these emails? <a href="https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule">Click here</a> for instructions.</p>
<p><em>Covers Thu Dec 10, 2026 · generated 2026-12-10 23:24 EST</em></p></div>