import type { MetadataRoute } from "next";
import { SITE } from "@/lib/site";
import { sitemapPages } from "@/lib/pages";
import { AREAS } from "@/lib/nav";

export const dynamic = "force-static";

const LASTMOD = "2026-12-03";

const TIER = new Map(AREAS.map((a) => [a.slug, a.tier]));

function priority(path: string): number {
  if (path === "/") return 1.0;
  if (path === "/emergency-locksmith-dulwich/") return 0.9;
  if (path === "/services/" || path === "/areas/") return 0.9;
  if (path.startsWith("/services/")) return 0.8;
  if (path.startsWith("/blog/")) return 0.5;
  if (path.startsWith("/areas/")) {
    const parts = path.split("/").filter(Boolean);
    if (parts.length === 3) return 0.7; // combination page
    if (parts.length === 2) {
      const tier = TIER.get(parts[1]);
      if (tier === 1) return 0.8;
      return 0.6; // Tier 2 / Tier 3 area, or borough hub
    }
  }
  if (path === "/reviews/") return 0.6;
  return 0.7;
}

export default function sitemap(): MetadataRoute.Sitemap {
  return sitemapPages.map((p) => ({
    url: `${SITE.domain}${p.path}`,
    lastModified: LASTMOD,
    changeFrequency: p.path === "/" ? ("weekly" as const) : ("monthly" as const),
    priority: priority(p.path),
  }));
}
