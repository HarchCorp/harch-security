import Link from "next/link";
import type { ReactNode } from "react";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScatterField } from "@/components/fx/scatter-field";

/* Shared building blocks for marketing pages. */

/* ---------------------------------------------------------------- hero -- */

export function PageHero({
  kicker,
  title,
  titleAccent,
  sub,
  ctas,
  status,
  aside,
  visual,
  paired = false,
}: {
  kicker: string;
  title: string;
  titleAccent?: string;
  sub: string;
  ctas?: ReactNode;
  status?: { tone: "ok" | "high" | "neutral"; label: string; note: string };
  aside?: ReactNode;
  /** optional hero mock rendered beside the headline (stacks on mobile) */
  visual?: ReactNode;
  /** chantier 133 — the 56px paired scale for solutions subpage heroes */
  paired?: boolean;
}) {
  if (visual) {
    return (
      <section className="bg-dots-paper hairline-b relative overflow-hidden">
        <div className="container-h relative pt-12 lg:pt-16 pb-10 lg:pb-12">
          <div className="grid grid-cols-1 lg:grid-cols-[1fr_1.35fr] gap-12 lg:gap-14 items-center">
            <div className="max-w-3xl min-w-0">
              <Reveal>
                <p className="kicker mb-6">{kicker}</p>
              </Reveal>
              <Reveal delay={60}>
                <h1 className="display-1-paired">
                  {title}
                  {titleAccent && (
                    <>
                      <br />
                      <span className="text-[#44403a]">{titleAccent}</span>
                    </>
                  )}
                </h1>
              </Reveal>
              <Reveal delay={140}>
                <p className="mt-7 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-2xl">{sub}</p>
              </Reveal>
              {status && (
                <Reveal delay={200}>
                  <div className="mt-8 flex flex-wrap items-center gap-3">
                    <Chip tone={status.tone}>{status.label}</Chip>
                    <span className="text-small muted">{status.note}</span>
                  </div>
                </Reveal>
              )}
              {ctas && (
                <Reveal delay={220}>
                  <div className="mt-9 flex flex-wrap gap-4">{ctas}</div>
                </Reveal>
              )}
            </div>
            <Reveal delay={180} className="min-w-0">
              {visual}
              <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 text-right">
                Illustrative — Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>
    );
  }
  return (
    <section className={`${paired ? "bg-dots-paper-wide" : "bg-dots-paper"} hairline-b`}>
      <div className={`container-h ${paired ? "pt-20 lg:pt-28" : "pt-16 lg:pt-24"} pb-12 lg:pb-16`}>
        <div className={`grid grid-cols-1 ${paired ? "lg:grid-cols-[minmax(0,1fr)_400px]" : "lg:grid-cols-[minmax(0,1fr)_360px]"} gap-12 lg:gap-16 items-start`}>
          <div className="max-w-3xl min-w-0">
            <Reveal>
              <p className="kicker mb-6">{kicker}</p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className={paired ? "display-1-paired !text-[clamp(2.4rem,4.1vw,3.75rem)]" : "display-1"}>
                {title}
                {titleAccent && (
                  <>
                    <br />
                    <span className="text-[#44403a]">{titleAccent}</span>
                  </>
                )}
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">{sub}</p>
            </Reveal>
            {status && (
              <Reveal delay={200}>
                <div className="mt-8 flex flex-wrap items-center gap-3">
                  <Chip tone={status.tone}>{status.label}</Chip>
                  <span className="text-small muted">{status.note}</span>
                </div>
              </Reveal>
            )}
            {ctas && (
              <Reveal delay={220}>
                <div className="mt-9 flex flex-wrap gap-4">{ctas}</div>
              </Reveal>
            )}
          </div>
          {aside && <div className="hidden lg:block">{aside}</div>}
        </div>
      </div>
    </section>
  );
}

/* ---------------------------------------------------------- section head -- */

export function SectionHead({
  kicker,
  title,
  accent,
  sub,
  night = false,
}: {
  kicker: string;
  title: string;
  accent?: string;
  sub?: string;
  night?: boolean;
}) {
  return (
    <Reveal className="max-w-3xl mb-12">
      <p className={`kicker mb-5 ${night ? "kicker-acid" : ""}`}>{kicker}</p>
      <h2 className={`display-2 ${night ? "text-cream" : ""}`}>
        {title}
        {accent && (
          <>
            <br />
            <span className={night ? "text-cream-2" : "muted"}>{accent}</span>
          </>
        )}
      </h2>
      {sub && (
        <p className={`mt-5 text-body ${night ? "muted-2" : "muted-2"} max-w-2xl`}>{sub}</p>
      )}
    </Reveal>
  );
}

/* ------------------------------------------------------------ features -- */

export function FeatureRow({
  n,
  title,
  text,
  night = false,
}: {
  n: string;
  title: string;
  text: string;
  night?: boolean;
}) {
  return (
    <Reveal>
      <div className={`flex gap-5 sm:gap-7 py-7 ${night ? "" : ""}`}>
        <span className={`font-mono text-[0.8125rem] pt-1.5 shrink-0 ${night ? "text-cream-3" : "text-ink-3"}`}>
          {n}
        </span>
        <div>
          <p className={`font-display text-[1.1875rem] mb-2 ${night ? "text-cream" : "text-ink"}`}>{title}</p>
          <p className={`text-small leading-relaxed max-w-xl ${night ? "muted-2" : "muted-2"}`}>{text}</p>
        </div>
      </div>
    </Reveal>
  );
}

