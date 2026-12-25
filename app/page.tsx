import { Hero } from "@/components/home/hero";
import { Statement } from "@/components/home/statement";
import { KillChain } from "@/components/home/kill-chain";
import { WaysIn } from "@/components/home/ways";
import { LabNotes, FinalCta } from "@/components/home/sections";
import { AboutBand } from "@/components/home/about-band";
import { Footer } from "@/components/footer";

/* The home page — the reference's architecture: a dark ground the whole
   page stands on, the light bands arriving as full-bleed islands framed
   by the ground's own breathing room (the 160px gaps), the dark bands
   continuous with the ground. Section order held to the reference's
   economy: hero, statement, kill chain, the ways in, the research,
   the about band, the CTA, the footer. */

export default function Home() {
  return (
    <div className="bg-night">
      <Hero />
      <Statement />
      <div aria-hidden="true" className="h-40 w-full" />
      <KillChain />
      <div aria-hidden="true" className="h-40 w-full" />
      <WaysIn />
      <div aria-hidden="true" className="h-40 w-full" />
      <LabNotes />
      <div aria-hidden="true" className="h-40 w-full" />
      <AboutBand />
      <div aria-hidden="true" className="h-40 w-full" />
      <FinalCta />
      <div aria-hidden="true" className="h-40 w-full" />
      <Footer />
    </div>
  );
}
