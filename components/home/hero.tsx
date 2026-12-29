"use client";

import Link from "next/link";
import { Signal, ArrowRight } from "@/components/ui";
import { Aurora } from "@/components/fx/aurora";
import { VideoLoop } from "@/components/fx/video-loop";
import { Reveal } from "@/components/reveal";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { Parallax } from "@/components/fx/parallax";

/* The Atlas hero (chantier 181 rev.2 → 186: the living fold). Warm paper
   under the aurora, the display in ink with one signal line, the patch-panel
   plate riding a slow parallax, the proof chip floating over it. Chantier
   186 wires the living layer in: the H1 rises word by word, the surfaces
   line is a rotating ticker, both CTAs are magnetic, the plate drifts with
   the scroll, and the ⌘K hint teaches the index. Mobile: one CTA, zero
   floating chaos — the chantier-180 lesson holds. */

export function Hero() {
  return (
    <section className="relative overflow-hidden bg-paper">
      {/* the atmosphere — the Atlas aurora over warm paper */}
      <Aurora />
      {/* the quiet tone plane — paper-adapted dot grid, breathing at the edges */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          backgroundImage: "radial-gradient(color-mix(in srgb,var(--color-ink) 9%,transparent) 1px, transparent 1.1px)",
          backgroundSize: "26px 26px",
          maskImage: "linear-gradient(180deg, transparent 4%, black 26%, rgba(0,0,0,0.18) 55%, transparent 88%)",
          WebkitMaskImage: "linear-gradient(180deg, transparent 4%, black 26%, rgba(0,0,0,0.18) 55%, transparent 88%)",
        }}
      />

      <div className="container-h relative pt-12 lg:pt-20 pb-10 lg:pb-16">
        <div className="grid lg:grid-cols-[1.02fr_0.98fr] gap-10 lg:gap-14 items-center min-w-0">
          {/* ---------------------------------------------------------------- text */}
          <div className="min-w-0 text-center lg:text-left">
            <div className="inline-flex mb-6 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
              <p className="pill-tag">
                <Signal size={13} className="text-ink" />
                An HarchCorp company — pilot cohort 01
              </p>
            </div>

            <h1 className="display-1 !text-[clamp(2.35rem,5.2vw,4.4rem)] !tracking-[-0.032em] !leading-[1.07] mx-auto lg:mx-0">
              <span className="block h-rise text-ink" style={{ "--d": "120ms" } as React.CSSProperties}>
                Prove your security
              </span>
              <span className="block h-rise text-ink" style={{ "--d": "220ms" } as React.CSSProperties}>
                the way an attacker would.
              </span>
            </h1>

            <p
              className="mt-5 mx-auto lg:mx-0 max-w-[34rem] text-[1.0625rem] leading-[1.65] text-ink-2 h-rise"
              style={{ "--d": "320ms" } as React.CSSProperties}
            >
              Autonomous offensive agents attack your apps, APIs, code and cloud like
              a real adversary — and prove every finding with evidence&nbsp;you&nbsp;can&nbsp;replay.
            </p>

            <div
              className="mt-7 flex flex-wrap items-center justify-center lg:justify-start gap-3 h-rise"
              style={{ "--d": "420ms" } as React.CSSProperties}
            >
              <Magnetic strength={5} scale>
                <Link href="/demo" className="btn-hero btn-hero-fill">
                  Request a pentest
                </Link>
              </Magnetic>
              <Magnetic strength={4}>
                <Link href="/products" className="btn-hero btn-hero-line hidden sm:inline-flex">
                  Explore the platform
                </Link>
              </Magnetic>
              <Link
                href="/products"
                className="sm:hidden kicker text-ink-3 hover:text-ink inline-flex items-center gap-2 transition-colors"
              >
                Explore the platform <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>

            {/* the micro trust line — what the agents run against, now rotating */}
            <p
              className="mt-6 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3 h-rise inline-flex items-center gap-2"
              style={{ "--d": "500ms" } as React.CSSProperties}
            >
              <span className="hidden sm:inline text-ink-2">the agents test</span>
              <span className="sm:hidden text-ink-2">testing</span>
              <span className="text-ink">
                <Ticker
                  items={["web apps", "APIs", "cloud estates", "pull requests", "IAM paths", "your live surface"]}
                  interval={1900}
                />
              </span>
              <span className="hidden md:inline text-ink-3">— in writing, in scope</span>
            </p>

            {/* the ⌘K hint — the index is one keystroke away */}
            <p className="mt-4 hidden md:flex items-center justify-center lg:justify-start gap-2 h-rise" style={{ "--d": "600ms" } as React.CSSProperties}>
              <CmdHint />
            </p>
          </div>

          {/* --------------------------------------------------------------- plate */}
          <Reveal delay={140} className="min-w-0">
            <div className="relative mx-auto w-full max-w-[560px]">
              <Parallax speed={-26} zoom={0.012} className="relative">
                {/* the living plate — real photograph + Ken Burns drift */}
                <div className="media-frame aspect-[4/3] lg:aspect-[5/4] w-full kenburns">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src="/media/img/platform-hero.jpg"
                    alt="Ethernet patch panel photograph"
                    className="duo-img"
                  />
                  <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                  <div aria-hidden="true" className="photo-scrim" />
                  {/* the glass chip — the proof promise, living OVER the photo
                      (glass over photography: the Atlas detail). Inside the
                      plate, so no section edge can ever clip it. */}
                  <div className="glass-strong absolute top-4 left-4 right-auto z-[4] px-4 py-3 max-w-[16rem] sm:max-w-[17rem]">
                    <div className="flex items-start gap-2.5">
                      <span className="mt-0.5 flex h-5 w-5 flex-none items-center justify-center rounded-[6px] bg-[#1a1817] text-white">
                        <Signal size={11} />
                      </span>
                      <div className="min-w-0">
                        <p className="font-mono text-[0.6875rem] font-medium tracking-[0.04em] text-ink">
                          Every finding arrives with its proof
                        </p>
                        <p className="hidden sm:block font-mono text-[0.625rem] font-medium leading-snug text-ink-2">
                          request · response · retest — replayable
                        </p>
                      </div>
                    </div>
                  </div>
                  {/* the plate's own caption — mono, bottom-left */}
                  <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
                    Your estate · the patch panel
                  </p>
                </div>

                {/* the live chip — the fiber loop as an insert INSIDE the plate's
                    corner (chantier 186: no bleeding edge — deliberate, framed,
                    captioned, parallaxed so it floats). */}
                <Parallax speed={18} className="hidden sm:block absolute bottom-4 right-4 z-[4] w-[136px] lg:w-[156px]">
                  <div className="media-frame !rounded-[10px] aspect-[4/3] overflow-hidden !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]">
                    <VideoLoop
                      src="/media/video/loop-fiber.mp4"
                      poster="/media/video/loop-fiber-poster.webp"
                    />
                    <p className="absolute left-2 bottom-1.5 z-[3] font-mono text-[0.5rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.9)]">
                      live · the fiber run
                    </p>
                  </div>
                </Parallax>
              </Parallax>
            </div>
          </Reveal>
        </div>

        {/* the scroll cue — the fold below is alive */}
        <div aria-hidden="true" className="mt-12 lg:mt-16 hidden lg:flex justify-center">
          <div className="scroll-cue">
            <span className="scroll-cue-line" />
          </div>
        </div>
      </div>
    </section>
  );
}

