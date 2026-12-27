#!/usr/bin/env python3
"""Fetch the feeds listed in _data/feeds.yml and write normalised JSON.

Usage: collect_feeds.py <feeds.yml> <output dir>

Writes <out>/<id>.json per feed and <out>/index.json. Keeps items from the
last 14 days (undated items: at most 30). Feed content is untrusted: it is
stored as data only, with HTML stripped and lengths capped. A failing feed is
recorded with its error and never stops the others.

In GitHub Actions it also writes a step summary and up to five notice
annotations so a dry run can be reviewed without opening the logs.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from email.utils import parsedate_to_datetime

import yaml
from defusedxml import ElementTree as ET

UA = "phrewww-feed-collector/1 (+https://phrewww.github.io/sources/)"
TIMEOUT = 30
MAX_BYTES = 8 * 1024 * 1024
WINDOW_DAYS = 14
MAX_ITEMS = 150
CVE_RE = re.compile(r"CVE-\d{4}-\d{4,}")
NOW = dt.datetime.now(dt.timezone.utc)
CUTOFF = NOW - dt.timedelta(days=WINDOW_DAYS)


def iso(d):
    return d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if d else None


def clean(text, limit=400):
    if not text:
        return ""
    text = re.sub(r"<[^>]*>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
        return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except (TypeError, ValueError):
        pass
    try:
        d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except ValueError:
        pass
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        return dt.datetime.fromisoformat(m.group(1)).replace(tzinfo=dt.timezone.utc)
    return None


def safe_link(u):
    u = (u or "").strip()
    return u if urllib.parse.urlparse(u).scheme in ("http", "https") else ""


def fetch(url, headers=None):
    h = {"User-Agent": UA, "Accept": "*/*"}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        data = r.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("response larger than %d bytes" % MAX_BYTES)
        return data


def local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def child_text(el, *names):
    for c in el:
        if local(c.tag) in names and (c.text or "").strip():
            return c.text
    return None


def parse_rss(data):
    root = ET.fromstring(data)
    items = []
    for el in root.iter():
        name = local(el.tag)
        if name not in ("item", "entry"):
            continue
        title = child_text(el, "title")
        link = None
        for c in el:
            if local(c.tag) == "link":
                link = c.get("href") if c.get("href") and c.get("rel", "alternate") == "alternate" else (c.text or link)
                if link:
                    break
        if not link:
            link = child_text(el, "guid", "id")
        date = parse_date(child_text(el, "pubdate", "published", "date", "issued"))
        updated = parse_date(child_text(el, "updated", "modified"))
        summary = child_text(el, "description", "summary", "content", "encoded")
        items.append({
            "title": clean(title, 300),
            "link": safe_link(link),
            "published": iso(date or updated),
            "updated": iso(updated) if updated and date and updated != date else None,
            "summary": clean(summary),
        })
    return items


def parse_kev(data):
    doc = json.loads(data)
    items = []
    for v in doc.get("vulnerabilities", []):
        d = parse_date(v.get("dateAdded"))
        cve = v.get("cveID", "")
        items.append({
            "title": clean("%s: %s %s, %s" % (cve, v.get("vendorProject", ""), v.get("product", ""), v.get("vulnerabilityName", "")), 300),
            "link": "https://www.cve.org/CVERecord?id=%s" % cve if CVE_RE.fullmatch(cve) else "",
            "published": iso(d),
            "summary": clean("%s Due date: %s. Known ransomware use: %s." % (
                v.get("shortDescription", ""), v.get("dueDate", ""), v.get("knownRansomwareCampaignUse", ""))),
        })
    return items, {"catalogVersion": doc.get("catalogVersion"), "dateReleased": doc.get("dateReleased")}


def gh_headers():
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        h["Authorization"] = "Bearer " + tok
    return h


def ghsa_item(a):
    d = parse_date(a.get("published_at"))
    pkgs = sorted({(v.get("package") or {}).get("name", "") for v in a.get("vulnerabilities") or []} - {""})
    sev = a.get("severity") or ""
    cve = a.get("cve_id") or ""
    return {
        "title": clean("%s%s: %s" % (a.get("ghsa_id", ""), " / " + cve if cve else "", a.get("summary", "")), 300),
        "link": safe_link(a.get("html_url")),
        "published": iso(d),
        "updated": iso(parse_date(a.get("updated_at"))),
        "summary": clean("Severity %s. Packages: %s. %s" % (sev, ", ".join(pkgs), a.get("description", ""))),
    }


def parse_ghsa(feed):
    since = CUTOFF.strftime("%Y-%m-%d")
    q = urllib.parse.urlencode({
        "affects": ",".join(feed["packages"]),
        "published": ">=" + since,
        "per_page": 100,
    })
    data = fetch("https://api.github.com/advisories?" + q, gh_headers())
    return [ghsa_item(a) for a in json.loads(data)]


def parse_ghsa_repo(feed):
    items, errors = [], []
    for repo in feed["repos"]:
        try:
            data = fetch("https://api.github.com/repos/%s/security-advisories?state=published&per_page=30&sort=published&direction=desc" % repo, gh_headers())
            for a in json.loads(data):
                it = ghsa_item(a)
                it["summary"] = clean("Repository %s. %s" % (repo, it["summary"]))
                items.append(it)
        except Exception as e:  # noqa: BLE001 - one repo failing must not stop the others
            errors.append("%s: %s" % (repo, str(e)[:120]))
    return items, errors


def collect(feed):
    rec = {k: feed.get(k) for k in ("id", "name", "kind", "format", "for", "covers")}
    rec["source"] = feed.get("url") or ", ".join(feed.get("packages") or feed.get("repos") or [])
    rec["fetched_at"] = iso(dt.datetime.now(dt.timezone.utc))
    extra = {}
    try:
        fmt = feed["format"]
        if fmt == "rss":
            items = parse_rss(fetch(feed["url"]))
        elif fmt == "kev":
            items, extra = parse_kev(fetch(feed["url"]))
        elif fmt == "ghsa":
            items = parse_ghsa(feed)
        elif fmt == "ghsa-repo":
            items, errs = parse_ghsa_repo(feed)
            if errs:
                extra["partial_errors"] = errs
                if len(errs) == len(feed["repos"]):
                    raise RuntimeError("all %d repositories failed; first: %s" % (len(errs), errs[0]))
        else:
            raise ValueError("unknown format " + fmt)
        rec["status"] = "partial: %d failed" % len(extra["partial_errors"]) if extra.get("partial_errors") else "ok"
    except Exception as e:  # noqa: BLE001 - record and continue
        items = []
        rec["status"] = "error: %s" % str(e)[:200]
    total = len(items)
    kept = [i for i in items if i.get("published") and parse_date(i["published"]) >= CUTOFF]
    undated = [i for i in items if not i.get("published")][:30]
    kept.sort(key=lambda i: i["published"], reverse=True)
    kept = kept[:MAX_ITEMS] + undated
    for i in kept:
        i["cves"] = sorted(set(CVE_RE.findall(i["title"] + " " + i["summary"])))
    dates = [i["published"] for i in items if i.get("published")]
    rec.update(extra)
    rec["items_total"] = total
    rec["items_14d"] = len(kept) - len(undated)
    rec["newest"] = max(dates) if dates else None
    rec["items"] = kept
    return rec


def main():
    cfg_path, out = sys.argv[1], sys.argv[2]
    with open(cfg_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    os.makedirs(out, exist_ok=True)
    index = {"generated_at": iso(NOW), "window_days": WINDOW_DAYS, "feeds": []}
    for feed in cfg["feeds"]:
        rec = collect(feed)
        with open(os.path.join(out, feed["id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        index["feeds"].append({k: rec.get(k) for k in (
            "id", "name", "kind", "for", "covers", "status", "fetched_at", "items_14d", "newest")})
    with open(os.path.join(out, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    report(index)


def report(index):
    rows = ["%s | %s | %s | %s" % (f["id"], "ok" if f["status"] == "ok" else f["status"][:90],
                                   f["items_14d"], (f["newest"] or "-")[:16]) for f in index["feeds"]]
    ok = sum(1 for f in index["feeds"] if f["status"] == "ok")
    print("%d of %d feeds ok" % (ok, len(rows)))
    print("\n".join(rows))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### Feed collector: %d of %d feeds ok\n\n| feed | status | items 14d | newest |\n|---|---|---|---|\n" % (ok, len(rows)))
            f.write("\n".join("| " + r + " |" for r in rows) + "\n")
    if os.environ.get("GITHUB_ACTIONS"):
        chunk = 6
        for n in range(0, len(rows), chunk):
            msg = "%0A".join(rows[n:n + chunk]).replace("::", ": :")
            print("::notice title=Feeds %d-%d (%d of %d ok)::%s" % (n + 1, min(n + chunk, len(rows)), ok, len(rows), msg))


if __name__ == "__main__":
    main()
