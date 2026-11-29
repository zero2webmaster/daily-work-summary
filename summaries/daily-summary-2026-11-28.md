<!-- daily-summary/v2 covers="2026-11-28" --><div style="font-size: 18px; line-height: 1.6;"><h1>Daily Work Summary — Sat Nov 28, 2026</h1>
<p><strong>81 commits</strong> across <strong>13 repos</strong></p>
<p>🧠 <strong>Skill Vault:</strong> 227 skills total <em>(Vault stats as of 2026-11-27)</em></p>
<hr />
<h2>zero2webmaster</h2>
<h3>land-history (15 commits)</h3>
<p><em>The work improved wetland detection in aerial imagery by refining detection algorithms, enabling login-free data access, anchoring historical photo calibration to blockchain records, and validating the detection screen against external reviews and test sites</em></p>
<ul>
<li>v0.13.0 - Choose Sudith's old aerial frames (1950-06-01, eight frames) before downloading any</li>
<li>v0.13.0 - Measure how far tree shadows reach on each photo, direction by direction</li>
<li>v0.12.0 - Keep tree shadows from counting as wetland "ghosts" on recent photos</li>
<li>v0.11.0 - Download any US study square's elevation, photos, land cover and treetop...</li>
<li>v0.10.1 - Judge screen v2 "useful" against the strongest public-layer comparator, ...</li>
<li>v0.10.0 - Tighten screen v2's scoring after a third outside review, each claim mea...</li>
<li>v0.9.0 - Set next session's goal: login-free lidar, NAIP and land-cover downloaders; note t...</li>
<li>v0.9.0 - Score screen v2 over up to three unseen sites, counting wetlands found ag...</li>
<li>v0.8.0 - Seal the old-photo calibration protocol with OpenTimestamps, before any 1930s-1950...</li>
<li>v0.8.0 - Make screen v2 an old-photo change screen, add relief-aware registration ...</li>
<li>v0.7.0 - Triage the second outside review of screen v2, fix the lands sign, and bu...</li>
<li>v0.6.0 - Estimate the pond each Sudith wetland would hold with its ditches plugged...</li>
<li>v0.5.0 - Complete two OpenTimestamps proofs: hold-out manifest (Bitcoin block 977900) and S...</li>
<li>v0.5.0 - Revise screen v2 after an outside review and calibrate it on Sudith: it f...</li>
<li>v0.4.0 - Download and seal Sudith calibration inputs for screen v2: four NAIP years, land c...</li>
</ul>
<h3>org-hq (10 commits)</h3>
<p><em>Terms of service requirements were implemented and activated, alongside updates to user-facing features including search functionality, memory storage options, and an art sale sharing capability</em></p>
<ul>
<li>v0.160.1 - first full crawler misnomer search imported (72 pages)</li>
<li>capability list brought up to v0.160.1 (terms on sign-in, art sale page, chat logg...</li>
<li>v0.160.1 - terms gate switched on (Kerry approved the wording)</li>
<li>v0.160.1 - Terms and privacy: no Contact Us button; say what Ask is</li>
<li>v0.160.0 - Terms everyone agrees to on sign-in (built, switched off)</li>
<li>v0.159.0 - Remove the "Save to memory" button from Ask</li>
<li>v0.158.1 - Save to memory keeps facts about you; FrogSpace sits with the other pla...</li>
<li>v0.158.0 - handoff notes FrogSpace migration applied and a text-only canary</li>
<li>v0.158.0 - The art sale's shared page for Kerry and Kelly Coates</li>
<li>v0.157.0 - "Save to memory" under each Ask answer</li>
</ul>
<h3>contest-management (9 commits)</h3>
<p><em>The system gained a photo gallery feature for art contests, along with improvements to image handling, cropping, sizing, and contest workflow controls</em></p>
<ul>
<li>Docs: session 20261128f (v1.131.0 artist photos gallery shipped)</li>
<li>v1.131.0 - Artist photos gallery for each contest</li>
<li>v1.130.0 - First-round figures, crops that fit, MB sizes, page controls</li>
<li>Docs: session 20261128d (v1.129.0 shipped; Notion source for 2009-2015 placements)</li>
<li>v1.129.0 - Crop fix for big PNGs, Straighten, picture sizes, Topics row, Writing last</li>
<li>v1.128.0 - Better photo before advancing; Undo decision (Kerry, entry 084BB5)</li>
<li>v1.127.1 - C8118F: Photo Contest invite for an art entry that is a photograph (Kim Woyak), se...</li>
<li>v1.127.1 - art-2015 imported from File Server folders; folder importer built (26cm)</li>
<li>v1.127.1 - Docs: art 2009-2017 File Server folders surveyed; Kerry's import rulings (26cm)</li>
</ul>
<h3>videomigrator-engine (9 commits)</h3>
<p><em>More info needed for a summary</em></p>
<ul>
<li>v10.66.3 - Handoff: the SAVE THE FROGS! Bunny key and WordPress login are on the Hetzner box ...</li>
<li>v10.66.3 - All 28 remaining SoundCloud lessons now have an original file; Kerry checks them o...</li>
<li>v10.66.3 - 22 more SoundCloud lessons matched to originals on Kerry's drive; the 6 still unkn...</li>
<li>v10.66.3 - Group lesson cut into Kalyan, Bhoopali and Jog; SAVE THE FROGS! region note correc...</li>
<li>v10.66.3 - The Bunny storage check now names each library's regions, not just how many there are</li>
<li>v10.66.3 - Handoff: laptop caught up with today's phone sessions; the Allow downloading butto...</li>
<li>v10.66.3 - Shorter roadmap: finished steps moved to the archive, and the phone-session branch...</li>
<li>v10.66.3 - Merge remote-tracking branch 'origin/claude/sharp-wozniak-3pppml' into claude/happ...</li>
<li>v10.66.3 - SAVE THE FROGS! video library checked: optimizing it would save only ab...</li>
</ul>
<h3>crawler (8 commits)</h3>
<p><em>The crawler was optimized to reduce redundant processing costs and memory constraints, while expanding its ability to discover new research content daily</em></p>
<ul>
<li>v0.17.1 - misnomer search stops following links to photos (not deployed yet)</li>
<li>docs - extraction cache is live (Kerry deployed v0.17.0); second call to the same ...</li>
<li>v0.17.0 - crawler no longer pays the AI model twice for a funder page that has not...</li>
<li>v0.16.2 - Crawl4AI's 3 GiB is live; usage log now records the memory limit each da...</li>
<li>v0.16.1 - Crawl4AI gets 3 GiB of memory instead of 2, so pages stop failing when t...</li>
<li>v0.16.0 - docs - Kuma push monitor 115 watches the daily research run; site-control key set</li>
<li>docs - daily research watch is live (Kerry deployed v0.16.0); first run found 13 c...</li>
<li>v0.16.0 - crawler now finds new open-access video research each day for VideoMigra...</li>
</ul>
<h3>site-control (6 commits)</h3>
<p><em>A new feature was developed to show a comprehensive list of all pages on a site with structured information, along with improvements to page creation and content organization</em></p>
<ul>
<li>v0.134.0 - US spelling in a research-feed test name (license)</li>
<li>v0.134.0 - start the weekly VideoMigrator draft by reading crawler's research feed</li>
<li>Every Page list shows one fact per column (v0.134.0)</li>
<li>Every Page list is live in production (v0.133.0, deploy BqQiuCToBC7wXY6z2W2dpf3i7iYX)</li>
<li>one list of every page on a site, whichever system serves it (v0.133.0)</li>
<li>Create New Page asks how you want to start, then shows only that way (v0.132.0)</li>
</ul>
<h3>z2w-skill-vault (6 commits)</h3>
<p><em>Layout refinements were applied across multiple pages, authentication verification was adjusted to handle incorrect login codes, contact information was simplified, and backend compatibility was improved to handle API response variations from a third-party service</em></p>
<ul>
<li>Multi-column rule: donate and checkout pages are not a one-column exception</li>
<li>Layout and button skills: long one-column pages go multi-column; no see-through bu...</li>
<li>z2w-magic-link-auth §11.6: login-code wrong guesses can live in verification_token...</li>
<li>app-terms-and-privacy: Contact Us is a linked sentence, no button (Kerry, 2026-11-28)</li>
<li>sdk-field-moved-silently §2b: test each fallback model separately with a daily canary</li>
<li>sdk-field-moved-silently §2b: Workers AI changed its answer envelope under a runni...</li>
</ul>
<h3>accounts (5 commits)</h3>
<p><em>Account management interfaces were redesigned with improved security features, organizational branding, and enhanced usability across login, profile, and device management pages</em></p>
<ul>
<li>profile menu, confirm-it's-you only when changing something (backup codes accepted...</li>
<li>Login security and admin pages wear the organization's brand in columns; no see-th...</li>
<li>Your account page wears SAVE THE FROGS! branding, full width in two columns with t...</li>
<li>a "Your account" page listing your apps and devices, with log out per device or ev...</li>
<li>a shorter check-your-email page with Log in beside the code, the logo in the top-l...</li>
</ul>
<h3>file-server (4 commits)</h3>
<p><em>Login authentication, button styling, and app token handling were improved across the interface</em></p>
<ul>
<li>v1.150.0 - 8-digit login codes beside the magic link (#116)</li>
<li>v1.149.0 - Title Case on every button; Z2W buttons in the portfolio gradient (#115)</li>
<li>docs: session 197 — v1.148.3 live, both new tokens verified</li>
<li>v1.148.3 - After minting an app token, defer to the app's agent (#114)</li>
</ul>
<h3>financial-engine (3 commits)</h3>
<p><em>Receipt handling and automated monitoring were improved to increase reliability and visibility of failures</em></p>
<ul>
<li>v0.75.0 - Receipt-file failures are emailed; reimbursable read from the body only</li>
<li>v0.74.0 - Reimbursable receipts are flagged; daily AI-model self-test</li>
<li>v0.73.0 - Receipt amounts work again in both ledgers; the daily retry sweep runs f...</li>
</ul>
<h3>static-sites (3 commits)</h3>
<p><em>Documentation and website content were expanded to include troubleshooting guidance and a new photo gallery page</em></p>
<ul>
<li>v1.112.0 - Docs: deployed (2b2a580e), routing live 104/104</li>
<li>v1.112.0 - Docs: how to read a page's public Airtable embed (TROUBLESHOOTING)</li>
<li>v1.112.0 - 2017 SAVE THE FROGS! Photo Contest winners page, as a real gallery</li>
</ul>
<h3>courses-engine (2 commits)</h3>
<p><em>The sign-in experience was redirected to display the course list instead of an outdated login page</em></p>
<ul>
<li>v0.100.1 - Status: Your Courses menu link and roadmap Step 1 updated on bansuribliss.com</li>
<li>Signing in now lands on the academy's course list, not the WordPress page that sti...</li>
</ul>
<h3>videomigrator-dashboard (1 commit)</h3>
<p><em>Lesson video playback was integrated with Bunny Stream, and the capability documentation was updated</em></p>
<ul>
<li>v1.42.0 - An approved lesson video plays from Bunny Stream on its upload page; cap...</li>
</ul>
<hr />
<p>Daily Work Summary initially created by <a href="https://zero2webmaster.com/kerry-kriger">Zero2Webmaster Founder Dr. Kerry Kriger</a></p>
<p>Contribute to the public repository at: https://github.com/zero2webmaster/daily-work-summary</p>
<p>Need to change the timing or timezone of these emails? <a href="https://github.com/zero2webmaster/daily-work-summary#customizing-the-email-schedule">Click here</a> for instructions.</p>
<p><em>Covers Sat Nov 28, 2026 · generated 2026-11-28 23:20 EST</em></p></div>