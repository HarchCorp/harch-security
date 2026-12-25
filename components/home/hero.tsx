import { HeroPair, Signal } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { ConsoleApp } from "@/components/mocks/console-app";
import { PixelField } from "@/components/fx/pixel-field";
import { HeroCards } from "@/components/home/hero-cards";
import { Statement } from "@/components/home/statement";

export function Hero() {
  /* The night hero — the reference's grammar, held to its measured spec:
     a #0c0d10 field carrying an animated halftone mosaic, a travelling
     diagonal beam rising bottom-left to top-right, and a bright glow off
     the lower-left corner; the bracketless centered badge, the 64px/400
     two-line display with a muted second line, one white CTA and one
     outlined, and the flat product window with two floating evidence
     cards riding its edges. */
  return (
    <section className="night relative overflow-hidden bg-night">
      {/* the living field — drifting halftone waves + the travelling beam */}
      <PixelField variant="hero" beamDeg={30} />
      {/* depth — chantier 139: the reference's lit-room depth measured from
          the live fold — a bright halo behind the headline (the text sits in
          light), the lower-left glow carrying the window, and true corner
          vignette (each corner pulled to black, the field reads inside a
          lit sphere, not on flat ground) */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          background:
            "radial-gradient(760px 420px at 50% 26%, rgba(255,255,255,0.13), transparent 62%), radial-gradient(820px 560px at 12% 92%, rgba(255,255,255,0.17), transparent 64%), radial-gradient(900px 600px at 88% 80%, rgba(255,255,255,0.06), transparent 58%), radial-gradient(1400px 900px at 50% 46%, transparent 52%, rgba(0,0,0,0.5) 100%)",
        }}
      />
      {/* the haze — a broad soft band along the streak's diagonal */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          background:
            "linear-gradient(30deg, transparent 40%, rgba(255,255,255,0.05) 50%, transparent 60%)",
        }}
      />
      <div className="container-h relative pt-14 lg:pt-20 pb-8 lg:pb-12 text-center">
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

        <h1 className="display-1 !text-[clamp(2.375rem,4.45vw,4rem)] !tracking-[-0.0281em] !leading-[1.094] text-balance mx-auto max-w-[50rem]">
          <span className="block h-rise text-cream !font-medium" style={{ "--d": "120ms" } as React.CSSProperties}>
            Prove your security
          </span>
          <span className="block h-rise !font-normal text-[#dcdfe4]" style={{ "--d": "220ms" } as React.CSSProperties}>
            the way an attacker would.
          </span>
        </h1>

        <p
          className="mt-5 mx-auto max-w-[32rem] text-[1rem] leading-[1.65] text-[#b9bcc4] h-rise"
          style={{ "--d": "320ms" } as React.CSSProperties}
        >
          Autonomous offensive agents attack your apps, APIs, code and cloud like
          a real adversary — and prove every finding with evidence you can replay.
        </p>

        <div
          className="mt-7 flex flex-wrap justify-center gap-3 h-rise"
          style={{ "--d": "420ms" } as React.CSSProperties}
        >
          <HeroPair primary="Request access" secondary="See how it works" secondaryHref="/how-it-works" />
        </div>
      </div>

      {/* the console — the reference's near-full-bleed window: anchored
          ~50px from the left, bleeding to the right edge, cropped flat by
          the fold, the two evidence cards riding its edges */}
      <div className="relative h-rise" style={{ "--d": "260ms" } as React.CSSProperties}>
        <div className="relative mx-auto w-[calc(100vw-100px)] max-w-[1500px]">
          <ConsoleApp hero />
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
