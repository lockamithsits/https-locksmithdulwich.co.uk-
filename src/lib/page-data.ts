export type Faq = { q: string; a: string };
export type LinkItem = { href: string; anchor: string };
export type Section = {
  h: string;
  p: string[];
  list?: string[];
  id?: string;
  links?: LinkItem[];
};

export type PageKind =
  | "home"
  | "service"
  | "area"
  | "combo"
  | "hub"
  | "about"
  | "contact"
  | "faq"
  | "prices"
  | "reviews"
  | "guide"
  | "legal";

export type PageData = {
  path: string;
  title: string;
  meta: string;
  h1: string;
  kind: PageKind;
  intro: string[];
  sections: Section[];
  faqs: Faq[];
  /** Contextual in-body links shown as a "Related" line. */
  related: LinkItem[];
  /** Links grid (services grid on home, service list on hubs). */
  linkGrid?: LinkItem[];
  /** Review indices (into REVIEWS) shown as a teaser. */
  reviewTeaser?: number[];
  /** Show the town-level Peckham map embed. */
  map?: boolean;
  /** Service name for the Service schema node. */
  serviceName?: string;
  /** Optional supporting photo shown after the intro (stock or real job photo). */
  image?: { src: string; alt: string; width: number; height: number };
  /** Area name for the Service schema node on area pages. */
  areaName?: string;
  /** Show the client-side postcode checker (home page only). */
  postcodeChecker?: boolean;
  /** Breadcrumb trail (label, href) after Home. */
  crumbs: LinkItem[];
  /** Exclude from indexing (legal pages) — page.tsx sets robots noindex. */
  noindex?: boolean;
};
