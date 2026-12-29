import type { Metadata } from "next";
import { Reveal } from "@/components/reveal";
import { TextSplit } from "@/components/fx/text-split";
import { Scramble } from "@/components/fx/scramble";
import { LEGAL_UPDATED } from "@/components/legal-page";

/* ============================================================================
   /privacy — the privacy policy. Chantier 186, the light legal treatment:
   the shared LegalPage's exact markup, inlined here so the heading can rise
   word by word and the two sections can carry the rail's anchors. The legal
   text itself is untouched, word for word — no flips, no gimmicks, no copy
   moved. Reduced motion and no-JS visitors read the page exactly as before.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Privacy policy",
  description: "What Harch collects, why, for how long — and the tracking we don't do. Short, honest, readable.",
  alternates: { canonical: "/privacy" },
};

export default function Privacy() {
  const sections = [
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
  ];

  return (
    <>
      <section id="sec-legal" data-rail-section="privacy" className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-20 pb-12 max-w-4xl">
          <Reveal>
            <p data-fx-host className="kicker mb-5 cursor-default">
              <Scramble text="Legal — privacy" trigger="hover" duration={420} />
            </p>
            <h1 className="display-2">
              <TextSplit text="Privacy, written to be read." step={70} as="span" className="block" />
              <span className="text-[#3f3f46] block">
                <TextSplit text="No tracking. No dark patterns. No dark copies." step={45} delay={260} as="span" />
              </span>
            </h1>
            <p className="mt-5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">
              Last updated — {LEGAL_UPDATED}
            </p>
          </Reveal>
        </div>
      </section>
      <section id="sec-text" data-rail-section="the text" className="bg-paper hairline-b">
        <div className="container-h py-14 max-w-3xl">
          <div className="prose-harch">
            {sections.map((s, i) => (
              <Reveal key={s.h} delay={Math.min(i * 40, 160)}>
                <div className={i > 0 ? "mt-10" : ""}>
                  <h2 className="!mt-0">{s.h}</h2>
                  {s.ps.map((p, j) => (
                    <p key={j}>{p}</p>
                  ))}
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
