import type { LinkItem } from "./page-data";

export type ServiceEntry = {
  slug: string;
  name: string;
  /** Full page href (emergency maps to /emergency-locksmith-dulwich/). */
  href: string;
  menu: string;
  footer: string;
  home: string;
  hub: string;
};

function svc(slug: string, name: string, menu?: string): ServiceEntry {
  return {
    slug,
    name,
    href: `/services/${slug}/`,
    menu: menu ?? name,
    footer: name.charAt(0).toLowerCase() + name.slice(1),
    home: `${name} in Dulwich`,
    hub: name,
  };
}

// 58 services (playbook Part 4, categories A–H). Non-automotive only.
export const SERVICES: ServiceEntry[] = [
  { ...svc("emergency-locksmith", "Emergency Locksmith"), href: "/emergency-locksmith-dulwich/" },
  svc("locked-out-of-house", "Locked Out of House", "Locked Out of House"),
  svc("locked-out-of-flat", "Locked Out of Flat / Communal Door", "Locked Out of Flat"),
  svc("broken-key-extraction", "Broken Key Extraction"),
  svc("lost-keys-replacement", "Lost Keys Replacement"),
  svc("burglary-repair-board-up", "Burglary Repair and Board-Up", "Burglary Repair"),
  svc("lock-snapping-repair", "Lock Snapping and Forced Entry Repair", "Lock Snapping Repair"),
  svc("door-unlocking", "Door Unlocking and Lock Picking", "Door Unlocking"),
  svc("lock-change", "Lock Change"),
  svc("front-door-lock-change", "Front Door Lock Change"),
  svc("back-door-lock-change", "Back Door Lock Change"),
  svc("upvc-door-lock-repair", "UPVC Door Lock Repair", "UPVC Door Lock Repair"),
  svc("composite-door-lock-repair", "Composite Door Lock Repair"),
  svc("euro-cylinder-replacement", "Euro Cylinder Replacement"),
  svc("anti-snap-lock-fitting", "Anti-Snap Lock Fitting"),
  svc("bs3621-insurance-approved-locks", "BS3621 Insurance-Approved Locks", "BS3621 Locks"),
  svc("mortice-lock-fitting-and-repair", "Mortice Lock Fitting and Repair", "Mortice Locks"),
  svc("nightlatch-and-yale-lock-fitting", "Nightlatch and Yale Lock Fitting", "Nightlatch & Yale Locks"),
  svc("deadlock-fitting", "Deadlock Fitting"),
  svc("rim-lock-fitting", "Rim Lock Fitting"),
  svc("high-security-locks", "High-Security Locks"),
  svc("door-handle-and-lock-case-repair", "Door Handle and Lock Case Repair", "Door Handle & Lock Case Repair"),
  svc("letterbox-and-door-chain-fitting", "Letterbox and Door Chain Fitting", "Letterbox & Door Chain Fitting"),
  svc("door-security-upgrades", "Door Security Upgrades"),
  svc("home-security-survey", "Home Security Survey"),
  svc("window-lock-repair-and-fitting", "Window Lock Repair and Fitting", "Window Lock Repair"),
  svc("patio-and-sliding-door-locks", "Patio and Sliding Door Locks", "Patio & Sliding Door Locks"),
  svc("french-and-bifold-door-locks", "French and Bifold Door Locks", "French & Bifold Door Locks"),
  svc("gate-locks", "Gate Locks"),
  svc("garage-and-shed-locks", "Garage and Shed Locks"),
  svc("padlocks-and-security-bolts", "Padlocks and Security Bolts"),
  svc("key-cutting", "Key Cutting"),
  svc("key-replacement-from-code-or-lock", "Key Replacement From Code or Lock", "Key Replacement From Code"),
  svc("restricted-and-security-key-cutting", "Restricted and Security Key Cutting", "Restricted Key Cutting"),
  svc("master-key-systems", "Master Key Systems"),
  svc("key-safes-and-lockboxes", "Key Safes and Lockboxes"),
  svc("landlord-locksmith", "Landlord Locksmith"),
  svc("tenant-change-lock-change", "Tenant-Change Lock Change"),
  svc("hmo-locks-and-thumb-turns", "HMO Locks and Thumb-Turns", "HMO Locks"),
  svc("letting-agent-locksmith-contracts", "Letting Agent Locksmith Contracts", "Letting Agent Contracts"),
  svc("fire-door-and-flat-entrance-door-locks", "Fire Door and Flat Entrance Door Locks", "Fire Door & Flat Entrance Locks"),
  svc("void-property-security", "Void Property Security"),
  svc("commercial-locksmith", "Commercial Locksmith"),
  svc("shop-and-retail-locks", "Shop and Retail Locks"),
  svc("office-lock-change", "Office Lock Change"),
  svc("roller-shutter-locks", "Roller Shutter Locks"),
  svc("panic-bars-and-fire-exit-hardware", "Panic Bars and Fire Exit Hardware", "Panic Bars & Fire Exit Hardware"),
  svc("door-closers", "Door Closers"),
  svc("access-control-and-keypad-entry", "Access Control and Keypad Entry", "Access Control & Keypad Entry"),
  svc("school-and-community-building-locks", "School and Community Building Locks", "School & Community Building Locks"),
  svc("smart-lock-installation", "Smart Lock Installation"),
  svc("keypad-and-digital-door-locks", "Keypad and Digital Door Locks", "Keypad & Digital Door Locks"),
  svc("keyless-entry", "Keyless Entry Systems", "Keyless Entry"),
  svc("smart-lock-repair", "Smart Lock Repair and Troubleshooting", "Smart Lock Repair"),
  svc("safe-opening", "Safe Opening"),
  svc("safe-supply-and-fitting", "Safe Supply and Fitting"),
  svc("safe-lock-repair-and-key-replacement", "Safe Lock Repair and Key Replacement", "Safe Lock Repair"),
  svc("cabinet-lock-opening", "Cabinet and Filing Cabinet Lock Opening", "Cabinet Lock Opening"),
];

