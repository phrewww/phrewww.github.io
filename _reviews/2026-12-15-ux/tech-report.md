# phrewww.github.io: link integrity, accessibility and technical health audit

Audited 15 December 2026 against the live site https://phrewww.github.io/ (head commit `d5a0ba1 Digest 2026-12-15`).
Read-only: nothing in the repository was changed. Working files, scripts and raw tool output are in `/home/claude/ux-review/tech/`
(`crawl.json`, `links.json`, `titles.json`, `axe.json`, `manual.json`, `weight.json`, `lh_*.json`, screenshots `*.png`).

## Summary

| Area | Result |
|---|---|
| Pages crawled | 26 HTML pages (all 26 sitemap URLs; crawling their links found no further HTML pages) plus 3 Atom feeds, sitemap.xml, robots.txt |
| Internal references checked | 619 (407 `<a>` links + 212 head/asset references) to 34 unique targets: **0 broken** |
| In-page / cross-page anchors | 134 fragment links (108 unique): **0 broken**; 0 duplicate `id`s on any page |
| External links | 241 instances, 208 unique URLs |
| reachable from shell (HTTP 200) | 181, of which 16 reach the page only through a redirect |
| refused from shell | 27: 6 GitHub URLs refused by this sandbox's proxy; 21 blocked by the target site's bot protection or rate limits (Cloudflare "Just a moment", Akamai "Access Denied", Vercel checkpoint, 429, 520, 401, timeouts). Status unknown from the shell |
| checked with WebFetch | 27 attempts covering all 27 refused URLs: **23 confirmed live**, 4 unverified (3 cisa.gov pages: WebFetch "client_error"; reuters.com: WebFetch site blocked) |
| genuinely broken (404/410/DNS/error page) | **0** |
| axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA + best-practice) | 10 pages x light/dark x 390/1440 px = 40 runs: **0 violations** (critical 0, serious 0, moderate 0, minor 0), 0 "incomplete" |
| Lighthouse (/, /watch/2026-12-15.html, /pressure/) | Performance 100/99/100, Accessibility 100, Best practices 100, SEO 100 |
| Page weight (cold cache, 390 px) | 6 requests, 124 to 134 KB transferred on every page; FCP about 0.45 s locally, 0.9 s on Lighthouse's throttled mobile profile; CLS 0 |
| Feeds | All 3 parse as Atom 1.0 with feedparser (bozo = False); 20/10/10 entries, unique ids, absolute links only |
| Liquid/Markdown leaks | None (no literal `{{`, `{%`, `](http`, `**`, `###`, ◆ or ◇ in any rendered page) |
| HTML parse errors (html5lib) | 0 on all 26 pages |

Overall: this is a technically very clean site. Nothing I found is a high-severity defect. The findings below are ranked by
how much they matter for a security publication that an AI model writes and publishes without review.

## Findings (most consequential first)

### 1. No Content Security Policy, while unreviewed AI-written Markdown is rendered with raw HTML allowed
- **Evidence:** response headers for `/` carry only `strict-transport-security`. No CSP header (GitHub Pages cannot set one) and no
  `<meta http-equiv="Content-Security-Policy">` in `_includes/head.html`. Day files (`watch/*.md`, `cyber/*.md`) are rendered
  by kramdown, which passes inline HTML through unchanged. `DESIGN.md` line 75 says raw HTML is "not needed", but nothing
  enforces that. Today no day file contains an HTML tag (grep found none).
- **Classification:** risk. **Severity:** medium.
- **Why it matters:** the content is compiled from untrusted web pages by a model. A prompt injection or a copied snippet that
  carries `<script>`, `<img onerror=…>` or `<iframe>` would be published and executed on a security site. The site needs no
  scripts, no third-party requests and no forms, so a strict policy costs nothing.
- **Fix:** add to `_includes/head.html`, before any other link:
  `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'none'">`
  (the templates set inline `style="--lv: …"`, `--days` and `--x` custom properties in `_includes/pressure-gauge.html` and the /pressure/ chart. CSP treats them as inline styles, so either
  add `'unsafe-inline'` to `style-src`, which is still safe without scripts, or move the levels to classes). Also add a
  pre-commit check to the morning run that rejects any `<[a-zA-Z/]` in `watch/*.md` and `cyber/*.md`.

