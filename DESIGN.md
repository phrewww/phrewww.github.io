# phrewww design system

phrewww.github.io publishes two daily security publications and a landing page
that introduces them. This file is for two kinds of reader: **automated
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

◆ Evidence: <paragraph, ≤120 words, ends with Markdown links to sources>

◇ Analysis: <paragraph, ≤120 words>

### <next item> ...
```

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
8. **Evidence paragraphs start with `◆ Evidence: `** (U+25C6, space, the word,
   colon, space). **Analysis paragraphs start with `◇ Analysis: `** (U+25C7).
   One paragraph each, in that order, per item.
9. Do not use `◆` anywhere else in the file: the item count is the number of
   `◆` characters.
10. Sources are Markdown links at the end of the Evidence paragraph.
11. No raw HTML, no images, no extra front-matter keys are needed.

### 1.4 How the site reads the contract (for designers)

| Contract element | Read by | Rendered as |
|---|---|---|
| `watch_entry` / `cyber_entry` | `site.pages \| where: "<flag>", true \| sort: "day"` in `_includes/day-list.html`, `_includes/pub-front.html`, `_includes/masthead.html`, `_layouts/watch.html` | Index list, landing fronts, cover "Latest" link, previous/next day |
| `layout: watch` | `_layouts/watch.html` (wraps `_layouts/base.html`) | Digest page for files with a flag; plain content for anything else |
| `# YYYY-MM-DD` | `watch.html` splits the rendered HTML on the first `</h1>` | Dateline: the giant date, as the page's `h1` |
| First paragraph | `watch.html` takes the first `<p>` after the H1 (unless it starts with ◆/◇) | Standfirst. Falls back to `headline` if missing |
| `### Title (YYYY-MM-DD)` | `watch.html` splits on `<h3`, and moves a trailing `(20YY-MM-DD)` into a rail label | Item heading, rendered as `h2.item-title` so the outline is h1 > h2 |
| `<p>◆ Evidence: ` | Liquid `replace` | `p.evidence` with a rail tag |
| `<p>◇ Analysis: ` | Liquid `replace` | `p.analysis` with a rail tag |
| Any other `<p>◆…` / `<p>◇…` | Liquid `replace` (fallback) | Same classes, original text kept |
| `◆` count | `_includes/count-items.html` | "6 items", "1 item", "Quiet day" |

All of this is plain Liquid that GitHub Pages runs without plugins. There is
**no JavaScript** on the site. If a file departs from the contract, the page
still renders: unmatched headings and paragraphs pass through unstyled.

Things that would break the contract on the design side: renaming the
`watch` layout, renaming the flags, sorting on anything other than `day`,
relying on Markdown changes, or adding client-side code that the daily
pages need to be readable.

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
the reading serif on the page. **Analysis** (hollow diamond ◇) switches to the
sans on a raised ground, the analyst's voice. Each carries a label in the
left-hand **rail**, along with the item date, so the reader can scan the
margin and the column separately. The distinction never depends on colour
alone: glyph, label, typeface and ground all differ.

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
| `--fog-100` | `#E8EBF0` | Light raised (analysis ground) |
| `--fog-300` | `#C9D0DB` | Light rules |
| `--slate-600` | `#535F75` | Light muted text |
| `--navy-900` | `#131C31` | Light ink; text on amber |
| `--navy-950` | `#0E1527` | Dark page |
| `--navy-850` | `#172038` | Dark raised |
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

Semantic tokens: `--surface`, `--surface-raised`, `--rule`, `--text`,
`--text-muted`. Series tokens (set by `.series-watch` / `.series-cyber`):
`--accent` (text, 4.5:1), `--accent-display` (large text and marks, 3:1),
`--band-bg`, `--band-fg`, `--band-muted`.

**Light and dark.** The site follows `prefers-color-scheme`. Semantic tokens
swap; the bands keep their colours in both schemes, because they are the
identity.

### 3.2 Contrast (WCAG 2.2, measured)

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Text on surface | 15.6 | 15.1 | 4.5 |
| Text on raised | 14.2 | 13.4 | 4.5 |
| Muted on surface | 5.9 | 7.9 | 4.5 |
| Muted on raised | 5.4 | 7.0 | 4.5 |
| Watch accent on surface | 7.2 | 8.4 | 4.5 |
| Watch accent on raised | 6.6 | 7.5 | 4.5 |
| Cyber accent text on surface | 5.9 | 10.1 | 4.5 |
| Cyber accent text on raised | 5.4 | 9.0 | 4.5 |
| Cyber display accent on surface | 3.8 | 10.1 | 3.0 (large/marks) |
| Cyber display accent on raised | 3.5 | 9.0 | 3.0 (large/marks) |
| White on violet band | 7.8 | 7.8 | 4.5 |
| Violet-200 on violet band | 5.5 | 5.5 | 4.5 |
| Navy on amber band | 8.4 | 8.4 | 4.5 |
| Amber-900 on amber band | 5.8 | 5.8 | 4.5 |

