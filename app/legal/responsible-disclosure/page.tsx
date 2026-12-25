import type { Metadata } from "next";
import { LegalPage, LEGAL_UPDATED } from "@/components/legal-page";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Responsible disclosure",
  description: "How to report vulnerabilities in Harch's own house — scope, safe harbor, and our commitments.",
  alternates: { canonical: "/legal/responsible-disclosure" },
};

export default function ResponsibleDisclosure() {
  return (
    <LegalPage
      kicker="Legal — responsible disclosure"
      title="Report it. We won't shoot the messenger."
      accent="A security company should be easy to report to."
      updated={LEGAL_UPDATED}
      sections={[
        {
          h: "Scope",
          ps: [
            `This policy applies to ${SITE.domain} and its public endpoints (this website, its API routes, and the surfaces it serves). It does not extend to third-party infrastructure we do not operate, and it does not authorize testing of any Harch customer, pilot or otherwise — their assets are theirs.`,
          ],
        },
        {
          h: "How to report",
          ps: [
            `Email ${SITE.email} with the subject "DISCLOSURE", or use the contact form with the topic "Security incident". Describe the finding, reproduction steps, and impact. A security.txt file lives at /.well-known/security.txt for tooling. You can expect an acknowledgment within five business days — usually faster.`,
          ],
        },
        {
          h: "Our commitments",
          ps: [
            "We acknowledge within five business days. We do not pursue legal action against good-faith researchers who avoid privacy violations, service degradation, and data exfiltration, and who give us a reasonable window before public disclosure.",
            "We will tell you how we intend to fix the issue, and we will credit you on this page when it is fixed — if you want the credit.",
          ],
        },
        {
          h: "Safe harbor",
          ps: [
            "If you act in good faith — respect our users' data, avoid disruption, and report promptly — you are within this policy. If you find something that exfiltrates data as part of the proof, stop there and describe the reachability instead: we practice what our evidence policy preaches.",
          ],
        },
      ]}
    />
  );
}
