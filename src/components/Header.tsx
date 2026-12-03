"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { createPortal } from "react-dom";
import { SITE } from "@/lib/site";
import { MENU_SERVICES, MENU_AREAS } from "@/lib/nav";

const NAV = [
  { href: "/about/", anchor: "About Locksmith Dulwich" },
  { href: "/contact/", anchor: "Contact" },
  { href: "/reviews/", anchor: "Reviews" },
  { href: "/prices/", anchor: "Prices" },
  { href: "/blog/", anchor: "Blog" },
];

function Dropdown({
  label,
  hubHref,
  hubAnchor,
  items,
}: {
  label: string;
  hubHref: string;
  hubAnchor: string;
  items: { href: string; anchor: string }[];
}) {
  const [open, setOpen] = useState(false);
  return (
    <div className="relative">
      <button
        type="button"
        aria-expanded={open}
        aria-haspopup="true"
        onClick={() => setOpen((v) => !v)}
        onBlur={(e) => {
          if (!e.currentTarget.parentElement?.contains(e.relatedTarget as Node)) setOpen(false);
        }}
        className="flex min-h-[44px] items-center px-3 py-2 text-[15px] font-semibold text-[#0b2138] hover:text-[#b45309]"
      >
        {label}
        <span aria-hidden="true" className="ml-1 text-xs">{open ? "▲" : "▼"}</span>
      </button>
      <div
        className={`absolute left-0 top-full z-50 w-72 rounded-lg border border-slate-200 bg-white py-2 shadow-lg ${
          open ? "" : "hidden"
        }`}
      >
        <Link
          href={hubHref}
          onClick={() => setOpen(false)}
          className="block min-h-[44px] px-4 py-2 text-[15px] font-bold text-[#0b2138] hover:bg-amber-50"
        >
          {hubAnchor}
        </Link>
        {items.map((it) => (
          <Link
            key={it.href}
            href={it.href}
            onClick={() => setOpen(false)}
            className="block min-h-[44px] px-4 py-2 text-[15px] text-slate-700 hover:bg-amber-50"
          >
            {it.anchor}
          </Link>
        ))}
      </div>
    </div>
  );
}

