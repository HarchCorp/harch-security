import { Signal, ArrowRight } from "@/components/ui";
import Link from "next/link";
import { Corners } from "@/components/fx/corners";
import { ConsoleApp } from "@/components/mocks/console-app";
import { PixelField } from "@/components/fx/pixel-field";
import { HeroCards } from "@/components/home/hero-cards";
import { Parallax } from "@/components/fx/parallax";
import { Statement } from "@/components/home/statement";

export function Hero() {
  /* The night hero — the reference's grammar, held to its measured spec:
     a #0c0d10 field carrying an animated halftone mosaic, a travelling
     diagonal beam rising bottom-left to top-right, and a bright glow off
     the lower-left corner; the bracketless centered badge, the 64px/400
     two-line display with a muted second line, one white CTA and one
     outlined, and the flat product window with two floating evidence
     cards riding its edges.
     Chantier 142 — the depth stack rebuilt to the reference's measured
     five-plane grammar (B1-01): the living canvas, the tone plane (dot
     grid), the ray sheen, the tall tonal plane the scene sits on, and
     the z-1 vignette — every plane in the graphite ramp. */
  return (
    <section className="night relative overflow-hidden bg-night">
      {/* plane 0 — the tall tonal plane: the scene sits on a graphite
          atmosphere taller than the hero itself (the reference's 2496px
          color plane, in Harch's night ramp) */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-x-0 -top-[1100px] h-[calc(100%+1500px)]"
        style={{
          background:
            "linear-gradient(180deg, rgba(30,31,38,0.55) 0%, rgba(20,21,26,0.32) 42%, transparent 78%)",
        }}
      />
      {/* plane 1 — the living field — drifting halftone waves + the travelling beam */}
      <PixelField variant="hero" beamDeg={30} />
      {/* plane 2 — the tone plane: the reference's texture layer as a
          quiet dot grid, night-adapted (cream at 4%). Chantier 180 v3 (D8):
          the mask no longer goes solid where the text sits — the audit
          caught dots perforating the display and subhead at every size.
          The grid now breathes at the hero's top and bottom edges and
          thins to 35% across the reading band (30–62%), and below sm the
          whole plane dims to 45%. */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 max-sm:opacity-45"
        style={{
          backgroundImage:
            "radial-gradient(rgba(241,241,243,0.045) 1px, transparent 1.1px)",
          backgroundSize: "26px 26px",
          maskImage:
            "linear-gradient(180deg, transparent 6%, black 20%, rgba(0,0,0,0.35) 38%, rgba(0,0,0,0.35) 58%, black 76%, transparent 94%)",
          WebkitMaskImage:
            "linear-gradient(180deg, transparent 6%, black 20%, rgba(0,0,0,0.35) 38%, rgba(0,0,0,0.35) 58%, black 76%, transparent 94%)",
        }}
      />
      {/* plane 3 — the ray sheen: the directional tonal band along the
          beam's diagonal (the haze, upgraded to the reference's ray
          grammar — two bands, not one). Chantier 188: it rides the
          dolly — ±18px across its pass, one spring, composited. */}
      <Parallax
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        distance={18}
        style={{
          background:
            "linear-gradient(30deg, transparent 38%, rgba(255,255,255,0.055) 48%, transparent 58%), linear-gradient(30deg, transparent 62%, rgba(255,255,255,0.03) 70%, transparent 78%)",
        }}
      />
      {/* the halo trio — chantier 139: a bright halo behind the headline,
          the lower-left glow carrying the window, the far-corner lift.
          Chantier 188: the deepest plane rides the dolly at ±34px —
          slower than the frame, so the fold reads as depth. */}
      <Parallax
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        distance={34}
        style={{
          background:
            "radial-gradient(760px 420px at 50% 26%, rgba(255,255,255,0.13), transparent 62%), radial-gradient(820px 560px at 12% 92%, rgba(255,255,255,0.17), transparent 64%), radial-gradient(900px 600px at 88% 80%, rgba(255,255,255,0.06), transparent 58%)",
        }}
      />
      {/* plane 5 — the vignette: the whole scene reads inside a lit sphere
          (z-1, the reference's framing overlay) */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 z-[1]"
        style={{
          background:
            "radial-gradient(1200px 640px at 50% 30%, transparent 55%, rgba(10,11,14,0.42) 100%)",
        }}
      />
      {/* chantier 180 v3 (D8) — the text pool: a single dark scrim behind
          the whole text zone (badge → CTA row), at every viewport. v3: the
          pool deepens (0.5 → 0.62) and widens down to 78% of the section so
          the CTA row lands on ink too — the audit found dots densest
          exactly behind the subcopy and the pill row at 390. Sits at z-[1],
          under the z-[2] content, above the dither planes. */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-x-0 top-0 z-[1] h-[78%]"
        style={{
          background:
            "radial-gradient(720px 520px at 50% 34%, rgba(10,11,14,0.62), transparent 74%)",
        }}
      />
      <div className="container-h relative z-[2] pt-14 lg:pt-20 pb-8 lg:pb-12 text-center">
        {/* the badge — the reference's trust-badge grammar: bracket-framed
            chip + sentence */}
        <div className="relative inline-flex mb-6 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
          <Corners className="hidden sm:block" color="var(--color-cream-2)" offset={-6} />
          <p className="flex items-center justify-center gap-2.5 px-3.5 font-mono text-[0.75rem] tracking-[0.08em] uppercase text-cream-2">
            <span className="flex items-center justify-center w-[18px] h-[18px] rounded-[3px] bg-acid">
              <Signal size={11} tone="cream" />
            </span>
            <span className="hidden sm:inline">An HarchCorp company — pilot cohort 01</span>
            <span className="sm:hidden">An HarchCorp company</span>
          </p>
        </div>

        {/* the headline — chantier 180 (A1): the display grows to 72px and
            the second line carries real ink (#e4e6ec, weight 500) — the
            audit's verdict was that the muted #dcdfe4/400 half dissolved
            into the dither and the two lines read near-equal. The measure
            widens to 57rem: "the way an attacker would." measured 778px
            at 64px in Space Grotesk; at 72px it needs ~875px on ONE line
            (the breaks stay authored; text-balance stays off). */}
        <h1 className="display-1 !text-[clamp(2.5rem,5vw,4.5rem)] !tracking-[-0.0281em] !leading-[1.094] mx-auto max-w-[57rem]">
          <span className="block h-rise text-cream !font-medium" style={{ "--d": "120ms" } as React.CSSProperties}>
            Prove your security
          </span>
          <span className="block h-rise !font-medium text-[#e4e6ec]" style={{ "--d": "220ms" } as React.CSSProperties}>
            the way an attacker would.
          </span>
        </h1>

        <p
          className="mt-5 mx-auto max-w-[34rem] text-[1.0625rem] leading-[1.65] text-[#d4d7de] h-rise"
          style={{ "--d": "320ms" } as React.CSSProperties}
        >
          Autonomous offensive agents attack your apps, APIs, code and cloud like
          a real adversary — and prove every finding with evidence&nbsp;you&nbsp;can&nbsp;replay.
        </p>

        {/* chantier 180 (A4): the CTA hierarchy — one filled primary per
            screen; the outlined console pill stays desktop-side, mobile
            gets it as a quiet kicker link (the audit caught two equal
            pills fighting at 390). */}
        <div
          className="mt-7 flex flex-wrap items-center justify-center gap-3 h-rise"
          style={{ "--d": "420ms" } as React.CSSProperties}
        >
          <Link href="/demo" className="btn-hero btn-hero-fill">
            Request access
          </Link>
          <Link href="/products" className="btn-hero btn-hero-line hidden sm:inline-flex">
            Enter the console
          </Link>
          <Link
            href="/products"
            className="sm:hidden kicker text-[#c5c7cd] hover:text-cream inline-flex items-center gap-2 transition-colors"
          >
            Enter the console <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        </div>
      </div>

      {/* the console — the reference's near-full-bleed window: anchored
          ~50px from the left, bleeding to the right edge, cropped flat by
          the fold, the two evidence cards riding its edges.
          Chantier 142 (A2-02/B2-01): below lg the full mock never renders
          — the reference's glimpse grammar instead: a cropped strip with
          the window's opening region and a bottom fade, one floating card
          riding its edge; the full window returns at lg. */}
      <div className="relative h-rise" style={{ "--d": "260ms" } as React.CSSProperties}>
        <div className="relative mx-auto w-[calc(100vw-100px)] max-w-[1500px]">
          {/* the glimpse strip — the mock's opening region, cropped with a
              fade, so the fold reads as a window on a bigger machine */}
          <div className="relative overflow-hidden rounded-[5px] border border-white/10 shadow-[0_40px_80px_-32px_rgba(0,0,0,0.45)] h-[210px] sm:h-[252px] md:h-[300px] lg:h-auto">
            <ConsoleApp hero />
            {/* chantier 180 (A2): the console-bridge chip is gone — it
                duplicated the “Enter the console” CTA ten pixels above
                and the audit counted five floating objects in one fold. */}
            {/* the bottom fade closes the glimpse below lg only — v3: the
                strip now ends right after the findings header (the tracker
                banner is hidden below lg), so the crop reads as a window
                on the run, not a mid-sentence cut (the audit called the
                old cut "unfinished") */}
            <div
              aria-hidden="true"
              className="lg:hidden pointer-events-none absolute inset-x-0 bottom-0 h-16 bg-gradient-to-b from-transparent via-night/70 to-night"
            />
          </div>
          <HeroCards />
        </div>
      </div>

      {/* the hero's exit is the page's first PixelBand seam (chantier 139 —
          the 160px dither band lives in page.tsx, not inside the hero) */}
    </section>
  );
}

/* The statement band — the reference's light band: one 48px/600 two-line
   statement, left-aligned, with deliberate whitespace below it. */
export function PositioningStrip() {
  return <Statement />;
}
