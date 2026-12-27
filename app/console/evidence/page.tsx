import { Suspense } from "react";
import { EvidenceStore } from "@/components/console/evidence-store";

export const metadata = {
  title: "Evidence — the console — Harch Security",
  description: "The evidence store — twelve hash-linked pairs behind the five findings, with the verify walk replayed in the browser.",
};

export default function ConsoleEvidencePage() {
  return (
    <Suspense>
      <EvidenceStore />
    </Suspense>
  );
}
