"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { WRITING, GUIDES } from "@/lib/content/articles";
import { Aurora } from "@/components/fx/aurora";
import { PhotoFrame } from "@/components/fx/photo";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";
import { Constellation } from "@/components/fx/constellation";
import { Ticker } from "@/components/fx/ticker";

/* Home sections (chantier 181 → 186: the reading rail alive). The research
   cards equalize (stretch + fixed image ratio + clamped deks — the
   misaligned bottoms the audit caught are gone), the framework chips
   scramble on hover, and the final CTA gets the interactive constellation —
   the estate lattice that leans away from your cursor. */

/* ------------------------------------------------------------ lab notes -- */

const FEATURED: { slug: string; img: string; kind: "writing" | "guide" }[] = [
  { slug: "what-a-pentest-report-must-contain", img: "/media/img/blog-law-proof.webp", kind: "writing" },
  { slug: "choosing-an-ai-pentesting-platform", img: "/media/img/blog-outsourcing.webp", kind: "guide" },
  { slug: "anatomy-of-an-idor", img: "/media/img/blog-zero-trust.webp", kind: "writing" },
];

function featuredArticles() {
  const pool = [...GUIDES, ...WRITING];
  return FEATURED.map((f) => ({ ...f, article: pool.find((a) => a.slug === f.slug) }))
    .filter((x) => x.article);
}

export function LabNotes() {
  const picks = featuredArticles();
  return (
    <section className="bg-paper relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="flex flex-wrap items-end justify-between gap-4 min-w-0">
            <div className="min-w-0">
              <p className="pill-tag">The research</p>
              <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
                The writing, and the
                <br />
                record behind it.
              </h2>
            </div>
            <Link
              href="/blog"
              className="inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink hover:text-ink-3 transition-colors"
            >
              <Magnetic strength={3}>
                <span className="inline-flex items-center gap-2">
                  All research <span aria-hidden="true">→</span>
                </span>
              </Magnetic>
            </Link>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid md:grid-cols-3 gap-5 lg:gap-6 min-w-0 items-stretch">
          {picks.map(({ article, img, kind }, i) => (
            <Reveal key={article!.slug} delay={i * 110} className="min-w-0 h-full">
              <Link href={`/${kind === "guide" ? "resources" : "blog"}/${article!.slug}`} className="group block h-full min-w-0">
                <article className="rail-photo h-full flex flex-col min-w-0">
                  <div className="rail-img flex-none">
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={img} alt={`${article!.title} — cover photograph`} loading="lazy" />
                    <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                    <div aria-hidden="true" className="photo-scrim" />
                    <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
                      {article!.readingMinutes} min · {kind === "guide" ? "field guide" : "essay"}
                    </p>
                  </div>
                  <div className="p-5 md:p-6 min-w-0 flex flex-col flex-1">
                    <h3 className="font-display font-medium text-[1.0625rem] md:text-[1.125rem] text-ink leading-snug group-hover:text-ink transition-colors">
                      <Scramble text={article!.title} trigger="hover" className="block" duration={520} />
                    </h3>
                    <p className="mt-2 text-small text-ink-2 leading-relaxed line-clamp-3">{article!.dek}</p>
                    <p className="mt-auto pt-3 border-t border-hairline font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 inline-flex items-center gap-2 self-start">
                      read <ArrowRightInline />
                    </p>
                  </div>
                </article>
              </Link>
            </Reveal>
          ))}
        </div>
        <Reveal delay={120}>
          <p className="mt-6 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
            Cover photography — Wikimedia Commons / Unsplash, credited in the media ledger
          </p>
        </Reveal>
      </div>
    </section>
  );
}

/* ------------------------------------------------------- the trust band -- */

const FRAMEWORKS = [
  "OWASP WSTG",
  "NIST SP 800-115",
  "MITRE ATT&CK",
  "SOC 2 evidence",
  "HIPAA surfaces",
  "PCI DSS scope",
  "GDPR data paths",
  "NIS2 reporting",
];

export function FrameworkBand() {
  return (
    <section className="bg-paper-2 hairline-t hairline-b relative">
      <div className="container-h py-14 md:py-16">
        <Reveal>
          <p className="text-center font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3">
            The maps the agents test against
          </p>
        </Reveal>
        <Reveal delay={90}>
          <SpotlightGrid className="mt-6 flex flex-wrap justify-center gap-2.5 max-w-[52rem] mx-auto min-w-0">
            {FRAMEWORKS.map((f) => (
              <span key={f} className="compliance-chip cursor-default">
                <Scramble text={f} trigger="hover" duration={420} />
              </span>
            ))}
          </SpotlightGrid>
        </Reveal>
      </div>
    </section>
  );
}

function ArrowRightInline() {
  return (
    <svg width="1em" height="1em" viewBox="0 0 16 16" fill="none" aria-hidden="true" className="transition-transform duration-200 group-hover:translate-x-1">
      <path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" strokeWidth="1.4" strokeLinecap="square" />
    </svg>
  );
}

/* ------------------------------------------------------------ final cta -- */

export function FinalCta() {
  return (
    <section className="night relative overflow-hidden bg-night">
      <Aurora />
      {/* the estate lattice — interactive: the nodes lean away from the cursor */}
      <div className="absolute inset-0">
        <Constellation tone="night" density={30} className="h-full" linkDist={150} />
      </div>
      {/* the quiet dot plane, night-adapted */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          backgroundImage: "radial-gradient(rgba(239,238,233,0.05) 1px, transparent 1.1px)",
          backgroundSize: "26px 26px",
          maskImage: "linear-gradient(180deg, transparent 6%, black 30%, rgba(0,0,0,0.3) 70%, transparent 96%)",
          WebkitMaskImage: "linear-gradient(180deg, transparent 6%, black 30%, rgba(0,0,0,0.3) 70%, transparent 96%)",
        }}
      />
      <div className="container-h relative pt-section pb-section text-center">
        <Reveal>
          <p className="pill-tag">Pilot cohort 01 — early 2027</p>
          <h2 className="mt-6 display-2 !text-[clamp(2.1rem,4vw,3.5rem)] !leading-[1.08] text-cream max-w-[24ch] mx-auto">
            Put an attacker
            <br />
            on your side.
          </h2>
          <p className="mt-5 mx-auto max-w-[34rem] text-[1.0625rem] leading-[1.65] text-cream-2">
            The first cohort runs continuous, scoped, evidence-first engagements
            with a handful of teams. Bring a surface; leave with the proof.
          </p>
        </Reveal>
        <Reveal delay={140}>
          <div className="mt-8 flex flex-wrap items-center justify-center gap-3">
            <Magnetic strength={6} scale>
              <Btn href="/demo" variant="inverse" arrow>
                Request a pentest
              </Btn>
            </Magnetic>
            <Magnetic strength={4}>
              <Link href="/products/pentest" className="btn btn-ghost">
                See a sample report
              </Link>
            </Magnetic>
          </div>
          <p className="mt-6 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            the cohort promise — <Ticker items={["scope in writing", "proof in every finding", "retests until closed", "one ledger, auditable"]} interval={2300} />
          </p>
        </Reveal>
      </div>
    </section>
  );
}