export type AreaEntry = {
  slug: string;
  name: string;
  district: string;
  districts: string;
  tier: 1 | 2 | 3;
  borough: string;
};

function area(slug: string, name: string, districts: string, tier: 1 | 2 | 3, borough: string): AreaEntry {
  return { slug, name, district: districts.split(",")[0].trim(), districts, tier, borough };
}

// 35 areas (playbook Part 5, Tiers 1–3).
export const AREAS: AreaEntry[] = [
  area("dulwich-village", "Dulwich Village", "SE21", 1, "Southwark"),
  area("east-dulwich", "East Dulwich", "SE22", 1, "Southwark"),
  area("west-dulwich", "West Dulwich", "SE21", 1, "Southwark"),
  area("dulwich-common-and-dulwich-wood", "Dulwich Common and Dulwich Wood", "SE21", 1, "Southwark"),
  area("herne-hill", "Herne Hill", "SE24", 1, "Lambeth"),
  area("sydenham-hill", "Sydenham Hill", "SE21, SE26", 1, "Southwark"),
  area("champion-hill", "Champion Hill", "SE5", 1, "Southwark"),
  area("denmark-hill", "Denmark Hill", "SE5", 1, "Southwark"),
  area("honor-oak", "Honor Oak", "SE23", 1, "Lewisham"),
  area("peckham-rye", "Peckham Rye", "SE15, SE22", 1, "Southwark"),
  area("goose-green-and-lordship-lane", "Goose Green and Lordship Lane", "SE22", 1, "Southwark"),
  area("camberwell", "Camberwell", "SE5", 2, "Southwark"),
  area("peckham", "Peckham", "SE15", 2, "Southwark"),
  area("nunhead", "Nunhead", "SE15", 2, "Southwark"),
  area("forest-hill", "Forest Hill", "SE23", 2, "Lewisham"),
  area("sydenham", "Sydenham", "SE26", 2, "Lewisham"),
  area("tulse-hill", "Tulse Hill", "SW2", 2, "Lambeth"),
  area("west-norwood", "West Norwood", "SE27", 2, "Lambeth"),
  area("gipsy-hill", "Gipsy Hill", "SE19", 2, "Lambeth"),
  area("upper-norwood-and-crystal-palace", "Upper Norwood and Crystal Palace", "SE19", 2, "Lambeth"),
  area("brixton", "Brixton", "SW2, SW9", 2, "Lambeth"),
  area("brockley", "Brockley", "SE4", 2, "Lewisham"),
  area("streatham", "Streatham", "SW16", 2, "Lambeth"),
  area("new-cross", "New Cross", "SE14", 3, "Lewisham"),
  area("lewisham-se13", "Lewisham", "SE13", 3, "Lewisham"),
  area("catford", "Catford", "SE6", 3, "Lewisham"),
  area("penge-and-anerley", "Penge and Anerley", "SE20", 3, "Bromley"),
  area("walworth-and-elephant-and-castle", "Walworth and Elephant and Castle", "SE17", 3, "Southwark"),
  area("kennington-and-oval", "Kennington and Oval", "SE11", 3, "Lambeth"),
  area("bermondsey", "Bermondsey", "SE1, SE16", 3, "Southwark"),
  area("london-bridge-and-borough", "London Bridge and Borough", "SE1", 3, "Southwark"),
  area("clapham", "Clapham", "SW4", 3, "Lambeth"),
  area("balham", "Balham", "SW12", 3, "Wandsworth"),
  area("blackheath", "Blackheath", "SE3", 3, "Greenwich"),
  area("beckenham", "Beckenham", "BR3", 3, "Bromley"),
];

