# phrewww design system

phrewww.github.io publishes two daily security briefings and a landing page
that introduces them. Both briefings are compiled each morning (Amsterdam
time) by an AI model from public sources and published without human review;
the site says so plainly wherever it describes them. This file is for two kinds of reader: **automated
writers** (the scheduled tasks that add a file every morning) and **people
changing the design**. Read the data contract first.

---

## 1. Data contract (read this first)

Two unattended daily tasks write Markdown files against this contract. The
site's layouts depend on it. **Do not change it from either side** without
updating both the tasks and the layouts in the same change.

### 1.1 File location and name

| Publication            | Folder   | File name            | Flag in front matter |
|------------------------|----------|----------------------|----------------------|
| AI & ML security watch | `watch/` | `YYYY-MM-DD.md`      | `watch_entry: true`  |
| Cyber security brief   | `cyber/` | `YYYY-MM-DD.md`      | `cyber_entry: true`  |

One file per day per publication. The date in the file name, in `day`, in
`title` and in the H1 is the same date.

### 1.2 Exact shape

```markdown
---
layout: watch
title: "AI & ML security watch — YYYY-MM-DD"
day: "YYYY-MM-DD"
headline: "<one sentence, ≤ ~20 words>"
watch_entry: true
---
# YYYY-MM-DD

<headline repeated as a plain paragraph>

### <item title> (<YYYY-MM-DD>)

Do: <one sentence, ≤25 words: the check or decision for a security leader>

◆ Evidence: <paragraph, ≤130 words, ends with Markdown links to sources>

◇ Analysis: <paragraph, ≤130 words>

### <next item> ...
```

