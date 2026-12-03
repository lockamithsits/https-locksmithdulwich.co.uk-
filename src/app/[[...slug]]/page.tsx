import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { allPages, pageByPath, slugToPath } from "@/lib/pages";
import { SITE } from "@/lib/site";
import { PageShell } from "@/components/PageShell";

export const dynamic = "force-static";

export function generateStaticParams() {
  return allPages.map((p) => ({
    slug: p.path === "/" ? [] : p.path.replace(/^\/|\/$/g, "").split("/"),
  }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug?: string[] }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const page = pageByPath.get(slugToPath(slug));
  if (!page) return {};
  const meta: Metadata = {
    title: page.title,
    description: page.meta,
    alternates: { canonical: `${SITE.domain}${page.path}` },
  };
  if (page.noindex) meta.robots = { index: false, follow: true };
  return {
    ...meta,
    openGraph: {
      title: page.title,
      description: page.meta,
      url: `${SITE.domain}${page.path}`,
      siteName: SITE.name,
      type: "website",
      images: [
        {
          url: "/og-image.png",
          width: 1200,
          height: 630,
          alt: "Locksmith Dulwich — Locksmith in Dulwich, South East London. Call 07984 547185.",
        },
      ],
    },
  };
}

export default async function Page({ params }: { params: Promise<{ slug?: string[] }> }) {
  const { slug } = await params;
  const page = pageByPath.get(slugToPath(slug));
  if (!page) notFound();
  return <PageShell page={page} />;
}
