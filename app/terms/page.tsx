import type { Metadata } from "next";
import { Reveal } from "@/components/reveal";
import { TextSplit } from "@/components/fx/text-split";
import { Scramble } from "@/components/fx/scramble";
import { LEGAL_UPDATED } from "@/components/legal-page";
import { SITE } from "@/lib/site";

/* ============================================================================
   /terms — the terms of use. Chantier 186, the light legal treatment: the
   shared LegalPage's exact markup, inlined here so the heading can rise word
   by word and the two sections can carry the rail's anchors. The legal text
   itself is untouched, word for word — no flips, no gimmicks, no copy moved.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Terms of use",
  description: "The terms for using this website. Pilot engagements are governed by their own written agreements.",
  alternates: { canonical: "/terms" },
};

export default function Terms() {
  const sections = [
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
  ];

  return (
    <>
      <section id="sec-legal" data-rail-section="terms of use" className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-20 pb-12 max-w-4xl">
          <Reveal>
            <p data-fx-host className="kicker mb-5 cursor-default">
              <Scramble text="Legal — terms" trigger="hover" duration={420} />
            </p>
            <h1 className="display-2">
              <TextSplit text="Terms, without the fog." step={70} as="span" className="block" />
              <span className="text-[#3f3f46] block">
                <TextSplit text="Read this site freely. Engage with us in writing." step={45} delay={260} as="span" />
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
