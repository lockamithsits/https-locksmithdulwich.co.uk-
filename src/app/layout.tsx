import type { Metadata, Viewport } from "next";
import { SITE } from "@/lib/site";
import { Header } from "@/components/Header";
import { Footer } from "@/components/Footer";
import { MobileCtaBar } from "@/components/MobileCtaBar";
import "./globals.css";
import "./article.css";

// Locksmith Dulwich — www.locksmithdulwich.co.uk (canonical).
// GSC verification meta owner-supplied 2026-12-03 (see verification below).
// Verification file public/googleb7d79ba7b0fa42b4.html is the same filename
// used on Lucky Locks / Autos Craft (owner's paste — do not rename; if GSC
// rejects the file method, the meta tag is authoritative). GTM container
// GTM-TDQPMJ5D owner-supplied 2026-12-03 (pasted tag, installed manually
// after <head>, one tag per page — no second tag, no GA4 ID, no other
// container). Do NOT invent or hardcode any other GTM/GA4 ID.

export const metadata: Metadata = {
  metadataBase: new URL(SITE.domain),
  title: "Locksmith Dulwich | 24/7 Emergency Locksmith SE21 SE22",
  description:
    "Locksmith in Dulwich, South East London — 24-hour emergency locksmith for lockouts, lock changes and repairs. Call Locksmith Dulwich on 07984 547185.",
  verification: {
    google: "I2Cu6V3Fe6AWXli2QSQW2HsZVbUC7C6YVs2pRMcn8wE",
  },
  openGraph: {
    siteName: SITE.name,
    type: "website",
    locale: "en_GB",
    images: [{ url: "/og-image.png", width: 1200, height: 630, alt: "Locksmith Dulwich — Locksmith in Dulwich, South East London. Call 07984 547185." }],
  },
  twitter: { card: "summary_large_image", images: ["/og-image.png"] },
  icons: {
    icon: [
      { url: "/favicon.ico", sizes: "any" },
      { url: "/favicon-16x16.png", sizes: "16x16", type: "image/png" },
      { url: "/favicon-32x32.png", sizes: "32x32", type: "image/png" },
      { url: "/favicon.svg", type: "image/svg+xml" },
    ],
    apple: [{ url: "/apple-touch-icon.png", sizes: "180x180", type: "image/png" }],
  },
  manifest: "/site.webmanifest",
};

export const viewport: Viewport = {
  themeColor: "#0b2138",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en-GB">
      <head>
        <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TDQPMJ5D"></script>
        <script
          dangerouslySetInnerHTML={{
            __html: `window.dataLayer = window.dataLayer || []; function gtag(){dataLayer.push(arguments);} gtag('js', new Date());`,
          }}
        />
      </head>
      <body>
        <Header />
        <main id="main-content" className="mx-auto max-w-6xl px-4 pb-28 pt-6 sm:px-6 md:pb-12">
          {children}
        </main>
        <Footer />
        <MobileCtaBar />
      </body>
    </html>
  );
}
