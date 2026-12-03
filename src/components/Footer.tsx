import Link from "next/link";
import { SITE } from "@/lib/site";
import { FOOTER_SERVICES, FOOTER_AREAS } from "@/lib/nav";

const COMPANY = [
  { href: "/about/", anchor: "About Locksmith Dulwich" },
  { href: "/contact/", anchor: "Contact Locksmith Dulwich" },
  { href: "/reviews/", anchor: "Reviews of Locksmith Dulwich" },
  { href: "/prices/", anchor: "What affects locksmith prices" },
  { href: "/blog/", anchor: "Locksmith guides" },
  { href: "/privacy-policy/", anchor: "Privacy Policy" },
  { href: "/terms/", anchor: "Terms and Conditions" },
  { href: "/cookies/", anchor: "Cookie Policy" },
];

export function Footer() {
  return (
    <footer className="border-t border-slate-200 bg-[#0b2138] text-slate-200">
      <div className="mx-auto grid max-w-6xl gap-8 px-4 py-10 sm:grid-cols-2 sm:px-6 lg:grid-cols-4">
        <div>
          <h2 className="text-base font-bold text-white">Services</h2>
          <ul className="mt-3 space-y-1">
            <li>
              <Link href="/services/" className="inline-block min-h-[44px] py-2 text-[15px] text-amber-300 hover:underline">
                All locksmith services
              </Link>
            </li>
            {FOOTER_SERVICES.map((it) => (
              <li key={it.href}>
                <Link href={it.href} className="inline-block min-h-[44px] py-2 text-[15px] hover:underline">
                  {it.anchor}
                </Link>
              </li>
            ))}
          </ul>
        </div>
        <div>
          <h2 className="text-base font-bold text-white">Areas</h2>
          <ul className="mt-3 space-y-1">
            <li>
              <Link href="/areas/" className="inline-block min-h-[44px] py-2 text-[15px] text-amber-300 hover:underline">
                Areas we cover
              </Link>
            </li>
            {FOOTER_AREAS.map((it) => (
              <li key={it.href}>
                <Link href={it.href} className="inline-block min-h-[44px] py-2 text-[15px] hover:underline">
                  {it.anchor}
                </Link>
              </li>
            ))}
          </ul>
        </div>
        <div>
          <h2 className="text-base font-bold text-white">Company</h2>
          <ul className="mt-3 space-y-1">
            <li>
              <Link href="/" className="inline-block min-h-[44px] py-2 text-[15px] hover:underline">
                Home
              </Link>
            </li>
            {COMPANY.map((it) => (
              <li key={it.href}>
                <Link href={it.href} className="inline-block min-h-[44px] py-2 text-[15px] hover:underline">
                  {it.anchor}
                </Link>
              </li>
            ))}
            <li>
              <a href="/llms.txt" className="inline-block min-h-[44px] py-2 text-[15px] hover:underline">
                For AI assistants: llms.txt
              </a>
            </li>
          </ul>
        </div>
        <div>
          <h2 className="text-base font-bold text-white">Locksmith Dulwich</h2>
          <p className="mt-3 text-[15px] leading-relaxed">
            Mobile locksmith — Dulwich, South East London
            <br />
            Phone:{" "}
            <a href={SITE.phoneHref} data-cta-location="footer" className="font-bold text-white hover:underline">
              07984 547185
            </a>
            <br />
            Open 24 hours
            <br />
            No street address is published — the locksmith comes to you.
          </p>
        </div>
      </div>
      <div className="border-t border-slate-700">
        <div className="mx-auto max-w-6xl px-4 py-6 text-sm sm:px-6">
          <p>© 2026 Locksmith Dulwich. Locksmith in Dulwich, South East London.</p>
          <p className="mt-2">{SITE.tagline}</p>
        </div>
      </div>
    </footer>
  );
}
