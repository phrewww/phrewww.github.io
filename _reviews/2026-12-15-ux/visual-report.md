# phrewww.github.io: visual design and heuristic UX review

Reviewed live on 15 Dec 2026 at 390x844 and 1440x900, in light and dark. Screenshots are in `/home/claude/ux-review/visual/` and named `<page>-<phone|desk>-<light|dark>-<view|full|tileN>.png`.

## Summary

1. The craft is high: the type system, the Evidence/Analysis split, the series colours and dark mode are good, and every contrast pair I measured passes AA. Most of the problems are about how information is arranged, not how it looks.
2. Triage is the weak point. Each item is about 370 words of unbroken prose. The structured judgements the site already stores for every item (maturity, exposure, remedy, severity) never appear on the day page, and "Status:" and "Decision:" sit inside the paragraphs.
3. The pressure gauge and the day pages are disconnected. Today's Cyber "Storm" is driven by an item that does not appear in today's Cyber issue. The driver link text does not match the heading it opens, and the day pages show no level at all.
4. The gauge has stopped telling readers anything. Cyber has been at Storm (pressure 1.00) for 9 days in a row and says "check exposure today" every morning, which invites alarm fatigue.
5. Phones get the weakest version. The home page hides the level's one-line action on phones, a day page runs to about 10,000 px with no way back to the contents, and "What this means" lands 9,500 px above the reading it explains.

---

## Findings, most consequential first

### 1. Day pages hide the triage data the site already has
- **Observed:** /cyber/2026-12-15.html, both viewports (`cyber-1215-desk-light-tile0.png`, `-tile1.png`, `cyber-1215-phone-light-tile1.png`). Each item is a heading, then about 180 words of serif Evidence, then about 180 words of sans Analysis. The left rail holds only "Reported <date>" and the same two labels (Evidence, Analysis) on every item. The rail is identical from item to item, so scanning it tells you nothing. The status is the first clause of the prose ("Status: exploited in the wild."). Meanwhile the day file's front matter scores every item on maturity, exposure, remedy and severity (`cyber/2026-12-15.md`, `pressure:`). Those values appear only on /pressure/, inside collapsed `<details>`.
- **Classification:** improvement opportunity (with the consequence of a usability risk)
- **Severity:** high
- **Why it matters:** this audience wants to know, per item, "exploited? do I run it? is there a fix? how bad?" before deciding to read on. Today that takes reading prose. Six items is about 2,200 words just to triage.
- **Fix:** render the four front-matter values as compact text chips in the rail under "Reported", e.g. `Exploited · Wide · Patch · Critical`. Use sentence case, text not colour, so it fits DESIGN.md's rule against all-caps eyebrows. Put the same chips after each title in "In this issue", so the contents page becomes the triage view. Mark `remedy: none` ("No fix") with the series accent. The `at:` field already maps each entry to its heading.

### 2. The action is buried mid-paragraph in Analysis
- **Observed:** every Analysis paragraph follows the same pattern: Placement… exposure… "Decision: …" … "What would change this: …". For the Microsoft 365 item, "Decision:" starts on line 7 of 13 (`cyber-1215-phone-light-tile2.png`), with nothing setting it apart typographically.
- **Classification:** usability risk
- **Severity:** high
- **Why it matters:** executives read for the decision, practitioners for the check. Both have to find it in the middle of the paragraph, on every item.
- **Fix:** the template already rewrites paragraph prefixes with Liquid `replace`. Do the same for `Decision:` and `What would change this:`, turning them into bold run-in labels. Better, have the writer emit Decision as its own line, rendered first under the item title as a one-line "Do:" before Evidence. Keep the Analysis rule and typeface for the rest.

