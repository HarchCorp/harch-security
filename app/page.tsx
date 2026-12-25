import { Hero, PositioningStrip } from "@/components/home/hero";
import { KillChain } from "@/components/home/kill-chain";
import { WaysIn } from "@/components/home/ways";
import { RunsSection } from "@/components/home/runs";
import { ProofSection } from "@/components/home/proof";
import { StatusStrip, LabNotes, TrustBar, Faq, FinalCta } from "@/components/home/sections";

export default function Home() {
  return (
    <>
      <Hero />
      <PositioningStrip />
      <KillChain />
      <WaysIn />
      <RunsSection />
      <ProofSection />
      <StatusStrip />
      <LabNotes />
      <TrustBar />
      <Faq />
      <FinalCta />
    </>
  );
}