### 2. Obvious primary sources missing where an item reports an official action
- **Evidence:** per-item source domains on day pages from 6 to 15 December (`links.json`). Examples:
  - `/cyber/2026-12-11.html` "CISA lists the exploited PAN-OS SAML flaw as a known exploited vulnerability": sources are Cyber Kendra and Rescana. No CISA or Palo Alto advisory, although `security.paloaltonetworks.com` is a listed source on /sources/.
  - `/cyber/2026-12-12.html` "CISA lists exploited Vite dev-server flaw; Unit 42 sees…": sources are The Hacker News and Windows Forum. No CISA or Unit 42 link.
  - `/cyber/2026-12-06.html` "CISA lists exploited Azure API Management and PingIDM flaws": sources are The Hacker News and SecurityWeek.
  - `/cyber/2026-12-10.html` "F5 confirms exploitation…" (Help Net Security, Security.nl) and "Palo Alto Networks reports exploit attempts…" (Help Net Security, Cyber Security News): no vendor advisory.
  - `/cyber/2026-12-12.html` "Google details Plume Castle…": The Hacker News and The Circuitry; no Google/Mandiant post.
  - `/cyber/2026-12-09.html` "SAP fixes eight critical flaws": SecurityWeek only. `/cyber/2026-12-07.html` TeamCity: no JetBrains link.
  - `/watch/2026-12-10.html` F5 AI Guardrails KEV item: CSO Online and SOC Prime only.
  Counter-examples done well: Fortinet (FortiGuard PSIRT), Cisco advisory, HashiCorp HCSEC, Veeam KB, `/cyber/2026-12-15.html` CISA alert.
- **Classification:** improvement opportunity (editorial sourcing). **Severity:** medium (credibility of "Evidence").
- **Fix:** in the run instructions (`DESIGN.md` data contract, or wherever the morning prompt lives), require one primary link
  when the headline names an agency or vendor action ("CISA lists/adds", "X confirms", "X fixes"): the CISA alert or KEV entry,
  or the vendor advisory. Allow a trade-press-only item only with an explicit "primary not found" note, as the Reuters item already does.

### 3. Link texts that misdescribe their destination
- **Evidence:**
  - `/watch/2026-12-10.html`: link text "CVE-2026-149066" goes to `strix.ai/cve/…` and "CVE-2026-149102" goes to `strix.ai/cve/…`. Both are a vendor's commercial pages, not the CVE record.
  - `/watch/2026-12-13.html`: "CVE-2026-95858" goes to `cve.threatint.com`, and "CVE-2026-95857" goes to `app.opencve.io`. Both are aggregators. `/watch/2026-12-09.html` labels the same kind of link honestly as "CVE record (OpenCVE)".
  - `/sources/`: "GitHub security advisories of major AI projects" links only to `github.com/vllm-project/vllm/security/advisories`.
  - `/watch/2026-12-10.html`: bare "Advisory" and "Fix commit". They make sense in context, but a screen-reader links list shows them without it.
  - Same name, different targets on one page: "Security.nl" x3 (`/cyber/2026-12-07.html`), "SecurityWeek" x3 (`/cyber/2026-12-09.html`), "The Hacker News" x2 and "BleepingComputer" x2 (`/cyber/2026-12-12.html`). This passes WCAG 2.4.4 (purpose clear in context) but fails 2.4.9 (AAA).
- **Classification:** confirmed defect (first three bullets), improvement opportunity (last two). **Severity:** low-medium.
- **Fix:** in the day files, name the host when a CVE ID links to a third party ("CVE-2026-149066 (Strix)"), or link to
  `https://www.cve.org/CVERecord?id=…` / the GHSA. In `_data/sources.yml`, rename the vLLM entry to "vLLM security advisories (GitHub)".
  Optionally make outlet names more specific ("Security.nl: 35,000 Exchange servers").

### 4. Feed and sitemap dates hide same-day revisions and predate publication
- **Evidence:** `_includes/atom.xml` lines 25, 37 and 38 hard-code `{{ p.day }}T06:30:00Z` for `published` and `updated`.
  `sitemap.xml` uses `p.day` as `lastmod`. Git shows that `watch/2026-12-10.md` and `cyber/2026-12-10.md` were revised at 16:41 and
  16:17 CET, after first publication at 07:50 and 07:35. The feed still says `2026-12-10T06:30:00Z`, so feed readers and crawlers
  never see the correction. The first commit each morning (for example 07:41 and 07:49 CET on 15 December, which is 06:41Z and 06:49Z) also comes after the claimed 06:30Z.
