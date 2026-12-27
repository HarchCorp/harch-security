import type { Metadata } from "next";
import { ConsoleShell, ToastHost } from "@/components/console/shell";

export const metadata: Metadata = {
  title: "The console — Harch Security",
  description:
    "The operator's side of an engagement: runs, findings, evidence, agents and scope in one workspace. The reference implementation of the product being built — illustrative demonstration corpus.",
  robots: { index: true, follow: true },
};

export default function ConsoleLayout({ children }: { children: React.ReactNode }) {
  return (
    <ConsoleShell>
      {children}
      <ToastHost />
    </ConsoleShell>
  );
}
