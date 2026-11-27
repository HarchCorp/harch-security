import type { Metadata } from "next";
import { Inter, Space_Mono } from "next/font/google";
import "./globals.css";
import { Toaster } from "@/components/ui/toaster";

// Harch brand fonts (HARCH_DESIGN_SYSTEM_V2): Inter for display/body,
// Space Mono for data/numbers/code. No serif, no other sans-serif.
const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  display: "swap",
});

const spaceMono = Space_Mono({
  variable: "--font-space-mono",
  subsets: ["latin"],
  weight: ["400", "700"],
  display: "swap",
});

export const metadata: Metadata = {
  title: {
    default: "Harch Security — AI-native cybersecurity engineering",
    template: "%s — Harch Security",
  },
  description:
    "Harch Security is building an AI-native cybersecurity company: a proprietary operational platform, a specialized AI workforce under controlled permissions, and concrete security outcomes. Currently in engineering phase, based in Morocco.",
  keywords: [
    "Harch Security",
    "HarchCorp",
    "AI-native cybersecurity",
    "security assessments",
    "vulnerability management",
    "security posture monitoring",
  ],
  authors: [{ name: "Harch Security" }],
  openGraph: {
    title: "Harch Security — AI-native cybersecurity engineering",
    description:
      "A cybersecurity company built around a proprietary AI-native operational platform. Engineering phase — capabilities described honestly as built or planned.",
    siteName: "Harch Security",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body
        className={`${inter.variable} ${spaceMono.variable} antialiased bg-white text-neutral-950`}
      >
        {children}
        <Toaster />
      </body>
    </html>
  );
}
