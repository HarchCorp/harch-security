import { Hero, StackBand } from "@/components/home/hero";
import { Statement } from "@/components/home/statement";
import { AttackDrawn } from "@/components/home/attack-drawn";
import { Evidence } from "@/components/home/evidence";
import { Industries } from "@/components/home/industries";
import { Offers } from "@/components/home/offers";
import { LabNotes, FrameworkBand, FinalCta } from "@/components/home/sections";
import { AboutBand } from "@/components/home/about-band";
import { PixelBand } from "@/components/fx/pixel-band";

/* The home page — Atlas edition (chantier 181). The dark ground is gone:
   the whole page stands on warm paper under the aurora, photography and
   living line-art carry the story, and the single night moment is the
   final CTA — arrived through the dither seam, closed by the light
   footer. Section economy held: hero + stack, the ways, the method, the
   evidence, the industries, the research, the frameworks, the offers,
   the about band, the CTA. */

export default function Home() {
  return (
    <div className="bg-paper">
      <Hero />
      <StackBand />
      <Statement />
      <AttackDrawn />
      <Evidence />
      <Industries />
      <LabNotes />
      <FrameworkBand />
      <Offers />
      <AboutBand />
      {/* the one night arrival of the page — the dither seam carries the
          paper into the blue-lit band (flip: the solid rides the bottom) */}
      <PixelBand brick="var(--color-night)" ground="var(--color-paper)" flip />
      <FinalCta />
      {/* the night exits into the light footer through the same grammar */}
      <PixelBand brick="var(--color-paper-2)" ground="var(--color-night)" />
    </div>
  );
}
