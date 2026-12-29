import { Reveal } from "@/components/reveal";
import { WaysCards } from "@/components/home/ways-cards";

/* The statement band — chantier 138, rebuilt to the reference's own
   band-one grammar (measured live): the two-line 48px statement riding
   the top of the light band, then the three equal illustration cards —
   a bordered square frame of grayscale pixel art, the 30px title with
   the arrow at the right edge, the one-line sub. The band is full of
   product, not air. */

export function Statement() {
  return (
    <section className="bg-paper-2 relative">
      {/* chantier 142 (A1-04): the band breathes at the shared section
          rhythm — 128px top and bottom at desktop, matching the
          reference's measured 128/128 instead of the cramped 64px close */}
      <div className="container-h pt-16 md:pt-32">
        <Reveal>
          <h2 className="display-2 !text-[clamp(2rem,3.33vw,3rem)] !tracking-[-0.0271em] !leading-[1.125] text-ink">
            One agent. Three ways in.
            <br />
            <span className="text-ink-3">Outside, inside, and at every merge.</span>
          </h2>
        </Reveal>
        <div className="mt-10 md:mt-12 pb-24 md:pb-32">
          <WaysCards />
        </div>
      </div>
    </section>
  );
}