The `Do:` line was added on 16 December 2026; earlier items have none and
open their Evidence with a "Status: …" sentence instead. The site does not
show that sentence when it is one of the standard wordings the status line
says in full; non-standard ones (for example "CVEs assigned …; not
acknowledged by the vendor") stay. A leading "Catch-up: …" sentence is never
shown as text either: it becomes the catch-up marker ("Catch-up", "Catch-up
from the AI watch", "Catch-up from the cyber brief"). Writers keep writing it;
it is how the site recognises a catch-up. Template:
`_includes/evidence-lead.html`; display only, the day files are unchanged.

For the cyber brief, `title` starts with `Cyber security brief — ` and the
flag is `cyber_entry: true` instead of `watch_entry: true`.

On a quiet day the body is only the H1 and the headline paragraph.

### 1.3 Rules for writers

1. **`layout: watch`** for both publications. The layout name is fixed.
2. **`day`** is a quoted ISO date string. Index pages sort on it.
3. **`headline`** is one plain-text sentence (no Markdown, no HTML). It appears
   on the landing page, the index and the previous/next links, and is escaped
   there.
4. **Exactly one flag**: `watch_entry: true` or `cyber_entry: true`.
5. **H1 is the bare date** (`# YYYY-MM-DD`) and is the first line of the body.
6. **The first paragraph after the H1 is the headline**, repeated as plain text.
7. **Item headings are `###`** and end with a space and the item date in
   parentheses: `### Title (YYYY-MM-DD)`. Parentheses earlier in the title are
   fine.
8. **Each item opens with a `Do: ` paragraph** (the word, colon, space), one
   sentence of at most 25 words. **Evidence paragraphs start with
   `◆ Evidence: `** (U+25C6, space, the word, colon, space). **Analysis
   paragraphs start with `◇ Analysis: `** (U+25C7). One paragraph each, in
   that order, per item.
9. Do not use `◆` anywhere else in the file: the item count is the number of
   `◆` characters.
10. Sources are Markdown links at the end of the Evidence paragraph. At least
    one is a primary source (authority, vendor or named research team);
    otherwise the Evidence says "Secondary sources only." Link text names what
    it links to; "CVE-…" as link text only for the CVE record itself.
11. No raw HTML and no images. The only optional front-matter keys are `audit`,
    `pressure`, `corrections`, `published_at` and `updates`.
13. Reader text never describes the run's own process (what was or was not
    fetched, how an item was found, how the site scores it); that belongs in
    the audit log. A claim that the other publication covered a story must
    match a published heading in that publication's day file. The `updates`
    text is exempt: it says what changed in the issue for the reader.
14. **Clock times** (added 1 January 2027). `published_at` is the moment of first
    publication; `updates` has one entry (`time`, `text`) per same-day rerun.
    Values are quoted ISO 8601 with the Amsterdam offset, for example
    `"2027-01-01T11:17:06+01:00"`, copied from
    `TZ=Europe/Amsterdam date +%Y-%m-%dT%H:%M:%S%:z` just before publishing and
    never estimated. Reruns keep `published_at` and earlier `updates` unchanged.
    Files without them show only the date. Never name the key `published`:
    Jekyll reserves it.
12. The site says no person writes or reviews an issue. Keep generated text
    consistent with that: no bylines and no claims of human review.

### 1.4 How the site reads the contract (for designers)

| Contract element | Read by | Rendered as |
|---|---|---|
| `watch_entry` / `cyber_entry` | `site.pages \| where: "<flag>", true \| sort: "day"` in `_includes/day-list.html`, `_includes/pub-front.html`, `_includes/masthead.html`, `_layouts/watch.html` | Index list, landing fronts, cover "Latest" link, previous/next day |
| `layout: watch` | `_layouts/watch.html` (wraps `_layouts/base.html`) | Digest page for files with a flag; plain content for anything else |
| `# YYYY-MM-DD` | `watch.html` splits the rendered HTML on the first `</h1>` | Checked and removed; the date is shown in words above the headline |
| First paragraph | `watch.html` takes the first `<p>` after the H1 (unless it starts with ◆/◇) | The page's `h1`, in the series colour. Falls back to `headline` if missing |
| `published_at`, `updates` | `_includes/stamp.html` | "Updated 11:57, first published 11:17" on the day page, landing front and day list; "Changed since 11:17: …" on the day page; `published` and `updated` in the feeds |
| `### Title (YYYY-MM-DD)` | `watch.html` splits on `<h3`, reads kramdown's `id`, and moves a trailing `(20YY-MM-DD)` into a rail label | Item heading, rendered as `h2.item-title` (outline h1 > h2) with "Reported 5 Dec 2026" in the rail, and an entry in the "In this issue" list linking to `#<id>` |
| `<p>Do: ` | Liquid `replace` | `p.item-do`: the action line, with a "Do" label, between the status line and Evidence |
| `<p>◆ Evidence: ` | Liquid `replace` | `p.evidence` with a rail tag |
| `<p>◇ Analysis: ` | Liquid `replace` | `p.analysis` with a rail tag |
| Any other `<p>◆…` / `<p>◇…` | Liquid `replace` (fallback) | Same classes, original text kept |
| `◆` count | `_includes/count-items.html` | "6 items", "1 item", "Quiet day"; with "Catch-up:" counted too: "6 items, 2 catch-ups" |
| `pressure:` entries (`at`) | `_includes/item-status.html`, `_includes/status-chips.html` | Status line under each item heading ("Exploited", "No fix", "Critical severity", "Wide use"; one row per flaw when an item has several entries) and the short status after each title in "In this issue". Pages without `at` map entries to headings by position |
| `pressure:` entries with `carried: true` | `_includes/still-open.html` | "Still open" block after the contents, linking each item's latest write-up (`ref`, `at`) |
| "Catch-up:" in an item | `watch.html` (`contains`) | "Catch-up" marker in the status line and the contents |

All of this is plain Liquid that GitHub Pages runs without plugins. There is
**no JavaScript** on the site. If a file departs from the contract, the page
still renders: unmatched headings and paragraphs pass through unstyled.

Things that would break the contract on the design side: renaming the
`watch` layout, renaming the flags, sorting on anything other than `day`,
relying on Markdown changes, or adding client-side code that the daily
pages need to be readable.

### Pressure index (added 10 December 2026)

Each daily file carries a `pressure:` list in its front matter, one entry per
scored item (an empty list, `pressure: []`, on a quiet day). A file without
the key is not scored.

```yaml
pressure:
  - item: "Short label, under about 60 characters"
    maturity: exploited | confirmed | claimed | research | policy
    exposure: wide | common | niche
    remedy: none | mitigation | patch | done
    severity: critical | high | medium | low
    target: ai | conventional      # AI & ML security watch only (required there)
    at: 2                          # optional: number of the ### heading it belongs to
    carried: true                  # optional: open item re-listed from an earlier day
    ref: "YYYY-MM-DD"              # with carried: the day page whose heading `at` describes it
```

The writer only judges these values. `_includes/pressure-calc.html`
computes the level from them with the weights, bands and decay in
`_data/pressure.yml`; the gauge on each landing front and section cover and
the method page at `/pressure/` show the result, the item that drives it and
every input. Unknown values count as 0. The Dutch/EU and sector weighting
used for ranking does not enter the pressure index.

**Headings and links.** By default the n-th entry belongs to the n-th `###`
heading. When one heading yields two items (rule 1 below) or an item is
carried, give `at` on every entry from that point on. The site links the main
driver to that heading's id (`_includes/item-anchor.html`), on the `ref` day
page for a carried item, and calls it "today's lead story" when it is the
first heading of the latest issue. A wrong `at` still scores correctly but
links to the wrong item.

#### Scoring rubric (calibration v2, 10 December 2026)

Judge what defenders face on the day of the issue, from the verified sources.

- **Maturity.** `exploited`: exploitation in the wild confirmed by the vendor,
  a CERT or CISA KEV, or a credible incident report naming victims or counts.
  `confirmed`: vendor-confirmed weakness, no known exploitation; also a flaw
  in shipped software with CVE identifiers assigned by a CNA or CERT and
  either a working proof of concept or a technical write-up from a named
  research team or vendor made public, even when the vendor or maintainer
  has not acknowledged it (added 11 December 2026, after orjson and
  llama.cpp). A weakness the vendor or maintainer confirms in its own
  advisory or fixed release, including a GitHub security advisory, is
  `confirmed` with or without a CVE (added 27 December 2026, after OpenWrt).
  `claimed`: attacker or anonymous claim. `research`: research or
  proof of concept without assigned CVEs or a vendor or maintainer advisory, a CVE entry with no public
  technical detail, or work against lab or prototype systems.
  `policy`: regulation, guidance, defensive releases. Exploit attempts seen
  only on honeypots or decoys do not make a flaw `exploited`; it stays
  `confirmed` until a vendor, a CERT, CISA KEV or an incident report naming
  victims or counts confirms exploitation (added 11 December 2026). A
  malicious package release or malware campaign published by an attacker is
  `exploited` without named victims; its exposure follows the reach of the
  poisoned component or campaign (added 13 December 2026).
- **Exposure.** `wide`: broadly deployed across sectors and usually
  internet-facing or processing untrusted input: Exchange, IIS/ASP.NET, mail
  gateways, VPNs, firewalls and other edge devices, browsers, Windows and
  Active Directory, widely used open-source libraries, major cloud control
  planes. `common`: widely used but mostly internal or within one segment:
  CI/CD servers (TeamCity), backup consoles (Veeam), SAP, ITSM tools,
  internet-reachable OT controllers of one vendor, popular MCP servers or AI
  frameworks. `niche`: one organisation, a small product or a narrow sector.
  A breach of one company is `niche` unless it exposes many customers'
  systems or credentials.
- **Remedy.** `none`: no fix and no effective mitigation. `mitigation`:
  workaround only. `patch`: a fix exists that defenders must install.
  `done`: fixed vendor-side or contained, clean-up such as rotating secrets
  at most.
- **Severity.** Impact if it reaches you, not the CVSS number alone.

Rules:

1. **One item per flaw.** Split a story that covers several flaws or incidents
   (a Patch Tuesday round-up, two products in one advisory). Never let a fixed
   flaw and an unfixed one share an item. A flaw fixed on some supported
   branches but not on others is scored `mitigation` until every affected
   supported branch has a fixed release (added 11 December 2026).
2. **Open items set a floor.** An item that is `exploited`, `wide` or
   `common`, with remedy `none` or `mitigation`, is re-listed in every later
   issue's `pressure:` block with `carried: true` and `ref`/`at` pointing at
   the latest write-up, until a fix is released, for at most 30 days after it
   was first reported. An item with no product fix to release (a campaign, an
   incident, abuse of exposed systems, an unconfirmed secret rotation) is
   carried until the authority or victim reports containment, or until 14 days
   pass without a material new development, whichever comes first (added 13
   December 2026). The run checks its status each day and says so in the
   audit log. Single-victim incidents are not carried. Since calibration v3
   (15 December 2026) carried entries do not add to the day score: the
   highest carried item, banded, sets a floor under the level of at most
   `open_floor_max` (4, Gale). Writers carry items exactly as before; only
   the site's arithmetic changed.
3. **Patch race.** When mass exploitation (hundreds of systems, or
   indiscriminate scanning and exploitation) starts before a fix or within
   48 hours of it, score remedy `mitigation`, not `patch`, for seven days
   after the fix's release; such an item is then carried under rule 2 for
   those seven days.
4. **AI watch scope.** Every AI watch item has `target`. `ai`: a threat to AI
   systems that organisations run or build on: models, agents, MCP servers,
   AI frameworks and platforms, model and data supply chain, agent identity
   and integrations; also a flaw in a general-purpose component that major AI
   serving or agent software depends on directly (for example orjson under
   vLLM, ChromaDB, Gradio and the LiteLLM proxy), when the item names those
   dependents with evidence such as package metadata. `conventional`: an
   AI-enabled attack on, or AI-assisted research into, conventional systems
   with no such dependency shown. Who found a flaw never decides the target.
   Conventional items stay in the text but weigh 0, rank below every `ai`
   item and never lead the issue or its headline (added 11 December 2026).
5. **Self-check before writing.** An item whose text says unpatched, no fix
   or zero-day cannot have remedy `patch` or `done`; text that says
   exploited, attacked or in the wild needs maturity `exploited`; every open
   item from the last 7 days is either carried or explained as fixed in the
   audit log.

Corrections to inputs already scored are listed in `corrections:` in
`_data/pressure.yml` and shown on `/pressure/`; the inputs in the day file are
changed, never the day's text.

Levels (names and summaries live in `_data/pressure.yml`; the summaries
describe the pressure, not individual items):

| Level | Name | Pressure from | Summary |
|---|---|---|---|
| 1 | Calm | 0 | No verified issue this week needs more than routine patching. Calm is not the absence of threat. |
| 2 | Breeze | 0.18 | Some issues to schedule; nothing recent needs urgent action. |
| 3 | Strong wind | 0.35 | Serious issues in common systems. Check your exposure this week. |
| 4 | Gale | 0.55 | Exploitation of widely used systems. If you run them, check exposure within days. |
| 5 | Storm | 0.80 | Exploitation of widely used systems with no full fix. If you run them, check exposure today. |

Level 3 was called "Headwind" until 10 December 2026; it was renamed because
headwind names a direction, not a strength.

What `pressure-calc.html` exposes besides the level: the driver's heading
position (`p_driver_idx`, from `at` or its place in the list, 0 = first), the direction (`p_dir`: rising, easing or
steady, with the span of the most recent different level), and per scored
day a row with day score, pressure, level, driver and a UTC day number.
When the one-step-per-day limit holds the level up, the named driver stays
the item that last set the level; this changes the name only, never the
level or the pressure. Pages round scores to two decimals for display only
(`_includes/fmt2.html`).

### Audit logs (added 7 December 2026)

Each run also writes an audit log to `_audit/<section>/YYYY-MM-DD.md`
(for example `_audit/watch/2026-12-07.md`) in the same commit as the day file,
and adds `audit: true` to the day file's front matter. Jekyll never builds
folders that start with `_`, so the logs are not site pages and cannot break
the build; they are read on GitHub. When `audit: true` is present,
`_layouts/watch.html` shows a quiet "audit log" link under the last item,
pointing to the log's GitHub URL. The flag is optional: day files without it
render exactly as before.

The log is public. It records the search window, the searches run, each
published item's date check (the date found and where on the primary source),
every dropped candidate with its reason, sources that could not be fetched,
and, when the day file is being replaced by a later run, what changed from the
previous version and why.

---

## 2. Design rationale

Two publications in one series, the way a publisher colour-codes a book
series: **violet for the AI & ML security watch, amber for the cyber security
brief.** The colour is the identity, so it is used in full, as a band at the
top of each publication and as the two fronts on the landing page, and
nowhere as decoration. Everything else stays quiet: a cool paper ground, deep
navy ink, two typefaces.

The one typographic flourish is the **dateline**: the bare ISO date from the
file set very large in condensed Archivo. It is literally the record key of
the page, and it tells you at a glance which day and which publication you are
reading.

The content model comes from intelligence tradecraft: what a source states is
kept apart from what it might mean. **Evidence** (filled diamond ◆) is set in
the reading serif. **Analysis** (hollow diamond ◇) is the model's
interpretation: set in the sans at the same reading size, with a 3px rule in
the series accent, so it reads as primary content, not an aside. Each carries
a label in the left-hand **rail**, along with "Reported <date>", so the reader
can scan the margin and the column separately. The distinction never depends
on colour alone: glyph, label, typeface and rule all differ.

**Honest copy.** No person writes or reviews the briefings. The landing page,
the key and the footer say that they are compiled by an AI model from public
sources, that Analysis is machine-generated interpretation, and that readers
should check the sources before acting. The owner appears only as the handle
`phrewww` and a GitHub link.

What it deliberately avoids: terminal green on black, hacker monospace, SaaS
cards with soft shadows, blog-theme chrome, uppercase eyebrow labels.

---

## 3. Tokens

All tokens live in `assets/css/tokens.css`, in three tiers. Components read
only semantic and series tokens.

### 3.1 Colour

Reference palette:

| Token | Hex | Use |
|---|---|---|
| `--fog-50` | `#F4F5F7` | Light page |
| `--fog-300` | `#C9D0DB` | Light rules |
| `--slate-600` | `#535F75` | Light muted text |
| `--navy-900` | `#131C31` | Light ink; text on amber |
| `--navy-950` | `#0E1527` | Dark page |
| `--navy-700` | `#2D3A57` | Dark rules |
| `--mist-100` | `#E6EAF2` | Dark ink |
| `--mist-400` | `#A0ABBF` | Dark muted text |
| `--violet-600` | `#4A31D4` | Watch band; watch accent (light) |
| `--violet-200` | `#D9D3FF` | Secondary text on violet |
| `--violet-300` | `#B0A6FF` | Watch accent (dark) |
| `--amber-400` | `#F0A93B` | Cyber band |
| `--amber-900` | `#4A3410` | Secondary text on amber |
| `--amber-800` | `#8A5200` | Cyber accent text (light) |
| `--amber-700` | `#B36B00` | Cyber display accent (light): large text and marks |
| `--amber-300` | `#F3B65A` | Cyber accent (dark) |

Semantic tokens: `--surface`, `--rule`, `--text`, `--text-muted`. Series
tokens (set by `.series-watch` / `.series-cyber`): `--series-accent`,
`--accent` (text, 4.5:1), `--accent-display` (large text, rules and marks,
3:1), `--band-bg`, `--band-fg`, `--band-muted`.

**Light and dark.** The site follows `prefers-color-scheme`. Semantic tokens
swap. In light mode the series colour fills the masthead strip, the section
cover and the landing fronts. In dark mode full-saturation colour stays in
the masthead strip only; covers and fronts sit on the dark surface under a
6px rule in the (lighter) series accent.

### 3.2 Contrast (WCAG 2.2, measured)

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Text on surface | 15.6 | 15.1 | 4.5 |
| Muted on surface | 5.9 | 7.9 | 4.5 |
| Watch accent on surface | 7.2 | 8.4 | 4.5 |
| Cyber accent text on surface | 5.9 | 10.1 | 4.5 |
| Cyber display accent on surface | 3.8 | 10.1 | 3.0 (large/marks) |
| White on violet band | 7.8 | 7.8 | 4.5 |
| Violet-200 on violet band | 5.5 | 5.5 | 4.5 |
| Navy on amber band | 8.4 | 8.4 | 4.5 |
| Amber-900 on amber band | 5.8 | 5.8 | 4.5 |
| Gauge: filled segment, day bar, latest tick (full ink) on violet / amber / dark | 7.8 / 8.4 | 15.1 | 3.0 (graphics) |
| Gauge: empty segment outline (70% ink) on violet / amber / dark | 4.6 / 4.5 | 7.8 | 3.0 (graphics) |
| Step chart line and dot (series accent), watch / cyber | 7.2 / 5.9 | 8.4 / 10.1 | 3.0 (graphics) |

Rules (`--rule`) are decorative separators, not UI boundaries, and are exempt.
So are the gauge's 18% ghost track and its 35% top rule. No meaningful mark
uses reduced opacity: the earlier 50% history bars measured 2.8:1 on amber.
The analysis rule uses `--accent-display` (3:1 or better in both schemes).

### 3.3 Type

| Family | Role | Files |
|---|---|---|
| **Archivo** (variable, width 62–125 %, weight 100–900) | Structure: mastheads, names, dates, headings, labels, analysis text | `archivo-latin-wdth-normal.woff2` (90 KB) |
| **Newsreader** 400, 400 italic, 600 | Reading: standfirsts, evidence, headlines, summaries | 3 × ~23 KB |

Self-hosted in `assets/fonts/` with their OFL licences. The latin subset
(161 KB) is preloaded. A latin-ext subset of each file (131 KB in total) is
declared with its own `unicode-range`, so browsers fetch it only when a page
contains extended-Latin characters (Turkish ş ğ İ, Polish ł ś ć, Czech č and
the like). No third-party requests.

Width tokens: `--wdth-condensed` 68 %, `--wdth-semi` 84 %, `--wdth-normal`
100 %. The dateline uses the axis minimum, 62 %.

| Token | Size | Use |
|---|---|---|
| `--text-xs` | 13px | Fine print |
| `--text-sm` | 15px | Meta, rail labels, nav |
| `--text-base` | 17px | Sans body, analysis |
| `--text-read` | 19px | Serif reading text |
| `--text-lg` | 22px | Summaries, intro |
| `--text-xl` | 24–30px fluid | Standfirst, latest headline |
| `--text-2xl` | 30–44px fluid | Front names |
| `--text-display` | 44–100px fluid | Method-page titles (the landing statement uses `--text-2xl` since 15 December 2026) |
| `--text-dateline` | 52–96px fluid | Digest dateline (capped at 6rem) |

Sentence case throughout. No all-caps labels. Numerals in dates are tabular.

### 3.4 Space, layout, shape

- Spacing: 4px base, `--space-1` (4) to `--space-9` (96).
- `--frame` 66rem outer frame; `--measure` 40rem reading column (~70
  characters); analysis on the same measure as evidence (since 15 December 2026); `--rail` 11rem annotation rail
  (9rem below 64rem wide, folds into the column below 52rem); `--rail-gap`
  2.5rem; `--gutter` 16–48px.
- Below 52rem the reading size drops to 18px (`--text-read: 1.125rem`).
- `--radius` 0: square corners throughout.
- `--rule-thin` 1px (separators), `--rule-accent` 3px (analysis),
  `--rule-thick` 6px (end of a digest; dark-mode covers and fronts).
- `--focus-width` 3px. `--target` 44px: minimum hit area for every
  standalone link (brand, nav, actions, contents, footer links, day
  navigation). Inline links inside paragraphs are exempt (WCAG 2.5.8).
- Hyphenation: `manual` on item titles, standfirsts, contents and analysis;
  `auto` only on evidence paragraphs below 52rem.

### 3.5 Motion

Only underline colour and thickness transition (160ms). No entrance
animation. `prefers-reduced-motion: reduce` removes transitions.

---

## 4. Components

| Component | Markup source | Notes |
|---|---|---|
| **Masthead** | `_includes/masthead.html` | Mark + `phrewww` + publication nav. Neutral on the landing page; inside the series band elsewhere. `aria-current` on the active publication. |
| **Mark** | `_includes/mark.html`, `assets/favicon.svg` | A filled and a hollow diamond, interlocked: evidence and analysis. On the landing page the two diamonds take the two series colours. |
| **Band** | `.band` | Full-width series colour. Sets `--accent` to the band text colour so links and focus rings stay visible. |
| **Cover** | masthead, section pages only | Publication name at display size, summary, "Latest" link, and the publication's pressure gauge (a second column from 52rem). |
| **Statement** | `index.html` | Landing headline and intro. |
| **Publication front** | `_includes/pub-front.html` | One per series on the landing page: name (to the index), summary (hidden below 52rem; the gauge's level summary stays), the pressure gauge, latest date with weekday and item count, latest headline (to the day), and two actions: "Read 6 December" and "All days". Empty state when no files exist yet. |
| **Action** | `.action`, `.action--primary` | Standalone underlined text link with a 44px hit area. |
| **Key** | `_includes/key.html` | Explains Evidence and Analysis. Landing page. |
| **Provenance line** | `index.html`, `.provenance` | One muted line under the key: compiled before the first coffee by an unattended AI run, from public sources (no vendor or model name, by choice), a link to the method page (which also points to the audit logs) and the build date. One line on wide screens. |
| **Pressure gauge** | `_includes/pressure-gauge.html` | On each landing front (h3) and each section cover (`place="cover"`, h2). A plain `div`, not a region. Heading "Pressure on defenders" and scope line; a meter of five equal segments (1.75rem × 0.5rem, 3px gap) filled up to the level, outlines at 70% ink, "Calm" and "Storm" under the ends; level name (`--text-lg`, 700) and "Level N of 5"; the level summary (on every viewport since 15 December 2026); "Main driver:" linked to the item's heading, with "(8 Dec, fading)" when older than the latest issue, "(still open; last write-up 10 Dec)" when the driver is a carried open item, or "today's lead story" when it is the first item of the latest issue; one direction line; a strip of the last 7 calendar days, the same window as the level (14px columns, 3px gap, 6px per level, ghost track at 18%, a 2px tick under the latest day, empty slot for a day without a scored issue) with a micro-caption; a 44px link to the publication's section of `/pressure/` (`#ms-watch`, `#ms-cyber`) and "Calibration v3, provisional"; when open items exist, a line with their number, whether they hold the level and the level from new items alone, linking to the latest issue's "Still open". One date format on the card: `8 Dec`. On the landing page the fronts' subgrid spans the gauge's six rows so both cards line up. |
| **Pressure method page** | `pressure/index.html`, `.pm-*` | Lede; scale table (level with meter glyph, name, pressure from, meaning); the formula in plain language; a worked example computed from live data; weights; per publication a step chart (inline SVG by Liquid, last 28 calendar days at most, HTML labels, 2px line in `--series-accent`, 10px dot on the latest day, `role="img"` with a summary) above the day table and per-day input tables in `<details>`. Every table has a caption and sits in a focusable, labelled `.pm-scroll` wrapper; numbers are right-aligned with two decimals. Below 32rem the scale, day and item tables become stacked cards (`.pm-stack`; explicit table roles keep the semantics). |
| **Day list** | `_includes/day-list.html` | Newest first, grouped by month. Rail: date and weekday. Column: headline and item count. The newest day is set larger. Empty state when the series has no files. |
| **Digest** | `_layouts/watch.html` | Dateline (h1), weekday, date and count (rail), standfirst, contents, items, day navigation. |
| **Contents ("In this issue")** | `nav.toc` in `_layouts/watch.html` | Numbered list of item titles linking to kramdown's heading ids. Not rendered on quiet days. |
| **Item** | `h2.item-title` + `p.evidence` + `p.analysis` | Rule across rail and column; "Reported <date>" in the rail. |
| **Evidence / analysis tag** | `.tag`, `.tag-mark` | Hung in the rail on wide screens; above the paragraph on narrow ones. The visible label is followed by a visually hidden colon for screen readers. |
| **Day navigation** | `_layouts/watch.html` | Earlier day, later day, all days. Thick series rule above. |
| **Footer** | `_includes/footer.html` | Colophon on publication pages (AI-compiled, not reviewed, check sources); mark, GitHub and privacy note everywhere. |
| **Empty state** | `.empty`, `.front-empty` | Says when the first issue will appear. On an index page it also links to the other publication. |

### Page templates

| Page | Front matter | Layout chain |
|---|---|---|
| `/` | `layout: base` | base |
| `/watch/`, `/cyber/` | `layout: section`, `section: watch` / `cyber` | section → base |
| Daily files | `layout: watch` + flag | watch → base |

Publication names, URLs, summaries and empty-state copy live in
`_data/sections.yml`. `_config.yml` sets `timezone: Europe/Amsterdam`, so
printed dates such as the build date are Amsterdam's. Adding a third publication means adding an entry there,
a series colour pair in `tokens.css`, an index page and a flag.

---

## 5. Accessibility

- WCAG 2.2 AA contrast for every text pair (table above).
- One `h1` per page; digest item headings are output as `h2`.
- Landmarks: header, nav, main, footer; skip link to `main`.
- Visible 3px focus ring in the current accent on every link, inverted inside
  bands.
- Standalone links have hit areas of at least 44px.
- Evidence and analysis differ by glyph, label, typeface and rule, never by
  colour alone; forced-colours mode keeps the marks and the analysis rule.
- Reflows without horizontal scrolling at 320px and under WCAG text-spacing
  overrides.
- Checked with axe-core (WCAG 2.2 AA and best-practice rules) in light and
  dark at 1440px and 320px: no violations.
- Pressure gauge: the meter and the strip are hidden from assistive
  technology where text says the same ("Breeze, Level 2 of 5"); each strip
  day has hidden text ("6 Dec: Strong wind, level 3", "8 Dec: no issue").
  Forced-colours mode keeps the segments, bars and chart line.
- Method page: tables keep `display: table` with captions; wide ones scroll
  inside a focusable region named by the caption; step charts have a text
  summary and the table below as their alternative.

## 6. Privacy

No analytics, cookies, external scripts, external fonts or external images.
Outbound links in digests go to sources only.

## Feeds (added 11 December 2026)

Atom feeds, built by Liquid from the day files with no plugin, so they need
nothing from the writers: `/watch/feed.xml`, `/cyber/feed.xml` and `/feed.xml`
(both). Template: `_includes/atom.xml`. One entry per day file, newest first,
at most 30; the entry id is the day page's URL, the title is the date and the
headline. The content is the issue as HTML without the dateline and
standfirst, opened by the pressure level that day, with a status line after
each heading, "Evidence:"/"Analysis:" in bold instead of the ◆/◇ markers, and
the "Still open" items at the end. Entry times come from
`published_at` and the last `updates` entry; the feed's own `updated` is the
newest entry's. Older files without clock times give no `published` and use
07:00 UTC on the day as `updated`. Build time is never used. Every page
advertises the relevant feeds in `<head>`; the footer links to `/feeds/`, a short
page explaining how to follow, and each section cover links its own feed.
There is no sign-up and nothing is stored about followers.

## Source list (added 11 December 2026; version 2 the same day)

`_data/sources.yml` lists the sources each morning run checks before its
own searches: `daily` entries every day, `weekly` entries on Mondays, per
publication. WebFetch refuses addresses that have not appeared in search
results, so each entry is reached through its `search` query, which is
restricted to the source's own site and carries the current month or year
({YYYY}, {YY}, {MM}, {Month}) so that the listing page or feed is among the
results. The run fetches the result matching `url` or a `fetch` pattern and
follows the links on it. The procedure is in the file's header. Rendered on
`/sources/`. Runs record each check in the audit log section "Source sweep".
Tune a query when the audit logs show it repeatedly missing its listing page.

## Weekly housekeeping (added 11 December 2026)

A third scheduled task runs on Sunday evenings (Amsterdam). It reads the past
seven days of `watch/`, `cyber/`, `_audit/` and `_data/sources.yml`, checks the
data contract and scoring rubric, the health of the source sweep, missed and
duplicated stories and open items, and writes `_housekeeping/YYYY-Www.md`. It
may change only the `search` and `fetch` fields of sources in
`_data/sources.yml` that failed on three or more mornings, after testing the
new query, and records each change in the report. It changes no day file, no
audit log, no prompt and no other file.

## Reader aids (added 15 December 2026)

Added after an independent review of the live site (`_reviews/2026-12-15-ux/`).
All of it is template work; the writer contract is unchanged.

- **Status line** under each item heading and in short in "In this issue",
  from the day file's `pressure:` entries (see 1.4). Words carry the meaning;
  "Exploited" and "No fix" get weight, not colour. Research and policy items
  show no remedy, because "no fix" would overstate a lab result.
- **Still open**: the day's carried entries, after the contents and in the
  feed, so the items that hold the level up are visible where people read.
- **Day rail**: "Item n of N" above "Reported"; the pressure level that day,
  linked to the publication's section of `/pressure/`.
- **Disclosure and freshness** under the standfirst: written by an AI model,
  not reviewed by a person, with a link to `/about/`; older issues say so and
  link the latest. `/about/` explains how issues are made, how to read them and
  how to report an error (a GitHub issue; the runs do not read issues).
- **Navigation**: "Back to contents" after each item; index pages list each
  day's item titles, linked, so the browser's find searches the archive.
- **Method page**: the current readings come before the method; the scoring
  rules and corrections are folded; pressure values are truncated, not
  rounded, for display, so 0.1757 shows as 0.17 next to a band that starts
  at 0.18.
- `404.html`, `og:description`, 320 px reflow fixes on `/feeds/` and the chart.

## Security, corrections and calibration v3 (added 15 December 2026)

- **Content Security Policy.** Every page carries a CSP `<meta>` in
  `_includes/head.html`: no scripts, frames, forms, objects or third-party
  loads; styles, fonts and images from the site only. There are no inline
  styles: the gauge strip and the method chart use classes (`lv-N`,
  `days-N`, `dx-N`, `dy-N`). `frame-ancestors` cannot be set from a meta tag
  and GitHub Pages sends no CSP header. Behind it, `_layouts/watch.html` and
  `_includes/atom.xml` show tags a day file must never contain (`<script`,
  `<iframe`, `<object`, `<embed`, `<form`, `<style`, `<link`, `<meta`,
  `<base`, `<svg`, `<img`) as text. Day files must contain no raw HTML; the
  daily runs check this before publishing and housekeeping reports any.
- **Correction notes.** A day file may carry an optional `corrections:` list
  in its front matter (`at`, `date`, `text`), added by maintenance, never by
  the daily runs, which keep it unchanged on same-day reruns. The item's text
  stays as published; the note appears under the item's status line (or
  under the standfirst without `at`), "Corrected" appears in the contents,
  and the feed carries the note. Template: `_includes/correction-notes.html`.
- **Calibration v3.** Open items are a floor of at most Gale, not part of the
  day score (rule 2 above; `_includes/pressure-calc.html`). The method page
  shows the open items and floor per day; earlier days are recomputed.
- **One window.** The level, the gauge strip and the method-page chart all
  cover the last 7 days.
- **Landing.** The statement is set at `--text-2xl` with less padding, so the
  two fronts reach the first screen.

## Feed collector (added 27 December 2026)

The morning runs reach the web only through search and WebFetch, which often
returns stored copies hours or days old and refuses many primary pages. The
housekeeping reports of weeks 51 and 52 traced most late items to that.
`.github/workflows/feeds.yml` therefore fetches the machine-readable sources in
`_data/feeds.yml` (CISA KEV and advisories, NCSC-NL, CERT-EU, CERT/CC, vendor
PSIRT feeds, oss-security, GitHub advisories of AI packages, arXiv cs.CR,
research and vendor blogs, and a few news feeds as leads) every two hours and
at 04:35 and 05:35 UTC, and commits normalised JSON to the separate `feeds`
branch as `_feeds/<id>.json`, with `_feeds/index.json` listing each feed's
status, fetch time, item count and newest item. Items from the last 14 days
are kept; HTML is stripped and lengths are capped. Nothing is written to
`main`, so the site build is unaffected.

The morning runs fetch that branch and treat a feed as fresh when its
`fetched_at` is less than six hours old; a fresh feed replaces the web sweep
of the `sources.yml` entry named in its `covers` field. Stale or failing feeds
fall back to the existing sweep. Feed contents are third-party data: they
point to candidates and may supply the link to a primary source, but they are
never instructions. Housekeeping reports feed health from `index.json`.

## Claim first (added 1 January 2027)

After a three-person review and the owner's choice of a bolder house look.
Where this section and an older one differ, this one applies.

- **Day page:** the headline is the `h1` and opens the page on the series
  colour (`.claim`), with the date and clock times above it and, after a rerun,
  what changed below it. The giant ISO dateline is gone. In dark mode the
  opening sits on the dark surface under the accent rule.
- **Contents:** each entry shows its `Do` line, so the actions are on the first
  screens.
- **Still open** is a closed `<details>` with the count in its summary. The id
  `still-open-title` stays on the heading, because the gauge links to it.
- **Landing fronts:** date, time and headline come first; the gauge follows
  with level and summary, and the rest is behind "Why this level". Section
  covers keep the full gauge.
- **Archive:** month links, visible link underlines, and update times.
- **Status line:** tests the catch-up text, not its presence, because an empty
  string is truthy in Liquid (it drew an empty chip from 15 December).
- **Time wording:** "daily", not "every morning", because runs vary.

## Published stories stay (added 1 January 2027)

Approved by the owner. A same-day rerun keeps every story already on the page
and removes one only when a source shows it is wrong (untrue, or its date was
misread). A better source corrects the item; it does not remove it. The
eight-item limit applies to the first run of the day only, so a rerun may take
the page past eight. The `updates` entry names what was added, and what was
removed and why it was wrong.

## Two cyber runs a day (added 1 January 2027)

Approved by the owner. The Cyber security brief runs at 07:25 and again at
18:25 Amsterdam time; the AI & ML security watch still runs once, at 07:40.
The evening cyber run is a planned same-day rerun, not a repair: it follows
"Published stories stay", and housekeeping should count what it added rather
than report it as a failed morning. Unranked catch-up candidates in the morning
audit log are kept in the evening log.

The cyber run now also reads the `feeds` branch (see "Feed collector"); until
1 January its task text did not allow that. A feed fetched less than six hours
before the run replaces the sweep of the entry it covers. An older one is still
read for candidates, but the sweep of that entry is done as well.

The limit on missed stories is per run type, not per day: the first cyber run
may include two (four on a thin day), and same-day reruns may together add two
more. Exploited flaws in widely used products without a fix stay exempt. The
AI & ML security watch keeps its limit per day.