- **Classification:** risk. **Severity:** low-medium (corrections to security advice do not reach subscribers).
- **Fix:** have the run write a `revised: 2026-12-10T16:41:00+01:00` front-matter key whenever it edits an existing day. In
  `_includes/atom.xml`, output `<updated>{{ p.revised | default: … }}</updated>` and compute the feed-level `updated` as the max of those.
  Use the same key for `<lastmod>` in `sitemap.xml`. The jekyll-last-modified-at plugin is not available on GitHub Pages, which is why the value has to come from front matter.

### 5. Reflow failures at 320 px on /feeds/ and /pressure/ (WCAG 1.4.10)
- **Evidence (Playwright, 320x640):** `/feeds/` has `scrollWidth` 328 against a 320 viewport. The feed URLs in `<dd><a>https://phrewww.github.io/watch/feed.xml</a>` do not
  wrap (right edge 327.5 px and 324.7 px). With the WCAG 1.4.12 text-spacing override at 390 px the overflow grows to 19 px.
  `/pressure/` has `scrollWidth` 324: the last label of `ol.pm-chart-x` (chart x-axis) sticks out 4 px. All other pages reflow cleanly at 320 px and at 200 % zoom (640 CSS px).
- **Classification:** confirmed defect. **Severity:** low (a few pixels of horizontal scroll and no content lost).
- **Fix:** in `assets/css/components.css`, add `.pm dd a { overflow-wrap: anywhere; }` (the feeds page uses `article.pm`). Mirror the
  existing `.digest-body a` rule on line 628. Right-align or end-anchor the last `.pm-chart-x li` so it stays inside the figure.

### 6. Out-of-date and redirecting source links on /sources/
- **Evidence (final URL after redirects):** "Google DeepMind blog" `deepmind.google/discover/blog/` goes to `/blog/`. "Google Project Zero"
  `googleprojectzero.blogspot.com` goes to `projectzero.google` (listed twice). "NCSC-NL nieuws" `ncsc.nl/actueel/nieuws` goes to `/nieuws`.
  "CERT-EU security advisories" goes to `/2026`. "ESET WeLiveSecurity" `welivesecurity.com/en/` goes to `eset.com/blog/en/research`, a rebrand,
  so the label is now wrong. In day pages, 8 links use bare domains (bleepingcomputer.com x2, crowdstrike.com, zscaler.com, securityweek.com, stepsecurity.io, techradar.com, cyber.gc.ca) and take an extra redirect.
- **Classification:** confirmed defect (stale URLs, wrong label for ESET). **Severity:** low.
- **Fix:** update the URLs and the ESET label in `_data/sources.yml`. Have the run keep the canonical `www.` form that the outlet uses.

### 7. Social and search metadata incomplete
- **Evidence:** no page has `og:description` or `og:image`, and there are no `twitter:` tags. `/pressure/`, `/sources/` and `/feeds/` all reuse the
  site-wide 74-character description ("Security for systems that reason and act…") as their meta description.
- **Classification:** improvement opportunity. **Severity:** low.
- **Fix:** in `_includes/head.html`, emit `<meta property="og:description">` with the same value as `description`. Add a
  `description:` front-matter key to `pressure/index.html`, `sources/index.html` and `feeds/index.html`. Add one static
  `og:image` (a 1200x630 PNG of the mark) under `assets/`.

### 8. No custom 404 page
- **Evidence:** `https://phrewww.github.io/does-not-exist/` returns 404 with GitHub's generic "Page not found · GitHub Pages", which has no site navigation.
- **Classification:** improvement opportunity. **Severity:** low.
- **Fix:** add `/404.html` with `layout: base`, `permalink: /404.html`, `sitemap: false`, and links to /watch/, /cyber/ and the latest day pages.

### 9. Font payload and render-blocking CSS (minor performance)
- **Evidence:** `archivo-latin-wdth-normal.woff2` is 90 KB, about 72 % of each page's 125 KB. It is the full variable font (wght 100–900, plus width),
  but the CSS uses weights 400–760 and widths 62–125 %. Two render-blocking stylesheets (`tokens.css` 3 KB gz, `components.css` 8 KB gz):
  Lighthouse estimates 60–130 ms savings. The CSS is unminified (2 KB savings). `cache-control: max-age=600` is the GitHub Pages default and cannot be changed.
- **Classification:** improvement opportunity. **Severity:** low.
- **Fix:** instance the font to `wght 400:760` with fonttools `varLib.instancer`. This should save roughly a third of the file
  (an estimate, not measured). Optionally merge `tokens.css` into `components.css`, or inline `tokens.css` in `_includes/head.html`.

