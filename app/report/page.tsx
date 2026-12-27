import type { Metadata } from "next";
import { Reveal } from "@/components/reveal";
import { Chip } from "@/components/ui";
import { ReportShell } from "@/components/report/report-shell";
import { ClosingCta } from "@/components/page";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

/* ============================================================================
   /report — the sample report. The flagship product demonstration: a full
   engagement report that reads like professional security software — evidence,
   attack paths, remediation, custody — operable, filterable, printable.
   Meridian is a fictional target; the format is the product.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Sample report — how a finding reads",
  description:
    "Read a Harch engagement report like a customer does: five case files with replayable evidence, attack paths, scoped fixes and a retest ledger. Meridian is a fictional target — the format is the product.",
  alternates: { canonical: "/report" },
};

export default function ReportPage() {
  return (
    <>
      {/* a compact intro band — the shell below is the hero */}
      <section className="bg-dots-paper hairline-b">
        <div className="container-h pt-10 lg:pt-14 pb-8 lg:pb-10">
          <div className="max-w-3xl">
            <Reveal>
              <p className="kicker mb-5">Sample report · illustrative demo</p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="display-1-paired">
                Read a finding like a customer does.
                <br />
                <span className="text-[#3f3f46]">Then try to imagine a PDF doing this.</span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-7 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-2xl">
                This is the report format Harch is being built to deliver: every finding an object
                with replayable evidence, an origin line, a scoped fix, and a retest ledger that
                closes it — or reopens it — by machine. Filter the cases, expand the proof, walk
                them with the arrow keys.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-7 flex flex-wrap items-center gap-3">
                <Chip tone="neutral">Meridian is a fictional target</Chip>
                <span className="text-small muted">
                  The data is a demonstration; the format is the product being built for cohort 01.
                </span>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* the report — a full interactive shell */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h pt-10 pb-section">
          <Reveal>
            <ReportShell />
          </Reveal>
          <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            Illustrative — Meridian is a fictional target · report format as designed, pre-pilot
          </p>
        </div>
      </section>

      {/* the same story, other surfaces — one canon across the site */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-14 lg:py-16">
          <Reveal>
            <p className="kicker mb-6">One story, several surfaces</p>
          </Reveal>
          <div className="grid md:grid-cols-2 xl:grid-cols-4 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
            {[
              {
                href: "/console/findings",
                k: "the working queue",
                glyph: "hex" as GlyphName,
                v: "The console — these five findings as the operator works them: filters, the master queue, every case one keystroke deep.",
              },
              {
                href: "/runs/run-041",
                k: "the operation",
                glyph: "terminal" as GlyphName,
                v: "The run that produced these findings — the map, the probe log, the dropped candidates, the investigation, the watch.",
              },
              {
                href: "/how-it-works",
                k: "the run",
                glyph: "endpoint" as GlyphName,
                v: "Watch the engagement evolve day by day — the mission console scrubs the same HR-041.",
              },
              {
                href: "/desk",
                k: "the desk",
                glyph: "scope" as GlyphName,
                v: "These findings in the customer's working queue — scope, review, evidence, exports, retest. The other side of the table.",
              },
              {
                href: "/platform/black-box",
                k: "the finding",
                glyph: "probe" as GlyphName,
                v: "How a finding reads inside the attack run — from probe to proof to retest.",
              },
            ].map((c, i) => (
              <Reveal key={c.href} delay={i * 80} className="h-full">
                <a href={c.href} className="group block bg-paper px-5 py-6 h-full hover:bg-paper-2 transition-colors">
                  <p className="flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-2">
                    <Glyph name={c.glyph} size={12} className="text-ink-3 shrink-0 group-hover:text-acid-2 transition-colors" />
                    {c.k}
                  </p>
                  <p className="text-[0.875rem] text-ink-2 leading-relaxed">{c.v}</p>
                  <p className="mt-4 font-mono text-[0.625rem] text-ink group-hover:text-acid-2 transition-colors">
                    open →
                  </p>
                </a>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <ClosingCta
        title="Want this on something you own?"
        accent="The pilot starts where the proof matters."
        sub="Cohort 01 is small on purpose: your target, our agents, findings you can replay yourself."
      />
    </>
  );
}
