import type { Metadata } from "next";
import Link from "next/link";
import { SectionHead, FeatureRow, FeatureGrid, CrossLinker, ClosingCta } from "@/components/page";
import { HeroPair, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Corners } from "@/components/fx/corners";
import { PixelField } from "@/components/fx/pixel-field";
import { PixelBand } from "@/components/fx/pixel-band";
import { ProofReplay } from "@/components/mocks/proof-replay";
import { ConsoleApp } from "@/components/mocks/console-app";
import { SessionForm } from "@/components/demo/session-form";
import { AgentDesk } from "@/components/demo/agent-desk";

export const metadata: Metadata = {
  title: "The walkthrough — watch one run, end to end",
  description:
    "The Harch demo, done honestly: replay finding F-001's recorded evidence one press at a time, operate the agent's desk — interrogate the corpus, verify the evidence chain from the bytes, argue the severity — then book a thirty-minute live walkthrough on your own app — read-only, scope in writing.",
  alternates: { canonical: "/demo" },
};

/* ------------------------------------------------------------------ hero --
   The demo page's hero follows the home hero's grammar — the night field,
   the centered display, then the product window in flow, not cropped: the
   instrument is interactive at every breakpoint, so it never rides a
   glimpse strip. */

function DemoHero() {
  return (
    <section className="night bg-night relative overflow-hidden">
      <PixelField variant="hero" beamDeg={26} />
      {/* the halo trio — the hero's lit sphere */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          background:
            "radial-gradient(760px 420px at 50% 24%, rgba(255,255,255,0.11), transparent 62%), radial-gradient(820px 560px at 12% 92%, rgba(255,255,255,0.14), transparent 64%)",
        }}
      />
      <div className="container-h relative z-[2] pt-14 lg:pt-20 pb-10 lg:pb-14 text-center">
        <div className="relative inline-flex mb-6 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
          <Corners className="hidden sm:block" color="var(--color-cream-2)" offset={-6} />
          <p className="flex items-center justify-center gap-2.5 px-3.5 font-mono text-[0.75rem] tracking-[0.08em] uppercase text-cream-2">
            <span className="hidden sm:inline">The demo — five minutes alone, thirty with the founder</span>
            <span className="sm:hidden">The demo</span>
          </p>
        </div>
        <h1 className="display-xl text-cream text-balance mx-auto h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
          Watch one run,
          <br />
          <span className="text-[#c5c7cd]">end to end.</span>
        </h1>
        <p
          className="mt-6 text-[1.0625rem] leading-[1.65] text-cream-2 max-w-[40rem] mx-auto h-rise"
          style={{ "--d": "220ms" } as React.CSSProperties}
        >
          The product is a standard of proof, so the demo is proof: replay a recorded finding
          like an operator, sit at the agent&apos;s desk and interrogate the corpus yourself, then
          book the live session if the format is the one you want.
        </p>
        <div
          className="mt-8 flex flex-wrap justify-center gap-4 h-rise"
          style={{ "--d": "320ms" } as React.CSSProperties}
        >
          <HeroPair primary="Book the walkthrough" primaryHref="/demo#book" secondary="How it works" secondaryHref="/how-it-works" />
        </div>
        <p
          className="mt-7 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3 h-rise"
          style={{ "--d": "400ms" } as React.CSSProperties}
        >
          Pre-pilot — cohort 01 · early 2027 · read-only by design
        </p>
      </div>

      {/* the instrument — in flow, interactive at every size */}
      <div className="container-h relative z-[2] pb-16 lg:pb-24">
        <div className="mx-auto max-w-4xl h-rise" style={{ "--d": "480ms" } as React.CSSProperties}>
          <ProofReplay />
        </div>
      </div>
    </section>
  );
}

/* --------------------------------------------------------------- content -- */

const STANDARD = [
  {
    n: "01",
    title: "Prove before prioritizing",
    text: "A finding counts only when reproduced end to end, from a clean session. The replay you just stepped through is the rule, not a feature.",
  },
  {
    n: "02",
    title: "Preserve the path",
    text: "The chain — how it got in, what it reached — is the deliverable. A vulnerability without its path is a headline without the article.",
  },
  {
    n: "03",
    title: "Retest the fix",
    text: "A finding closes when the replayed proof fails — not when someone believes the patch. The machine holds the fix to the same standard.",
  },
];

