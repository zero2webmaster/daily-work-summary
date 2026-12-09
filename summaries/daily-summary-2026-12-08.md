<!-- daily-summary/v2 covers="2026-12-08" --><div style="font-size: 18px; line-height: 1.6;"><h1>Daily Work Summary — Tue Dec 08, 2026</h1>
<p><strong>130 commits</strong> across <strong>23 repos</strong></p>
<p>🧠 <strong>Skill Vault:</strong> 5 improved today · 233 skills total</p>
<hr />
<h2>zero2webmaster</h2>
<h3>z2w-skill-vault (16 commits)</h3>
<p><em>Various backend systems and integrations were refined to fix edge cases in authentication, file deduplication, account isolation, caching, data synchronization, and content handling</em></p>
<ul>
<li>z2w-magic-link-auth §3.0d: in signIn, an OpenID login's user is the provider's, so...</li>
<li>file-server-service-api: service_files dedups identical bytes, so two consumer row...</li>
<li>hetzner-server-setup: idle-reboot checks must find jobs by working directory (deta...</li>
<li>brand-is-not-the-account: nameserver pair is only a hint; apex domains attach only...</li>
<li>Sync messages name the one folder skills are linked into</li>
<li>sync-when-safe.sh no longer reports every skill missing because Cursor's folder is...</li>
<li>sentry-runtime-errors: move two sections that answer a different question into ref...</li>
<li>Publishing a new skill no longer turns GitHub's skill check red</li>
<li>wordpress-content-harvest: §26 a pipeline can silently drop each post's featured p...</li>
<li>brand-is-not-the-account: record Kerry's three Bunny accounts and which brand each...</li>
<li>vercel-isr-write-budget: getCache() falls back to per-instance memory, and its key...</li>
<li>neon-postgres: move the open-pixel case into references (§6e)</li>
<li>neon-postgres: buffer the long tail of user-driven writes off Neon (§6b-bis)</li>
<li>airtable-connection: a dateTime field set to show UTC may hold local wall-clock ti...</li>
<li>terminal-secret-hygiene: print the value in the admin's terminal with the pointer ...</li>
<li>wordpress-bulk-content-edit: WordPress turns &amp;&amp; in an inlined script into &#038;&amp;#...</li>
</ul>
<h3>audit-engine (15 commits)</h3>
<p><em>Performance monitoring and optimization work was conducted across multiple system components, with infrastructure tracing and cost estimates completed for database services</em></p>
<ul>
<li>Handoff: tested-commit survey shipped (v2.86.0), org-hq vendor-accounts question a...</li>
<li>v2.86.0 - check whether the code on main is the code a Tests line says was tested</li>
<li>Handoff: v2.85.0 merged, commerce-engine Neon first reading after its cache fix (s...</li>
<li>Merge cloud session 20261208e (v2.85.0 Neon sleep-timer estimate) into main</li>
<li>v2.84.3 - Weekly capability-list tracking, 2026-12-08: 57 of 70 apps have the list; 3 apps c...</li>
<li>v2.85.0 - estimate whether a 1-minute Neon sleep timer would pay for the Scale plan</li>
<li>v2.84.3 - handoff — Observability Plus available on request for the email-engine Neon trace</li>
<li>v2.84.3 - Merge remote-tracking branch 'origin/main' into claude/practical-feynman-t7b8fk</li>
<li>v2.84.3 - email-engine Neon re-measured and traced; branches merged (session 20261208d)</li>
<li>v2.84.3 - Merge remote-tracking branch 'origin/claude/laughing-galileo-oo67u2' into claude/p...</li>
<li>v2.84.3 - Merge remote-tracking branch 'origin/claude/elegant-hypatia-q8hcyz' into claude/pr...</li>
<li>v2.84.2 - file-server Neon always-awake traced (session 20261208c)</li>
<li>v2.84.2 - handoff — commerce-engine Neon always-awake traced (session 20261208b)</li>
<li>v2.84.3 - handoff — fix takes effect after merge to main</li>
<li>v2.84.3 - Page-address check recognises commerce-engine's fixed order page</li>
</ul>
<h3>site-control (12 commits)</h3>
<p><em>The site for World Salamander Day was built out with its design, content imported from an existing blog, translated into multiple languages, and launched with its articles and navigation in place</em></p>
<ul>
<li>moved articles keep their WordPress dates, and a flag language switcher (v0.149.0)</li>
<li>worldsalamanderday.org is the main address, and old preview links land on the righ...</li>
<li>v0.148.1 - worldsalamanderday.org/articles is live (domain row added, articles published)</li>
<li>French translations keep their ordinal paragraphs, and the other 10 languages are ...</li>
<li>the "more articles" grids get a bigger heading, six articles in two rows of three,...</li>
<li>SAVE THE FROGS! posts show each video once and get their "more articles" picture g...</li>
<li>Spanish drafts of 515 SAVE THE FROGS! posts, with icon-list items now translated (...</li>
<li>the SAVE THE FROGS! blog is imported (516 post drafts) and the first Spanish draft...</li>
<li>captions are always italic, and the roadmap leads with the SAVE THE FROGS! blog (v...</li>
<li>a translation tool for the SAVE THE FROGS! blog, most-visited posts first, with a ...</li>
<li>worldsalamanderday.org gets its colors, logo header, menu and footer, and the prev...</li>
<li>worldsalamanderday.org's articles get their top pictures back, with real alt text,...</li>
</ul>
<h3>static-sites (11 commits)</h3>
<p><em>A wildlife organization website and related ecotourism project pages were built, deployed, and translated into multiple languages</em></p>
<ul>
<li>v1.121.0 - SAVE THE FROGS! Colombia Ecotour sales page, preview for Kerry</li>
<li>v1.120.1 - worldsalamanderday.org cutover live: live check passes</li>
<li>v1.120.1 - Docs: WSD cutover handed to Kerry (Worker, domains, www rule)</li>
<li>v1.120.1 - worldsalamanderday.org: homepage photo credit names Alex Staffen</li>
<li>v1.120.0 - worldsalamanderday.org: Kerry's first review applied</li>
<li>v1.119.0 - worldsalamanderday.org: five pages built, preview deployed</li>
<li>v1.118.0 - worldsalamanderday.org groundwork: harvest, hosting, redirects, Fable b...</li>
<li>v1.117.0 - Docs: translated STF pages deployed (079f1145); STF blog goes to site-c...</li>
<li>v1.117.0 - SAVE THE FROGS! pages translated with Claude into 12 languages</li>
<li>v1.116.1 - Project Chat page: video note dropped; old cover deleted</li>
<li>v1.116.0 - Z2W Project Chat page live at zero2webmaster.com/project-chat/</li>
</ul>
<h3>org-hq (10 commits)</h3>
<p><em>Letter requests and email communications were improved to maintain correct mailing addresses and signer details across the system</em></p>
<ul>
<li>v0.188.1 - Bansuri Bliss email signer has Kerry's title</li>
<li>Handoff: cloud branches merged and live, v0.188.0, what is left for Kerry</li>
<li>v0.188.0 - Letter requests keep the mailing address</li>
<li>v0.187.0 - Merge remote-tracking branch 'origin/claude/bold-bell-ce9tej'</li>
<li>v0.186.0 - Merge remote-tracking branch 'origin/claude/gallant-albattani-5mb7uh'</li>
<li>v0.185.3 - Merge remote-tracking branch 'origin/claude/nice-hawking-btlvm7'</li>
<li>v0.187.0 - Shared branded-PDF kit; email signer on the brand record</li>
<li>v0.185.3 - New-client form pages get readable addresses</li>
<li>v0.186.0 - Daily inbox: one place to see what every app is waiting on</li>
<li>v0.185.2 - Remove the unused compact-signature checkbox</li>
</ul>
<h3>email-engine (7 commits)</h3>
<p><em>Welcome messaging and transactional email improvements were refined across member onboarding, receipts, and account access communications</em></p>
<ul>
<li>v0.169.0 - The Art Contest 2026 winners got their member welcome</li>
<li>v0.168.0 - A welcome email for new SAVE THE FROGS! members</li>
<li>v0.167.0 - The reconnect email can say "you wrote to us in 2019"</li>
<li>v0.166.2 - Organization name, not the From name; plain receipt subject</li>
<li>v0.166.1 - Colons after the receipt totals labels</li>
<li>v0.166.0 - Opens written every 30 minutes; receipt and login wording</li>
<li>v0.165.0 - Staff login email and a "next step" box on shop receipts</li>
</ul>
<h3>videomigrator-dashboard (6 commits)</h3>
<p><em>Users can now link video uploads to event pages, and library videos can be renamed and tracked to their YouTube locations</em></p>
<ul>
<li>Handoff: v1.70.0 live (event page links), migration 0043 applied, token probe matc...</li>
<li>v1.70.0 - Merge branch 'p33-event-links'</li>
<li>Handoff: laptop catch-up done; v1.70.0 (event page links) built on a branch, waits...</li>
<li>v1.70.0 - An upload can be linked to an event page (event, date or talk) and its v...</li>
<li>Merge claude/busy-pascal-hgsg17 (handoff note for v1.68.0)</li>
<li>v1.69.0 - Old library videos are renamed by clicking the title, and an upload's pa...</li>
</ul>
<h3>contest-management (5 commits)</h3>
<p><em>Members' voting functionality was enhanced with automatic sending when voting opens and improved visual and administrative interfaces</em></p>
<ul>
<li>v1.170.1 - Members' vote: the "Scheduled" note is light green</li>
<li>v1.170.0 - Docs: automatic members' vote send verified on production (send and cancel)</li>
<li>v1.170.0 - Members' vote: send automatically when voting opens</li>
<li>Redeploy v1.169.1 (Vercel did not pick up 22f2bf4)</li>
<li>v1.169.1 - Logo visible on the admin bar; ballot links to the contest page</li>
</ul>
<h3>project-chat (5 commits)</h3>
<p><em>The extension's packaging, distribution, and user experience features were refined across multiple releases</em></p>
<ul>
<li>v1.14.0 - roadmap notes pins are already built and the extension is not on Open VSX yet</li>
<li>1.14.0 is live on the Marketplace</li>
<li>project-chat 1.14.0: Arrange keeps finished chats together</li>
<li>project-chat 1.13.2: the published extension is one minified file</li>
<li>project-chat 1.13.1: the new walkthrough video, and the listing's homepage is the ...</li>
</ul>
<h3>commerce-engine (4 commits)</h3>
<p><em>Staff gained the ability to sign in to the admin with their own email, while email formatting, templates, and shop page performance were refined</em></p>
<ul>
<li>v0.178.0 - Staff can now sign in to the admin with their own email (switched on, K...</li>
<li>v0.177.0 - Every email amount reads "USD $150.00"; staff emails use their own temp...</li>
<li>v0.176.0 - Staff can sign in to the admin with their own email (built, off until K...</li>
<li>v0.175.0 - Shop pages reuse a saved copy so the database can sleep; one-day home v...</li>
</ul>
<h3>event-engine (4 commits)</h3>
<p><em>The event system now supports video migration and display capabilities, with past sessions showing accurate timing information and talk pages displaying enhanced speaker information</em></p>
<ul>
<li>v0.226.1 — a past session with no known time no longer says "Time to be announced"...</li>
<li>v0.226.0 - STATUS — VideoMigrator token set; empty commits do not rebuild</li>
<li>v0.226.0 - rebuild so SERVICE_TOKEN_VIDEOMIGRATOR_STF reaches production</li>
<li>v0.226.0 — VideoMigrator can push a video onto a session or talk page; talk pages ...</li>
</ul>
<h3>file-server (4 commits)</h3>
<p><em>Database lookup performance was improved by implementing a caching mechanism that reduces unnecessary database access</em></p>
<ul>
<li>v1.157.0 - Session 207: lookup lifetime is a recommendation, not Kerry's decision</li>
<li>Session 207: v1.157.0 live and measured; lookup stays 1 day</li>
<li>v1.157.0 - A public picture's lookup no longer wakes the database (#127)</li>
<li>Session 207 notes: Neon lookup cache built (v1.157.0, PR #127)</li>
</ul>
<h3>land-history (4 commits)</h3>
<p><em>Historical archival records were catalogued and prepared for storage, including aerial photographs, access approvals, and supporting documentation</em></p>
<ul>
<li>v0.16.0 - Download Sudith's 1950 aerial photos from USGS and seal them unopened</li>
<li>v0.15.0 - Record that USGS approved M2M access on 2026-11-30; only the token is missing</li>
<li>v0.15.0 - Rename Kathlyn's PDF to uc-reserve-wetland-assessment-2026-12-06.pdf</li>
<li>v0.15.0 - Complete the Bitcoin timestamps for the three UC reserve records</li>
</ul>
<h3>videomigrator-engine (4 commits)</h3>
<p><em>Video content and metadata were updated across multiple lessons, with improved loudness standardization and database accounting for moved educational videos</em></p>
<ul>
<li>v10.81.0 - Handoff: Kerry's new titles are on the moved SAVE THE FROGS! videos and the Pa or ...</li>
<li>v10.81.0 - Handoff: two missing Bansuri lesson videos are back and four lesson videos now pla...</li>
<li>v10.81.0 - Handoff: YouTube upload works, the grant-review transcript went to courses-engine,...</li>
<li>v10.81.0 - All 112 moved SAVE THE FROGS! videos now count in the database, so thei...</li>
</ul>
<p><strong>z2w-agent-coordination:</strong> 4 coordination commits<br />
<em>Session monitoring and error tracking were refined across multiple components</em></p>
<h3>marketing-engine (3 commits)</h3>
<p><em>The Colombia ecotour sales page was developed and refined with pricing, logistics details, and imagery</em></p>
<ul>
<li>v0.1.0 - Colombia ecotour page final changes from Kerry (two-person price, private rooms no...</li>
<li>v0.1.0 - Colombia ecotour page updated with Kerry's prices, private rooms on request, 12 ec...</li>
<li>v0.1.0 - draft sales page for the February 2027 Colombia ecotour, ready for Kerry's review</li>
</ul>
<h3>multi-lingual-api (3 commits)</h3>
<p><em>Documentation was updated to reflect billing policy clarifications, service capacity information, and terminology corrections</em></p>
<ul>
<li>v1.33.1 - docs: STF blog token and Claude cap live, USA ruling, possible new credit after De...</li>
<li>v1.33.1 - docs: STF blog token and Claude cap prepared for Kerry's terminal; glossary fixes ...</li>
<li>v1.33.1 - docs: who pays for app strings vs page content, static-sites corrected; rename ite...</li>
</ul>
<h3>vps-ops (3 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.7.2 - Record Kerry's approval of the Ollama ownership plan</li>
<li>v0.7.2 - Record the answer to Kerry's question about who should own Ollama</li>
<li>v0.7.2 - Nightly reboot no longer misses video jobs left running in tmux</li>
</ul>
<h3>z2w-ai-engine (3 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.46.2 - STATUS: contest-management's App Key was already minted (1,998 calls on 2026-12-02)</li>
<li>STATUS: 0.46.2 published and service 0.42.1 deployed (verified)</li>
<li>v0.46.2 / service v0.42.1 - Model registry: Sonnet 4.5 retired, Opus 4.5 deprecated</li>
</ul>
<h3>ai-studio (2 commits)</h3>
<p><em>Image handling was improved to support user uploads and AI modifications while addressing audit findings related to address scheduling</em></p>
<ul>
<li>v0.21.0 - Schedule readable addresses for images and transcriptions (audit-engine finding)</li>
<li>Upload your own picture and have the AI change it (v0.21.0)</li>
</ul>
<h3>leaderboard (2 commits)</h3>
<p><em>Users can now manage co-teachers for their classes, and display improvements were made to the co-teachers interface and answer content</em></p>
<ul>
<li>v2.101.1 - Co-teachers box without hint text; Kerry's answers on pack expiry and f...</li>
<li>v2.101.0 - Add or remove a class's co-teachers in the app</li>
</ul>
<h3>z2w-crowdcommerce (2 commits)</h3>
<p><em>Production deployment improvements and configuration updates were made to support new features and fix command functionality</em></p>
<ul>
<li>v0.96.1 — Fauna del Noroeste created in production; logo command fixed; checklist ...</li>
<li>v0.96.0 — Fauna del Noroeste step 2 groundwork; Kerry's sponsor sentence</li>
</ul>
<h3>accounts (1 commit)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v0.10.1 - Board Suite and File Server have "Log in with SAVE THE FROGS!" built, waiting to b...</li>
</ul>
<hr />
<p>Daily Work Summary initially created by <a href="https://zero2webmaster.com/kerry-kriger">Zero2Webmaster Founder Dr. Kerry Kriger</a></p>
<p>Contribute to the public repository at: https://github.com/zero2webmaster/daily-work-summary</p>
<p>Need to change the timing or timezone of these emails? <a href="https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule">Click here</a> for instructions.</p>
<p><em>Covers Tue Dec 08, 2026 · generated 2026-12-08 23:23 EST</em></p></div>