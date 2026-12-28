import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { WRITING, GUIDES } from "@/lib/content/articles";
import { Aurora } from "@/components/fx/aurora";
import { PhotoFrame } from "@/components/fx/photo";

/* Home sections, Atlas edition (chantier 181) — the research rail now
   carries real cover photography (editorial, credited); the trust band
   names the frameworks and methodologies the work is held to; the final
   CTA is the page's single night moment — blue-lit, aurora, honest. */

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
              className="inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-[#2244ee] hover:text-[#1a35c7] transition-colors"
            >
              All research <span aria-hidden="true">→</span>
            </Link>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid md:grid-cols-3 gap-5 lg:gap-6 min-w-0">
          {picks.map(({ article, img, kind }, i) => (
            <Reveal key={article!.slug} delay={i * 110} className="min-w-0">
              <Link href={`/${kind === "guide" ? "resources" : "blog"}/${article!.slug}`} className="group block min-w-0">
                <article className="rail-photo min-w-0">
                  <div className="rail-img">
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={img} alt={`${article!.title} — cover photograph`} loading="lazy" />
                    <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                    <div aria-hidden="true" className="photo-scrim" />
                    <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(11,16,36,0.85)]">
                      {article!.readingMinutes} min · {kind === "guide" ? "field guide" : "essay"}
                    </p>
                  </div>
                  <div className="p-5 md:p-6 min-w-0">
                    <h3 className="font-display font-medium text-[1.0625rem] md:text-[1.125rem] text-ink leading-snug group-hover:text-[#2244ee] transition-colors">
                      {article!.title}
                    </h3>
                    <p className="mt-2 text-small text-ink-2 leading-relaxed line-clamp-3">{article!.dek}</p>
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
          <div className="mt-6 flex flex-wrap justify-center gap-2.5 max-w-[52rem] mx-auto min-w-0">
            {FRAMEWORKS.map((f) => (
              <span key={f} className="compliance-chip">{f}</span>
            ))}
          </div>
        </Reveal>
      </div>
    </section>
  );
}

/* ------------------------------------------------------------ final cta -- */

export function FinalCta() {
  return (
    <section className="night relative overflow-hidden bg-night">
      <Aurora />
      {/* the quiet dot plane, night-adapted */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          backgroundImage: "radial-gradient(rgba(239,241,248,0.05) 1px, transparent 1.1px)",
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
            <Btn href="/demo" variant="inverse" arrow>
              Request a pentest
            </Btn>
            <Link href="/products/pentest" className="btn btn-ghost">
              See a sample report
            </Link>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
