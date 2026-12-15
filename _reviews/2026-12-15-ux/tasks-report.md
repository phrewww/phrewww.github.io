# Task-based walkthrough: phrewww.github.io

Date of walkthrough: 15 Dec 2026 (live site, build "15 December 2026").
Method: Python Playwright with system Chrome. Personas A and C at 390x844, persona B at 1440x900. Navigation by clicking visible links from the start page (home, or a day page for C). "Screens" means viewport heights scrolled. Screenshots are in `/home/claude/ux-review/tasks/`. Helper scripts are in `/home/claude/ux-review/scripts/`. Nothing in the site repo was modified, and no forms were submitted.

## Task results

| # | Task | Persona | Outcome | Effort |
|---|------|---------|---------|--------|
| 1 | Most important AI item today, and does it need action today? | A (phone) | Success with difficulty | 2 clicks, ~1.7 screens; got conflicting signals |
| 1 | same | B (desk) | Success with difficulty | 1 click, ~1.5 screens; same conflict |
| 2 | Anything exploited today, and is there a patch? | A | Success with difficulty | 0 clicks for the gauge answer (1 screen). Reading both day pages takes 2 clicks and ~16.6 screens; the Storm driver is not on today's page |
| 2 | same | B | Success with difficulty | 3 clicks plus 1 disclosure. Full list of open items only on /pressure/ (~7 screens down, collapsed) |
| 3 | What the level means and which item drives it | A | Success with difficulty | 1 click; worked example at 4.7 screens, cyber section at 11.3 screens of 15 |
| 3 | same | B | Success | 1 click plus 1 disclosure, ~6.7 screens |
| 4 | Verify an item against its primary source | B, today's AI item (AI Hulud) | Success | 2 clicks to AIR; the source supports the claims |
| 4 | same | B, 10 Dec "F5 confirms exploitation" | Failure (no primary source) | 2 clicks; only Help Net Security and Security.nl are linked |
| 5a | Find the issue from 3 days ago | B | Success | 2 clicks, ~1 screen |
| 5b | Find last week's item by product name ("TeamViewer") | B | Success with difficulty, close to failure | 7 clicks, ~36 screens scrolled (estimated ~60 on a phone); no search |
| 6 | Subscribe without email | A | Success | 1 click (footer link, 2 screens down); tapping a feed shows raw XML |
| 7 | What is this, who writes it, how far to trust it (landing on a day page) | C | Success with difficulty | 15 screens to the first AI disclosure, or 1 click on the brand to reach home. No About page, no operator, no corrections channel |
| 8 | Get home and switch digests | A | Success | 3 clicks; from the bottom of a page you scroll back 5 to 15 screens first |

## Walkthrough notes (where I hesitated or guessed wrong)

- T1 (A): On home, the watch front gives two candidates for "most important". The headline is "AI Hulud worm … nothing new in today's window." The gauge's "Main driver" is a different item: "Bifrost … (14 Dec, fading)". I opened today's page (`A1-watch-today-top.png`). Item 1 says "Status: exploited in the wild … still spreading", as plain prose at the start of the Evidence paragraph (`A1-watch-item1.png`). The level is Breeze, which per /pressure/ means "nothing recent needs urgent action". On mobile that sentence is hidden on home, so I only learned it later. I could not tell whether action was needed today. The Analysis paragraph says "Decide whether…", which is a decision for this week, not a verdict for today.
- T2 (A): The cyber front shows "Storm 5 of 5, Main driver: Exchange Server SE zero-day: still no fix (15 Dec)" (`A2-home-cyber-front.png`). That answers the question, but the link opens the 10 Dec page (`A2-exchange-driver-landing.png`), whose text says "There is still no security update" as of 10 Dec. Today's cyber page (11.7 screens, `A2-cyber-today-top.png`) never mentions Exchange. Its contents list has no exploited or fixed markers, so I had to read all six Evidence paragraphs.
- T2 (B): The full picture is only in /pressure/ → "Show inputs for 15 Dec (13 items)" (`B3-cyber-inputs-15dec.png`). Seven of the 13 scored items are "carried" open, exploited items (Exchange, FLASHHILL NetScaler bootkit, TURNTAG, HashiCorp…) that appear nowhere on today's brief.
- T3 (A): Both "What this means and how it's calculated" links go to the top of /pressure/, not to the publication's section, although the ids `#ms-watch` and `#ms-cyber` exist. On a phone the cyber explanation starts 11.3 screens down (`A3-pressure-cyber-mobile.png`).
- T4 (B): AI Hulud → AIR returns 200, and the page supports the figures (345 repos in 44 minutes; "more than 400" by 10 Dec). AIR's own title says 385, and AIR notes that a third of the repos were made by the operator. The digest leaves that caveat out. Today's PostHog and Brandefense links also resolve. A scan of all 82 items shows that 19 (23%) link only to news or aggregator sites (see finding 2).
- T5 (B): The archive index shows only each day's headline (`B5-cyber-index.png`). Ctrl-F "TeamViewer" finds nothing. "Earlier day" appears only at the very bottom of each day page (`B5-day-nav-bottom.png`), so I hopped 12→11→10→9→8→7 Dec, scrolling each page to the end (6.3+8.1+9.3+7.1+5.1 screens).
- T7 (C): I landed on /cyber/2026-12-10.html (`C7-day-landing.png`). Nothing above the fold says an AI wrote it, and the first disclosure is the footer at 15.0 of 15.4 screens (`C7-day-footer.png`). The page also does not say it is 5 days old or that newer issues exist. The `<title>` and meta description carry no disclosure either.