export function Header() {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [servicesOpen, setServicesOpen] = useState(false);
  const [areasOpen, setAreasOpen] = useState(false);
  const toggleRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!mobileOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setMobileOpen(false);
        toggleRef.current?.focus();
      }
    };
    document.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [mobileOpen]);

  // Always in the initial HTML; the hamburger only toggles visibility (hidden class).
  const mobileMenu = (
    <div
      className={`fixed inset-0 z-[100] overflow-y-auto bg-white ${mobileOpen ? "" : "hidden"}`}
      role="dialog"
      aria-modal="true"
      aria-label="Menu"
      aria-hidden={!mobileOpen}
    >
      <div className="flex items-center justify-between border-b border-slate-200 px-4 py-3">
        <Link href="/" onClick={() => setMobileOpen(false)} className="text-lg font-extrabold text-[#0b2138]">
          Locksmith Dulwich
        </Link>
        <button
          type="button"
          aria-label="Close menu"
          onClick={() => setMobileOpen(false)}
          className="flex h-11 w-11 items-center justify-center rounded-md text-2xl text-[#0b2138]"
        >
          ✕
        </button>
      </div>
      <nav className="px-4 py-4" aria-label="Mobile">
        <Link
          href="/"
          onClick={() => setMobileOpen(false)}
          className="block min-h-[48px] border-b border-slate-100 py-3 text-base font-bold text-[#0b2138]"
        >
          Home
        </Link>
        <button
          type="button"
          aria-expanded={servicesOpen}
          onClick={() => setServicesOpen((v) => !v)}
          className="flex min-h-[48px] w-full items-center justify-between border-b border-slate-100 py-3 text-base font-bold text-[#0b2138]"
        >
          Services <span aria-hidden="true">{servicesOpen ? "▲" : "▼"}</span>
        </button>
        <div className={`border-b border-slate-100 py-1 pl-4 ${servicesOpen ? "" : "hidden"}`}>
          <Link href="/services/" onClick={() => setMobileOpen(false)} className="block min-h-[44px] py-2 font-bold text-[#0b2138]">
            All locksmith services
          </Link>
          {MENU_SERVICES.map((it) => (
            <Link key={it.href} href={it.href} onClick={() => setMobileOpen(false)} className="block min-h-[44px] py-2 text-slate-700">
              {it.anchor}
            </Link>
          ))}
        </div>
        <button
          type="button"
          aria-expanded={areasOpen}
          onClick={() => setAreasOpen((v) => !v)}
          className="flex min-h-[48px] w-full items-center justify-between border-b border-slate-100 py-3 text-base font-bold text-[#0b2138]"
        >
          Areas <span aria-hidden="true">{areasOpen ? "▲" : "▼"}</span>
        </button>
        <div className={`border-b border-slate-100 py-1 pl-4 ${areasOpen ? "" : "hidden"}`}>
          <Link href="/areas/" onClick={() => setMobileOpen(false)} className="block min-h-[44px] py-2 font-bold text-[#0b2138]">
            Areas we cover
          </Link>
          {MENU_AREAS.map((it) => (
            <Link key={it.href} href={it.href} onClick={() => setMobileOpen(false)} className="block min-h-[44px] py-2 text-slate-700">
              {it.anchor}
            </Link>
          ))}
        </div>
        {NAV.map((it) => (
          <Link
            key={it.href}
            href={it.href}
            onClick={() => setMobileOpen(false)}
            className="block min-h-[48px] border-b border-slate-100 py-3 text-base font-bold text-[#0b2138]"
          >
            {it.anchor}
          </Link>
        ))}
        <a
          href={SITE.phoneHref}
          className="mt-6 flex min-h-[48px] items-center justify-center rounded-lg bg-[#b45309] px-4 py-3 text-base font-bold text-white"
        >
          Call {SITE.phoneDisplay}
        </a>
      </nav>
    </div>
  );

  return (
    <header className="sticky top-0 z-40 border-b border-slate-200 bg-white/95 backdrop-blur">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[110] focus:rounded focus:bg-white focus:px-4 focus:py-2 focus:font-bold"
      >
        Skip to main content
      </a>
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-2 px-4 sm:px-6">
        <Link href="/" className="py-3" aria-label="Locksmith Dulwich — home">
          <span className="flex items-center gap-2">
            <span aria-hidden="true" className="flex h-10 w-10 items-center justify-center rounded-lg bg-[#0b2138] text-lg font-extrabold text-amber-400">
              LD
            </span>
            <span className="text-lg font-extrabold leading-tight text-[#0b2138] sm:text-xl">
              Locksmith Dulwich
            </span>
          </span>
          <span className="mt-1 block pl-12 text-xs text-slate-600">Locksmith in Dulwich, South East London</span>
        </Link>
        <nav className="hidden items-center lg:flex" aria-label="Main">
          <Link href="/" className="flex min-h-[44px] items-center px-3 py-2 text-[15px] font-semibold text-[#0b2138] hover:text-[#b45309]">
            Home
          </Link>
          <Dropdown label="Services" hubHref="/services/" hubAnchor="All locksmith services" items={MENU_SERVICES} />
          <Dropdown label="Areas" hubHref="/areas/" hubAnchor="Areas we cover" items={MENU_AREAS} />
          {NAV.map((it) => (
            <Link
              key={it.href}
              href={it.href}
              className="flex min-h-[44px] items-center px-3 py-2 text-[15px] font-semibold text-[#0b2138] hover:text-[#b45309]"
            >
              {it.anchor}
            </Link>
          ))}
        </nav>
        <div className="flex items-center gap-2">
          <a
            href={SITE.phoneHref}
            data-cta-location="header"
            className="flex min-h-[48px] items-center rounded-lg bg-[#b45309] px-4 py-2 text-[15px] font-bold text-white hover:bg-[#92400e]"
          >
            Call {SITE.phoneDisplay}
          </a>
          <button
            ref={toggleRef}
            type="button"
            aria-label={mobileOpen ? "Close menu" : "Open menu"}
            aria-expanded={mobileOpen}
            aria-controls="mobile-menu"
            onClick={() => setMobileOpen((v) => !v)}
            className="flex h-11 w-11 items-center justify-center rounded-md text-2xl text-[#0b2138] lg:hidden"
          >
            {mobileOpen ? "✕" : "☰"}
          </button>
        </div>
      </div>
      {typeof document !== "undefined" ? createPortal(mobileMenu, document.body) : null}
    </header>
  );
}
