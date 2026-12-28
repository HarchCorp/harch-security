import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { VerifyScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";

/* Proof, not promises (chantier 181) — replaces the old runs section.
   The evidence grammar, cleaned of every mini-terminal: the seal
   illustration, the three proof formats, and one real photograph for
   texture (the NOC, credited). The sample report is the conversion door. */

const PROOFS = [
  {
    t: "Pairs, not screenshots",
    b: "A request that reproduces and a response that shows the impact — your engineers replay them line by line.",
  },
  {
    t: "The origin, named",
    b: "The file, the line, the commit that introduced the weakness — so the fix lands where the bug was born.",
  },
  {
    t: "Closed by retest",
    b: "A finding only closes when the retest proves it closed. Regressions that come back are caught in the act.",
  },
];

export function Evidence() {
  return (
    <section className="bg-paper-2 relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="max-w-[46rem]">
            <p className="pill-tag">The evidence</p>
            <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
              Proof, not promises.
            </h2>
            <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2">
              Any scanner can list weaknesses. The report you can act on is the one
              whose every claim survives a replay. That is the bar every Harch
              finding clears before it reaches you.
            </p>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid lg:grid-cols-[1fr_1fr] gap-6 lg:gap-10 items-stretch min-w-0">
          {/* the seal scene */}
          <Reveal className="min-w-0">
            <div className="media-frame aspect-[16/11] bg-paper w-full h-full min-h-[260px]">
              <VerifyScene className="absolute inset-0 w-full h-full" />
            </div>
          </Reveal>

          {/* the three formats + the photo */}
          <div className="grid gap-5 min-w-0">
            {PROOFS.map((p, i) => (
              <Reveal key={p.t} delay={i * 100}>
                <div className="atlas-card flex gap-4 p-5 md:p-6 min-w-0">
                  <svg width="20" height="20" viewBox="0 0 16 16" fill="none" className="flex-none mt-1" aria-hidden="true">
                    <path d="M8 1.2 13.6 3.4v4.1c0 3.4-2.3 6.4-5.6 7.3-3.3-.9-5.6-3.9-5.6-7.3V3.4Z" stroke="#2244ee" strokeWidth="1.4" />
                    <path d="M5.4 8.1 7.2 10l3.4-3.6" stroke="#2244ee" strokeWidth="1.4" />
                  </svg>
                  <div className="min-w-0">
                    <h3 className="font-display font-medium text-[1.0625rem] text-ink">{p.t}</h3>
                    <p className="mt-1.5 text-small text-ink-2 leading-relaxed">{p.b}</p>
                  </div>
                </div>
              </Reveal>
            ))}
          </div>
        </div>

        {/* the sample report strip — the honest conversion door */}
        <Reveal delay={140}>
          <div className="mt-10 md:mt-12 grid md:grid-cols-[1fr_auto] gap-6 md:gap-10 items-center min-w-0 max-w-[62rem] mx-auto">
            <div className="relative min-w-0">
              <PhotoFrame
                src="/media/img/cat-operations.jpg"
                alt="Network operations center photograph"
                tint="soft"
                className="aspect-[16/7] md:aspect-[16/6]"
              >
                <p className="absolute left-4 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-white/85">
                  A real report — cut open, public
                </p>
              </PhotoFrame>
            </div>
            <div className="md:max-w-[16rem] min-w-0 text-center md:text-left">
              <p className="text-small text-ink-2 leading-relaxed">
                The sample report is public — every section, cut open, with the
                five questions that expose a hollow one.
              </p>
              <Btn href="/products/pentest#sample-report" variant="primary" arrow className="mt-4">
                Read the sample report
              </Btn>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
