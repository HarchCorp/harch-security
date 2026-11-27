import type { ReactNode } from "react";
import type { Metadata } from "next";
import { fontVariables } from "@/lib/fonts";
import "../globals.css";

export const metadata: Metadata = {
  title: "Operator Login — Harch Security",
  robots: { index: false, follow: false },
};

export default function AuthRootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${fontVariables} antialiased bg-neutral-950 text-white`}>
        {children}
      </body>
    </html>
  );
}