### 10. Atom entry content keeps raw ◆/◇ glyphs and a duplicate H1
- **Evidence:** in `/watch/feed.xml` the entry `content` starts with `<h1 id="2026-12-15">2026-12-15</h1>` and its paragraphs start "◆ Evidence:" and
  "◇ Analysis:". On the web pages, `_layouts/watch.html` replaces these with an `aria-hidden` mark plus the words "Evidence" or "Analysis", which works well.
  In a feed reader, a screen reader announces "black diamond Evidence" and "white diamond Analysis", and the date heading repeats the entry title.
- **Classification:** improvement opportunity. **Severity:** low.
- **Fix:** in `_includes/atom.xml`, apply the same `replace` chain as `_layouts/watch.html`: drop the glyph and keep "Evidence:" / "Analysis:" in `<strong>`. Strip the leading `<h1>`.

### 11. Minor accessibility observations (no WCAG A/AA failure)
- `/pressure/`: 23 tables, each in a `div.pm-scroll[role=region][tabindex=0]`. That gives 24 named regions in the landmark list and many tab stops.
  This is the accepted pattern for scrollable tables, but for the per-day tables inside `<details>` you could drop `role=region`
  and `tabindex` where the table does not overflow at 390 px.
- Day pages: the "Reported 10 Dec 2026" rail date sits inside each `<h2>`, so the headings list reads "…project settings Reported 10 Dec 2026".
  Consider moving it outside the heading (`_layouts/watch.html`, item heading block).
- Home page: two identical `<h3>` headings "Pressure on defenders" (one per publication). They are correctly nested under their `<h2>`, but they could
  include the publication name in a visually hidden span (`_includes/pressure-gauge.html`).
- The 14-day bar strip in the gauge is visual-only for sighted users: its text equivalent is in visually hidden spans. Low-vision sighted
  users get no text for individual days. The /pressure/ table covers this, which is acceptable.

### What I checked and found sound
- Keyboard: the skip link is the first tab stop, becomes visible on focus and moves focus to `main#main`. Every tab stop on 8 pages (17–60 stops each)
  has a 3 px solid outline. The focus ring stays visible on the coloured band in both schemes (screenshots `focus_watch_light.png` and `focus_watch_dark.png`).
- Headings: a single H1 on every page, no skipped levels. Landmarks: one banner, `nav[aria-label=Publications]`, `main`, `contentinfo`.
  Day pages add `article`, `nav` "In this issue" and `nav` "Other days".
- Pressure gauge: the meter is `aria-hidden` and its meaning is given in text ("Breeze Level 2 of 5"). The 14-day history is an
  `ol` labelled "Level by day, last 14 days" with per-day spoken text. The /pressure/ charts are `svg role=img` with full text alternatives, backed by tables.
- ◆/◇ markers: on web pages, decorative `aria-hidden` spans plus the words "Evidence" / "Analysis". The brand mark SVG is `aria-hidden` and the link name is "phrewww".
- Contrast: the smallest text is 13 px (gauge labels), and axe passes it in both schemes. Reduced motion: `prefers-reduced-motion` neutralises all
  transitions (`components.css` line 831), and the page has 0 running animations. 200 % zoom: no overflow on any page. Text spacing: no clipping.
- Fonts: self-hosted, `font-display: swap`, the two above-the-fold faces are preloaded, and other faces are not fetched. No third-party requests, no JS, no console errors.
- Canonical and `og:url` match the URL on all 26 pages. `robots.txt` allows everything and points to the sitemap. The sitemap is well-formed XML with
  26 URLs, all 200, matching the crawl. Extensionless day URLs (`/watch/2026-12-15`) return 200, and the canonical tag removes the duplication. HTTP redirects to HTTPS. HSTS is present.

## Appendix A: broken links and broken anchors
- Broken internal links: **none** (0 of 619 references).
- Broken anchors: **none** (0 of 134 fragment links. All gauge "Main driver" links and table-of-contents links resolve to existing `id`s).
- Genuinely broken external links: **none**.