export const BOROUGHS = ["southwark", "lambeth", "lewisham", "bromley"] as const;

/** 8 core services used for Tier 1 combination pages. */
export const COMBO_SERVICES = [
  "emergency-locksmith",
  "locked-out-of-house",
  "lock-change",
  "upvc-door-lock-repair",
  "anti-snap-lock-fitting",
  "landlord-locksmith",
  "key-cutting",
  "smart-lock-installation",
] as const;

/** 2 services used for Tier 2 combination pages. */
export const COMBO_SERVICES_TIER2 = ["emergency-locksmith", "locked-out-of-house"] as const;

export const serviceHref = (slug: string) =>
  slug === "emergency-locksmith" ? "/emergency-locksmith-dulwich/" : `/services/${slug}/`;
export const areaHref = (slug: string) => `/areas/${slug}/`;
export const comboHref = (area: string, service: string) => `/areas/${area}/${service}/`;

const MENU_SERVICE_SLUGS = [
  "emergency-locksmith",
  "locked-out-of-house",
  "lock-change",
  "upvc-door-lock-repair",
  "anti-snap-lock-fitting",
  "bs3621-insurance-approved-locks",
  "key-cutting",
  "landlord-locksmith",
  "smart-lock-installation",
  "burglary-repair-board-up",
  "commercial-locksmith",
  "safe-opening",
];

export const MENU_SERVICES: LinkItem[] = MENU_SERVICE_SLUGS.map((slug) => {
  const s = SERVICES.find((x) => x.slug === slug)!;
  return { href: s.href, anchor: s.menu };
});
export const FOOTER_SERVICES: LinkItem[] = MENU_SERVICE_SLUGS.map((slug) => {
  const s = SERVICES.find((x) => x.slug === slug)!;
  return { href: s.href, anchor: s.footer };
});
export const HOME_SERVICES: LinkItem[] = [
  "emergency-locksmith",
  "locked-out-of-house",
  "lock-change",
  "upvc-door-lock-repair",
  "anti-snap-lock-fitting",
  "key-cutting",
  "landlord-locksmith",
  "smart-lock-installation",
].map((slug) => {
  const s = SERVICES.find((x) => x.slug === slug)!;
  return { href: s.href, anchor: s.home };
});
export const HUB_SERVICES: LinkItem[] = SERVICES.map((s) => ({ href: s.href, anchor: s.hub }));
export const MENU_AREAS: LinkItem[] = AREAS.filter((a) => a.tier === 1).map((a) => ({
  href: areaHref(a.slug),
  anchor: a.name,
}));
export const FOOTER_AREAS: LinkItem[] = AREAS.filter((a) => a.tier <= 2).map((a) => ({
  href: areaHref(a.slug),
  anchor: `Locksmith in ${a.name}`,
}));
export const HOME_AREAS: LinkItem[] = AREAS.filter((a) => a.tier <= 2).map((a) => ({
  href: areaHref(a.slug),
  anchor: `Locksmith in ${a.name}`,
}));
export const HUB_AREAS: LinkItem[] = AREAS.map((a) => ({
  href: areaHref(a.slug),
  anchor: `${a.name} locksmith`,
}));