### 3. The gauge and the issue it summarises don't connect
- **Observed:** home and /cyber/ show "Storm 5 of 5 · Main driver: Exchange Server SE zero-day: still no fix (15 Dec)" (`home-desk-light-full.png`). The link opens /cyber/2026-12-10.html at a heading that reads "Shadowserver counts about 35,000 Exchange servers exposed…". So the link text, the date and the destination heading all disagree. Today's Cyber issue (6 items, `cyber-1215-desk-light-view.png`) does not mention Exchange at all; the item driving Storm is a carried item that lives only in front matter. The Watch driver has the same problem: "Bifrost AI gateway MCP stdio RCE (CVE-2026-90898)" opens a heading that reads "Bifrost AI gateways left without authentication reportedly hijacked…". No day page shows the pressure level.
- **Classification:** usability risk. The mismatch between label and destination is a consistency defect (Nielsen #4, and #1 visibility of system status).
- **Severity:** high
- **Why it matters:** a reader who sees Storm on the home page and taps "Read 15 December" finds six items, none of them the Storm cause. Readers will doubt the gauge or the issue, and the site's credibility rests on traceability.
- **Fix:** (a) give each day page a one-line pressure strip under the dateline, e.g. "Storm, 5 of 5. Still open: Exchange Server SE zero-day (since 7 Dec) →". (b) Add a short "Still open" list under "In this issue" for `carried: true` items, linking to their `ref` pages. (c) Make the driver link text the destination heading, or show "(first reported 10 Dec)" rather than "(15 Dec)".

### 4. The gauge is saturated, so the top level carries no information
- **Observed:** /pressure/ (`pressure-desk-light-tile4.png`, `-tile5.png`): Cyber has been at "5 · Storm" with pressure 0.91–1.00 every day from 7 to 15 Dec. The home sparkline is a solid block of maximum bars (`home-desk-light-full.png`). Rule 2 keeps open items at full weight for up to 30 days, so Storm can last a month. Every day the card says "If you run them, check exposure today."
- **Classification:** usability risk (indicator design)
- **Severity:** high
- **Why it matters:** a five-level scale used by senior readers has to discriminate. An alarm that says "today" for nine days running trains readers to ignore it, and it cannot signal a second, worse event. That is crying wolf.
- **Fix (design side):** separate "new pressure" from "standing exposure". For example, show the level from new items and an "open, unfixed" count next to it ("Gale · 1 open zero-day, day 9"). Or change the copy after N days at the same driver ("Storm, unchanged since 7 Dec: same Exchange zero-day; nothing new today"). Put "since <date>" next to the level name, where it is seen, instead of in the 13px direction line. The calibration itself is outside this review, but the display should at least make persistence visible.

### 5. On phones the home page hides the action line and buries the urgent publication
- **Observed:** `home-phone-light-full.png` against `home-desk-light-full.png`. Below 52rem, `.front .gauge-summary { display: none; }` (components.css line 794) removes "Exploitation of widely used systems with no full fix. If you run them, check exposure today." A phone reader sees "Storm 5 of 5" and no meaning. Watch always comes first, so the Storm card starts at about 1,010 px and the word "Storm" sits at y=1,163 (measured), past the first screen. DESIGN.md says the summary is hidden "so the latest headline reaches the first screen". Only the Watch headline does, and it is the less urgent one.
- **Classification:** usability risk (a deliberate rule with a poor outcome)
- **Severity:** medium-high
- **Why it matters:** the brief says readers are often on phones. The shortest path to "do I need to act?" is the level plus its one sentence, and phones lose that sentence.
- **Fix:** hide the section blurb (`.front-summary`) on phones but keep `.gauge-summary`. Add a two-row "Today" strip at the top of the home page on all viewports ("Cyber · Storm 5/5 · check exposure today / AI & ML · Breeze 2/5"), or sort the two fronts by level on phones.

### 6. The desktop home page spends its first screen on a slogan
- **Observed:** `home-desk-light-view.png`. The 100px display statement "Security for systems that reason and act." and the intro take y=150–450. The levels appear at y=823 of 900, just above the fold, and no headline is visible. The slogan also describes only the AI watch, not the Cyber brief.
- **Classification:** improvement opportunity
- **Severity:** medium
- **Why it matters:** returning readers come daily for the state of things, not the pitch. Above the fold should answer "what's the pressure and what's new?" in about 5 seconds.
- **Fix:** shrink the statement to `--text-2xl` or move it into a single line beside the mark, which lifts both fronts by about 350 px. Alternatively, keep the statement for first-time visitors and lead with the "Today" strip from finding 5.

### 7. New items and catch-ups look the same
- **Observed:** /watch/2026-12-15.html (`watch-1215-desk-light-tile0.png`). Both items are catch-ups ("Reported 10 Dec", "Reported 11 Dec"), and the standfirst says "…nothing new in today's window." The home page still sets that standfirst at 30px as the day's lead (`home-desk-light-view.png` area). On the Cyber issue, 2 of 6 items are catch-ups. "Catch-up" appears only as words inside the Evidence prose, and the "Reported" date is muted 15px grey.
- **Classification:** usability risk
- **Severity:** medium
- **Why it matters:** "Is this new since yesterday?" is the first triage question for a daily reader. Re-reading old news under a "today" frame wastes attention and erodes trust.
- **Fix:** add a "Catch-up" or "Earlier report" chip in the rail and the contents when the item date is before the issue date. The layout already parses that date, so this is a Liquid comparison. On the home front, when an issue has no new items, say so in the meta line ("2 items, both catch-ups") instead of showing the lead at full size.

### 8. Long phone pages with no way back
- **Observed:** /cyber/2026-12-15.html on phone is 9,909 px for 6 items, about 1,500 px each (`cyber-1215-phone-light-tile1.png`…`tile6.png`). The masthead is not sticky, there is no "back to contents" link, and the 1–6 numbers in "In this issue" are not repeated on the item headings. Once past the contents, the reader doesn't know whether they are on item 3 or item 5.
- **Classification:** usability risk (Nielsen #3 user control, #6 recognition over recall)
- **Severity:** medium
- **Why it matters:** phone readers jump to one item from the contents, then want the next. Today that means scrolling back through 5,000+ px.
- **Fix:** repeat the number in each item heading ("3 / 6" in the rail or as a prefix), and add a small "↑ Contents" link after each Analysis. No JavaScript is needed, which keeps the no-JS principle. Optionally make the masthead band `position: sticky` at a reduced height on phones.

### 9. "What this means" lands at the top of a 12,700 px page
- **Observed:** the gauge link points to `/pressure/` with no fragment. On phone, the current readings are at `#ms-watch` (y=6,653) and `#ms-cyber` (y=9,517), after the scale, the formula, nine scoring rules, a worked example, a weights table and the corrections log (`pressure-phone-light-tile*.png`). The anchors exist but nothing links to them.
- **Classification:** confirmed defect (wayfinding)
- **Severity:** medium
- **Why it matters:** the reader tapped from a specific gauge and lands in method detail, eleven screens away from the reading they were asking about.
- **Fix:** link each gauge to `/pressure/#ms-<id>`. Move the two "current reading" sections up, after "The scale" (what it means) and before the formula (how it's calculated), and collapse "Scoring rules" and "Corrections" into `<details>`.

### 10. The 14-day strip is hard to read
- **Observed:** home and section covers (`home-desk-light-full.png`, `cyber-desk-light-full.png`). The strip covers 14 days, the level uses a 7-day window, and the /pressure/ step chart covers 6–15 Dec (10 days), so there are three different windows. Days with no issue (2–5 Dec) show only the 18% ghost track. On amber these read as full-height pale bars, i.e. as data ("lighter Storm"). There is no level scale, and Breeze versus Strong wind differs by 6 px. The micro-captions ("2 Dec · Last 14 days · 15 Dec") are set condensed at 13px.
- **Classification:** usability risk
- **Severity:** low-medium
- **Why it matters:** the strip is the only trend cue on the home page, and it can be misread as "the four days before were also high".
- **Fix:** use one window everywhere (7 or 14 days). Drop the ghost track for "no issue" days and use a baseline dot instead. Add a one-word end label ("Storm" at the top-left of the strip). On the method page, start the chart at the same day as the strip.

### 11. Section indexes don't show each day's level or novelty
- **Observed:** /cyber/ and /watch/ (`cyber-desk-light-full.png`, `cyber-phone-light-full.png`). Each row has the date, weekday, headline and "N items". The level history is on /pressure/ only.
- **Classification:** improvement opportunity
- **Severity:** low-medium
- **Why it matters:** looking back ("when did this start? which days were heavy?") is a common executive question before a briefing.
- **Fix:** add the level name and the five-segment glyph (already drawn for the scale table) to the rail of each day row, plus "n new / n catch-up".

### 12. Audit-log note is stuck in a narrow right column on phones
- **Observed:** `cyber-1215-phone-dark-tile6.png`. "How this issue was compiled… audit log" starts at x=192 on a 390px screen and wraps to four lines in about 180 px. Cause: `.audit-link` keeps `padding-left: calc(var(--rail) + var(--rail-gap))`. The 52rem media query resets `.digest-body` but not `.audit-link`.
- **Classification:** confirmed defect
- **Severity:** low
- **Fix:** add `.audit-link { padding-left: 0; }` inside `@media (max-width: 52rem)`. Also say that the link leaves the site for GitHub (e.g. "audit log on GitHub").

### 13. Wayfinding outside the two publications
- **Observed:** the masthead links only the two publications. Pressure, Sources and Feeds are reachable only from the footer or a gauge link, and when you are on them no nav item is marked current (`pressure-desk-light-tile0.png`, `sources-desk-light-full.png`). On phone the footer wraps "GitHub" onto its own line (`feeds-phone-light-full.png`).
- **Classification:** improvement opportunity
- **Severity:** low
- **Fix:** add "Method" (Pressure) to the masthead nav, with `aria-current` and the underline on /pressure/, /sources/ and /feeds/ (all three are about method). Tidy the phone footer into two even rows.

### 14. Typographic rhythm on the secondary pages
- **Observed:** on /sources/, /pressure/ and /feeds/ the display H1 nearly touches the lede; the descenders of "every morning" almost meet "Before searching" (`sources-desk-light-full.png`). On /pressure/, condensed h2s ("How the level is calculated") sit next to normal-width h3s ("Scoring rules", "A worked example", "Weights"), which look like a different system (`pressure-desk-light-tile1.png`/`tile2.png`). On day pages, Analysis is capped at 36rem against 40rem for Evidence, so each item has two ragged right edges.
- **Classification:** improvement opportunity
- **Severity:** low
- **Fix:** add `margin-bottom: var(--space-5)` under the page H1. Set h3 in the same condensed width as h2 at a smaller size. Let Analysis use the full 40rem measure minus its rule padding.

### 15. Dark-mode chrome is heavy on section pages
- **Observed:** `watch-desk-dark-view.png`, `cyber-1215-phone-dark-tile0.png`. The full-saturation violet or amber masthead band stays in dark mode (intended, per DESIGN.md), and section covers add a 6px accent rule 30px below it. That makes two accent bars stacked at the top of a dark page. The bright amber band is the brightest thing on screen when reading at night.
- **Classification:** improvement opportunity
- **Severity:** low
- **Fix:** in dark mode, reduce the masthead band to a 6px accent rule with the nav on the surface colour, or drop the cover rule when the band is present.

### 16. The feed omits the level
- **Observed:** /feeds/ says "The pressure level is not in the feed."
- **Classification:** improvement opportunity
- **Severity:** low
- **Why it matters:** feed readers are the most engaged audience, and they lose the main signal.
- **Fix:** prefix each entry title with the level ("Storm · 2026-12-15 — CISA adds…") and put the strip line from finding 3 at the top of the entry content.

---

## What works and should be kept

- **Evidence/Analysis separation.** Filled versus hollow diamond, serif versus sans, a plain paragraph versus one with an accent rule. It is the site's best idea, it carries the epistemic distinction without colour, and it holds in dark and forced-colours modes.
- **Type system.** Condensed Archivo for structure and Newsreader for reading. The giant ISO dateline gives each day an unmistakable record key. The reading measure is about 70 characters, and line height is generous on phone (18/29).
- **Series identity.** Violet and amber work as a publisher's series colour, applied consistently to the band, the dateline, the TOC numerals and the analysis rule.
- **Contrast and targets.** Every pair I measured passes AA (muted text 5.9:1 light and 7.9:1 dark; amber-900 on amber 5.8:1). Standalone links have 44px hit areas.
- **Dark mode.** It is genuinely designed rather than inverted: the fronts move onto the surface under an accent rule, and the accents are lightened (violet-300, amber-300).
- **"In this issue" contents and the earlier/later day navigation.** The day navigation shows each neighbour's headline, not just a date.
- **Honest provenance.** "Not reviewed by a person", the source links at the end of Evidence, audit logs, and a method page with a worked example computed from live data and a public corrections log. These are rare and valuable for this audience. Keep them, but move them below the readings (finding 9).
- **Gauge basics.** The five-segment meter with its text equivalent ("Storm 5 of 5") and the plain-language summary sentence is the right pattern. Its problems are the saturation and its absence from phones and day pages, not the gauge itself.
- **Performance and privacy.** No JavaScript, self-hosted fonts and no third-party requests make pages fast on phones.
