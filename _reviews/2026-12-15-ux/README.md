# Independent UX review — 15 December 2026: actions

Three reviewers worked independently on the live site, with read-only access and no
sight of each other's or the owner's views: visual and heuristic UX
(`visual-report.md`), a task-based walkthrough with three personas
(`tasks-report.md`), and links, accessibility and technical health
(`tech-report.md`). Screenshots were not kept in the repository.

Spot-checked against the repository before writing this list: the false
cross-reference (cyber 15 Dec, Power BI), the CSS rule hiding the level summary
on phones, the method links without anchors, the missing CSP, and the count of
items whose sources are news only (15 of 82 by a narrow news-domain list; the
walkthrough counted 19).

Baseline: no broken links or anchors (619 internal, 241 external), 0 axe
violations in 40 runs, Lighthouse 99–100, no JavaScript, 6 requests per page.
The problems are arrangement and content, not craft.

## A. Layout and templates (no change to the daily tasks)

| # | Action | Source | Effort |
|---|--------|--------|--------|
| A1 | Status line per item from its `pressure` entries (for example "Exploited, no fix, critical"), in text, shown under the heading and after each title in "In this issue". Entries already map to headings through `at`. | visual 1, tasks 4 | M |
| A2 | "Still open" block on each day page and feed entry, built from `carried: true` entries, linking to each `ref` write-up. Driver link reads "open since <first>, last update <ref>" instead of today's date. | visual 3, tasks 1 and 5 | M |
| A3 | Keep the level summary on phones (drop the rule at components.css ~794); link each gauge to `/pressure/#ms-<id>`; move the current readings above the method detail. | visual 5 and 9, tasks 10 and 11 | S |
| A4 | Catch-up marker when the item date is before the issue date; explain "catch-up" in the key. | visual 7, tasks 3 and 13 | S |
| A5 | Phone navigation: item number on each heading, a "Contents" link after each item; fix `.audit-link` padding below 52rem. | visual 8 and 12 | S |
| A6 | One line under the dateline: written by an AI model from public sources, not reviewed by a person; on older issues, a pointer to the latest. Short About page with an error-report route. | tasks 6 | S |
| A7 | Indexes list each day's item titles, so the archive can be searched with Ctrl-F. | tasks 8 | S |
| A8 | Smaller fixes: one measure for Evidence and Analysis; display rounding at band edges; 320 px reflow on /feeds/ and /pressure/; feed `updated` from the last commit rather than a fixed 06:30; `og:description`; a 404 page; repeated date heading and raw ◆/◇ in feed entries; mislabelled "GitHub advisories" link on /sources/. | visual 14, tasks 12, tech | S each |

## B. Security

| # | Action | Source | Effort |
|---|--------|--------|--------|
| B1 | Content Security Policy `<meta>` in `_includes/head.html` (no scripts, self-hosted styles and fonts only). The day files are written unattended from attacker-reachable web pages and kramdown passes raw HTML through, so an injected tag would publish. Add a "no HTML tags" rule to both prompts' self-check and to housekeeping's checks. | tech 1 | S |

## C. Daily-task prompts (both tasks)

| # | Action | Source |
|---|--------|--------|
| C1 | Every item links at least one authority, vendor or named-research source; otherwise the Evidence says "secondary sources only". "CISA lists" and "vendor confirms" items must link the CISA or vendor page. | tasks 2, tech 2 |
| C2 | A claim of earlier coverage in the other publication must match a published heading there (check the day file, not the audit log). | tasks 7 |
| C3 | Decision as its own short line ("Do: …") after the title, rendered by the template; Analysis keeps placement, exposure and what would change it. Needs a template change as well. | visual 2 |
| C4 | No process notes in reader text (what was fetched or not, how the brief scores); those go to the audit log. Headlines do not say "nothing new in today's window" when items exist. | tasks 3, owner review |
| C5 | CVE link text points to the CVE record, or says what it links to. | tech 3 |

## D. Decisions for the owner

| # | Decision | Notes |
|---|----------|-------|
| D1 | Gauge saturation: cyber has been Storm since 7 Dec and capped at 1.00 since 10 Dec. Display-only option: show "since <date>" and "new today: n, open: n" beside the level. Calculation option: separate an open-items floor from new pressure. | The display option needs no calibration change; the calculation option changes the method. |
| D2 | One history window everywhere (7 or 14 days). | Display only. |
| D3 | Home first screen: shrink the statement or lead with a "Today" strip on all viewports. | Design. |
| D4 | The false Power BI cross-reference in cyber 15 Dec: corrections normally never change day text. Allow a logged text correction for factual errors, or add a correction note only. | Precedent for future factual errors. |
