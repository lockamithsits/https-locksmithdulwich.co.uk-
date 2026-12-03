import { SITE } from "@/lib/site";

export function MobileCtaBar() {
  return (
    <div className="fixed inset-x-0 bottom-0 z-40 border-t border-slate-200 bg-white px-4 py-2 md:hidden">
      <a
        href={SITE.phoneHref}
        data-cta-location="sticky-bar"
        className="flex min-h-[48px] items-center justify-center rounded-lg bg-[#b45309] px-4 py-3 text-base font-bold text-white"
      >
        Call {SITE.phoneDisplay} — open 24 hours
      </a>
    </div>
  );
}
