import type { Metadata, Viewport } from "next";
import "./globals.css";
import { SITE } from "@/lib/site";
import { Navbar, AnnouncementBar } from "@/components/nav";
import { Footer } from "@/components/footer";
import { ScrollProgress } from "@/components/fx/scroll-progress";
import { CursorGlow } from "@/components/fx/cursor-glow";
import { CommandPalette } from "@/components/fx/command";
import { SectionRail } from "@/components/fx/rail";

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  title: {
    default: "Harch Security — Autonomous offensive security agents",
    template: "%s — Harch Security",
  },
  description: SITE.description,
  applicationName: SITE.name,
  authors: [{ name: "Harch Security", url: SITE.url }],
  creator: "HarchCorp",
  publisher: "HarchCorp",
  keywords: [
    "autonomous offensive security",
    "AI pentesting",
    "AI pentest",
    "agentic pentester",
    "continuous pentesting",
    "offensive security agents",
    "cloud attack paths",
    "web application penetration testing",
    "API security testing",
    "AI security testing",
    "Harch Security",
  ],
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    siteName: SITE.name,
    locale: "en_US",
    url: SITE.url,
    title: "Harch Security — Autonomous offensive security agents",
    description: SITE.description,
  },
  twitter: {
    card: "summary_large_image",
    title: "Harch Security — Autonomous offensive security agents",
    description: SITE.description,
  },
  robots: {
    index: true,
    follow: true,
    googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1, "max-video-preview": -1 },
  },
  icons: {
    icon: [
      { url: "/favicon.svg", type: "image/svg+xml" },
      { url: "/favicon-32.png", sizes: "32x32", type: "image/png" },
      { url: "/favicon-16.png", sizes: "16x16", type: "image/png" },
    ],
    apple: [{ url: "/apple-touch-icon-180.png", sizes: "180x180" }],
  },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#fafafa" },
    { media: "(prefers-color-scheme: dark)", color: "#0c0d10" },
  ],
  width: "device-width",
  initialScale: 1,
};

const orgJsonLd = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "Harch Security",
  alternateName: "HarchCorp Security",
  url: SITE.url,
  logo: `${SITE.url}/brand/mark-light.svg`,
  email: SITE.email,
  foundingDate: SITE.founded,
  founder: { "@type": "Person", name: "Amine Harchelkorane" },
  description: SITE.description,
  sameAs: [SITE.repo],
  parentOrganization: { "@type": "Organization", name: "HarchCorp" },
};

const siteJsonLd = {
  "@context": "https://schema.org",
  "@type": "WebSite",
  name: "Harch Security",
  url: SITE.url,
  description: SITE.description,
  inLanguage: "en",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" id="top" suppressHydrationWarning>
      <head>
        {/* Flags JavaScript before first paint so [data-reveal] can hide content
            only when the animation layer is actually available (see globals.css). */}
        <script dangerouslySetInnerHTML={{ __html: "document.documentElement.classList.add('js')" }} />
      </head>
      <body>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(orgJsonLd) }}
        />
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(siteJsonLd) }}
        />
        <a
          href="#main"
          className="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-[100] focus:bg-night focus:text-acid-night focus:px-4 focus:py-2 focus:font-mono focus:text-[0.75rem] focus:tracking-[0.1em] focus:uppercase"
        >
          Skip to content
        </a>
        <AnnouncementBar />
        <Navbar />
        {/* Chantier 186 — the living layer: reading rail, pointer companion,
            scroll progress, and the ⌘K index ride on every page. */}
        <ScrollProgress />
        <CursorGlow />
        <SectionRail />
        <CommandPalette />
        <main id="main">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
