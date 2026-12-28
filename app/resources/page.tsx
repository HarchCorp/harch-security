import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { GUIDES } from "@/lib/content/articles";
import { categoryTail, dateLong, exhibitTotal, headings, pad2 } from "@/lib/reading";

/* each guide's cover photograph — real, editorial, credited in the media
   ledger (chantier 184: the covers replace the glyphed TOC rows) */
const GUIDE_IMG: Record<string, string> = {
  "ai-penetration-testing": "/media/img/cat-operations.jpg",
  "continuous-penetration-testing": "/media/img/cat-network.jpg",
  "cloud-attack-path-analysis": "/media/img/cat-data.jpg",
  "source-code-assisted-pentest": "/media/img/cat-architecture.jpg",
  "choosing-an-ai-pentesting-platform": "/media/img/blog-outsourcing.webp",
};

export const metadata: Metadata = {
  title: "Field guides",
  description:
    "Pentesting, continuous security and cloud attack paths — explained with sources. Vendor-neutral field guides from the team building Harch.",
  alternates: { canonical: "/resources" },
};

/* ============================================================================
   THE MANUAL COVER — the guides index, Atlas edition (chantier 184): the
   stat rail computed from the real content stays; each guide rides the home
   LabNotes grammar — a real cover photograph, the mono reading chip on the
   scrim, the paper card under it carrying the guide's real structure
   (sections, exhibits, workflow).
   ========================================================================== */

function structureStats(g: (typeof GUIDES)[number]): string {
  const secs = headings(g).length;
  const ex = exhibitTotal(g);
  const wf = g.sections.filter((s) => s.type === "steps").length;
  /* the reading time lives on the photo chip now (chantier 184); the stats
     line carries the structure the guide is really built of */
  return [
    `${pad2(secs)} sections`,
    `${pad2(ex)} exhibits`,
    wf > 0 ? `${wf} workflow` : null,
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

      {/* ---------- the guides — rail-photo cards, the LabNotes grammar ---------- */}
      <section className="bg-paper">
        <div className="container-h pt-2 pb-20 lg:pb-24">
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5 min-w-0">
            {GUIDES.map((g, i) => (
              <Reveal key={g.slug} delay={i * 70} className="min-w-0">
                <Link href={`/resources/${g.slug}`} className="group block h-full min-w-0">
                  <article className="rail-photo h-full flex flex-col min-w-0">
                    <div className="rail-img">
                      {/* eslint-disable-next-line @next/next/no-img-element */}
                      <img
                        src={GUIDE_IMG[g.slug] ?? "/media/img/cat-operations.jpg"}
                        alt={`${g.title} — cover photograph`}
                        loading="lazy"
                      />
                      <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                      <div aria-hidden="true" className="photo-scrim" />
                      <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(11,16,36,0.85)]">
                        {pad2(g.readingMinutes)} min · field guide
                      </p>
                    </div>
                    <div className="p-5 min-w-0 flex flex-col flex-1">
                      <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                        Field guide <span aria-hidden="true" className="text-ink-3/60">/</span>{" "}
                        <span className="text-[#52525b]">{categoryTail(g.category)}</span>
                      </p>
                      <h2 className="mt-2.5 font-display font-medium text-[1.125rem] md:text-[1.1875rem] text-ink leading-snug group-hover:text-[#2244ee] transition-colors">
                        {g.title}
                      </h2>
                      <p className="mt-auto pt-4 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                        {structureStats(g)}
                      </p>
                    </div>
                  </article>
                </Link>
              </Reveal>
            ))}
          </div>

          <Reveal delay={140}>
            <p className="mt-6 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
              Cover photography — Wikimedia Commons / Unsplash, credited in the media ledger
            </p>
          </Reveal>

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