## Findings, most consequential first

### 1. Day pages leave out the open, exploited items that set the day's level
- Evidence: Home → Cyber "Read 15 December" (/cyber/2026-12-15.html, `A2-cyber-today-top.png`). The issue lists 6 items, and the Storm driver (Exchange zero-day, no fix) is not among them. /pressure/ → "Show inputs for 15 Dec (13 items)" (`B3-cyber-inputs-15dec.png`) shows 7 carried items, all "exploited" with remedy "mitigation", that are absent from the page. A reader who reads only "today's brief" (the main path from home and the feed) misses the single most urgent item. The feed page says "The pressure level is not in the feed", so feed readers never see these items at all.
- Classification: usability risk (information-architecture gap with safety impact).
- Severity: high.
- Fix: Add a "Still open" block to every day page and feed entry, built from the `carried: true` entries in the `pressure:` front matter. Give each one line with its label, maturity, remedy, "first reported" date and a link to the latest write-up. This needs no change to the writer contract.

### 2. About a quarter of items never reach a primary source, despite the site saying news is never the only source
- Evidence: /sources/ (`C7-sources.png`) says "news (used to find candidates, never as the only source)". A scan of the Evidence links in all 82 items (6–15 Dec) finds 19 that cite only news or aggregator sites, including several that drive the level:
  - "F5 confirms exploitation…" (/cyber/2026-12-10.html): Help Net Security and Security.nl only, no F5 advisory.
  - "CISA lists exploited Vite dev-server flaw" (/cyber/2026-12-12.html): The Hacker News and Windows Forum only, no CISA KEV link.
  - "llama.cpp: ZDI publishes CVEs" (/watch/2026-12-11.html): two radar.offseq.com pages, no ZDI link.
  - The Exchange "35,000 servers" item (the Storm driver's link target): Security.nl and Security Boulevard.
- Classification: confirmed defect (the claim on /sources/ does not hold).
- Severity: high (the site's trust model is "check the sources before acting").
- Fix: Add a rule to the writer's self-check: at least one link per item to an authority, vendor or named-research source, or the item is labelled "secondary sources only". Render the source kind next to each link (for example "CISA · authority", "The Hacker News · news"). Add a build-time lint that fails or flags items whose links are all on news domains.

### 3. Conflicting signals about what matters today on the AI watch
- Evidence: Home (`A0-home-mobile.png`) and /watch/2026-12-15.html. The headline ends "nothing new in today's window". The gauge driver is a different item from yesterday, marked "fading". Breeze means "nothing recent needs urgent action". Item 1, though, is "exploited in the wild … still spreading" across 400+ repositories and touches developers' credentials. Its `exposure: niche` scoring keeps it from driving the level, and nothing on the reader-facing page explains that. 4 of 20 headlines carry "nothing new" or "quiet" wording. "Catch-up" (on 9 of 20 day files) is never explained in the site's own pages.
- Classification: usability risk.
- Severity: high for persona A, who would likely stop at "nothing new".
- Fix: Drop "nothing new in today's window" from headlines; say "Catch-up from 10–11 Dec" in the meta line instead. Under the dateline, add a one-line "Lead" that names item 1 with its status and the level's driver if they differ (for example "Highest-scoring open item: Bifrost (14 Dec)"). Explain "catch-up" in the key.

### 4. Status and fix state are buried in prose; nothing is scannable
- Evidence: "Status: exploited in the wild" is the first words of a serif paragraph (`A1-watch-item1.png`, `B4-powerbi-item-desktop.png`). The "In this issue" list shows titles only. Whether a patch exists is mid-paragraph, for example "Both flaws are fixed (8 and 10 December)". The front matter already holds `maturity` and `remedy` for each item.
- Classification: improvement opportunity.
- Severity: high value, low effort.
- Fix: Render two text chips from the existing front matter under each item title and in the contents list, for example "Exploited · No fix", "Exploited · Patch", "Fixed by vendor". Use text, not colour alone. A CISO could then answer task 2 from the contents list in 1 screen.

### 5. Driver links mislabel date and target, and land on stale text without warning
- Evidence: Home cyber driver "Exchange Server SE zero-day: still no fix (15 Dec)" → /cyber/2026-12-10.html#shadowserver… (`A2-exchange-driver-landing.png`), a 10 Dec write-up. The watch driver label "Bifrost AI gateway MCP stdio RCE (CVE-2026-90898)" lands on a heading worded "Bifrost AI gateways left without authentication reportedly hijacked to steal LLM provider keys" (`A3-bifrost-driver-landing.png`). I paused to check I was in the right place.
- Classification: usability risk.
- Severity: medium.
- Fix: Label carried drivers "(open since 6 Dec; last update 10 Dec)" rather than "(15 Dec)". Make the scoring label match the published heading, or show the heading. On the target page, show an "Open item, still unfixed as of 15 Dec" note when it is reached as a driver, for example via a `?driver` anchor or a static "Still open" block (finding 1).

### 6. Persona C gets no AI disclosure, operator or freshness cue on day pages
- Evidence: /cyber/2026-12-10.html on a phone. The first "AI model … without human review" text is at 15.0 of 15.4 screens (`C7-day-footer.png`), and the meta description is just the headline. No About page, no named operator beyond the handle, no contact or corrections route. The /pressure/ corrections log covers scores, not text. The page does not say it is an old issue or that its "no security update" statements may have changed.
- Classification: usability risk.
- Severity: medium-high (security guidance read out of date and without context).
- Fix: Put one line under the dateline: "Written by an AI model from public sources; not reviewed by a person. About this site." On non-latest issues, add "This is the 10 Dec issue. Latest: 15 Dec", with the still-open status from finding 1. Add a short About page (who runs it, how to report an error, corrections policy) and link it from the footer.

### 7. A false cross-reference in today's cyber brief
- Evidence: /cyber/2026-12-15.html, item 3 (Power BI zero-day) says "Catch-up: first covered in the AI & ML security watch on 2026-12-14". /watch/2026-12-14.html has no such item (Bifrost, GitLab, Five Eyes). `_audit/watch/2026-12-14.md` line 119 shows it was considered and dropped as a "conventional target".
- Classification: confirmed defect (content).
- Severity: medium (a reader who goes to check will not find it, which erodes trust).
- Fix: Correct the text. Add a writer self-check that a claimed cross-coverage date matches a published heading in the other section.

### 8. The archive cannot be searched by product name
- Evidence: Task 5b, "TeamViewer" (cyber 7 Dec, item 3). The index lists only headlines (`B5-cyber-index.png`). Day navigation is only at the bottom (`B5-day-nav-bottom.png`). It took 7 clicks and ~36 screens on desktop; a phone would need ~60 (day pages are 7–15 screens on mobile).
- Classification: usability risk.
- Severity: medium (it grows every day).
- Fix: On each index, list each day's item titles under its headline (from the `###` headings or `pressure[].item`), so Ctrl-F works. Add an "All items" page with one row per item and a status chip. Add earlier and later links near the dateline too. A no-JS option is a link to a site search on a search engine.

### 9. The cyber gauge is saturated and carries no daily information
- Evidence: /pressure/ cyber table (`B3-cyber-inputs-15dec.png`). Level 5 every day since 7 Dec. Pressure is 1.00 (capped) on 10–15 Dec, because the Exchange carry (0.80) plus a third of NemesIIS already exceeds 1. Under the 30-day carry rule this can last into January, with "check exposure today" shown daily.
- Classification: usability risk (alarm fatigue).
- Severity: medium.
- Fix: Show what changed today next to the level (new exploited items today: n; open items: n). Or separate an "open-items floor" from new pressure in the display. Consider showing the uncapped value or the number of open no-fix items so movement stays visible.

### 10. The level's meaning is hidden on mobile home
- Evidence: `components.css` line 794, `.front .gauge-summary { display: none; }` below 52rem. On a phone, home shows "Storm 5 of 5" without "If you run them, check exposure today" (`A2-home-cyber-front.png` vs `B0-home-desktop.png`). The summary is the one actionable sentence for persona A.
- Classification: confirmed defect (a deliberate rule, but it removes the key cue for the main mobile persona).
- Severity: medium.
- Fix: Keep `.gauge-summary` on mobile; hide the 14-day history bars instead if space is the concern.

### 11. Method-page links do not jump to the right section
- Evidence: Both fronts link to `/pressure/`. The sections already have `id="ms-watch"` and `id="ms-cyber"`. On mobile the cyber section starts 11.3 screens down.
- Classification: improvement opportunity.
- Severity: low-medium (one-line fix).
- Fix: Link each front's "What this means…" to `/pressure/#ms-watch` or `/pressure/#ms-cyber`, and add a short "Why today" summary at the top of each section.

### 12. The pressure table contradicts the scale near band edges
- Evidence: /pressure/, AI watch row "2026-12-10 · 1 · Calm · 0.18", while the scale says Breeze starts at 0.18. The likely cause is that 0.1757 is rounded for display (`_includes/fmt2.html`).
- Classification: confirmed defect (display).
- Severity: low.
- Fix: Round down for display, or show three decimals when a value sits within 0.005 of a band edge.

### 13. Jargon a reader has to decode
- Evidence: "today's window", "Catch-up", "carried", "fading", "Placement:", "Calibration v2, provisional" appear on reader pages without explanation. The index covers promise "the past 24 hours", yet 3 of 6 cyber items and both AI items today are catch-ups from 9–11 Dec.
- Classification: improvement opportunity.
- Severity: low-medium.
- Fix: Add a short glossary to the "How to read each item" key. Reword the cover lines to "new in the past 24 hours, plus catch-ups".

### 14. Feed links open raw XML on a phone
- Evidence: /feeds/ → tap watch feed URL (`A6-feed-tapped.png`). There is no copy affordance; the user has to long-press the link to copy it. The rest of the feed page is clear, and autodiscovery `<link rel="alternate">` tags are present.
- Classification: improvement opportunity.
- Severity: low.
- Fix: Add an XSL stylesheet to the feeds that renders "This is a feed: paste this address into your reader", or show the URLs as selectable code text with a separate "open" link.

### 15. Switching between digests is generic
- Evidence: The nav switches to the other digest's index, not the same day. The footer has no digest links, so from the end of a 12-screen page you scroll all the way up.
- Classification: improvement opportunity.
- Severity: low.
- Fix: Add "Same day in the Cyber security brief →" next to the day navigation, and both digest links in the footer.

## What worked well
- The Evidence and Analysis split, the rail labels and the "Reported <date>" make claims auditable. Desktop reading layout is clean (`B4-powerbi-item-desktop.png`).
- Analysis paragraphs state uncertainty and what would change the assessment. That is unusually honest for machine-written content.
- /pressure/ is transparent: full inputs, weights, corrections log and a worked example. Per-day audit logs exist. Persona B could reconstruct every level.
- The feed page is clear and private by design, with autodiscovery tags.
- Persistent top nav and brand link make getting home trivial. Sampled source links resolved (CISA returns 403 to scripts only).
