export const SITE = {
  name: "Locksmith Dulwich",
  domain: "https://www.locksmithdulwich.co.uk",
  phoneDisplay: "07984 547185",
  phoneHref: "tel:+447984547185",
  phoneIntl: "+447984547185",
  // No email published: call-only CTA. No street address is published:
  // Locksmith Dulwich is a mobile, service-area locksmith. The locksmith
  // comes to you. Do NOT add an address, email, prices, reviews, ratings,
  // accreditations, response times or a "no call-out fee" claim — all gated
  // until the owner confirms them (see HANDOVER.md).
  hours: "Open 24 hours",
  tagline:
    "Locksmith in Dulwich, South East London — emergency lockouts, lock changes and repairs. Call 07984 547185, open 24 hours.",
  summary:
    "Locksmith Dulwich is a 24-hour emergency locksmith for homes, landlords and businesses in Dulwich and South East London. Locked out, lock change, UPVC door lock repair, anti-snap locks, key cutting and smart lock installation. Call 07984 547185.",
  areaLong: "Dulwich, South East London",
} as const;

// GSC verification meta owner-supplied 2026-12-03 (also in layout.tsx
// metadata.verification). Verification file:
// public/googleb7d79ba7b0fa42b4.html — same filename as Lucky Locks /
// Autos Craft (owner's paste; if GSC rejects the file method, the meta tag
// is authoritative). GTM container GTM-TDQPMJ5D owner-supplied 2026-12-03,
// installed manually in layout.tsx <head> (one tag per page — no second
// tag, no GA4 ID, no other container). Do NOT invent or hardcode any other
// GTM/GA4 ID.
export const GSC_META: string | null = "I2Cu6V3Fe6AWXli2QSQW2HsZVbUC7C6YVs2pRMcn8wE";
export const GTM_ID: string | null = "GTM-TDQPMJ5D";