export function FeatureGrid({
  items,
  night = false,
}: {
  items: { n: string; title: string; text: string }[];
  night?: boolean;
}) {
  return (
    <div className="grid md:grid-cols-3 gap-x-8 gap-y-10">
      {items.map((it, i) => (
        <Reveal key={it.n} delay={i * 90}>
          <p className={`font-mono text-[0.75rem] mb-3 ${night ? "text-cream-3" : "text-ink-3"}`}>{it.n}</p>
          <p className={`font-display text-[1.0625rem] mb-2 ${night ? "text-cream" : "text-ink"}`}>{it.title}</p>
          <p className={`text-small leading-relaxed ${night ? "text-cream-2/85" : "muted-2"}`}>{it.text}</p>
        </Reveal>
      ))}
    </div>
  );
}

/* --------------------------------------------------------- cross linker -- */

const FOUR_WAYS = [
  { href: "/platform/black-box", label: "Black-box pentest" },
  { href: "/platform/white-box", label: "White-box analysis" },
  { href: "/platform/code-review", label: "Continuous code review" },
  { href: "/platform/cloud", label: "Cloud attack paths" },
];

export function CrossLinker({ current }: { current?: string }) {
  return (
    <section className="bg-paper-2 hairline-b">
      <div className="container-h py-16 lg:py-20">
        <Reveal className="mb-10">
          <p className="kicker mb-4">One platform, four ways in</p>
          <h2 className="display-3">
            Outside, inside, at every merge — <span className="muted">and across the estate.</span>
          </h2>
        </Reveal>
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {FOUR_WAYS.map((w, i) => {
            const here = w.href === current;
            const inner = (
              <>
                <p className="font-display text-[1rem] flex items-center gap-3">
                  {w.label}
                  {here && <Chip tone="proof">you&apos;re here</Chip>}
                </p>
                <ArrowRight
                  className={`mt-4 transition-all ${here ? "text-acid-2" : "text-ink-3 group-hover:text-ink group-hover:translate-x-1"}`}
                />
              </>
            );
            return (
              <Reveal key={w.href} delay={i * 70}>
                {here ? (
                  <div className="panel-raised p-5 h-full flex flex-col justify-between border-acid-2/60">
                    {inner}
                  </div>
                ) : (
                  <Link href={w.href} className="group panel p-5 h-full flex flex-col justify-between hover:border-hairline-2 transition-colors">
                    {inner}
                  </Link>
                )}
              </Reveal>
            );
          })}
        </div>
      </div>
    </section>
  );
}

/* ----------------------------------------------------------- closing cta -- */

export function ClosingCta({
  title,
  accent,
  sub,
  secondary,
}: {
  title: string;
  accent?: string;
  sub?: string;
  secondary?: { label: string; href: string };
}) {
  /* No Reveal here — the money section renders unconditionally (chantier 126:
     a missed observer transition left it as an empty dark band). */
  return (
    <section className="night bg-night relative overflow-hidden">
      {/* the particle field — every closing band breathes (chantier 129) */}
      <ScatterField tone="night" />
      <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            {title}
            {accent && (
              <>
                <br />
                <span className="text-cream-3">{accent}</span>
              </>
            )}
          </h2>
          {sub && <p className="mt-5 text-body muted-2 max-w-xl mx-auto">{sub}</p>}
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href={secondary?.href ?? "/status"} variant="ghost">{secondary?.label ?? "Platform status"}</Btn>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
      </div>
    </section>
  );
}

/* ------------------------------------------------------------- faq used on pages -- */

export function FaqBlock({ items }: { items: { q: string; a: string }[] }) {
  /* Visible FAQ + matching FAQPage JSON-LD (chantier 126 — the schema was
     missing; every engine that reads it gets the same honest answers). */
  const faqJsonLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
  return (
    <section className="bg-paper hairline-b">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(faqJsonLd) }}
      />
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions, answered</p>
            <h2 className="display-3">
              The honest answers.
            </h2>
          </Reveal>
          <Reveal delay={100}>
            <div className="hairline-t">
              {items.map((f, i) => (
                <details key={i} className="hairline-b group">
                  <summary className="flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink list-none">
                    {f.q}
                    <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0 mt-1" aria-hidden="true">
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-6 text-small muted-2 leading-relaxed max-w-2xl">{f.a}</p>
                </details>
              ))}
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* --------------------------------------------------- honest note banner -- */

export function HonestyNote({ text }: { text: string }) {
  return (
    <div className="container-h -mt-2 mb-10">
      <p className="inline-flex flex-wrap items-center gap-3 border border-hairline-2 bg-paper-2 rounded-[3px] px-4 py-3 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
        <span className="w-1.5 h-1.5 rounded-full bg-acid-2 shrink-0" aria-hidden="true" />
        {text}
      </p>
    </div>
  );
}
