import type { Metadata } from "next";
import Link from "next/link";
import { HonestyNote, ClosingCta } from "@/components/page";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Corners } from "@/components/fx/corners";
import { PathScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { FINDINGS } from "@/components/canon";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { Tilt } from "@/components/fx/tilt";
import { CopyChip } from "@/components/fx/copy";
import { DrawIn } from "@/components/fx/draw-in";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { Scramble } from "@/components/fx/scramble";

export const metadata: Metadata = {
  title: "Solutions",
  description:
    "Where Harch fits: startups closing their first enterprise deal, security teams that need continuous coverage, engineering teams that want findings as code, and enterprises that lost the map of their estate.",
  alternates: { canonical: "/solutions" },
};

/* ============================================================================
   THE OPERATIONS ATLAS — the solutions hub with its own art direction.
   One-punch hero ("How would they get in?") · the standard of proof card —
   the rule itself, carried without any demo data · the four situations as
   a numbered index panel · the chooser rows.
   ========================================================================== */

const SOLUTIONS = [
  {
    href: "/solutions/startups",
    kicker: "For startups",
    title: "Your first enterprise deal wants a pentest.",
    text: "The security questionnaire arrives with the deal attached — and nobody on the team owns it. Harch is being built so a team of ten answers with continuous, reproduced findings instead of a rushed annual audit.",
  },
  {
    href: "/solutions",
    kicker: "For security teams",
    title: "An always-on red team, not a longer queue.",
    text: "You already know the open-finding count is a bad metric. Harch is being built to give your program continuous offensive coverage where every finding survives the question: prove it.",
  },
  {
    href: "/solutions",
    kicker: "For engineering teams",
    title: "Findings that arrive as code.",
    text: "A ticket that says “possible vulnerability in auth” costs an afternoon of archaeology. Harch is being built so findings arrive as the line, the why, the diff and the test — objects, not prose.",
  },
  {
    href: "/solutions/enterprise",
    kicker: "For enterprise",
    title: "Nobody can draw the estate anymore.",
    text: "After the fifth acquisition, the map of who-can-reach-what lives in nobody's head. Harch is being built to redraw it — read-only, cross-cloud, verified hop by hop.",
  },
];

const CHOOSER = [
  {
    situation: "An enterprise questionnaire just landed on your desk",
    action: "start with the pentest story",
    href: "/solutions/startups",
  },
  {
    situation: "You own security for a fleet of services",
    action: "start with continuous coverage",
    href: "/solutions",
  },
  {
    situation: "You just want to know what an attacker reaches before Friday",
    action: "talk to us directly",
    href: "/demo",
  },
];

export default function SolutionsPage() {

  return (
    <>
      {/* ---------- the one-punch hero + the standard of proof ---------- */}
      <section id="sec-hero" data-rail-section="the fold" className="bg-dots-paper hairline-b relative overflow-hidden">
        <div className="container-h pt-12 lg:pt-14 pb-12 lg:pb-14">
          <div className="grid lg:grid-cols-[minmax(0,1fr)_460px] gap-12 lg:gap-14 items-center">
            <div className="min-w-0">
              <Reveal>
                <p className="kicker kicker-acid mb-6 flex items-center gap-3">
                  <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-acid shrink-0" />
                  Solutions — four situations, one standard
                </p>
              </Reveal>
              <Reveal delay={60}>
                <h1 className="font-display font-medium text-[clamp(2.375rem,4.45vw,4rem)] leading-[1.07] tracking-[-0.035em] text-ink">
                  <TextSplit text="How would" step={70} as="span" />
                  <br />
                  <TextSplit text="they get in?" step={70} delay={180} as="span" />
                </h1>
              </Reveal>
              <Reveal delay={120}>
                <p className="mt-6 font-mono text-[0.75rem] tracking-[0.18em] uppercase text-ink">
                  Different teams. Same standard of proof.
                </p>
              </Reveal>
              {/* the situations line — the four doors, rotating (chantier 186-B) */}
              <Reveal delay={150}>
                <p className="mt-3 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                  four situations —{" "}
                  <span className="text-ink">
                    <Ticker
                      items={["for startups", "for security teams", "for engineering teams", "for enterprise"]}
                      interval={2200}
                    />
                  </span>
                </p>
              </Reveal>
              <Reveal delay={160}>
                <p className="mt-5 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-none">
                  Harch is being built for teams that ship and need to know — continuously, with
                  evidence — what an attacker would reach today.
                </p>
              </Reveal>
              <Reveal delay={200}>
                <div className="mt-7 flex flex-wrap gap-4">
                  <Magnetic strength={5} scale>
                    <Btn href="/demo" dots>Request access</Btn>
                  </Magnetic>
                  <Magnetic strength={4}>
                    <Btn href="/how-it-works" variant="ghost">How it works</Btn>
                  </Magnetic>
                </div>
              </Reveal>
            </div>

            {/* the standard of proof — night card, leaning into the pointer */}
            <Reveal delay={180} className="min-w-0">
              <Tilt max={4} glare={false} className="min-w-0">
              <figure className="relative m-0 bg-paper border border-hairline-2 p-6 not-prose shadow-[0_18px_44px_-24px_rgba(16,16,20,0.25)]">
                <Corners color="var(--color-ink)" />
                <div className="flex items-center justify-between gap-4 mb-5">
                  <span className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-ink-3">
                    The standard of proof
                  </span>
                  <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3/70">
                    the rule, always
                  </span>
                </div>
                <div className="border border-hairline bg-paper-2 px-4 py-4">
                  <div className="flex items-baseline justify-between gap-4 font-mono text-[0.75rem] tracking-[0.06em] uppercase leading-[1.6]">
                    <span className="text-ink">
                      A finding is a claim — carried by its proof
                    </span>
                    <span className="text-ink-3 shrink-0">or dropped</span>
                  </div>
                  <div className="mt-3 flex flex-wrap items-center gap-2.5">
                    <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-[#1a1817] shrink-0" />
                    <span className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink">
                      request · response · retest — replayable
                    </span>
                    <CopyChip value="A finding is a claim — carried by its proof — or dropped" label="copy the rule" />
                  </div>
                </div>
                <div className="mt-5 grid grid-cols-3 gap-2.5">
                  {[
                    ["The line", true],
                    ["The path", false],
                    ["The replay", false],
                  ].map(([c, hi]) => (
                    <span
                      key={c as string}
                      className={`font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-center py-3 border ${
                        hi
                          ? "border-hairline-2 text-ink"
                          : "border-hairline text-ink-3"
                      }`}
                    >
                      {c as string}
                    </span>
                  ))}
                </div>
                <p className="mt-5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70 leading-[1.7]">
                  No proof. No finding — what doesn&apos;t reproduce is dropped.
                </p>
              </figure>
              </Tilt>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ---------- the index — the atlas rows ---------- */}
      <section id="sec-index" data-rail-section="where Harch fits" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <Reveal className="max-w-3xl mb-12">
            <p className="kicker mb-6">The index</p>
            <h2 className="display-2">
              Where Harch fits.
              <br />
              <span className="muted">Not by industry. By the problem.</span>
            </h2>
          </Reveal>
          <div className="hairline-t">
            {SOLUTIONS.map((s, i) => (
              <Reveal key={s.href} delay={i * 60}>
                <Link href={s.href} className="atlas-row group no-underline">
                  <span className="row-num">0{i + 1}</span>
                  <span className="min-w-0 block">
                    <span className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 block mb-3">
                      <Scramble text={s.kicker} trigger="hover" duration={420} />
                    </span>
                    <span className="block font-display text-[1.375rem] leading-[1.2] text-ink max-w-lg group-hover:underline underline-offset-4 decoration-1">
                      {s.title}
                    </span>
                    <span className="block mt-3 text-[0.9375rem] leading-[1.6] text-ink-2 max-w-xl">
                      {s.text}
                    </span>
                  </span>
                  <ArrowRight className="row-arrow shrink-0 text-ink" />
                </Link>
              </Reveal>
            ))}
          </div>

          {/* the Atlas band (chantier 183) — the sequence every situation
              runs, drawn end to end, beside the estate it runs against:
              one moving line-art plate, one real photograph. The home
              Evidence grammar — no mini-screens, nothing fake. */}
          <Reveal delay={140}>
            <p className="mt-16 max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              Four doors, one grammar — read-only in, proof attached, retest out:
            </p>
          </Reveal>
          <div className="mt-6 grid md:grid-cols-2 gap-5 min-w-0">
            <figure className="m-0 min-w-0">
              <div className="media-frame aspect-[16/10] bg-paper-2">
                <DrawIn dur={1600} className="absolute inset-0">
                  <PathScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
                {/* the live chip — the estate under test, riding its own drift
                    INSIDE the plate (chantier 186-B: framed, captioned, never
                    bleeding past the edges) */}
                <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                  <HoverVideo
                    src="/media/video/loop-serverroom.mp4"
                    poster="/media/video/loop-serverroom-poster.webp"
                    caption="live · the estate"
                    className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                  />
                </Parallax>
              </div>
              <figcaption className="mt-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                connect · probe · prove · retest — whichever door you came in through
              </figcaption>
            </figure>
            <figure className="m-0 min-w-0">
              <PhotoFrame
                src="/media/img/cat-threat.jpg"
                alt="Supercomputer racks photograph"
                tint="soft"
                scrim
                className="aspect-[16/10]"
              >
                <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
                  the estate under test · credited photography
                </p>
              </PhotoFrame>
              <figcaption className="mt-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                Illustrative — the route, drawn; the estate, photographed
              </figcaption>
            </figure>
          </div>
        </div>
      </section>

      {/* ---------- the chooser ---------- */}
      <section id="sec-chooser" data-rail-section="the chooser" className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-5">A quicker way in</p>
            <h2 className="display-2">
              Not sure which one you are?
              <br />
              <span className="muted">Start from the sentence that is true today.</span>
            </h2>
          </Reveal>
          <div className="hairline-t">
            {CHOOSER.map((r, i) => (
              <Reveal key={r.href} delay={i * 80}>
                <Link
                  href={r.href}
                  className="group hairline-b flex flex-wrap items-center justify-between gap-x-8 gap-y-3 py-7 px-2 -mx-2 hover:bg-paper/70 transition-colors"
                >
                  <p className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink max-w-xl">
                    {r.situation}
                  </p>
                  <span className="kicker kicker-acid flex items-center gap-2 group-hover:underline underline-offset-4">
                    <Scramble text={r.action} trigger="hover" duration={420} />
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </span>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <HonestyNote text="Harch is pre-launch. The pilot cohort is deliberately small — every deployment gets founder-level attention." />

        <ClosingCta
          title="Tell us what you're defending."
          sub="One paragraph about your application is enough to start the conversation. If the fit is right, you hear back from a founder — not a form letter."
        />
      </section>
    </>
  );
}
