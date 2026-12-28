import { Hero } from "@/components/home/hero";
import { Statement } from "@/components/home/statement";
import { KillChain } from "@/components/home/kill-chain";
import { RunsSection } from "@/components/home/runs";
import { LabNotes, TrustBar, FinalCta } from "@/components/home/sections";
import { AboutBand } from "@/components/home/about-band";
import { PixelBand } from "@/components/fx/pixel-band";

/* The home page — the reference's architecture: a dark ground the whole
   page stands on, the light bands arriving as full-bleed islands, and every
   seam bridged by the reference's OWN gap grammar (chantier 139): a 160px
   band of the quiet side's color carrying the dark side's color out through
   a two-row brick dither — the solid 40px flush against the dark side, the
   chunky pixel blocks scattering into the light. Section order held to the
   reference's economy: hero, the ways in, kill chain, the runs, the research,
   the about band, the CTA, the footer. */

export default function Home() {
  return (
    <div className="bg-night">
      <Hero />
      {/* night exits into the light field (normal: solid flush below hero) */}
      <PixelBand brick="var(--color-night)" ground="var(--color-paper-2)" />
      <Statement />
      {/* night arrives from below (flip): the solid rides the bottom —
          chantier 180 (B2): the interior seams fall to the 64px page
          divider so the dither stays a signature, not the only sentence */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" flip />
      <KillChain />
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />
      <RunsSection />
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" flip />
      <LabNotes />
      {/* night arrives from below (flip): the solid rides the bottom —
          64px interior divider (chantier 180 B2) */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" flip />
      {/* chantier 160 — the same-bar band joins the home: the three objects,
          settled, the reference's own placement after the lab notes */}
      <TrustBar />
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />
      <AboutBand />
      {/* the accent announces itself — the reference's saturated blue grows
          up through the paper seam; Harch's accent is the action-ink, so the
          ink bricks rise ahead of the cream band (flip: solid rides bottom) */}
      <PixelBand brick="var(--color-ink)" ground="var(--color-paper)" flip />
      <FinalCta />
      {/* the cream exits through bricks into the night footer — the layout's
          own <Footer/> closes every route (chantier 142: the page-level copy
          rendered a SECOND footer on production — +1821px at 390) */}
      <PixelBand brick="var(--color-cream)" ground="var(--color-night)" />
    </div>
  );
}
