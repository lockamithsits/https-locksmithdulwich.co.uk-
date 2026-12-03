import type { PageData } from "./page-data";
import { SITE } from "./site";
import { SERVICES, AREAS } from "./nav";

const LOCKSMITH_ID = `${SITE.domain}/#locksmith`;

export function locksmithNode() {
  return {
    "@context": "https://schema.org",
    "@type": "Locksmith",
    "@id": LOCKSMITH_ID,
    name: "Locksmith Dulwich",
    url: `${SITE.domain}/`,
    image: `${SITE.domain}/og-image.png`,
    telephone: SITE.phoneIntl,
    description: SITE.summary,
    openingHoursSpecification: {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
      opens: "00:00",
      closes: "23:59",
    },
    areaServed: [
      { "@type": "City", name: "London" },
      ...AREAS.map((a) => ({ "@type": "Place", name: `${a.name}, London ${a.districts}` })),
      { "@type": "AdministrativeArea", name: "London Borough of Southwark" },
      { "@type": "AdministrativeArea", name: "London Borough of Lambeth" },
      { "@type": "AdministrativeArea", name: "London Borough of Lewisham" },
      { "@type": "AdministrativeArea", name: "London Borough of Bromley" },
    ],
    // No aggregateRating: no reviews are on file for this brand.
    // No sameAs: no GBP/social URLs have been supplied.
    hasOfferCatalog: {
      "@type": "OfferCatalog",
      name: "Locksmith services",
      itemListElement: SERVICES.map((s) => ({
        "@type": "Offer",
        itemOffered: { "@type": "Service", name: `${s.name} Dulwich` },
      })),
    },
  };
}

export function faqNode(page: PageData) {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: page.faqs.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
}

export function breadcrumbNode(page: PageData) {
  const items = [
    { "@type": "ListItem", position: 1, name: "Home", item: `${SITE.domain}/` },
    ...page.crumbs.map((c, i) => ({
      "@type": "ListItem",
      position: i + 2,
      name: c.anchor,
      item: `${SITE.domain}${c.href}`,
    })),
  ];
  return { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: items };
}

export function serviceNode(page: PageData) {
  return {
    "@context": "https://schema.org",
    "@type": "Service",
    name: page.serviceName ?? page.areaName ?? page.h1,
    description: page.intro[0],
    areaServed: {
      "@type": "City",
      name: page.areaName
        ? `${page.areaName}, Dulwich, South East London`
        : "Dulwich, South East London",
    },
    provider: { "@id": LOCKSMITH_ID },
  };
}

export function articleNode(page: PageData) {
  return {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: page.h1,
    description: page.meta,
    url: `${SITE.domain}${page.path}`,
    author: { "@type": "Organization", name: "Locksmith Dulwich", url: `${SITE.domain}/` },
    publisher: { "@type": "Organization", name: "Locksmith Dulwich", url: `${SITE.domain}/` },
    datePublished: "2026-12-03",
    dateModified: "2026-12-03",
    mainEntityOfPage: `${SITE.domain}${page.path}`,
  };
}

export function webPageNode(page: PageData, type: string, extra?: Record<string, unknown>) {
  return {
    "@context": "https://schema.org",
    "@type": type,
    name: page.h1,
    url: `${SITE.domain}${page.path}`,
    description: page.meta,
    ...(extra ?? {}),
  };
}
