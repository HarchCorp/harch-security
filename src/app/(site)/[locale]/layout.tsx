import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { NextIntlClientProvider, hasLocale } from "next-intl";
import { setRequestLocale } from "next-intl/server";
import { fontVariables } from "@/lib/fonts";
import { routing } from "@/i18n/routing";
import { SiteHeader } from "@/components/site/header";
import { SiteFooter } from "@/components/site/footer";
import { OrgJsonLd } from "@/components/site/jsonld";
import "../../globals.css";

export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export const metadata: Metadata = {
  metadataBase: new URL("https://harchsecurity.tech"),
  title: {
    default: "Harch Security — AI-native cybersecurity engineering",
    template: "%s — Harch Security",
  },
  description:
    "Harch Security is building an AI-native cybersecurity company: a proprietary operational platform, a specialized AI workforce under controlled permissions, and concrete security outcomes. Development stage — described honestly. English + Français.",
  applicationName: "Harch Security",
  authors: [{ name: "Harch Security" }],
  alternates: {
    canonical: "/en",
    languages: {
      en: "/en",
      fr: "/fr",
    },
  },
  openGraph: {
    title: "Harch Security — AI-native cybersecurity engineering",
    description:
      "A cybersecurity company built around a proprietary AI-native operational platform. Development stage — capabilities described honestly as implemented or planned.",
    siteName: "Harch Security",
    type: "website",
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default async function SiteRootLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) {
    // Unknown locale never reaches the layout through the middleware; this
    // branch is a safety net that sends the visitor to the default door.
    redirect("/en");
  }
  setRequestLocale(locale);

  return (
    <html lang={locale} suppressHydrationWarning>
      <body
        className={`${fontVariables} antialiased bg-white text-neutral-950`}
      >
        <NextIntlClientProvider>
          <OrgJsonLd locale={locale} />
          <a
            href="#main"
            className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[100] focus:bg-neutral-950 focus:px-4 focus:py-2 focus:text-sm focus:text-white"
          >
            Skip to content
          </a>
          <div className="flex min-h-screen flex-col bg-white">
            <SiteHeader />
            <main id="main" className="flex-1">
              {children}
            </main>
            <SiteFooter />
          </div>
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
