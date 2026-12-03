import type { Metadata } from "next";
import Link from "next/link";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Page Not Found | Locksmith Dulwich | 07984 547185",
  description:
    "This page does not exist. Locksmith Dulwich is a 24-hour emergency locksmith in Dulwich, South East London — call 07984 547185.",
};

export default function NotFound() {
  return (
    <article className="prose-article">
      <h1>Wrong turn — this page is not here</h1>
      <p className="lead">
        The link you followed leads nowhere on this site. If you have a lock or key problem, do not waste time hunting — get straight through to us.
      </p>
      <div className="cta-row">
        <a href={SITE.phoneHref} data-cta-location="404" className="cta-call">
          Call {SITE.phoneDisplay}
        </a>
      </div>
      <p>
        <Link href="/">Back to the home page</Link>
      </p>
    </article>
  );
}
