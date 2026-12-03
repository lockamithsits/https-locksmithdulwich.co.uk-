#!/usr/bin/env python3
"""Generate public/llms.txt + public/llms-full.txt for Locksmith Dulwich.
Reads out/sitemap.xml for the authoritative indexable URL list and
out/**/*.html for page titles + FAQs (byte-matched to visible text).
Service/area lists are parsed from src/lib/content-services.ts and
src/lib/content-areas.ts so they always match the built site.
Run: python3 scripts/gen-llms.py  (then rebuild so public/ lands in out/).
"""
import os
import re
import sys
import unicodedata
from html import unescape

SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/workspace/locksmith-dulwich")
OUT = os.path.join(SITE, "out")
PUB = os.path.join(SITE, "public")
LIB = os.path.join(SITE, "src", "lib")
BASE = "https://www.locksmithdulwich.co.uk"

FACTS = """# Locksmith Dulwich

> Locksmith Dulwich is a locksmith serving Dulwich and South East London. A 24-hour emergency locksmith for lockouts, lock changes and repairs. Call 07984 547185.

- Business name: Locksmith Dulwich
- Website: https://www.locksmithdulwich.co.uk/
- Phone: 07984 547185
- Hours: Open 24 hours, 7 days a week
- Contact: Call only — no WhatsApp, no contact form. Call 07984 547185.
- Service area: Dulwich (SE21, SE22) and South East London — Southwark, Lambeth, Lewisham and Bromley
- Address model: Mobile, service-area locksmith — the locksmith comes to you. No street address is published and there is no shop to visit.
- Main service: locksmith Dulwich

## Services

"""

NOT_CLAIM = """
## What we do not claim

- No prices are published. Call 07984 547185 for a fixed quote on the phone.
- No arrival times are published. Call 07984 547185 and we will tell you.
- No call-out fee is stated. No free quote or free call-out is offered.
- We do not offer car locksmith work, car key replacement, or car lockouts.
- No street address is published. The locksmith comes to you.
- If a child or pet is locked in, call 999 first, then call 07984 547185.
- No guarantee, warranty, insurance, DBS or accreditation claim is made in this file.
- No reviews or ratings are published. Customer reviews will appear on the reviews page when available.
"""

def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", unescape(s))).strip()

def page_file(path):
    return os.path.join(OUT, "index.html") if path == "/" else os.path.join(OUT, path.strip("/"), "index.html")

def main():
    sm = open(os.path.join(OUT, "sitemap.xml")).read()
    sm_urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    paths = [u[len(BASE):] for u in sm_urls]
    assert all(p.startswith("/") for p in paths), "sitemap has non-Dulwich URLs"

    # Titles + FAQs from the built export
    titles, faqs = {}, []
    for path in paths:
        html = open(page_file(path), encoding="utf-8").read()
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        titles[path] = norm(m.group(1)) if m else path
        for q, a in re.findall(r'<details class="faq-item"><summary>(.*?)</summary>\s*<p>(.*?)</p>', html, re.S):
            faqs.append((path, norm(q), norm(a)))
    print(f"pages: {len(paths)}, faqs: {len(faqs)}, sitemap urls: {len(sm_urls)}")
    assert len(set(q for _, q, _ in faqs)) == len(faqs), "faq questions not unique"

    # Services: names from content-services.ts (+ emergency, the core page)
    svc_src = open(os.path.join(LIB, "content-services.ts"), encoding="utf-8").read()
    svc_names = re.findall(r'"serviceName": "([^"]+)"', svc_src)
    services = ["Emergency locksmith — locked out or lock broken, call 07984 547185. Open 24 hours."]
    services += [f"{n} — call 07984 547185." for n in svc_names if n != "Emergency Locksmith"]
    # Areas: names + postcodes from content-areas.ts
    area_src = open(os.path.join(LIB, "content-areas.ts"), encoding="utf-8").read()
    area_names = re.findall(r'"areaName": "([^"]+)"', area_src)
    area_pcs = re.findall(r'"meta": "Locksmith in [^,]+, ([A-Z0-9/]+) —', area_src)
    areas = [f"{n}, London {pc}" if pc else n for n, pc in zip(area_names, area_pcs)]
    print(f"services: {len(services)}, areas: {len(areas)}")

    llms = FACTS
    llms += "".join(f"- {s}\n" for s in services)
    llms += "\n## Areas served\n\n"
    llms += "".join(f"- {a}\n" for a in areas)
    llms += NOT_CLAIM
    llms += "\n## Pages\n\n"
    for p in paths:
        llms += f"- {titles[p]}: {BASE}{p}\n"
    llms += f"\n## Optional\n\n- Full facts and FAQs: {BASE}/llms-full.txt\n"

    full = llms.replace(
        f"## Optional\n\n- Full facts and FAQs: {BASE}/llms-full.txt\n",
        "",
    )
    full += "\n## Frequently asked questions\n\n"
    for path, q, a in faqs:
        full += f"### {q}\n\n{a}\n\n"
    full += f"## Optional\n\n- Short facts: {BASE}/llms.txt\n"

    open(os.path.join(PUB, "llms.txt"), "w").write(llms)
    open(os.path.join(PUB, "llms-full.txt"), "w").write(full)
    print("wrote public/llms.txt + public/llms-full.txt")

if __name__ == "__main__":
    main()
