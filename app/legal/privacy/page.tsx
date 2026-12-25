import type { Metadata } from "next";
import { LegalPage, LEGAL_UPDATED } from "@/components/legal-page";

export const metadata: Metadata = {
  title: "Privacy policy",
  description: "What Harch collects, why, for how long — and the tracking we don't do. Short, honest, readable.",
  alternates: { canonical: "/legal/privacy" },
};

export default function Privacy() {
  return (
    <LegalPage
      kicker="Legal — privacy"
      title="Privacy, written to be read."
      accent="No tracking. No dark patterns. No dark copies."
      updated={LEGAL_UPDATED}
      sections={[
        {
          h: "Data we collect",
          ps: [
            "When you use the contact form, the information you type (name, work email, company, team size, topic, and your message) is submitted to our server so we can respond. When you email us instead, the same information arrives by that channel.",
            "This website sets no tracking cookies, embeds no third-party analytics or advertising scripts, and fingerprints nobody. Server logs exist for security and operations, are retained for a short operational window, and are not used to profile visitors.",
          ],
        },
        {
          h: "Purpose and retention",
          ps: [
            "Contact information is used only for the exchange that prompted it. We do not sell, rent, or share personal data with third parties for their own marketing — and we will not add you to a list you didn't ask to be on.",
            "Lead submissions are stored in the Harch lead store, or in platform function logs when durable storage is not yet configured (the submission response tells you which, honestly). Engagement data — findings, proofs, run history — is scoped to your workspace and retained for the life of the engagement plus a stated window, then deleted.",
          ],
        },
        {
          h: "Evidence handling",
          ps: [
            "Our offensive testing collects evidence of reachability, not copies of your data: record counts, name fields, truncated identifiers. Secrets discovered during an authorized run are flagged in place — the values are never persisted, transmitted, or reused after the run ends.",
          ],
        },
        {
          h: "Your rights",
          ps: [
            "Depending on your jurisdiction, you may request access to, correction of, or deletion of personal data we hold about you, by writing to the contact address of this site. We answer rights requests ourselves — there is no processor maze to navigate.",
          ],
        },
        {
          h: "Changes",
          ps: [
            "If this policy changes in a way that matters, the change will be visible on this page with a new 'last updated' date — not buried in an email you'll never open.",
          ],
        },
      ]}
    />
  );
}
