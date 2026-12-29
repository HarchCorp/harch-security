import { HeroCanvas } from "@/components/fx/hero-canvas";
import { PixelBand } from "@/components/fx/pixel-band";
import Link from "next/link";
import type { ReactNode } from "react";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScatterField } from "@/components/fx/scatter-field";
import { PixelField } from "@/components/fx/pixel-field";

/* Shared building blocks for marketing pages. */

/* ---------------------------------------------------------------- hero -- */

export function PageHero({
  kicker,
  title,
  titleAccent,
  accentInline = false,
  sub,
  ctas,
  status,
  aside,
  visual,
  below,
  paired = false,
  heroTone = "night",
  scale = "xl",
  layout = "stack",
  bottom = "air",
}: {
  kicker?: string;
  title: string;
  titleAccent?: string;
  /** chantier 137 — single-line two-tone titles (the reference's pr-review
      headline carries the muted half inside the same line) */
  accentInline?: boolean;
  sub: string;
  ctas?: ReactNode;
  status?: { tone: "ok" | "high" | "neutral"; label: string; note: string };
  aside?: ReactNode;
  /** optional hero mock rendered under the CTA row, cropped at the fold */
  visual?: ReactNode;
  /** chantier 180 — an index strip rendered under the CTA row (the
      products hub's fold now shows the platform surface itself) */
  below?: ReactNode;
  /** chantier 135 — solutions subpage heroes use the light compact scale */
  paired?: boolean;
  /** chantier 135 — per-page hero tone, matching the reference page-by-page */
  heroTone?: "night" | "light";
  /** chantier 135 — 108px display for the reference's largest light heroes */
  scale?: "xl" | "xxl";
  /** chantier 135 r2 — asymmetric split hero (white-box / cloud grammar:
      left headline column, window below-right bleeding off the right edge) */
  layout?: "stack" | "split";
  /** chantier 180 — "air" keeps the measured 300/380px field below the
      CTAs; "tight" closes it when the page carries no window mock */
  bottom?: "air" | "tight";
}) {
  if (visual && layout === "split") {
    /* The asymmetric hero — measured on the reference's white-box and
       cloud-security pages: left-aligned display headline in the left
       ~52%, sub + CTAs under it; the product window starts below the
       headline baseline, offset right, bleeding off the viewport's right
       edge, with a floating provenance card overlapping its lower-left. */
    return (
      <section className="bg-paper hairline-b relative overflow-hidden">
        {/* the dotted panel behind the window — the reference's light field */}
        <div
          aria-hidden="true"
          className="pointer-events-none absolute right-0 top-16 bottom-0 w-[60%] bg-dots-paper max-lg:top-8 max-lg:w-[52%] max-lg:opacity-50"
          style={{
            maskImage: "linear-gradient(to left, black 55%, transparent 96%)",
            WebkitMaskImage: "linear-gradient(to left, black 55%, transparent 96%)",
            opacity: 0.65,
          }}
        />
        <div className="relative pt-10 lg:pt-12 pb-0 container-h lg:px-10 lg:min-h-[1100px]">
          {/* the window — absolutely placed like the reference: begins below the
              headline baseline at ~x34%, and bleeds off the right viewport edge */}
          <Reveal delay={180} className="lg:absolute lg:top-[390px] lg:left-[40%] lg:right-[-5rem] z-0">
            <div className="relative">
              {/* auto height at lg — the window shows the whole mock (the
                  fixed crop amputated 190–330px at mobile, chantier 141 D-01);
                  chantier 142 (B2-03): below lg the reference's glimpse
                  grammar — the mock's opening region in a capped strip with
                  a bottom fade, never a full reflow */}
              <div className="relative overflow-hidden max-lg:h-[320px] sm:max-lg:h-[360px]">
                {visual}
                <div
                  aria-hidden="true"
                  className="lg:hidden pointer-events-none absolute inset-x-0 bottom-0 h-[96px]"
                  style={{ background: "linear-gradient(to bottom, transparent, rgba(244,244,245,0.96))" }}
                />
              </div>
              {/* the provenance card — overlapping the window's lower-left */}
              <div className="hidden lg:flex absolute -bottom-5 -left-10 z-10 night rounded-[3px] border border-nline-2 bg-night-3 px-4 py-3 shadow-[0_24px_56px_-16px_rgba(0,0,0,0.65)] font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3" aria-hidden="true">
                <span className="text-cream-2">meridian/payments-api</span>
                <span>·</span>
                <span>introduced in PR #482</span>
              </div>
            </div>
          </Reveal>
          <div className="relative z-10 grid gap-8 lg:max-w-[52%] lg:pt-2">
            <div className="min-w-0 max-w-[44rem]">
              <Reveal delay={60}>
                <h1 className="display-xl text-ink text-balance">
                  {title}
                  {titleAccent && (
                    <>
                      <br />
                      <span className="text-ink-3">{titleAccent}</span>
                    </>
                  )}
                </h1>
              </Reveal>
              <Reveal delay={140}>
                <p className="mt-5 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-[27rem]">{sub}</p>
              </Reveal>
              {ctas && (
                <Reveal delay={200}>
                  <div className="mt-6 flex flex-wrap gap-3">{ctas}</div>
                </Reveal>
              )}
              <Reveal delay={240}>
                <div className="mt-5 flex flex-wrap items-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 max-w-[26rem]">
                  {status && (
                    <span className="flex items-center gap-2.5">
                      <span className={`inline-block w-[6px] h-[6px] ${status.tone === "ok" ? "bg-[var(--color-ok)]" : "bg-[var(--color-ink-3)]"}`} aria-hidden="true" />
                      <span>{status.label} — {status.note}</span>
                    </span>
                  )}
                  <span>Illustrative — Meridian is a fictional target</span>
                </div>
              </Reveal>
            </div>
          </div>
        </div>
      </section>
    );
  }
  if (paired) {
    /* Chantier 137 — the paired hero with a visual: the reference's
       solutions-subpage grammar — text column left (the 64px display),
       the framed product card right, the pixel band under both. Without
       a visual it stays the compact light hub hero. */
    if (visual) {
      return (
        <section className="bg-paper hairline-b relative overflow-hidden">
          <div
            aria-hidden="true"
            className="pointer-events-none absolute right-0 top-0 h-full w-[46%] bg-dots-paper max-lg:opacity-45"
            style={{
              maskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
              WebkitMaskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
              opacity: 0.55,
            }}
          />
          <div className="container-h relative pt-12 lg:pt-16 pb-0">
            <div className="grid lg:grid-cols-[1.15fr_1fr] gap-10 lg:gap-14 items-start">
              <div className="min-w-0 pb-12 lg:pb-16">
                <Reveal>
                  <p className="kicker mb-5 flex items-center gap-2">
                    <span className="w-[7px] h-[7px] bg-ink inline-block" aria-hidden="true" />
                    {kicker}
                  </p>
                </Reveal>
                <Reveal delay={60}>
                  {/* chantier 142 (A1-12): the two-tone h1 grammar — the accent
                      breaks to its own muted line, and the paired heroes run
                      the reference's solutions display scale (48px in the
                      ~576px column) so the headline reads as display, not
                      as a five-line paragraph */}
                  <h1 className="display-1 !text-[clamp(2rem,3.4vw,3rem)] text-ink text-balance max-w-[36rem]">
                    {title}
                    {titleAccent && (
                      <span className="block text-ink-3">{titleAccent}</span>
                    )}
                  </h1>
                </Reveal>
                <Reveal delay={140}>
                  <p className="mt-6 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-[34rem]">{sub}</p>
                </Reveal>
                {ctas && (
                  <Reveal delay={200}>
                    <div className="mt-7 flex flex-wrap gap-3">{ctas}</div>
                  </Reveal>
                )}
                {status && (
                  <Reveal delay={240}>
                    <div className="mt-6 flex flex-wrap items-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                      <span className="inline-block w-[6px] h-[6px] bg-ink-3" aria-hidden="true" />
                      <span>{status.label}</span>
                      <span>{status.note}</span>
                    </div>
                  </Reveal>
                )}
              </div>
              <Reveal delay={160} className="min-w-0 lg:pt-10 pb-10 lg:pb-14">
                {visual}
                {/* the living hero field — chantier 140: the reference's
                    solutions-subpage canvas (a stepping route scene, not a
                    static illustration) as the band under the product card */}
                <div className="relative mt-6 h-[180px] sm:h-[220px] lg:h-[260px] border border-hairline-2 bg-paper overflow-hidden">
                  <HeroCanvas height={260} />
                  {/* the frame's corner ticks — the ways-card crop grammar */}
                  {["tl", "tr", "bl", "br"].map((pos) => {
                    const posCls =
                      pos === "tl" ? "top-2 left-2 border-t border-l"
                      : pos === "tr" ? "top-2 right-2 border-t border-r"
                      : pos === "bl" ? "bottom-2 left-2 border-b border-l"
                      : "bottom-2 right-2 border-b border-r";
                    return (
                      <span key={pos} aria-hidden="true" className={`pointer-events-none absolute w-[14px] h-[14px] border-ink-2 opacity-60 ${posCls}`} />
                    );
                  })}
                </div>
              </Reveal>
            </div>
          </div>
        </section>
      );
    }
    return (
      <section className="bg-paper hairline-b relative overflow-hidden">
        {/* the dither ridge — the light hero's floating object */}
        <div
          aria-hidden="true"
          className="pointer-events-none absolute right-0 top-0 h-full w-[46%] bg-dots-paper max-lg:opacity-45"
          style={{
            maskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
            WebkitMaskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
            opacity: 0.55,
          }}
        />
        <div className="container-h relative pt-12 lg:pt-16 pb-10 lg:pb-12">
          <Reveal>
            <p className="kicker mb-5">{kicker}</p>
          </Reveal>
          <Reveal delay={60}>
            <h1 className="display-1 text-ink text-balance max-w-4xl">
              {title}
              {titleAccent && (
                <>
                  {" "}
                  <span className="text-ink-3">{titleAccent}</span>
                </>
              )}
            </h1>
          </Reveal>
          <Reveal delay={140}>
            <p className="mt-6 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-xl">{sub}</p>
          </Reveal>
          {status && (
            <Reveal delay={200}>
              <div className="mt-7 flex flex-wrap items-center gap-3">
                <Chip tone={status.tone}>{status.label}</Chip>
                <span className="text-small muted">{status.note}</span>
              </div>
            </Reveal>
          )}
          {ctas && (
            <Reveal delay={220}>
              <div className="mt-8 flex flex-wrap gap-4">{ctas}</div>
            </Reveal>
          )}
        </div>
      </section>
    );
  }
  if (visual) {
    /* Chantier 135 — the product-hero grammar, reconstructed from the
       reference: centered display at the measured 90–108px/400 scale,
       subtext at ~640px, the CTA pair, and the product window at ~77%
       viewport width, CROPPED at the section boundary like the reference
       (the window never shows its bottom edge in the hero). */
    const light = heroTone === "light";
    const h1cls = scale === "xxl" ? "display-xl !text-[clamp(3rem,7.5vw,6.75rem)]" : "display-xl";
    return (
      <section
        className={`${light ? "bg-paper" : "night bg-night"} hairline-b relative overflow-hidden`}
      >
        {light ? (
          /* the light hero's floating object — the dither ridge */
          <div
            aria-hidden="true"
            className="pointer-events-none absolute right-0 top-0 h-full w-[44%] bg-dots-paper max-lg:opacity-45"
            style={{
              maskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
              WebkitMaskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
              opacity: 0.5,
            }}
          />
        ) : (
          <>
          {/* the living field — the reference's product pages carry the
              same animated halftone mosaic as the home, page-wide */}
          <PixelField variant="hero" beamDeg={24} />
          {/* depth — the twin radial glows, concentrated under the window */}
          <div
            aria-hidden="true"
            className="pointer-events-none absolute inset-0"
            style={{
              background:
                "radial-gradient(880px 460px at 50% 78%, rgba(255,255,255,0.075), transparent 60%), radial-gradient(640px 380px at 12% 24%, rgba(255,255,255,0.045), transparent 58%)",
            }}
          />
          </>
        )}
        <div className="container-h relative pt-8 lg:pt-12 text-center">
          <Reveal delay={60}>
            <h1 className={`${h1cls} ${light ? "text-ink" : "text-cream"} text-balance mx-auto`}>
              {title}
              {titleAccent && accentInline && (
                <> <span className={light ? "text-ink-3" : "text-[#c5c7cd]"}>{titleAccent}</span></>
              )}
              {titleAccent && !accentInline && (
                <>
                  <br />
                  <span className={light ? "text-ink-3" : "text-[#c5c7cd]"}>{titleAccent}</span>
                </>
              )}
            </h1>
          </Reveal>
          <Reveal delay={140}>
            <p className={`mt-5 text-[1.0625rem] leading-[1.6] ${light ? "text-ink-2" : "text-cream-2"} max-w-[40rem] mx-auto`}>{sub}</p>
          </Reveal>
          {ctas && (
            <Reveal delay={200}>
              <div className="mt-6 flex flex-wrap justify-center gap-3">{ctas}</div>
            </Reveal>
          )}
          {/* the meta line — chantier 137: the reference's product heroes carry
              no eyebrow and no chip row; Harch's honesty rides as one quiet
              mono line (status note + the illustrative caption) */}
          <Reveal delay={240}>
            <div className={`mt-6 flex flex-wrap items-center justify-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase ${light ? "text-ink-3" : "text-cream-3"}`}>
              {status && (
                <span className="flex items-center gap-2.5">
                  <span className={`inline-block w-[6px] h-[6px] ${status.tone === "ok" ? "bg-[var(--color-ok)]" : "bg-[var(--color-ink-3)]"}`} aria-hidden="true" />
                  <span>{status.label} — {status.note}</span>
                </span>
              )}
              <span>Illustrative — Meridian is a fictional target</span>
            </div>
          </Reveal>
          {/* the window — the reference's measured geometry: the mock rides
              a light-gray frame card (its heroCenterStage), ~1240px wide,
              cropped mid-window at the section floor */}
          <Reveal delay={260} className="min-w-0">
            <div className="mx-auto mt-4 w-full max-w-[1240px]">
              <div className={`${light ? "bg-paper-2" : "bg-night-2/60"} rounded-[8px] p-2 sm:p-2.5 shadow-[0_18px_50px_-30px_rgba(16,16,20,0.4)]`}>
                {/* auto height at lg — the window fits its mock (chantier 141
                    D-01; the fixed 420/480/520 crop cut 73–331px of console
                    content). chantier 142 (B2-03): below lg the glimpse
                    grammar — a capped strip with a bottom fade instead of the
                    full-mock reflow */}
                <div className={`relative overflow-hidden rounded-[6px] max-lg:h-[300px] sm:max-lg:h-[340px] md:max-lg:h-[380px]`}>
                  {visual}
                  <div
                    aria-hidden="true"
                    className="lg:hidden pointer-events-none absolute inset-x-0 bottom-0 h-[88px]"
                    style={{
                      background: light
                        ? "linear-gradient(to bottom, transparent, var(--color-paper-2))"
                        : "linear-gradient(to bottom, transparent, rgba(12,13,16,0.92))",
                    }}
                  />
                </div>
              </div>
            </div>
          </Reveal>
        </div>
      </section>
    );
  }
  /* Chantier 135 — product pages without a window carry the same centered
     hero grammar at the 90px scale; the tone follows the reference page. */
  const lightStd = heroTone === "light";
  return (
    <section
      className={`${lightStd ? "bg-paper" : "night bg-night"} relative overflow-hidden hairline-b`}
    >
      {/* the living field — the animated halftone mosaic, gathering dense
          toward the lower left exactly as the reference's field page does */}
      {/* chantier 180 v2 — glyphs off on the exposed stack-hero fields: the
          audit read the faint code fragments as "illegible ghosted labels,
          broken rendering" on the hubs where the field is the whole hero */}
      {!lightStd && <PixelField variant="hero" beamDeg={24} glyphs={false} />}
      {!lightStd && (
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0"
          style={{
            background:
              "radial-gradient(760px 420px at 50% 64%, rgba(255,255,255,0.07), transparent 62%), radial-gradient(560px 340px at 10% 22%, rgba(255,255,255,0.045), transparent 58%)",
          }}
        />
      )}
      {lightStd && (
        <div
          aria-hidden="true"
          className="pointer-events-none absolute right-0 top-0 h-full w-[44%] bg-dots-paper max-lg:opacity-45"
          style={{
            maskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
            WebkitMaskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
            opacity: 0.5,
          }}
        />
      )}
      {/* chantier 180 v3 (D8) — the stack-hero text pool: the hub audits
          caught the subhead and the pre-pilot badge sinking into the dot
          field. A dark pool behind the whole text column (kicker → CTAs)
          restores the reading surface on the night stack heroes. v4: the
          pool deepens to 0.66 — the 0.55 pass still let the canvas dots
          punch through the subhead glyphs.
          Chantier 187 (E, debt 1 of the 180): +1 notch — the 180's own
          audit left the sub's second line ("a repository") at the pool's
          fading edge. The gradient widens 800→880px, sinks 38→41%, the
          fade band 74→77%, the field 85→92%: the whole CTA column now
          sits on the ink, "a repository" included. */}
      {!lightStd && (
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-x-0 top-0 z-[1] h-[92%]"
          style={{
            background:
              "radial-gradient(880px 560px at 50% 41%, rgba(10,11,14,0.66), transparent 77%)",
          }}
        />
      )}
      <div className={`container-h relative z-[2] pt-12 lg:pt-16 text-center ${
        bottom === "tight" ? "pb-[96px] lg:pb-[112px]" : "pb-[300px] lg:pb-[380px]"
      }`}>
        {kicker && (
          <Reveal>
            <p className="kicker mb-6">{kicker}</p>
          </Reveal>
        )}
        <Reveal delay={60}>
          <h1 className={`display-xl ${lightStd ? "text-ink" : "text-cream"} text-balance mx-auto`}>
            {title}
            {titleAccent && (
              <>
                <br />
                <span className={lightStd ? "text-ink-3" : "text-[#c5c7cd]"}>{titleAccent}</span>
              </>
            )}
          </h1>
        </Reveal>
        <Reveal delay={140}>
          <p className={`mt-6 text-[1.0625rem] leading-[1.65] text-pretty ${lightStd ? "text-ink-2" : "text-[#d4d7de]"} max-w-[40rem] mx-auto`}>{sub}</p>
        </Reveal>
        {status && (
          <Reveal delay={200}>
            <div className="mt-7 flex flex-wrap items-center justify-center gap-3">
              <Chip tone={status.tone}>{status.label}</Chip>
              <span className={`text-small ${lightStd ? "muted" : "night-muted"}`}>{status.note}</span>
            </div>
          </Reveal>
        )}
        {ctas && (
          <Reveal delay={220}>
            <div className="mt-8 flex flex-wrap justify-center gap-4">{ctas}</div>
          </Reveal>
        )}
        {below && (
          <Reveal delay={280}>
            <div className="mt-12 text-left">{below}</div>
          </Reveal>
        )}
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
          {/* chantier 187 (B) — the numbered rows answer the pointer: the
              index inks and the hairline draws under the title. The house
              register — affirmed, never loud. */}
          <div className="group">
            <p className={`font-mono text-[0.75rem] mb-3 transition-colors duration-150 ${night ? "text-cream-3 group-hover:text-acid-night" : "text-ink-3 group-hover:text-ink"}`}>{it.n}</p>
            <p className={`font-display text-[1.0625rem] mb-2 ${night ? "text-cream" : "text-ink"}`}>
              {it.title}
              <span aria-hidden="true" className={`block h-px w-0 mt-2 transition-[width] duration-300 ${night ? "bg-nline-2 group-hover:w-10" : "bg-hairline-2 group-hover:w-10"}`} />
            </p>
            <p className={`text-small leading-relaxed ${night ? "text-cream-2/85" : "muted-2"}`}>{it.text}</p>
          </div>
        </Reveal>
      ))}
    </div>
  );
}

/* --------------------------------------------------------- cross linker -- */

const FOUR_WAYS = [
  { href: "/products/black-box-pentest", label: "Black-box pentest" },
  { href: "/products/white-box-pentest", label: "White-box analysis" },
  { href: "/products/pr-review", label: "Continuous code review" },
  { href: "/products/cloud-security", label: "Cloud attack paths" },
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
    <>
      {/* the light page hands into the night closing band through the
          reference's 64px brick divider (chantier 139) */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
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
            <Btn href="/demo" dots>Request access</Btn>
            <Btn href={secondary?.href ?? "/how-it-works"} variant="ghost">{secondary?.label ?? "How it works"}</Btn>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
      </div>
    </section>
    </>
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
                  <summary className="faq-q flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink-2 list-none">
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
