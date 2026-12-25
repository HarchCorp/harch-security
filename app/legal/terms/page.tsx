import type { Metadata } from "next";
import { LegalPage, LEGAL_UPDATED } from "@/components/legal-page";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Terms of use",
  description: "The terms for using this website. Pilot engagements are governed by their own written agreements.",
  alternates: { canonical: "/legal/terms" },
};

export default function Terms() {
  return (
    <LegalPage
      kicker="Legal — terms"
      title="Terms, without the fog."
      accent="Read this site freely. Engage with us in writing."
      updated={LEGAL_UPDATED}
      sections={[
        {
          h: "The site",
          ps: [
            `This website (${SITE.domain}) is operated by ${SITE.operator}. It is provided as-is, for information, and describes a platform in development: capability pages state what Harch is being built to do, and the platform status page states what exists today. Nothing on this site is an offer to provide services — pilot engagements are made under separate written agreements signed by both parties.`,
            "This site is open source. You may read the code, quote the copy, and open issues; the repository's license governs reuse.",
          ],
        },
        {
          h: "Acceptable use",
          ps: [
            "Don't attack this site or its endpoints outside the responsible disclosure policy — and don't use our ideas to attack anyone who hasn't authorized you to. Offensive security is a discipline, and authorization is the difference between a pentest and a crime.",
          ],
        },
        {
          h: "No security warranty",
          ps: [
            "We work in public and we take this site's security seriously — but no website, ours included, is perfect. The responsible disclosure page is the honest channel for telling us when we're not.",
          ],
        },
        {
          h: "Intellectual property",
          ps: [
            `The Harch name, mark, and written content on this site belong to ${SITE.operator}. Third-party names, standards, and trademarks referenced (NIST, OWASP, and others) belong to their owners, and are cited with respect.`,
          ],
        },
        {
          h: "Disputes",
          ps: [
            "If something goes wrong, write to us first. Good-faith resolution comes before formal process — and any formal process that does follow will be governed by the terms of the written agreement covering the engagement, where one exists.",
          ],
        },
      ]}
    />
  );
}
