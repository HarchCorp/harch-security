import { WaysCards } from "@/components/home/ways-cards";
import { InkHeadline } from "@/components/home/ink-headline";

/* The statement band — chantier 138, rebuilt to the reference's own
   band-one grammar (measured live): the two-line 48px statement riding
   the top of the light band, then the three equal illustration cards —
   a bordered square frame of grayscale pixel art, the 30px title with
   the arrow at the right edge, the one-line sub. The band is full of
   product, not air.

   Chantier 188 — the statement itself now develops like film: the words
   ink in on the scroll ramp (one CSS variable written per frame, zero
   re-renders — the walk's own pattern). The formula and its guards
   live in globals §8; no-JS and reduced-motion keep full ink. */

export function Statement() {
  return (
    <section className="bg-paper-2 relative">
      {/* chantier 142 (A1-04): the band breathes at the shared section
          rhythm — 128px top and bottom at desktop, matching the
          reference's measured 128/128 instead of the cramped 64px close */}
      <div className="container-h pt-16 md:pt-32">
        <InkHeadline
          className="display-2 !text-[clamp(2rem,3.33vw,3rem)] !tracking-[-0.0271em] !leading-[1.125] text-ink"
          lines={[
            { text: "One agent. Three ways in." },
            { text: "Outside, inside, and at every merge.", className: "text-ink-3" },
          ]}
        />
        <div className="mt-10 md:mt-12 pb-24 md:pb-32">
          <WaysCards />
        </div>
      </div>
    </section>
  );
}
