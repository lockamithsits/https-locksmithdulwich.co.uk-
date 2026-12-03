#!/usr/bin/env python3
"""QA for Locksmith Dulwich (www.locksmithdulwich.co.uk).
Data-driven: derives the page set from out/ + sitemap.xml, then checks
titles 50-60 / metas 140-155 (decoded), uniqueness, canonicals, FAQ
byte-match, placeholders, claim sweep, tel/forms, shingles (20-word),
sitemap/llms counts, CSS utilities, GSC meta + GTM on every page.
Usage: python3 scripts/qa.py [project-dir]
Exit 0 = all pass, 1 = failures.
"""
import json
import os
import re
import sys
import unicodedata
from html import unescape

PROJ = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/workspace/locksmith-dulwich")
OUT = os.path.join(PROJ, "out")
DOMAIN = "https://www.locksmithdulwich.co.uk"
PHONE = "07984 547185"
TEL = "+447984547185"
GSC_META = "I2Cu6V3Fe6AWXli2QSQW2HsZVbUC7C6YVs2pRMcn8wE"
GTM_ID = "GTM-TDQPMJ5D"
GSC_FILE = "googleb7d79ba7b0fa42b4.html"
EXPECTED_BUILT = 234      # 231 indexable + 3 legal noindex (404/_not-found excluded)
EXPECTED_INDEXABLE = 231  # 1 home + 1 emergency + 57 services + 35 areas + 4 boroughs
                          # + 112 combos + 14 blog + 1 services hub + 1 areas hub
                          # + 1 blog hub + 1 prices + 1 about + 1 contact + 1 reviews
LEGAL = {"/privacy-policy/", "/terms/", "/cookies/"}

fails, passes = [], []

def check(name, ok, detail=""):
    (passes if ok else fails).append(f"{name}" + (f" — {detail}" if detail and not ok else ""))

def norm_text(s):
    s = unescape(s)
    s = unicodedata.normalize("NFKC", s)
    return re.sub(r"\s+", " ", s).strip()

def visible_text(html):
    html = re.sub(r"<script[\s\S]*?</script>", " ", html)
    html = re.sub(r"<style[\s\S]*?</style>", " ", html)
    html = re.sub(r"<[^>]+>", " ", html)
    return norm_text(html)

def shingles(text, n=20):
    toks = re.findall(r"[a-z0-9'’]+", text.lower())
    return {" ".join(toks[i:i+n]) for i in range(len(toks)-n+1)}

def page_paths():
    """All built pages: every index.html under out/, as URL paths."""
    paths = []
    for root, _, files in os.walk(OUT):
        if "index.html" in files:
            rel = os.path.relpath(root, OUT)
            p = "/" if rel == "." else f"/{rel}/"
            if p in ("/404/", "/_not-found/"):
                continue  # Next internal 404 pages, not site pages
            paths.append(p)
    return sorted(paths)