const CONSOLE_LINKS = [
  { label: "This console, real — walk the workspace yourself", href: "/products" },
  { label: "The run the instrument came from — the whole record", href: "/demo#desk-graph" },
  { label: "The agent's desk — the instruments, live", href: "/demo#desk" },
  { label: "The sample report behind this console", href: "/products/pentest#sample-report" },
  { label: "How a run is scoped", href: "/how-it-works" },
  { label: "The standard, published at the lab", href: "/blog" },
];

const AGENDA = [
  {
    n: "01",
    title: "Your target, not our deck",
    text: "The session runs against an app you choose — staging first, production only if you say so. Read-only from the first request, scope in writing before it.",
  },
  {
    n: "02",
    title: "One finding, end to end",
    text: "From the request that reached it to the retest that closes it — the same instrument you operated above, running live on your scope.",
  },
  {
    n: "03",
    title: "What is real today",
    text: "The engine's current state, the pilot cohort terms, what is planned and what is built — the status list, not roadmap theater.",
  },
  {
    n: "04",
    title: "The questions you came with",
    text: "The stack, the compliance deadline, the pricing shape — asked and answered in the open, by the person building the machine.",
  },
];

/* ------------------------------------------------------------------ page -- */

export default function DemoPage() {
  return (
    <>
      <DemoHero />

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the standard the instrument enforces */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The standard"
            title="The proof,"
            accent="made operable."
            sub="A finding is not a sentence in a PDF — it is a recorded request you can replay yourself. The instrument above is finding F-001 of the Meridian engagement, drawn from the same canon every interface on this site reads — and the desk below hands you the rest of that canon, instruments attached."
          />
          <FeatureGrid items={STANDARD} />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the agent's desk: the instruments, operable */}
      <AgentDesk />

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      {/* C — the console the evidence comes from */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The machine room"
            title="The console"
            accent="the evidence comes from."
            sub="The same engagement as the operator sees it — live runs in flight, the open findings across the estate, the retest queue, one window."
          />
          <Reveal delay={120}>
            <ConsoleApp />
          </Reveal>
          <div className="mt-8 grid gap-2.5 sm:grid-cols-3">
            {CONSOLE_LINKS.map((l) => (
              <Reveal key={l.href}>
                <Link
                  href={l.href}
                  className="group flex items-center justify-between gap-3 border border-hairline bg-paper rounded-[3px] px-4 py-3 transition-colors hover:border-hairline-2"
                >
                  <span className="text-small text-ink-2">{l.label}</span>
                  <ArrowRight className="text-ink-3 transition-transform group-hover:translate-x-1 shrink-0" />
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* D — what the live session covers */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The live session"
            title="Thirty minutes,"
            accent="on your app."
            sub="The walkthrough is not a deck — it runs against a target you choose, with the founder at the console. What gets covered:"
          />
          <div className="max-w-3xl hairline-t">
            {AGENDA.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} night />
              </div>
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* E — the booking */}
      <section id="book" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <div className="grid gap-10 lg:grid-cols-[1fr_1.35fr] lg:gap-14 items-start">
            <div className="lg:sticky lg:top-24">
              <SectionHead
                kicker="Book it"
                title="The session form."
                accent="The founder replies."
                sub="No calendar gymnastics, no qualification call before the call — one form, one reply, from the person building the machine."
              />
              <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Prefer email — amine@harchcorp.com · the founder reads everything
              </p>
            </div>
            <Reveal delay={100}>
              <SessionForm />
            </Reveal>
          </div>
        </div>
      </section>

      <CrossLinker current="/demo" />

      <ClosingCta
        title="Run it on your app."
        accent="Read-only. Scope in writing."
        sub="The pilot cohort opens early 2027 — the walkthrough happens before that, on the scope you pick."
        secondary={{ label: "Platform status", href: "/security" }}
      />
    </>
  );
}
