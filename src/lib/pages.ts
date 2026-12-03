import type { PageData } from "./page-data";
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
