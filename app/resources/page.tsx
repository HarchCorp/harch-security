import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight, Btn } from "@/components/ui";
import { GUIDES } from "@/lib/content/articles";
import { categoryTail, dateLong, exhibitTotal, headings, pad2 } from "@/lib/reading";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

/* each guide's own technical mark (chantier 143) — the mark names the
   field the guide covers */
const GUIDE_GLYPH: Record<string, GlyphName> = {
  "ai-penetration-testing": "probe",
  "continuous-penetration-testing": "retest",
  "cloud-attack-path-analysis": "cloud",
  "choosing-an-ai-pentesting-platform": "scope",
  "source-code-assisted-pentest": "git",
};

export const metadata: Metadata = {
  title: "Field guides",
  description:
    "Pentesting, continuous security and cloud attack paths — explained with sources. Vendor-neutral field guides from the team building Harch.",
  alternates: { canonical: "/resources" },
};

/* ============================================================================
   THE MANUAL COVER — the guides index with its own art direction.
   Stat rail computed from the real content · numbered TOC rows carrying each
   guide's real structure (sections, exhibits, workflow, reading time).
   ========================================================================== */

function structureStats(g: (typeof GUIDES)[number]): string {
  const secs = headings(g).length;
  const ex = exhibitTotal(g);
  const wf = g.sections.filter((s) => s.type === "steps").length;
  return [
    `${pad2(secs)} sections`,
    `${pad2(ex)} exhibits`,
    wf > 0 ? `${wf} workflow` : null,
    `${pad2(g.readingMinutes)} min`,
  ]
    .filter(Boolean)
    .join(" · ")
    .toUpperCase();
}

export default function GuidesIndex() {
  const totalMin = GUIDES.reduce((a, g) => a + g.readingMinutes, 0);
  const latest = GUIDES.reduce((a, g) => (g.date > a.date ? g : a), GUIDES[0]);

  return (
    <>
      {/* ---------- the cover — the inset editorial column ---------- */}
      <section className="bg-dots-paper-dense hairline-b">
        <div className="container-h pt-16 lg:pt-24 pb-12 lg:pb-14">
          <div className="lg:pl-[6.875rem]">
            <Reveal>
              <p className="kicker kicker-acid mb-7 flex items-center gap-3">
                <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-acid shrink-0" />
                Field guides — explained with sources
              </p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="display-1">
                The methods, without
                <br />
                <span className="text-[#3f3f46]">the magic tricks.</span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">
                Long-form, vendor-neutral guides to the security testing methods we are encoding
                into Harch. Read them critically — half of them were written to be used against us.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="stat-rail mt-10 max-w-[30rem]">
                <div>
                  <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">Guides</p>
                  <p className="font-display text-[1.25rem] text-ink mt-1.5">{pad2(GUIDES.length)}</p>
                </div>
                <div>
                  <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">Reading</p>
                  <p className="font-display text-[1.25rem] text-ink mt-1.5">{pad2(totalMin)} min</p>
                </div>
                <div className="min-w-0">
                  <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">Latest</p>
                  <p className="font-display text-[1.25rem] text-ink mt-1.5">{dateLong(latest.date)}</p>
                </div>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ---------- the gap band ---------- */}
      <div className="bg-paper-2 hairline-b h-[clamp(3rem,6vw,5.5rem)]" aria-hidden="true" />

      {/* ---------- the TOC rows ---------- */}
      <section className="bg-paper">
        <div className="container-h pt-2 pb-20 lg:pb-24">
          <div className="flex flex-col gap-5">
            {GUIDES.map((g, i) => (
              <Reveal key={g.slug} delay={i * 70}>
                <Link href={`/resources/${g.slug}`} className="manual-row group no-underline">
                  <span className="m-num">{pad2(i + 1)}</span>
                  <span className="min-w-0">
                    <span className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink mb-3 flex items-center gap-2">
                      <Glyph name={GUIDE_GLYPH[g.slug] ?? "map"} size={13} className="text-acid-2 shrink-0" />
                      Field guide
                      <span aria-hidden="true" className="text-ink-3">/</span>
                      <span className="text-[#52525b]">{categoryTail(g.category)}</span>
                    </span>
                    <span className="block font-display text-[1.375rem] leading-[1.25] text-ink group-hover:underline underline-offset-4 decoration-1">
                      {g.title}
                    </span>
                    <span className="block mt-3 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                      {structureStats(g)}
                    </span>
                  </span>
                  <span className="flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-[#52525b] font-medium">
                    Open
                    <ArrowRight className="w-3.5 h-3.5 transition-transform group-hover:translate-x-1" />
                  </span>
                </Link>
              </Reveal>
            ))}
          </div>

          <Reveal delay={200} className="mt-14 hairline-t pt-10">
            <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
              <div className="max-w-xl">
                <p className="kicker mb-3">Where Harch fits</p>
                <p className="text-body muted-2">
                  The guides describe the methods. The platform pages describe how we are building
                  them into autonomous agents — and the status page states what exists today.
                </p>
              </div>
              <div className="flex gap-3 shrink-0">
                <Btn href="/products" variant="ghost">The platform</Btn>
                <Btn href="/security" variant="ghost">Status</Btn>
              </div>
            </div>
          </Reveal>
        </div>
      </section>
    </>
  );
}
