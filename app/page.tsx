import { Hero, PositioningStrip } from "@/components/home/hero";
import { KillChain } from "@/components/home/kill-chain";
import { WaysIn, ShippingSteps } from "@/components/home/ways";
import { ProofSection } from "@/components/home/proof";
import { StatusStrip, LabNotes, TrustBar, Faq, FinalCta } from "@/components/home/sections";

export default function Home() {
  return (
    <>
      <Hero />
      <PositioningStrip />
      <KillChain />
      <WaysIn />
      <ShippingSteps />
      <ProofSection />
      <StatusStrip />
      <LabNotes />
      <TrustBar />
      <Faq />
      <FinalCta />
    </>
  );
}
