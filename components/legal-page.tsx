import type { Metadata } from "next";
import { Reveal } from "@/components/reveal";
import { SITE } from "@/lib/site";

type LegalSection = { h: string; ps: string[] };

function LegalPage({ kicker, title, accent, updated, sections }: {
  kicker: string;
  title: string;
  accent: string;
  updated: string;
  sections: LegalSection[];
}) {
  return (
    <>
      <section className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-20 pb-12 max-w-4xl">
          <Reveal>
            <p className="kicker mb-5">{kicker}</p>
            <h1 className="display-2">
              {title}
              <br />
              <span className="text-[#44403a]">{accent}</span>
            </h1>
            <p className="mt-5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">
              Last updated — {updated}
            </p>
          </Reveal>
        </div>
      </section>
      <section className="bg-paper hairline-b">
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

export { LegalPage };
export type { LegalSection };
export const LEGAL_UPDATED = "2026-12-25";
export const legalMetadataBase = SITE;
