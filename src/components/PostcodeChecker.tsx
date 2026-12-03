"use client";

import { useState } from "react";
import Link from "next/link";
import { SITE } from "@/lib/site";

// Outward postcode district -> area page. Client-side only, static-safe.
const COVERED: Record<string, { href: string; name: string }> = {
  SE21: { href: "/areas/dulwich-village/", name: "Dulwich Village" },
  SE22: { href: "/areas/east-dulwich/", name: "East Dulwich" },
  SE24: { href: "/areas/herne-hill/", name: "Herne Hill" },
  SE5: { href: "/areas/camberwell/", name: "Camberwell" },
  SE15: { href: "/areas/peckham/", name: "Peckham" },
  SE23: { href: "/areas/honor-oak/", name: "Honor Oak" },
  SE26: { href: "/areas/sydenham/", name: "Sydenham" },
  SW2: { href: "/areas/tulse-hill/", name: "Tulse Hill" },
  SE27: { href: "/areas/west-norwood/", name: "West Norwood" },
  SE19: { href: "/areas/gipsy-hill/", name: "Gipsy Hill" },
  SE4: { href: "/areas/brockley/", name: "Brockley" },
  SW16: { href: "/areas/streatham/", name: "Streatham" },
  SE14: { href: "/areas/new-cross/", name: "New Cross" },
  SE13: { href: "/areas/lewisham-se13/", name: "Lewisham" },
  SE6: { href: "/areas/catford/", name: "Catford" },
  SE20: { href: "/areas/penge-and-anerley/", name: "Penge and Anerley" },
  SE17: { href: "/areas/walworth-and-elephant-and-castle/", name: "Walworth and Elephant and Castle" },
  SE11: { href: "/areas/kennington-and-oval/", name: "Kennington and Oval" },
  SE16: { href: "/areas/bermondsey/", name: "Bermondsey" },
  SE1: { href: "/areas/london-bridge-and-borough/", name: "London Bridge and Borough" },
  SW4: { href: "/areas/clapham/", name: "Clapham" },
  SW12: { href: "/areas/balham/", name: "Balham" },
  SE3: { href: "/areas/blackheath/", name: "Blackheath" },
  BR3: { href: "/areas/beckenham/", name: "Beckenham" },
};

export function PostcodeChecker() {
  const [value, setValue] = useState("");
  const [result, setResult] = useState<"none" | "yes" | "no">("none");
  const [hit, setHit] = useState<{ href: string; name: string } | null>(null);

  function check() {
    const district = value.trim().toUpperCase().replace(/\s+/g, "").replace(/^(SE|SW|BR)(\d+).*/, "$1$2");
    const found = COVERED[district];
    if (found) {
      setHit(found);
      setResult("yes");
    } else {
      setHit(null);
      setResult("no");
    }
  }

  return (
    <section aria-label="Check your area" className="mt-6 rounded-xl border border-slate-200 bg-white p-4 sm:p-5">
      <h2 className="!mt-0">Do we cover your area?</h2>
      <p>Enter your postcode — SE21, SE22, SE24 and the surrounding South East London districts are covered.</p>
      <div className="mt-3 flex flex-wrap gap-2">
        <label className="sr-only" htmlFor="postcode-check">
          Your postcode
        </label>
        <input
          id="postcode-check"
          type="text"
          value={value}
          onChange={(e) => setValue(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") check();
          }}
          placeholder="e.g. SE22"
          autoComplete="postal-code"
          className="min-h-[48px] flex-1 rounded-lg border border-slate-300 px-3 py-2 text-base"
        />
        <button
          type="button"
          onClick={check}
          className="min-h-[48px] rounded-lg bg-[#0b2138] px-5 py-2 text-base font-bold text-white"
        >
          Check
        </button>
      </div>
      {result === "yes" && hit && (
        <p className="mt-3">
          Yes, we cover your area. See the{" "}
          <Link href={hit.href}>locksmith page for {hit.name}</Link> or call{" "}
          <a href={SITE.phoneHref}>{SITE.phoneDisplay}</a>.
        </p>
      )}
      {result === "no" && (
        <p className="mt-3">
          That postcode is outside the areas listed on this site. Call{" "}
          <a href={SITE.phoneHref}>{SITE.phoneDisplay}</a> and ask whether the locksmith can attend.
        </p>
      )}
    </section>
  );
}