## Appendix B: external links not verifiable from the shell, and how they were resolved
| Page | Link text | URL | Shell | WebFetch |
|---|---|---|---|---|
| all pages (footer) | GitHub | github.com/phrewww | 403 proxy | live |
| /watch/2026-12-07.html | MCP servers v2.7.0 release | github.com/modelcontextprotocol/servers/releases/tag/v2.7.0 | 403 proxy | live |
| /watch/2026-12-07.html | GHSA-3r4g-w7c3-fqrx | github.com/modelcontextprotocol/servers/security/advisories/GHSA-3r4g-w7c3-fqrx | 403 proxy | live |
| /watch/2026-12-10.html | Advisory | github.com/sooperset/mcp-atlassian/security/advisories/GHSA-v86x-v63q-987r | 403 proxy | live |
| /watch/2026-12-10.html | Fix commit | github.com/metatool-ai/metamcp/commit/ec54ade… | 403 proxy | live |
| /sources/ | GitHub security advisories of major AI projects | github.com/vllm-project/vllm/security/advisories | 403 proxy | live |
| /watch/2026-12-07.html | Cyber Security News | cybersecuritynews.com/nvidia-gpu-flaw-korea-data-center/ | 520 | live |
| /watch/2026-12-07.html | CoinDesk | coindesk.com/tech/2026/12/07/… | 429 Vercel | live |
| /watch/2026-12-07.html | Reuters (original, not read) | reuters.com/world/us-nsa-weighing-restrictions-…-2026-12-06/ | 401 | **unverified** (WebFetch: site blocked) |
| /watch/2026-12-14.html | ACSC | cyber.gov.au/news/updated-joint-guidance-on-careful-adoption-of-agentic-ai-services | timeout | live |
| /cyber/2026-12-08.html | CISA alert | cisa.gov/news-events/alerts/2026/12/07/cisa-adds-one-known-exploited-vulnerability-catalog | 403 Akamai | **unverified** (client_error) |
| /cyber/2026-12-08.html | WindowsForum | windowsforum.com/news/cisa-sets-federal-deadline-…455800/ | 403 | live |
| /cyber/2026-12-08.html | AGCO Form 8-K | sec.gov/Archives/edgar/data/0000880266/…/agco-20261206x8k.htm | 403 | live |
| /cyber/2026-12-09.html | ITdaily | itdaily.be/blogs/beveiliging/ag-insurance-datalek-cyberincident | 429 | live |
| /cyber/2026-12-10.html | Huntress | huntress.com/blog/nemesiis-exploitation-iis-aspnet | 403 | live |
| /cyber/2026-12-10.html | Security Boulevard | securityboulevard.com/2026/12/exchange-zero-day-… | 403 | live |
| /cyber/2026-12-10.html | Cyber Security News | cybersecuritynews.com/pan-os-exploit-crash-firewalls | 520 | live |
| /cyber/2026-12-11.html | Sophos | sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys | timeout | live |
| /cyber/2026-12-11.html | Cyber Kendra | cyberkendra.com/2026/12/cve-2026-0342-pan-os-saml-flaw-exploited.html | 403 | live |
| /cyber/2026-12-11.html | Let's Data Science | letsdatascience.com/news/trail-of-bits-and-openai-… | 403 Cloudflare | live |
| /cyber/2026-12-12.html | Windows Forum | windowsforum.com/news/cve-2026-140097-…456528/ | 403 | live |
| /cyber/2026-12-14.html | Trustnet | trustnet.com/news/13489913/hargreaves-lansdown-… | 403 Cloudflare | live |
| /cyber/2026-12-14.html | Axios | axios.com/2026/12/11/trump-orders-agencies-ai-cyber-defense | 403 Cloudflare | live |
| /cyber/2026-12-14.html | Cybersecurity Dive | cybersecuritydive.com/news/trump-cybersecurity-memorandum-…/877160/ | 403 | live |
| /cyber/2026-12-15.html | CISA alert | cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-… | 403 Akamai | **unverified** (client_error) |
| /cyber/2026-12-15.html | VentureBeat | venturebeat.com/security/an-ai-agent-exploited-a-power-bi-… | 429 Vercel | live |
| /sources/ | CISA Known Exploited Vulnerabilities additions | cisa.gov/known-exploited-vulnerabilities-catalog | 403 Akamai | **unverified** (client_error) |

The three CISA URLs follow CISA's normal URL patterns and are blocked for automated clients at the CDN. A manual check in a normal browser is recommended before treating them as live.

## Method notes
- Crawl and link checks: Python `requests` through the agent proxy, CA bundle `~/.ccr/ca-bundle.crt`, browser user-agent, 20 s timeout, redirects followed.
  Titles of all 181 reachable external pages were fetched to look for soft-404s (none found).
- axe-core 4.14.1 was injected with Python Playwright using `/usr/bin/google-chrome`, tags `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice`.
  A sanity run confirmed axe evaluated 33 rules with passes (for example 83 `color-contrast` nodes).
- Lighthouse 12 (npx) ran headless with its default mobile emulation. Page weight was measured with CDP and the cache disabled at 390 px.
- Feeds were parsed with `feedparser`, and the sitemap with `xml.etree`. Markup was parsed with `html5lib`.