def main():
    paths = page_paths()
    pages = {}
    for p in paths:
        fp = os.path.join(OUT, p.strip("/"), "index.html") if p != "/" else os.path.join(OUT, "index.html")
        with open(fp, encoding="utf-8") as f:
            pages[p] = f.read()
    check(f"{EXPECTED_BUILT} built pages", len(pages) == EXPECTED_BUILT, f"got {len(pages)}")
    indexable = [p for p in paths if p not in LEGAL]
    check(f"{EXPECTED_INDEXABLE} indexable pages", len(indexable) == EXPECTED_INDEXABLE, f"got {len(indexable)}")
    check("3 legal noindex pages", set(LEGAL) <= set(paths), f"missing {set(LEGAL) - set(paths)}")

    # --- titles / metas / H1 / canonicals ---
    titles, metas, h1s = {}, {}, {}
    bad_t = bad_m = bad_h = bad_c = 0
    for path, html in pages.items():
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        t = norm_text(m.group(1)) if m else ""
        titles[path] = t
        if path not in LEGAL and not (50 <= len(t) <= 60):
            bad_t += 1; fails.append(f"title length {path}: {len(t)} {t!r}")
        dm = re.search(r'<meta name="description" content="([^"]*)"', html)
        d = unescape(dm.group(1)) if dm else ""
        metas[path] = d
        if path not in LEGAL and not (140 <= len(d) <= 155):
            bad_m += 1; fails.append(f"meta length {path}: {len(d)} {d!r}")
        hs = [norm_text(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)]
        h1s[path] = hs
        if len(hs) != 1:
            bad_h += 1; fails.append(f"h1 count {path}: {len(hs)} {hs}")
        if hs and PHONE in hs[0]:
            bad_h += 1; fails.append(f"phone in h1 {path}")
        cm = re.search(r'<link rel="canonical" href="([^"]*)"', html)
        if not cm or cm.group(1) != f"{DOMAIN}{path}":
            bad_c += 1; fails.append(f"canonical {path}: {cm.group(1) if cm else None}")
    check("titles 50-60 (indexable)", bad_t == 0, f"{bad_t} bad")
    check("metas 140-155 (indexable)", bad_m == 0, f"{bad_m} bad")
    check("h1 exactly 1/page, no phone", bad_h == 0, f"{bad_h} bad")
    check("canonicals self-referencing", bad_c == 0, f"{bad_c} bad")
    check("unique titles", len(set(titles.values())) == len(titles), f"{len(set(titles.values()))} unique of {len(titles)}")
    check("unique metas", len(set(metas.values())) == len(metas))
    check("unique h1s", len({v[0] for v in h1s.values() if v}) == len(h1s))
    check("no h1==title", all(titles[p] != (h1s[p][0] if h1s[p] else "") for p in pages))

    # --- GSC / GTM / verification file ---
    all_html = "".join(pages.values())
    check(f"GSC meta {GSC_META} on every page",
          all(f'content="{GSC_META}"' in h for h in pages.values()))
    check(f"{GTM_ID} on every page",
          all(f"googletagmanager.com/gtm.js?id={GTM_ID}" in h for h in pages.values()))
    other_gtm = set(re.findall(r"GTM-[A-Z0-9]+", all_html)) - {GTM_ID}
    check("no other GTM- ID anywhere", not other_gtm, f"found {other_gtm}")
    gsc_fp = os.path.join(OUT, GSC_FILE)
    check("GSC verification file exact content",
          os.path.exists(gsc_fp) and open(gsc_fp, encoding="utf-8").read() == f"google-site-verification: {GSC_FILE}\n",
          "missing or wrong content")
    check("exactly one GSC meta tag per page",
          all(h.count('<meta name="google-site-verification"') == 1 for h in pages.values()))
    check("no locksmithpeckham.co.uk refs", "locksmithpeckham.co.uk" not in all_html)
    check("no lucky-locks / luckylocks refs", "lucky-locks" not in all_html.lower() and "luckylocks" not in all_html.lower())
    check("no trustlock refs", "trustlock" not in all_html.lower())
    check("no meta content=\"undefined\"", 'content="undefined"' not in all_html)

    # --- FAQ byte-match ---
    total_faq = 0
    all_qs = []
    faq_bad = 0
    for path, html in pages.items():
        vis = [(norm_text(q), norm_text(a)) for q, a in
               re.findall(r'<details class="faq-item"><summary>(.*?)</summary>\s*<p>(.*?)</p>', html, re.S)]
        ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        faq_ld = None
        for blob in ld:
            try:
                obj = json.loads(blob)
            except Exception:
                continue
            if isinstance(obj, dict) and obj.get("@type") == "FAQPage":
                faq_ld = [(norm_text(e["name"]), norm_text(e["acceptedAnswer"]["text"])) for e in obj["mainEntity"]]
        total_faq += len(vis)
        if vis:
            if faq_ld is None:
                faq_bad += 1; fails.append(f"no FAQPage JSON-LD {path}")
            elif faq_ld != vis:
                faq_bad += 1; fails.append(f"faq byte-match fail {path}")
            for q, a in vis:
                all_qs.append(q)
                w = len(a.split())
                if not (10 <= w <= 90):
                    faq_bad += 1; fails.append(f"faq answer length {path} ({w}w): {q[:60]}")
        else:
            if faq_ld is not None:
                faq_bad += 1; fails.append(f"page without visible faq carries FAQPage LD {path}")
    check("faq byte-match/counts/word-length", faq_bad == 0, f"{faq_bad} issues")
    check("faq questions unique", len(set(all_qs)) == len(all_qs), f"{len(set(all_qs))} unique of {len(all_qs)}")
    print(f"INFO: total FAQs {total_faq}")

    # --- links / orphans ---
    live = {p.strip("/") for p in paths}
    def href_to_path(h):
        if h.startswith(DOMAIN + "/"):
            h = h[len(DOMAIN):]
        if not h.startswith("/"):
            return None
        return h.split("#")[0].split("?")[0].strip("/")
    inlinks = {p: 0 for p in live}
    broken = []
    for path, html in pages.items():
        for href in re.findall(r'href="([^"]+)"', html):
            if href.startswith("/_next/") or re.search(r"\.(png|ico|svg|css|js|webmanifest|txt|xml)$", href.split("#")[0].split("?")[0]):
                fp = os.path.join(OUT, href.split("#")[0].split("?")[0].lstrip("/"))
                if not os.path.exists(fp):
                    broken.append(f"{path} -> {href} (asset missing)")
                continue
            t = href_to_path(href)
            if t is None:
                continue
            if t in live:
                inlinks[t] += 1
            else:
                broken.append(f"{path} -> {href}")
    check("0 broken internal links", not broken, "; ".join(broken[:5]))
    orphans = [p for p, n in inlinks.items() if n < 2 and p != ""]
    check("0 orphans (>=2 inlinks)", not orphans, f"{orphans[:10]}")
    core = {"", "emergency-locksmith-dulwich", "services", "areas", "prices", "about", "contact", "reviews", "blog"}
    home_links = {href_to_path(h) for h in re.findall(r'href="([^"]+)"', pages["/"]) if href_to_path(h) is not None}
    check("homepage links all core pages", core <= home_links, f"missing {core - home_links}")

    # --- sitemap / llms / robots ---
    sm = open(os.path.join(OUT, "sitemap.xml")).read()
    sm_urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    check(f"sitemap {EXPECTED_INDEXABLE} urls", len(sm_urls) == EXPECTED_INDEXABLE, f"got {len(sm_urls)}")
    check("sitemap == indexable canonicals", set(sm_urls) == {f"{DOMAIN}{p}" for p in indexable})
    for f in ["llms.txt", "llms-full.txt"]:
        fp = os.path.join(OUT, f)
        if os.path.exists(fp):
            urls = {u.rstrip("/") + "/" for u in re.findall(r"https://www\.locksmithdulwich\.co\.uk/[^\s\"')]*", open(fp).read())}
            page_urls = {u for u in urls if u == f"{DOMAIN}/" or u in {f"{DOMAIN}{p}" for p in paths}}
            check(f"{f} {EXPECTED_INDEXABLE} urls", len(page_urls) == EXPECTED_INDEXABLE, f"got {len(page_urls)}")
        else:
            check(f"{f} exists", False, "missing — run gen-llms + rebuild")
    rb = open(os.path.join(OUT, "robots.txt")).read()
    check("robots sitemap ref", "sitemap.xml" in rb)
    check("robots AI-crawler allowlist", all(b in rb for b in ["GPTBot", "ClaudeBot", "PerplexityBot"]))

    # --- favicon / css / og ---
    check(f"favicon link tags {len(pages)}/{len(pages)}", sum(1 for h in pages.values() if 'rel="icon"' in h) == len(pages))
    css = ""
    for root, _, files in os.walk(os.path.join(OUT, "_next", "static")):
        for f in files:
            if f.endswith(".css"):
                css += open(os.path.join(root, f), errors="ignore").read()
    check("built css has tailwind utilities", ".bg-" in css and ".flex" in css and len(css) > 5000, f"css {len(css)} chars")
    check("og image exists", os.path.exists(os.path.join(OUT, "og-image.png")))
    check(f"og meta {len(pages)}/{len(pages)}", sum(1 for h in pages.values() if 'property="og:image"' in h and "/og-image.png" in h) == len(pages))
    check("no <img> without alt", all(
        re.search(r'alt="([^"]*)"', m.group(0)) and re.search(r'alt="([^"]*)"', m.group(0)).group(1).strip()
        for h in pages.values() for m in re.finditer(r"<img[^>]*>", h)))
    check("no stock hero image", "hero-locksmith" not in all_html)

    # --- tel / wa.me / forms ---
    tel_links = re.findall(r'href="tel:([^"]+)"', all_html)
    check("tel: all +447984547185", tel_links and all(t == TEL for t in tel_links), f"{len(tel_links)} tel links, bad: {sorted(set(t for t in tel_links if t != TEL))[:3]}")
    check("no wa.me links", "wa.me" not in all_html)
    check("no <form>", "<form" not in all_html.lower())
    check("no whatsapp", "whatsapp" not in visible_text(all_html).lower())

    # --- claim + placeholder sweep (visible text) ---
    all_vis = " ".join(visible_text(h) for h in pages.values())
    bans = [
        ("£ figures", r"£", all_vis),
        ("placeholder brackets", r"\[(CONFIRM|INSERT|ADD|TODO|PLACEHOLDER|VERIFY)[^\]]*\]", all_html),
        ("TODO/PLACEHOLDER words", r"\bTODO\b|\bPLACEHOLDER\b", all_html),
        ("dbs", r"\bdbs\b", all_vis.lower()),
        ("business insurance claims", r"fully insured|we are insured|public liability|insurance-backed|insured locksmith", all_vis.lower()),
        ("ukla / mla / accreditation", r"\bukla\b|\bmla\b|accredit", all_vis.lower()),
        ("guarantee(d)", r"guarante", all_vis.lower()),
        ("46 grove vale (other brand address)", r"grove vale", all_vis.lower()),
        ("car locksmith / car key / key fob / automotive", r"\bcar (locksmith|key|lockout)\b|key fob|automotive|vehicle", all_vis.lower()),
        ("cheapest / fastest / guaranteed", r"cheapest|fastest|guaranteed", all_vis.lower()),
        ("response times / minutes", r"within (the hour|\d+ ?min)|arrives in|same[- ]day|response time|\bminutes\b", all_vis.lower()),
        ("quickly / quick", r"\bquickly\b|\bquick\b", all_vis.lower()),
        ("free quote / free call-out / no hidden fees / no call-out fee", r"free quote|free call-out|no hidden fees|no call-out fee", all_vis.lower()),
        ("sibling brands", r"trustlock|lucky locks|locksmith peckham", all_vis.lower()),
        ("facebook / instagram / twitter", r"facebook|instagram|twitter", all_vis.lower()),
        ("ratings / reviews counts", r"ratingvalue|reviewcount|5\.0★|★", all_vis),
        ("door repair (gated)", r"door repair", all_vis.lower()),
        ("founded / since 20", r"founded|since 20\d\d", all_vis.lower()),
    ]
    for name, pat, hay in bans:
        n = len(re.findall(pat, hay))
        check(f"banned: {name} = 0", n == 0, f"got {n}")

    # --- schema gates ---
    check("no aggregateRating", '"aggregateRating"' not in all_html)
    check("no geo in schema", '"geo"' not in all_html)
    check("no hasMap", "hasMap" not in all_html)
    check("no priceRange", "priceRange" not in all_html)
    check("no AutomotiveBusiness", "AutomotiveBusiness" not in all_html)
    check("no HowTo", "HowTo" not in all_html)
    check("Locksmith schema present", '"Locksmith"' in all_html)
    blog_posts = [p for p in paths if p.startswith("/blog/") and p != "/blog/"]
    check("14 blog posts", len(blog_posts) == 14, f"got {len(blog_posts)}")
    check("Article schema on all blog posts", all('"Article"' in pages[p] for p in blog_posts))

    # --- shingles: within-site, article body only ---
    def page_body(h):
        m = re.search(r"<article[\s\S]*?</article>", h)
        h = m.group(0) if m else h
        h = re.sub(r'<ul class="trust-strip"[^>]*>[\s\S]*?</ul>', " ", h)
        def strip_link_ul(m):
            block = m.group(0)
            items = re.findall(r"<li[^>]*>(.*?)</li>", block, re.S)
            if items and all(re.search(r"<a\s", it) for it in items):
                return " "
            return block
        h = re.sub(r"<ul[^>]*>[\s\S]*?</ul>", strip_link_ul, h)
        h = re.sub(r'<section>\s*<h2>Related pages</h2>[\s\S]*?</section>', " ", h)
        h = re.sub(r'<div class="cta-row">[\s\S]*?</div>', " ", h)
        def repl_p(m):
            inner = m.group(1)
            no_links = re.sub(r"<a[^>]*>.*?</a>", "", inner, flags=re.S)
            if re.sub(r"[·\s]", "", re.sub(r"<[^>]+>", "", no_links)) == "":
                return " "
            return m.group(0)
        h = re.sub(r"<p>(.*?)</p>", repl_p, h, flags=re.S)
        return visible_text(h)
    own = {p: shingles(page_body(h)) for p, h in pages.items()}
    shared = []
    plist = list(own)
    for i in range(len(plist)):
        for j in range(i+1, len(plist)):
            inter = own[plist[i]] & own[plist[j]]
            inter = {s for s in inter if "07984 547185" not in s}
            if inter:
                shared.append((plist[i], plist[j], sorted(inter)[:2]))
    check("shared 20-word shingles = 0", not shared, f"{len(shared)} pairs; e.g. {shared[:2]}")

    print(f"\nQA: {len(passes)} passed, {len(fails)} failed")
    for f in fails:
        print("FAIL:", f)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
