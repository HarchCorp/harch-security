import type { ReactNode } from "react";
import type { Metadata } from "next";
import { fontVariables } from "@/lib/fonts";
import "../globals.css";
import { Toaster } from "@/components/ui/toaster";

export const metadata: Metadata = {
  title: "Harch Platform — Operator Console",
  robots: { index: false, follow: false },
};

export default function ConsoleRootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${fontVariables} antialiased bg-neutral-50 text-neutral-950`}>
        {children}
        <Toaster />
      </body>
    </html>
  );
}