Rules (`--rule`) are decorative separators, not UI boundaries, and are exempt.

### 3.3 Type

| Family | Role | Files |
|---|---|---|
| **Archivo** (variable, width 62–125 %, weight 100–900) | Structure: mastheads, names, dates, headings, labels, analysis text | `archivo-latin-wdth-normal.woff2` (90 KB) |
| **Newsreader** 400, 400 italic, 600 | Reading: standfirsts, evidence, headlines, summaries | 3 × ~23 KB |

Self-hosted in `assets/fonts/` with their OFL licences (161 KB total, latin
subset). No third-party requests.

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
| `--text-display` | 44–100px fluid | Landing statement, cover title |
| `--text-dateline` | 56–160px fluid | Digest dateline |

Sentence case throughout. No all-caps labels. Numerals in dates are tabular.

### 3.4 Space, layout, shape

- Spacing: 4px base, `--space-1` (4) to `--space-9` (96).
- `--frame` 66rem outer frame; `--measure` 40rem reading column (~70
  characters); `--rail` 11rem annotation rail (9rem below 64rem wide, folds
  into the column below 52rem); `--rail-gap` 2.5rem; `--gutter` 20–48px.
- `--radius` 3px, used only on the analysis ground. Publication fronts use a
  cut top-right corner (`--cut`, 24px), like the tab of a dossier folder.
- `--rule-thin` 1px (separators), `--rule-thick` 6px (end of a digest).
- `--focus-width` 3px.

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
| **Cover** | masthead, section pages only | Publication name at display size, summary, "Latest" link. |
| **Statement** | `index.html` | Landing headline and intro. |
| **Publication front** | `_includes/pub-front.html` | One per series on the landing page: name (to the index), summary, latest date, latest headline (to the day), item count, "All days". Empty state when no files exist yet. |
| **Key** | `_includes/key.html` | Explains Evidence and Analysis. Landing page. |
| **Day list** | `_includes/day-list.html` | Newest first, grouped by month. Rail: date and weekday. Column: headline and item count. The newest day is set larger. Empty state when the series has no files. |
| **Digest** | `_layouts/watch.html` | Dateline (h1), weekday, date and count (rail), standfirst, items, day navigation. |
| **Item** | `h2.item-title` + `p.evidence` + `p.analysis` | Rule across rail and column; item date in the rail. |
| **Evidence / analysis tag** | `.tag`, `.tag-mark` | Hung in the rail on wide screens; above the paragraph on narrow ones. The visible label is followed by a visually hidden colon for screen readers. |
| **Day navigation** | `_layouts/watch.html` | Earlier day, later day, all days. Thick series rule above. |
| **Footer** | `_includes/footer.html` | Colophon on publication pages; mark, GitHub, TLP:CLEAR, privacy note everywhere. |
| **Empty state** | `.empty`, `.front-empty` | Says when the first issue will appear. On an index page it also links to the other publication. |

### Page templates

| Page | Front matter | Layout chain |
|---|---|---|
| `/` | `layout: base` | base |
| `/watch/`, `/cyber/` | `layout: section`, `section: watch` / `cyber` | section → base |
| Daily files | `layout: watch` + flag | watch → base |

Publication names, URLs, summaries and empty-state copy live in
`_data/sections.yml`. Adding a third publication means adding an entry there,
a series colour pair in `tokens.css`, an index page and a flag.

---

## 5. Accessibility

- WCAG 2.2 AA contrast for every text pair (table above).
- One `h1` per page; digest item headings are output as `h2`.
- Landmarks: header, nav, main, footer; skip link to `main`.
- Visible 3px focus ring in the current accent on every link, inverted inside
  bands.
- Evidence and analysis differ by glyph, label, typeface and ground, never by
  colour alone; forced-colours mode keeps the marks and the analysis border.
- Reflows without horizontal scrolling at 320px and under WCAG text-spacing
  overrides.
- Checked with axe-core (WCAG 2.2 AA and best-practice rules) in light and
  dark at 1440px and 320px: no violations.

## 6. Privacy

No analytics, cookies, external scripts, external fonts or external images.
Outbound links in digests go to sources only.
