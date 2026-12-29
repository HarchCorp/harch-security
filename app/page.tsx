import { Hero, StackBand } from "@/components/home/hero";
import { Statement } from "@/components/home/statement";
import { AttackDrawn } from "@/components/home/attack-drawn";
import { Evidence } from "@/components/home/evidence";
import { Industries } from "@/components/home/industries";
import { Offers } from "@/components/home/offers";
import { LabNotes, FrameworkBand, FinalCta } from "@/components/home/sections";
import { AboutBand } from "@/components/home/about-band";
import { PixelBand } from "@/components/fx/pixel-band";
import { StatsBand } from "@/components/home/stats-band";
import { ReportCompare } from "@/components/home/report-compare";

/* The home page — the living Atlas (chantier 186). The paper ground holds;
   the blue is gone (the ink is the accent now); between the folds the page
   breathes: the honest numbers, the ways that draw themselves, the seam you
   drag between hollow and honest, the rail you ride through the industries,
   and the single night arrival — now a lattice that leans away from your
   cursor. Section economy held, with the two new folds carrying the proof
   story (the numbers, the comparison). */

export default function Home() {
  return (
    <div className="bg-paper">
      <section id="sec-hero" data-rail-section="the fold">
        <Hero />
        <StackBand />
      </section>
      <section id="sec-numbers" data-rail-section="the numbers">
        <StatsBand />
      </section>
      <section id="sec-ways" data-rail-section="three ways in">
        <Statement />
      </section>
      <section id="sec-method" data-rail-section="the method">
        <AttackDrawn />
      </section>
      <section id="sec-evidence" data-rail-section="the evidence">
        <Evidence />
      </section>
      <section id="sec-report" data-rail-section="the report, cut open">
        <ReportCompare />
      </section>
      <section id="sec-industries" data-rail-section="the surfaces">
        <Industries />
      </section>
      <section id="sec-research" data-rail-section="the writing">
        <LabNotes />
      </section>
      <FrameworkBand />
      <section id="sec-engagements" data-rail-section="the engagements">
        <Offers />
      </section>
      <AboutBand />
      {/* the one night arrival of the page — the dither seam carries the
          paper into the lit-black band (flip: the solid rides the bottom) */}
      <PixelBand brick="var(--color-night)" ground="var(--color-paper)" flip />
      <FinalCta />
      {/* the night exits into the light footer through the same grammar */}
      <PixelBand brick="var(--color-paper-2)" ground="var(--color-night)" />
    </div>
  );
}