/* The ⌘K hint chip — opens the index on click, tells the shortcut on hover. */
function CmdHint() {
  return (
    <>
      <button
        type="button"
        className="cmd-hint"
        onClick={() => window.dispatchEvent(new CustomEvent("harch:cmdk"))}
        aria-label="Open the site index"
      >
        <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
          <circle cx="7" cy="7" r="5" stroke="currentColor" strokeWidth="1.5" />
          <path d="M11 11l3.5 3.5" stroke="currentColor" strokeWidth="1.5" />
        </svg>
        Search the estate
        <kbd>⌘K</kbd>
      </button>
      <span className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3/70">
        every page, one keystroke away
      </span>
    </>
  );
}

/* The stack band — the logos marquee riding the hero's exit: the real
   surfaces the agents deploy against (simple-icons marks, CC0), drifting
   slowly, pausing on hover, lighting up in the signal. */
import { Logo } from "@/components/fx/logos";

const STACK: { name: string; label: string }[] = [
  { name: "aws", label: "AWS" },
  { name: "gcloud", label: "Google Cloud" },
  { name: "azure", label: "Azure" },
  { name: "k8s", label: "Kubernetes" },
  { name: "github", label: "GitHub" },
  { name: "terraform", label: "Terraform" },
  { name: "hashicorp", label: "HashiCorp" },
  { name: "cloudflare", label: "Cloudflare" },
  { name: "postgresql", label: "PostgreSQL" },
  { name: "nginx", label: "NGINX" },
];

export function StackBand() {
  const items = [...STACK, ...STACK];
  return (
    <section className="bg-paper hairline-t relative" aria-label="The stack the agents test">
      <div className="container-h py-8 lg:py-10">
        <p className="text-center font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 mb-6">
          The agents test where you already deploy
        </p>
        <div
          className="logo-band relative"
          style={{ ["--marquee-s" as string]: "46s" } as React.CSSProperties}
        >
          <div className="logo-marquee">
            {items.map((s, i) => (
              <span key={`${s.name}-${i}`} className="logo-item flex items-center gap-2.5">
                <Logo name={s.name as never} size={17} />
                <span className="font-mono text-[0.75rem] tracking-[0.06em]">{s.label}</span>
              </span>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
