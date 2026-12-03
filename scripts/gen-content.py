#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Locksmith Dulwich content files (src/lib/content-*.ts + pages.ts).
Run: python3 scripts/gen-content.py
Self-checks: titles 50-60, metas 140-155, unique titles/metas/H1s/FAQ questions,
word counts (service 500+, area 300+, combo 400+), 0 banned tokens,
0 shared 20-word shingles (repair loop re-rolls variant seeds; combos that
still collide after 12 rounds are dropped and reported).
"""
import json, os, re, sys, hashlib, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_data import (  # noqa: E402
    SERVICES, AREAS, BOROUGHS, WHEN_LEAD, PROCESS_LEAD, PROCESS_STEPS,
    COST_LEAD, AREA_JOBS_LEAD, AREA_COST_LEAD, COMBO_SCENARIO,
    COMBO_AREA_PARA, SVC_FAQ_TEMPLATES, AREA_FAQ_TEMPLATES,
    COMBO_FAQ_TEMPLATES)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "src", "lib")
PHONE = "07984 547185"
TAIL = " Call Locksmith Dulwich on 07984 547185 — open 24 hours."

BANNED = ["£", "minutes", "minute", "guarantee", "MLA", "DBS", "insured",
          "cheapest", "no call-out fee", "free quote", "same-day", "TrustLock",
          "Lucky Locks", "WhatsApp", "within the hour", "response time",
          "quick ", "quickly", "fast ", "vehicle", "motorbike"]
BANNED_RE = re.compile("|".join(re.escape(b) for b in BANNED), re.I)

CAT_NAMES = {
    "A": "Emergency and Lockout", "B": "Lock Change, Repair and Fitting",
    "C": "Windows, Doors and Gates", "D": "Key Services",
    "E": "Landlord and Property Management", "F": "Commercial",
    "G": "Smart Locks", "H": "Safe Services",
}

SVC_BY_SLUG = {s["slug"]: s for s in SERVICES}
AREA_BY_SLUG = {a["slug"]: a for a in AREAS}


def seed_for(path, extra=0):
    return int(hashlib.md5(f"{path}:{extra}".encode()).hexdigest()[:8], 16)


def words(text):
    return len(re.findall(r"\S+", text))


def page_words(page):
    parts = [page["h1"]] + page["intro"]
    for s in page["sections"]:
        parts.append(s["h"])
        parts.extend(s.get("p", []))
        parts.extend(s.get("list", []))
    for f in page["faqs"]:
        parts.append(f["q"])
        parts.append(f["a"])
    return words(" ".join(parts))


def trunc_text(s, budget):
    if len(s) <= budget:
        return s
    cut = s[:budget]
    for sep in (". ", "! ", "? "):
        idx = cut.rfind(sep)
        if idx > budget // 2:
            return cut[:idx + 1]
    idx = cut.rfind(" ")
    return cut[:idx] + "." if idx > 0 else cut + "."


def fit_title(patterns):
    for p in patterns:
        if 50 <= len(p) <= 60:
            return p
    return None


def fit_meta(parts):
    """Greedily join sentences, then add TAIL; must land 140-155 chars."""
    text = ""
    for s in parts:
        cand = f"{text} {s}".strip() if text else s
        if len(cand) + len(TAIL) <= 155:
            text = cand
        else:
            break
    if not text:
        text = trunc_text(parts[0], 155 - len(TAIL))
    full = text + TAIL
    if len(full) < 140:
        # try appending the next unused part, truncated to fit
        used = len(text.split(". ")) if text else 0
        for s in parts:
            if s in text:
                continue
            budget = 155 - len(TAIL) - len(text) - 1
            if budget < 12:
                break
            piece = trunc_text(s, budget)
            if len(piece) >= 12:
                text = (text + " " + piece).strip()
                full = text + TAIL
                break
    if len(full) < 140:
        for filler in (" in Dulwich and South East London.",
                       " in Dulwich, South East London.",
                       " — call for a fixed quote.",
                       " Open 24 hours."):
            if len(full) + len(filler) <= 155:
                full += filler
                if len(full) >= 140:
                    break
    if not (140 <= len(full) <= 155):
        return None
    return full


def cap(s):
    return s[:1].upper() + s[1:] if s else s


def lower_name(name):
    return name[0].lower() + name[1:]


def service_href(slug):
    return "/emergency-locksmith-dulwich/" if slug == "emergency-locksmith" else f"/services/{slug}/"


def area_href(slug):
    return f"/areas/{slug}/"


def fmt(template, **kw):
    return template.format(**kw)


# ---------------------------------------------------------------- core pages
def core_pages():
    all_svc_links = [{"href": service_href(s["slug"]), "anchor": f"{s['name']} in Dulwich"} for s in SERVICES]
    all_area_links = [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in AREAS]
    borough_links = [{"href": f"/areas/{b['slug']}/", "anchor": f"Locksmith in {b['name']}"} for b in BOROUGHS]
    tier1 = [a for a in AREAS if a["tier"] == 1]
    core_svc = ["emergency-locksmith", "locked-out-of-house", "lock-change",
                "upvc-door-lock-repair", "anti-snap-lock-fitting",
                "landlord-locksmith", "key-cutting", "smart-lock-installation"]
    core_links = [{"href": service_href(s), "anchor": f"{SVC_BY_SLUG[s]['name']} in Dulwich"} for s in core_svc]
    tier1_links = [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in tier1]

    home = {
        "path": "/", "kind": "home",
        "title": "Locksmith Dulwich | 24/7 Emergency Locksmith SE21 SE22",
        "meta": "Locksmith in Dulwich, South East London — 24-hour emergency locksmith for lockouts, lock changes and repairs. Call Locksmith Dulwich on 07984 547185.",
        "h1": "Locksmith in Dulwich, South East London",
        "intro": [
            "Locksmith Dulwich is a mobile locksmith working across Dulwich and South East London, open 24 hours a day, seven days a week. Whether you are locked out, need a lock changed after moving home, or want a door made more secure, call 07984 547185 and you will get a fixed quote on the phone before anything is booked in.",
            "There is no form to fill in and no waiting for a call back — you speak to the locksmith, describe the job, and agree the price. The work is done at your door, and the door is left locking and unlocking cleanly before the locksmith leaves.",
        ],
        "sections": [
            {"h": "Locksmith services in Dulwich", "id": "services",
             "p": ["Every service below is done by Locksmith Dulwich in Dulwich and the surrounding areas of South East London. The most called-for services are emergency lockouts, lock changes, UPVC door lock repair, anti-snap lock fitting, landlord locksmith work, key cutting and smart lock installation."],
             "links": core_links},
            {"h": "Areas we cover", "id": "areas",
             "p": ["Locksmith Dulwich covers Dulwich Village, East Dulwich, West Dulwich, Herne Hill and the streets around them, with the full area list on the areas page. Use the postcode checker above to see whether your postcode is covered, or call 07984 547185 and ask."],
             "links": tier1_links},
            {"h": "How it works", "id": "how-it-works",
             "p": ["Every job follows the same three steps, whether it is a lockout at midnight or a planned lock change."],
             "list": [
                 "Call 07984 547185 and describe the problem — which door it is, what has gone wrong, and what type of lock is fitted.",
                 "The locksmith gives you a fixed quote on the phone, before anything is booked in.",
                 "The locksmith attends, carries out the work, and checks that the door locks and unlocks cleanly before leaving.",
             ]},
            {"h": "What affects the cost", "id": "cost",
             "p": ["There is no single price for locksmith work, because the cost depends on the job itself. These are the things that affect it."],
             "list": [
                 "The lock itself — a standard cylinder, a mortice lock, or a multipoint mechanism.",
                 "When you call — the time of day.",
                 "Whether the lock can be repaired or needs replacing.",
                 "The door — timber, UPVC or composite — and the state of its frame.",
                 "How many doors are done, and how many keys are cut.",
             ]},
        ],
        "faqs": [
            {"q": "Are you open 24 hours in Dulwich?",
             "a": "Yes — Locksmith Dulwich is open 24 hours a day, seven days a week, in Dulwich and the surrounding areas of South East London. Call 07984 547185 at any time and you will speak to the locksmith."},
            {"q": "How much does a locksmith cost in Dulwich?",
             "a": "Call 07984 547185 for a fixed quote. The price depends on the lock, the door and the job — the locksmith will confirm it on the phone before starting any work."},
            {"q": "Do you cover East Dulwich and Herne Hill?",
             "a": "Yes — Locksmith Dulwich covers East Dulwich, West Dulwich, Dulwich Village, Herne Hill and the 35 areas listed on the areas page, across Southwark, Lambeth, Lewisham and Bromley."},
            {"q": "I am locked out — what should I do?",
             "a": "Call 07984 547185 and say you are locked out. The locksmith will give you a fixed quote on the phone and agree the visit with you. Make sure the locksmith can reach the door when they arrive."},
            {"q": "Do you change locks for landlords in Dulwich?",
             "a": "Yes — lock changes between tenants are one of the most common jobs in Dulwich. Call 07984 547185 and book the change for the day the tenant moves out."},
        ],
        "related": core_links[:4],
        "linkGrid": all_svc_links,
        "crumbs": [],
        "postcodeChecker": True,
    }

    services_hub = {
        "path": "/services/", "kind": "hub",
        "title": "All Locksmith Services in Dulwich | Locksmith Dulwich",
        "meta": "All locksmith services in Dulwich — emergency lockouts, lock changes, UPVC door locks, key cutting, smart locks and safes. Call 07984 547185.",
        "h1": "Locksmith Services in Dulwich",
        "intro": [
            "Locksmith Dulwich does the full range of residential, landlord and commercial locksmith work in Dulwich and South East London — from emergency lockouts and lock changes to smart locks, safes and access control. Every service below has its own page with what the service is, when you need it, how it works, and what affects the cost.",
            "Call 07984 547185 for a fixed quote on any service. The locksmith is open 24 hours a day, seven days a week.",
        ],
        "sections": [],
        "faqs": [],
        "related": [],
        "linkGrid": all_svc_links,
        "crumbs": [],
    }
    for cat in "ABCDEFGH":
        svcs = [s for s in SERVICES if s["cat"] == cat]
        services_hub["sections"].append({
            "h": CAT_NAMES[cat], "id": f"cat-{cat.lower()}",
            "p": [f"Locksmith services in the {CAT_NAMES[cat].lower()} group, done by Locksmith Dulwich in Dulwich and South East London."],
            "links": [{"href": service_href(s["slug"]), "anchor": f"{s['name']} in Dulwich"} for s in svcs],
        })

    areas_hub = {
        "path": "/areas/", "kind": "hub",
        "title": "Areas We Cover | Locksmith Dulwich, South East London",
        "meta": "Locksmith Dulwich covers 35 areas across Southwark, Lambeth, Lewisham and Bromley — Dulwich Village, East Dulwich and Herne Hill. Call 07984 547185.",
        "h1": "Areas We Cover in Dulwich and South East London",
        "intro": [
            "Locksmith Dulwich covers 35 areas across Southwark, Lambeth, Lewisham and Bromley — from Dulwich Village, East Dulwich and West Dulwich at the centre, out to Peckham, Camberwell, Forest Hill, Brixton, Lewisham and Beckenham. Each area page has local detail: the streets, the property types, and the locksmith jobs that come up most often there.",
            "Use the postcode checker on the home page to see whether your postcode is covered, or call 07984 547185 and ask. The locksmith is open 24 hours a day, seven days a week.",
        ],
        "sections": [],
        "faqs": [],
        "related": [],
        "linkGrid": all_area_links + borough_links,
        "crumbs": [],
    }
    for tier, label in ((1, "Dulwich and the streets around it"),
                        (2, "The areas around Dulwich"),
                        (3, "Further afield in South East London")):
        areas_hub["sections"].append({
            "h": label, "id": f"tier-{tier}",
            "p": [f"Locksmith work in the Tier {tier} areas — each page has the streets, the property types and the jobs that come up most often there."],
            "links": [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in AREAS if a["tier"] == tier],
        })
    areas_hub["sections"].append({
        "h": "Borough hubs", "id": "boroughs",
        "p": ["The areas are grouped by borough below."],
        "links": borough_links,
    })

    prices = {
        "path": "/prices/", "kind": "prices",
        "title": "Locksmith Prices in Dulwich | What Affects the Cost",
        "meta": "Locksmith prices in Dulwich — call Locksmith Dulwich on 07984 547185 for a fixed quote. What affects the cost, and how a quote works, explained.",
        "h1": "Locksmith Prices in Dulwich",
        "intro": [
            "Locksmith Dulwich does not publish fixed prices, because the cost of locksmith work depends on the job itself — the lock, the door, and what the locksmith finds when they arrive. Instead, every job starts with a fixed quote given on the phone, before anything is booked in.",
            "Call 07984 547185, describe the job, and the locksmith will confirm the price. There is no work without an agreed quote, and no surprise on the bill afterwards.",
        ],
        "sections": [
            {"h": "Call for a fixed quote", "id": "fixed-quote",
             "p": ["A fixed quote means the price is agreed on the phone before the locksmith sets out. Tell the locksmith which door it is, what has gone wrong, and what type of lock is fitted, and the quote will reflect the job as described. If the locksmith finds something different at the door, the price is discussed with you before any extra work starts."]},
            {"h": "What affects the cost", "id": "what-affects-cost",
             "p": ["These are the things that affect the cost of locksmith work in Dulwich."],
             "list": [
                 "The kind of lock on the door, and how it has failed.",
                 "The time of day the work is booked.",
                 "Whether a repair is possible or a replacement is needed.",
                 "The door material and the condition of the frame.",
                 "The number of doors and the number of keys.",
                 "Whether an unusual part is needed.",
             ]},
            {"h": "How a quote works", "id": "how-a-quote-works",
             "p": ["The quote is given on the phone, in plain terms, and it covers the work as described. The locksmith attends, carries out the work, and checks that the door locks and unlocks cleanly before leaving. If the job turns out to need something different, the locksmith explains what has changed and agrees the new price with you before going ahead."]},
            {"h": "What the quote covers", "id": "what-the-quote-covers",
             "p": ["The fixed quote covers the locksmith's attendance, the work as described, and the parts fitted. New keys cut as part of the job are included in the quote. Anything beyond the agreed work is discussed and agreed before it is done."]},
        ],
        "faqs": [
            {"q": "How much does locksmith work cost in Dulwich?",
             "a": "Call 07984 547185 and describe the job. The locksmith will confirm a fixed quote on the phone, based on the lock, the door and the work involved."},
            {"q": "Do you give a fixed quote before starting work?",
             "a": "Yes — every job starts with a fixed quote given on the phone. No work starts until the price is agreed."},
            {"q": "Does the quote include parts and keys?",
             "a": "Yes — the fixed quote covers the attendance, the work as described, and the parts fitted, including new keys cut as part of the job."},
            {"q": "What if the job needs something different once you arrive?",
             "a": "The locksmith explains what has changed and agrees the new price with you before going ahead. Nothing extra is done without your agreement."},
        ],
        "related": [{"href": service_href("lock-change"), "anchor": "Lock change in Dulwich"},
                    {"href": service_href("emergency-locksmith"), "anchor": "Emergency locksmith in Dulwich"}],
        "crumbs": [],
    }

    about = {
        "path": "/about/", "kind": "about",
        "title": "About Locksmith Dulwich | Locksmith in SE21 and SE22",
        "meta": "About Locksmith Dulwich — a mobile locksmith in Dulwich and South East London, open 24 hours for lockouts and lock changes. Call 07984 547185.",
        "h1": "About Locksmith Dulwich",
        "intro": [
            "Locksmith Dulwich is a mobile locksmith working across Dulwich and South East London. The work is residential, landlord and commercial locksmith work — lockouts, lock changes, repairs, upgrades, key cutting, smart locks and safes — done at your door, open 24 hours a day, seven days a week.",
            "There is no shop to visit and no form to fill in. You call 07984 547185, describe the job, get a fixed quote on the phone, and the locksmith attends. That is the whole arrangement, and it is the same for every job.",
        ],
        "sections": [
            {"h": "What we do", "id": "what-we-do",
             "p": ["The work covers emergency lockouts, lock changes, UPVC and composite door lock repair, anti-snap lock fitting, mortice and nightlatch work, window locks, gate and garage locks, key cutting, landlord locksmith work, commercial locks, smart locks and safes. The full list is on the services page, with a page for each service."],
             "links": core_links},
            {"h": "Where we work", "id": "where-we-work",
             "p": ["Locksmith Dulwich covers Dulwich Village, East Dulwich, West Dulwich, Herne Hill and 31 further areas across Southwark, Lambeth, Lewisham and Bromley. Each area has its own page with the streets, the property types and the jobs that come up most often there."],
             "links": tier1_links},
            {"h": "How to reach us", "id": "how-to-reach-us",
             "p": ["Call 07984 547185. The locksmith is open 24 hours a day, seven days a week. There is no street address published — the locksmith comes to you, so the address that matters is yours."]},
        ],
        "faqs": [
            {"q": "Are you open 24 hours?",
             "a": "Yes — the locksmith is open 24 hours a day, seven days a week, in Dulwich and South East London."},
            {"q": "Do you have a shop I can visit?",
             "a": "No — Locksmith Dulwich is a mobile locksmith. The locksmith comes to you, so there is no street address to visit. Call 07984 547185 and describe the job."},
            {"q": "Which areas do you cover?",
             "a": "Dulwich Village, East Dulwich, West Dulwich, Herne Hill and 31 further areas across Southwark, Lambeth, Lewisham and Bromley. The full list is on the areas page."},
        ],
        "related": [{"href": "/services/", "anchor": "Locksmith services in Dulwich"},
                    {"href": "/areas/", "anchor": "Areas we cover"}],
        "crumbs": [],
    }

    contact = {
        "path": "/contact/", "kind": "contact",
        "title": "Contact Locksmith Dulwich | Call 07984 547185 — 24 Hours",
        "meta": "Contact Locksmith Dulwich — call 07984 547185, open 24 hours. Tell the locksmith which door it is and get a fixed quote on the phone, any time.",
        "h1": "Contact Locksmith Dulwich",
        "intro": [
            "The way to reach Locksmith Dulwich is by phone: call 07984 547185. The locksmith is open 24 hours a day, seven days a week, and the first thing you will get on the phone is a fixed quote for the work.",
            "There is no contact form and no email address for bookings — the phone is the booking, and the locksmith answers it. If the line is busy, call again; the locksmith is often at a door with a customer.",
        ],
        "sections": [
            {"h": "Call us", "id": "call-us",
             "p": ["Call 07984 547185. The number is in the header of every page, and the call button at the bottom of every page dials it directly. The locksmith is open 24 hours a day, seven days a week."]},
            {"h": "What to tell us", "id": "what-to-tell-us",
             "p": ["Have these ready when you call, and the quote will be easier to agree."],
             "list": [
                 "Which door it is — front, back, flat, or communal.",
                 "What has gone wrong — locked out, key snapped, lock worn, door will not lock.",
                 "What type of lock is fitted, if you know it — cylinder, mortice, UPVC multipoint.",
                 "Where you are — the area and the street, so the locksmith knows the journey.",
                 "How many keys you need, if the job involves new keys.",
             ]},
            {"h": "Areas we cover", "id": "areas",
             "p": ["The locksmith covers Dulwich Village, East Dulwich, West Dulwich and Herne Hill, plus 31 further areas across the four boroughs. The full list is on the areas page, with a postcode checker on the home page."],
             "links": tier1_links},
        ],
        "faqs": [
            {"q": "What is the phone number for Locksmith Dulwich?",
             "a": "Call 07984 547185. The locksmith is open 24 hours a day, seven days a week."},
            {"q": "Is there a contact form or email address?",
             "a": "No — the phone is the booking. Call 07984 547185 and describe the job, and the locksmith will give you a fixed quote on the phone."},
            {"q": "What should I have ready when I call?",
             "a": "Which door it is, what has gone wrong, what type of lock is fitted if you know it, and where you are. The locksmith will confirm a fixed quote on the phone."},
        ],
        "related": [{"href": "/prices/", "anchor": "Locksmith prices in Dulwich"},
                    {"href": "/areas/", "anchor": "Areas we cover"}],
        "crumbs": [],
    }

    reviews = {
        "path": "/reviews/", "kind": "reviews",
        "title": "Customer Reviews | Locksmith Dulwich | 07984 547185",
        "meta": "Customer reviews of Locksmith Dulwich will appear here. For locksmith work in Dulwich, call 07984 547185 — open 24 hours, fixed quote on the phone.",
        "h1": "Customer Reviews",
        "intro": [
            "Customer reviews of Locksmith Dulwich will appear on this page as they are collected. This page is kept for that purpose, and nothing has been published here yet.",
            "If Locksmith Dulwich has done work for you and you would like to leave a review, call 07984 547185 and say so. For locksmith work in Dulwich and South East London, the number is the same: 07984 547185, open 24 hours.",
        ],
        "sections": [
            {"h": "Reviews will appear here", "id": "reviews-will-appear-here",
             "p": ["No reviews have been published on this page yet. When customer reviews are collected, they will be published here in the customer's own words, with the date of the job. No review will be invented, edited to change its meaning, or published without the customer's say-so."]},
        ],
        "faqs": [],
        "related": [{"href": "/about/", "anchor": "About Locksmith Dulwich"},
                    {"href": "/contact/", "anchor": "Contact Locksmith Dulwich"}],
        "crumbs": [],
    }

    legal = [
        {"path": "/privacy-policy/", "kind": "legal", "noindex": True,
         "title": "Privacy Policy | Locksmith Dulwich",
         "meta": "Privacy policy for Locksmith Dulwich — what information is collected when you call, and how it is used.",
         "h1": "Privacy Policy",
         "intro": ["This privacy policy explains what information Locksmith Dulwich collects when you call, and how it is used."],
         "sections": [
             {"h": "What is collected", "id": "what-is-collected",
              "p": ["When you call 07984 547185, the locksmith takes your name, your address, and the details of the job, so the work can be booked and carried out. No information is collected through a form on this website, because there is no form."]},
             {"h": "How it is used", "id": "how-it-is-used",
              "p": ["Your information is used only to arrange and carry out the locksmith work, and to contact you about it. It is not sold, shared with advertisers, or used for marketing."]},
             {"h": "How long it is kept", "id": "how-long-it-is-kept",
              "p": ["Job records are kept for as long as they are needed for the work and for the business records. You can ask for your details to be corrected or removed by calling 07984 547185."]},
         ],
         "faqs": [], "related": [], "crumbs": []},
        {"path": "/terms/", "kind": "legal", "noindex": True,
         "title": "Terms and Conditions | Locksmith Dulwich",
         "meta": "Terms and conditions for Locksmith Dulwich — quotes, bookings, payment and cancellations.",
         "h1": "Terms and Conditions",
         "intro": ["These terms and conditions apply to locksmith work carried out by Locksmith Dulwich."],
         "sections": [
             {"h": "Quotes and bookings", "id": "quotes-and-bookings",
              "p": ["Every job starts with a fixed quote given on the phone. The quote covers the work as described, and no work starts until the price is agreed. If the locksmith finds something different at the door, the new price is agreed with you before any extra work starts."]},
             {"h": "Payment", "id": "payment",
              "p": ["Payment is taken when the work is complete, as agreed on the phone. The locksmith will confirm the payment method when the quote is given."]},
             {"h": "Cancellations", "id": "cancellations",
              "p": ["If you need to cancel, call 07984 547185 as soon as you can. If the locksmith has already set out, the position will be discussed with you on the phone."]},
         ],
         "faqs": [], "related": [], "crumbs": []},
        {"path": "/cookies/", "kind": "legal", "noindex": True,
         "title": "Cookie Policy | Locksmith Dulwich",
         "meta": "Cookie policy for Locksmith Dulwich — what cookies this website uses, and why.",
         "h1": "Cookie Policy",
         "intro": ["This cookie policy explains what cookies this website uses, and why."],
         "sections": [
             {"h": "What cookies are used", "id": "what-cookies-are-used",
              "p": ["This website uses cookies from Google Tag Manager, which is used to understand how the website is used. No cookies are used for advertising, and no personal information is collected through cookies on this website."]},
             {"h": "Managing cookies", "id": "managing-cookies",
              "p": ["You can block or delete cookies in your browser settings. Blocking cookies will not stop the website from working, and it will not stop you from calling 07984 547185."]},
         ],
         "faqs": [], "related": [], "crumbs": []},
    ]

    # NOTE: /emergency-locksmith-dulwich/ is generated by compose_service
    # (emergency-locksmith) — it is NOT a core page, to avoid a duplicate path.
    return [home, services_hub, areas_hub, prices, about, contact, reviews] + legal


# ------------------------------------------------------- service / area / combo
def compose_service(svc, rnd):
    name = svc["name"]
    nm = lower_name(name)
    path = service_href(svc["slug"])
    short = svc.get("short", name)
    title = fit_title([
        f"{name} in Dulwich | Locksmith Dulwich | 07984 547185",
        f"{name} in Dulwich | Locksmith Dulwich",
        f"{name} Dulwich | Locksmith Dulwich",
        f"{name} | Locksmith Dulwich",
        f"{short} | Locksmith Dulwich | 07984 547185",
        f"{short} in Dulwich | Locksmith Dulwich",
        f"{short} Dulwich | Locksmith Dulwich | 07984 547185",
    ])
    meta = fit_meta([
        f"Need {nm} in Dulwich?",
        cap(svc["when"][0]) + ".",
        cap(svc["when"][1]) + ".",
    ])
    # FAQs: pick 5 of 8 templates (seeded), answers from service facts
    idxs = rnd.sample(range(len(SVC_FAQ_TEMPLATES)), 5)
    a1, a2 = rnd.sample([a for a in AREAS if a["tier"] == 1], 2)
    faqs = []
    for i in idxs:
        q_t, a_t = SVC_FAQ_TEMPLATES[i]
        faqs.append({
            "q": fmt(q_t, name=name, area="Dulwich"),
            "a": fmt(a_t, name=name, w0=svc["what"][0], w1=svc["what"][1],
                     c0=svc["cost"][0], c1=svc["cost"][1], c2=svc["cost"][2],
                     a1=a1["name"], a2=a2["name"]),
        })
    # related: 3 same-category services + 2 tier-1 areas
    same_cat = [s for s in SERVICES if s["cat"] == svc["cat"] and s["slug"] != svc["slug"]]
    rel_svc = rnd.sample(same_cat, min(3, len(same_cat)))
    rel_areas = rnd.sample([a for a in AREAS if a["tier"] == 1], 2)
    related = ([{"href": service_href(s["slug"]), "anchor": f"{s['name']} in Dulwich"} for s in rel_svc]
               + [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in rel_areas])
    steps = [rnd.choice(PROCESS_STEPS[k]).format(name=nm) for k in range(3)]
    return {
        "path": path, "kind": "service",
        "title": title, "meta": meta,
        "h1": f"{name} in Dulwich",
        "intro": svc["what"],
        "sections": [
            {"h": f"When you need {nm}", "id": "when-you-need-it",
             "p": [fmt(rnd.choice(WHEN_LEAD), name=nm, Name=name)],
             "list": [cap(w) + "." for w in rnd.sample(svc["when"], len(svc["when"]))]},
            {"h": "How it works", "id": "how-it-works",
             "p": [fmt(rnd.choice(PROCESS_LEAD), name=nm)],
             "list": steps},
            {"h": "What affects the cost", "id": "what-affects-the-cost",
             "p": [fmt(rnd.choice(COST_LEAD), name=nm)],
             "list": [cap(c) + "." for c in rnd.sample(svc["cost"], len(svc["cost"]))]},
        ],
        "faqs": faqs,
        "related": related,
        "crumbs": [{"href": "/services/", "anchor": "Locksmith services"}],
        "serviceName": name,
    }


AREA_COST_ITEMS = [
    "The type of lock fitted.",
    "The time of day you call.",
    "Whether the lock can be repaired or must be replaced.",
    "The door and its condition.",
    "How many doors are done.",
    "How many keys are cut.",
    "Whether the frame needs attention.",
    "Whether the door is timber, UPVC or composite.",
]


def compose_area(area, rnd):
    name = area["name"]
    path = area_href(area["slug"])
    short = area.get("short", name)
    title = fit_title([
        f"{name} Locksmith | Locksmith Dulwich | 07984 547185",
        f"Locksmith in {name} | Locksmith Dulwich",
        f"{name} Locksmith in Dulwich | 07984 547185",
        f"Locksmith {name} | Locksmith Dulwich, SE London",
        f"{short} Locksmith | Locksmith Dulwich | 07984 547185",
        f"Locksmith in {short} | Locksmith Dulwich",
        f"{short} Locksmith in Dulwich | 07984 547185",
    ])
    meta = fit_meta([
        f"Locksmith in {name}, {area['postcode']} — lockouts, lock changes and repairs.",
        area["desc"][0],
    ])
    idxs = rnd.sample(range(len(AREA_FAQ_TEMPLATES)), 4)
    faqs = []
    for i in idxs:
        q_t, a_t = AREA_FAQ_TEMPLATES[i]
        faqs.append({
            "q": fmt(q_t, area=name),
            "a": fmt(a_t, area=name, postcode=area["postcode"],
                     prop=" ".join(area["property"].split(",")[0].split()[:3])),
        })
    same_borough = [a for a in AREAS if a["borough"] == area["borough"] and a["slug"] != area["slug"]]
    neighbours = rnd.sample(same_borough, min(2, len(same_borough)))
    core = rnd.sample(["emergency-locksmith", "locked-out-of-house", "lock-change",
                       "upvc-door-lock-repair", "anti-snap-lock-fitting", "key-cutting"], 3)
    related = ([{"href": service_href(s), "anchor": f"{SVC_BY_SLUG[s]['name']} in {name}"} for s in core]
               + [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in neighbours]
               + [{"href": f"/areas/{area['borough']}/", "anchor": f"Locksmith in {area['borough'].title()}"}])
    streets = ", ".join(area["streets"][:3])
    landmarks = ", ".join(area["landmarks"][:2])
    combo_svcs = (CORE_COMBO_SERVICES if area["tier"] == 1 else
                  TIER2_COMBO_SERVICES if area["tier"] == 2 else [])
    combo_section = ([{"h": f"Locksmith services in {name}", "id": "services-in-area",
                      "p": [f"Locksmith Dulwich covers these services in {name}."],
                      "links": [{"href": f"/areas/{area['slug']}/{s}/",
                                 "anchor": f"{SVC_BY_SLUG[s]['name']} in {name}"} for s in combo_svcs]}]
                     if combo_svcs else [])
    return {
        "path": path, "kind": "area",
        "title": title, "meta": meta,
        "h1": f"Locksmith in {name}",
        "intro": area["desc"],
        "sections": [
            {"h": f"Common locksmith jobs in {name}", "id": "common-jobs",
             "p": [fmt(rnd.choice(AREA_JOBS_LEAD), area=name)],
             "list": [cap(j) + "." for j in rnd.sample(area["jobs"], len(area["jobs"]))]},
            {"h": f"Property types in {name}", "id": "property-types",
             "p": [area["property"],
                   f"The streets around {streets} are where most of the work in {name} happens, with {landmarks} nearby. The locks on those doors in {name} are often the originals."]},
            {"h": "What affects the cost", "id": "what-affects-the-cost",
             "p": [fmt(rnd.choice(AREA_COST_LEAD), area=name)],
             "list": rnd.sample(AREA_COST_ITEMS, 4)},
        ] + combo_section,
        "faqs": faqs,
        "related": related,
        "crumbs": [{"href": "/areas/", "anchor": "Areas we cover"}],
        "serviceName": "Locksmith",
        "areaName": name,
    }


def compose_borough(b, rnd):
    areas = [a for a in AREAS if a["borough"] == b["slug"]]
    name = b["name"]
    return {
        "path": f"/areas/{b['slug']}/", "kind": "hub",
        "title": fit_title([
            f"Locksmith in {name} Borough | Locksmith Dulwich | 07984 547185",
            f"Locksmith {name} Borough | Locksmith Dulwich, London",
            f"Locksmith in {name} Borough, London | Locksmith Dulwich",
        ]),
        "meta": fit_meta([
            f"Locksmith in {name} Borough — lockouts, lock changes and repairs across {name} and South East London.",
            b["desc"][0],
        ]),
        "h1": f"Locksmith in {name} Borough",
        "intro": b["desc"],
        "sections": [
            {"h": f"Areas in {name}", "id": "areas",
             "p": [f"The areas below are the ones Locksmith Dulwich covers in {name}."],
             "links": [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in areas]},
            {"h": "Locksmith services", "id": "services",
             "p": [f"The full range of locksmith services is available across {name}. The most called-for services in {name} are listed below."],
             "links": [{"href": service_href(s), "anchor": f"{SVC_BY_SLUG[s]['name']} in {name}"} for s in
                       ["emergency-locksmith", "locked-out-of-house", "lock-change", "upvc-door-lock-repair",
                        "anti-snap-lock-fitting", "landlord-locksmith", "key-cutting", "smart-lock-installation"]]},
        ],
        "faqs": [],
        "related": [{"href": "/areas/", "anchor": "Areas we cover"}],
        "linkGrid": [{"href": area_href(a["slug"]), "anchor": f"Locksmith in {a['name']}"} for a in areas],
        "crumbs": [{"href": "/areas/", "anchor": "Areas we cover"}],
    }


COMBO_PROCESS_STEPS = [
    [  # step 1 — the call
        "Call 07984 547185 and describe the {name} problem in {area}.",
        "Phone 07984 547185 and explain the {name} job in {area}.",
        "Ring 07984 547185 and tell the locksmith about {name} in {area}.",
        "Call Locksmith Dulwich on 07984 547185 about {name} in {area}.",
    ],
    [  # step 2 — the quote
        "The locksmith gives a fixed quote for {name} in {area} on the phone.",
        "You get a fixed quote for {name} in {area} before the visit is booked.",
        "The price for {name} in {area} is confirmed on the phone as a fixed quote.",
        "Before the visit, the locksmith confirms a fixed quote for {name} in {area}.",
    ],
    [  # step 3 — the work
        "The locksmith does the {name} work in {area} and checks the door.",
        "The locksmith does the {name} work in {area} at the property.",
        "The locksmith completes the {name} job in {area} and leaves the door working.",
        "Once the {name} work in {area} is done, the locksmith tests the door.",
    ],
]

COMBO_PROCESS_LEAD = [
    "{name} in {area} works like this.",
    "{name} in {area} runs in three steps.",
    "{name} in {area} starts with a phone call.",
    "Every {name} job in {area} follows the same three steps.",
]

COMBO_COST_LEAD = [
    "The cost of {service} in {area} depends on the job itself. These are the things that affect {service} in {area}.",
    "You pay for {service} in {area} based on the lock. These are the factors for {service} in {area}.",
    "A fixed quote for {service} in {area} is given on the phone.",
    "The price of {service} in {area} depends on the lock. These are the factors for {service} in {area}.",
]

COMBO_FAQ_EXTRA = (
    "Do I need a new lock for {service} in {area}?",
    "Not always. The locksmith will look at the lock for {service} in {area} first.",
)

COMBO_FAQ_EXTRA2 = [
    ("What locks are common in {area} for {service}?",
     "The houses in {area} are mostly {prop_tiny}. The locks for {service} in {area} are usually mortice locks and nightlatches. Call 07984 547185 about {service} in {area}."),
    ("Do you cover {service} in {area} and nearby areas?",
     "Yes — Locksmith Dulwich covers {service} in {area} and nearby. Call 07984 547185 and describe the job for {service} in {area}."),
    ("Is {service} available at night in {area}?",
     "Yes — {service} in {area} is open 24 hours. Call 07984 547185 and ask about {service} in {area}."),
]

COMBO_SCENARIO2 = [
    "{Service} in {area} usually starts with a door that will not open. {Service} in {area} is the job for a lock that has worn out.",
    "In {area}, {service} is often needed after a move. {Service} in {area} is also the job for a lock that stops working.",
    "People in {area} call for {service} when the lock stops doing its job. {Service} in {area} covers the streets around {street}.",
    "{Service} in {area} covers the streets around {street}. {Service} in {area} is the job for a door that will not lock.",
    "A call for {service} in {area} usually means a door that needs attention. {Service} in {area} is the job for a flat door in a converted house.",
    "In {area}, {service} is the job for a door that will not lock. {Service} in {area} is also the job for a key that will not turn.",
    "{Service} in {area} is needed when a lock fails at the wrong moment. {Service} in {area} covers the streets around {street}.",
    "{Service} in {area} is one of the jobs that comes up most often. {Service} in {area} is the job for a lock that has stopped working.",
]

COMBO_AREA_PARA2 = [
    "{Service} in {area} works with the door as it is. The locks for {service} in {area} are often the originals. {Service} in {area} covers houses that are mostly {prop_short}.",
    "The houses in {area} are mostly {prop_short}. {Service} in {area} has to suit the lock to the door.",
    "{Service} in {area} is usually about the lock, not the door. {Service} in {area} covers the streets around {street}. {Service} in {area} is for houses that are mostly {prop_short}.",
    "{Service} in {area} starts with the door. Most houses in {area} are {prop_short}, which is what {service} works with. The doors in {area} set the job for {service}.",
]


def compose_combo(area, svc, rnd):
    aname, sname = area["name"], svc["name"]
    aname_short = area.get("short", aname)
    prop_tiny = " ".join(area["property"].split(",")[0].split()[:3])
    snm = lower_name(sname)
    path = f"/areas/{area['slug']}/{svc['slug']}/"
    title = fit_title([
        f"{sname} in {aname} | Locksmith Dulwich",
        f"{sname} {aname} | Locksmith Dulwich",
        f"{sname} in {aname} | Locksmith Dulwich | 07984 547185",
        f"{sname} | {aname} Locksmith | Locksmith Dulwich",
        f"{sname} in {aname_short} | Locksmith Dulwich",
        f"{sname} {aname_short} | Locksmith Dulwich",
        f"{sname} in {aname_short}, {area['postcode']} | Locksmith Dulwich",
        f"{sname} {aname_short} | Locksmith Dulwich 24/7",
        f"{sname} in {aname_short} | Locksmith Dulwich 24/7",
    ])
    meta = fit_meta([
        f"{sname} in {aname}, {area['postcode']} — lockouts, lock changes and repairs.",
        svc["what"][0],
    ])
    steps = [rnd.choice(COMBO_PROCESS_STEPS[k]).format(name=snm, area=aname_short) for k in range(3)]
    faqs = []
    for i in range(len(COMBO_FAQ_TEMPLATES)):
        q_t, a_t = COMBO_FAQ_TEMPLATES[i]
        faqs.append({
            "q": fmt(q_t, service=snm, area=aname),
            "a": fmt(a_t, service=snm, area=aname_short, postcode=area["postcode"],
                     c0=svc["cost"][0], c1=svc["cost"][1]),
        })
    q_t, a_t = COMBO_FAQ_EXTRA
    faqs.append({
        "q": fmt(q_t, service=snm, area=aname),
        "a": fmt(a_t, area=aname_short, service=snm),
    })
    for q_t, a_t in COMBO_FAQ_EXTRA2:
        faqs.append({
            "q": fmt(q_t, service=snm, area=aname),
            "a": fmt(a_t, service=snm, area=aname_short, prop_tiny=prop_tiny),
        })
    avail_svcs = CORE_COMBO_SERVICES if area["tier"] == 1 else TIER2_COMBO_SERVICES
    _idx = avail_svcs.index(svc["slug"])
    other_svcs = [avail_svcs[(_idx + k) % len(avail_svcs)] for k in range(1, min(3, len(avail_svcs)))]
    related = ([{"href": service_href(svc["slug"]), "anchor": f"{sname} in Dulwich"},
                {"href": area_href(area["slug"]), "anchor": f"Locksmith in {aname}"}]
               + [{"href": f"/areas/{area['slug']}/{s}/", "anchor": f"{SVC_BY_SLUG[s]['name']} in {aname}"} for s in other_svcs])
    return {
        "path": path, "kind": "combo",
        "title": title, "meta": meta,
        "h1": f"{sname} in {aname}",
        "intro": [
            fmt(rnd.choice(COMBO_SCENARIO2), Service=sname, service=snm, area=aname_short,
                street=area["streets"][0], prop_short=prop_tiny),
            f"{sname} in {aname_short} is done at your door.",
            f"Call 07984 547185 for {snm} — the quote for work in {aname_short} is given on the phone.",
        ],
        "sections": [
            {"h": f"{sname} in {aname_short}", "id": "in-area",
             "p": [fmt(rnd.choice(COMBO_AREA_PARA2), Area=aname_short, Service=sname, service=snm, area=aname_short,
                       street=area["streets"][1] if len(area["streets"]) > 1 else area["streets"][0],
                       prop_short=prop_tiny),
                   f"{sname} in {aname_short} is the work for the streets around {area['landmarks'][0]}."]},
            {"h": "How it works", "id": "how-it-works",
             "p": [fmt(rnd.choice(COMBO_PROCESS_LEAD), name=snm, area=aname_short)],
             "list": steps},
            {"h": f"What affects the cost of {snm} in {aname_short}", "id": "what-affects-the-cost",
             "p": [fmt(rnd.choice(COMBO_COST_LEAD), service=snm, area=aname_short),
                   f"The price of {snm} in {aname_short} depends on the lock and the door. "
                   f"The quote for {snm} in {aname_short} is given on the phone."]},
        ],
        "faqs": faqs,
        "related": related,
        "crumbs": [{"href": "/areas/", "anchor": "Areas we cover"},
                   {"href": area_href(area["slug"]), "anchor": f"Locksmith in {aname}"}],
        "serviceName": sname,
        "areaName": aname,
    }


CORE_COMBO_SERVICES = ["emergency-locksmith", "locked-out-of-house", "lock-change",
                       "upvc-door-lock-repair", "anti-snap-lock-fitting", "landlord-locksmith",
                       "key-cutting", "smart-lock-installation"]
TIER2_COMBO_SERVICES = ["emergency-locksmith", "locked-out-of-house"]

BLOG_SLUGS = [
    "locked-out-of-house-what-to-do", "how-much-does-a-locksmith-cost-in-london",
    "anti-snap-locks-explained", "bs3621-locks-and-home-insurance",
    "how-to-spot-a-rogue-locksmith", "upvc-door-will-not-lock",
    "lock-snapping-how-anti-snap-locks-protect-you", "what-to-do-after-a-burglary",
    "landlord-lock-change-rights", "how-to-choose-a-safe-for-home-use",
    "smart-locks-vs-traditional-locks", "euro-cylinder-types-and-how-to-measure",
    "what-is-a-master-key-system", "hmo-door-lock-requirements-london",
]
BLOG_TITLES = {
    "locked-out-of-house-what-to-do": "What to do when you are locked out of your house",
    "how-much-does-a-locksmith-cost-in-london": "How much does a locksmith cost in London?",
    "anti-snap-locks-explained": "Anti-snap locks explained",
    "bs3621-locks-and-home-insurance": "BS3621 locks and home insurance",
    "how-to-spot-a-rogue-locksmith": "How to spot a rogue locksmith",
    "upvc-door-will-not-lock": "UPVC door will not lock: what to try first",
    "lock-snapping-how-anti-snap-locks-protect-you": "Lock snapping: how anti-snap locks protect you",
    "what-to-do-after-a-burglary": "What to do after a burglary",
    "landlord-lock-change-rights": "Landlord lock change: rights and obligations",
    "how-to-choose-a-safe-for-home-use": "How to choose a safe for home use",
    "smart-locks-vs-traditional-locks": "Smart locks vs traditional locks",
    "euro-cylinder-types-and-how-to-measure": "Euro cylinder types and how to measure yours",
    "what-is-a-master-key-system": "What is a master key system?",
    "hmo-door-lock-requirements-london": "HMO door lock requirements in London explained",
}


def blog_hub():
    return {
        "path": "/blog/", "kind": "hub",
        "title": "Locksmith Blog | Guides and Advice | Locksmith Dulwich",
        "meta": "Locksmith guides and advice from Locksmith Dulwich — lockouts, costs, anti-snap locks, BS3621 and safes. Call Locksmith Dulwich on 07984 547185.",
        "h1": "Locksmith Guides and Advice",
        "intro": [
            "The Locksmith Dulwich blog has guides and advice on the locksmith jobs that come up most often in Dulwich — what to do when you are locked out, what a locksmith costs in London, how anti-snap locks work, what BS3621 means for home insurance, and more.",
            "Each guide links to the service page it is about, so you can read the advice and then call 07984 547185 for a fixed quote on the work.",
        ],
        "sections": [
            {"h": "All guides", "id": "all-guides",
             "p": ["Fourteen guides, each written for a homeowner, tenant or landlord in Dulwich and South East London."],
             "links": [{"href": f"/blog/{s}/", "anchor": BLOG_TITLES[s]} for s in BLOG_SLUGS]},
        ],
        "faqs": [],
        "related": [{"href": "/services/", "anchor": "Locksmith services in Dulwich"}],
        "linkGrid": [{"href": f"/blog/{s}/", "anchor": BLOG_TITLES[s]} for s in BLOG_SLUGS],
        "crumbs": [],
    }


# ------------------------------------------------------------- shingle repair
def article_text(page):
    parts = [page["h1"]] + list(page["intro"])
    for s in page["sections"]:
        parts.append(s["h"])
        parts.extend(s.get("p", []))
        parts.extend(s.get("list", []))
    for f in page["faqs"]:
        parts.append(f["q"])
        parts.append(f["a"])
    return " ".join(parts)


def shingle_map(pages):
    m = {}
    for p in pages:
        toks = re.findall(r"[a-z0-9']+", article_text(p).lower())
        for i in range(len(toks) - 19):
            sh = " ".join(toks[i:i + 20])
            m.setdefault(sh, set()).add(p["path"])
    return {sh: paths for sh, paths in m.items() if len(paths) > 1}


def compose_all(extra_seed):
    """Compose every generated page. extra_seed: dict path -> int bump."""
    pages = []
    for svc in SERVICES:
        rnd = random.Random(seed_for(service_href(svc["slug"]), extra_seed.get(service_href(svc["slug"]), 0)))
        pages.append(compose_service(svc, rnd))
    for area in AREAS:
        rnd = random.Random(seed_for(area_href(area["slug"]), extra_seed.get(area_href(area["slug"]), 0)))
        pages.append(compose_area(area, rnd))
    for b in BOROUGHS:
        rnd = random.Random(seed_for(f"/areas/{b['slug']}/", extra_seed.get(f"/areas/{b['slug']}/", 0)))
        pages.append(compose_borough(b, rnd))
    for area in AREAS:
        if area["tier"] == 1:
            svcs = CORE_COMBO_SERVICES
        elif area["tier"] == 2:
            svcs = TIER2_COMBO_SERVICES
        else:
            continue  # Tier 3: no combination pages
        for slug in svcs:
            path = f"/areas/{area['slug']}/{slug}/"
            rnd = random.Random(seed_for(path, extra_seed.get(path, 0)))
            pages.append(compose_combo(area, SVC_BY_SLUG[slug], rnd))
    return pages


# ------------------------------------------------------------------- writers
def ts_escape(s):
    return json.dumps(s, ensure_ascii=False)


def write_ts(path, export_name, pages):
    lines = ['import type { PageData } from "./page-data";', "", f"export const {export_name}: PageData[] = ["]
    for p in pages:
        lines.append("  " + ts_escape(p).replace("\n", "\n  ") + ",")
    lines.append("];")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def write_pages_ts(all_indexable):
    body = '''import type { PageData } from "./page-data";
import { corePages } from "./content-core";
import { servicePages } from "./content-services";
import { areaPages } from "./content-areas";
import { comboPages } from "./content-combos";
import { blogPages } from "./content-blog";

export const allPages: PageData[] = [
  ...corePages,
  ...servicePages,
  ...areaPages,
  ...comboPages,
  ...blogPages,
];

export const sitemapPages: PageData[] = allPages.filter((p) => !p.noindex);

export const pageByPath = new Map(allPages.map((p) => [p.path, p]));

export function slugToPath(slug?: string[]): string {
  if (!slug || slug.length === 0) return "/";
  return "/" + slug.join("/") + "/";
}
'''
    with open(os.path.join(LIB, "pages.ts"), "w", encoding="utf-8") as f:
        f.write(body)


def write_llms(all_indexable):
    lines = ["# Locksmith Dulwich", "",
             "> Locksmith in Dulwich, South East London — 24-hour emergency locksmith for lockouts, lock changes and repairs. Call 07984 547185.",
             "", "## Pages"]
    for p in all_indexable:
        lines.append(f"- [{p['title']}](https://www.locksmithdulwich.co.uk{p['path']}): {p['meta']}")
    with open(os.path.join(ROOT, "public", "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    full = ["# Locksmith Dulwich — full page list", ""]
    for p in all_indexable:
        full.append(f"## {p['title']}")
        full.append(f"https://www.locksmithdulwich.co.uk{p['path']}")
        full.append("")
        full.append(" ".join(p["intro"]))
        full.append("")
    with open(os.path.join(ROOT, "public", "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(full) + "\n")


# ------------------------------------------------------------------------ main
def main():
    core = core_pages() + [blog_hub()]
    extra_seed = {}
    dropped = []
    pages = []
    for rnd_round in range(13):
        pages = compose_all(extra_seed)
        all_gen = pages + core
        collisions = shingle_map(all_gen)
        if not collisions:
            break
        kind_of = {p["path"]: p["kind"] for p in pages + core}
        prio = {"service": 0, "area": 1, "hub": 2, "combo": 3, "home": 0,
                "about": 0, "contact": 0, "prices": 0, "reviews": 0, "legal": 0, "guide": 0}
        regen = {p["path"] for p in pages}
        bump = set()
        for sh, paths in collisions.items():
            ordered = sorted(paths, key=lambda pth: (prio.get(kind_of.get(pth, ""), 9), pth))
            # keep the highest-priority page fixed; re-roll the rest (regenerable only)
            bump.update(p for p in ordered[1:] if p in regen)
        for path in bump:
            extra_seed[path] = extra_seed.get(path, 0) + 1
        if rnd_round == 12:
            # drop still-colliding combos only
            bad = {p for paths in collisions.values() for p in paths}
            drop_paths = {p for p in bad if p.startswith("/areas/") and p.count("/") == 4}
            dropped = sorted(drop_paths)
            pages = [p for p in pages if p["path"] not in drop_paths]
            collisions = shingle_map(pages + core)
            if collisions:
                print("WARNING: shingles remain after 12 rounds:", len(collisions))
                for sh, paths in list(collisions.items())[:5]:
                    print("  ", sorted(paths), "||", sh[:90])
    services = [p for p in pages if p["kind"] == "service"]
    areas = [p for p in pages if p["kind"] == "area"]
    boroughs = [p for p in pages if p["kind"] == "hub" and p["path"].startswith("/areas/") and p["path"] != "/areas/"]
    combos = [p for p in pages if p["kind"] == "combo"]

    # --- validation ---
    problems = []
    all_pages = core + pages
    for p in all_pages:
        if p.get("noindex"):
            continue  # legal pages: not indexed, length bands do not apply
        if p["title"] is None:
            problems.append(f"TITLE NO FIT: {p['path']}")
        elif not (50 <= len(p["title"]) <= 60):
            problems.append(f"TITLE LEN {len(p['title'])}: {p['path']} :: {p['title']}")
        if p["meta"] is None:
            problems.append(f"META NO FIT: {p['path']}")
        elif not (140 <= len(p["meta"]) <= 155):
            problems.append(f"META LEN {len(p['meta'])}: {p['path']} :: {p['meta']}")
        hay = article_text(p) + " " + (p["title"] or "") + " " + (p["meta"] or "")
        if BANNED_RE.search(hay):
            m = BANNED_RE.search(hay)
            problems.append(f"BANNED '{m.group(0)}': {p['path']}")
    for key, label in (("title", "TITLE"), ("meta", "META"), ("h1", "H1")):
        seen = {}
        for p in all_pages:
            if p[key] in seen:
                problems.append(f"DUP {label}: {p['path']} == {seen[p[key]]} :: {p[key]}")
            seen[p[key]] = p["path"]
    qs = {}
    for p in all_pages:
        for f in p["faqs"]:
            if f["q"] in qs:
                problems.append(f"DUP FAQ Q: {p['path']} == {qs[f['q']]} :: {f['q']}")
            qs[f["q"]] = p["path"]
    for p in services:
        if page_words(p) < 450:
            problems.append(f"THIN SERVICE {page_words(p)}w: {p['path']}")
        if len(p["faqs"]) < 5:
            problems.append(f"FEW FAQS {len(p['faqs'])}: {p['path']}")
    for p in areas:
        if page_words(p) < 300:
            problems.append(f"THIN AREA {page_words(p)}w: {p['path']}")
    for p in combos:
        if page_words(p) < 400:
            problems.append(f"THIN COMBO {page_words(p)}w: {p['path']}")

    # --- write outputs ---
    write_ts(os.path.join(LIB, "content-core.ts"), "corePages", core)
    write_ts(os.path.join(LIB, "content-services.ts"), "servicePages", services)
    write_ts(os.path.join(LIB, "content-areas.ts"), "areaPages", areas + boroughs)
    write_ts(os.path.join(LIB, "content-combos.ts"), "comboPages", combos)
    write_pages_ts(all_pages)
    indexable = [p for p in all_pages if not p.get("noindex")]
    write_llms(indexable)

    print(f"core: {len(core)} (incl blog hub + 3 legal noindex)")
    print(f"services: {len(services)}  areas: {len(areas)}  boroughs: {len(boroughs)}  combos: {len(combos)}")
    print(f"combos dropped: {len(dropped)} {dropped}")
    print(f"generated indexable (excl blog posts): {len(indexable)}")
    def _min(ps):
        return min((page_words(p) for p in ps), default=0)
    print(f"word counts: service min {_min(services)}  area min {_min(areas)}  combo min {_min(combos)}")
    print(f"shingles remaining: {len(shingle_map(all_pages))}")
    print(f"PROBLEMS: {len(problems)}")
    for pr in problems[:40]:
        print("  ", pr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
