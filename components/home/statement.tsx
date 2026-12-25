import { Reveal } from "@/components/reveal";

/* The statement band — the reference's light band: one two-line statement
   in its measured 48px/600 scale, left-aligned on a near-white field,
   framed by the page's vertical hairlines, with deliberate whitespace
   carrying the rest of the band. The grammar of the reference's
   \"One team. Three ways in.\" band, held to it. */

export function Statement() {
  return (
    <section className="bg-paper-2 relative">
      <div className="container-h pt-24 md:pt-28">
        <Reveal>
          <h2 className="display-2 !text-[clamp(1.75rem,3.33vw,3rem)] !tracking-[-0.0271em] !leading-[1.125] text-ink">
            One agent. Three ways in.
            <br />
            <span className="text-ink-3">Outside, inside, and at every merge.</span>
          </h2>
        </Reveal>
      </div>
      {/* the band's own weight — the reference's deliberate air, measured:
          the statement band stands ~900px tall, the words riding its top */}
      <div aria-hidden="true" className="h-[300px] md:h-[430px] lg:h-[640px]" />
    </section>
  );
}
