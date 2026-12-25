import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureGrid, FaqBlock, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Chip } from "@/components/ui";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Security & trust",
  description:
    "What Harch touches, stores, and never does — plus the honest list of what we don't offer yet. An offensive tool must be a defensible guest.",
  alternates: { canonical: "/security" },
};

export default function Security() {
  return (
    <>
      <PageHero
        kicker="Security & trust"
        title="What Harch touches, stores,"
        titleAccent="and never does."
        sub="An offensive security tool is a guest with sharp tools. Guests earn trust with rules, written down and enforced — not with adjectives. This page is our rules of engagement, and our honest limits."
        status={{ tone: "neutral", label: "No certifications — yet", note: "When we hold one, you will read it here the same day." }}
      />

      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Rules of engagement"
            title="Written authorization. Enforced scope."
            accent="Read-only, everywhere."
          />
          <FeatureGrid
            items={[
              {
                n: "01",
                title: "Authorization, in writing",
                text: "No probe fires before scope is confirmed in writing: targets, environments, ceilings, windows. The run harness refuses targets that aren't on the list — enforcement lives in code, not policy.",
              },
              {
                n: "02",
                title: "Read-only cloud access",
                text: "Cloud accounts connect through one scoped, read-only role per account. Nothing shared, nothing standing, no write access — ever. The graph is drawn from live policy, not from interviews.",
              },
              {
                n: "03",
                title: "Ceilings and kill switches",
                text: "Every run carries request-rate ceilings, forbidden-action lists (no deletion, no mass modification, no encryption) and a kill switch that stops the run cold. A scope breach stops the attack, not a debate.",
              },
            ]}
          />
        </div>
      </section>

      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Evidence handling"
            title="Proof without exfiltration."
            accent="Reachability, not copies."
            sub="The point of a proof is that a human could do it again — not that we took your customers' data for a walk."
          />
          <div className="grid md:grid-cols-2 gap-5">
            {[
              ["Evidence shows reach", "A record count, a name field, a truncated ID — enough to prove impact, never a bulk copy of customer data."],
              ["Secrets: reported, never stored", "Credentials discovered during a run are flagged in place — the value is never persisted, transmitted, or reused after the run ends."],
              ["Retention, short and stated", "Run artifacts — requests, responses, findings — are retained for the life of the engagement plus a stated window, then deleted. No dark copies."],
              ["No tracking, anywhere", "This site sets no tracking cookies, embeds no third-party analytics, and runs no ad scripts. Our contact form stores what you type, and nothing else."],
            ].map(([t, d], i) => (
              <Reveal key={t} delay={i * 80}>
                <div className="panel p-6 h-full">
                  <p className="font-display text-[1.0625rem] text-ink mb-2">{t}</p>
                  <p className="text-small muted-2 leading-relaxed">{d}</p>
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <section className="night bg-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Honesty, itemized"
            title="What we don't offer —"
            accent="yet. Said in writing."
            sub="Most vendors bury their limits in an FAQ nobody reads. We put ours on the security page, in the first person."
          />
          <div className="grid md:grid-cols-3 gap-5">
            {[
              ["SOC 2 / ISO 27001", "Not held today. It is on the plan, and this page changes the day an audit passes — not the day we schedule one."],
              ["On-prem / air-gapped", "Not offered. Harch runs in the cloud, and our pilots' data handling is governed by this page. Self-hosting may come as the platform matures; we won't rush it."],
              ["Compliance attestation", "We are not an audit firm and will not sell you a certification. Human pentest attestations, where you need them, come from accredited providers — we complement them."],
            ].map(([t, d], i) => (
              <Reveal key={t} delay={i * 90}>
                <div className="panel !bg-night-2 !border-nline p-6 h-full">
                  <Chip tone="dropped" dot={false} className="mb-4">not yet</Chip>
                  <p className="font-display text-[1.0625rem] text-cream mb-2">{t}</p>
                  <p className="text-small text-cream-2/85 leading-relaxed">{d}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220} className="mt-10">
            <p className="text-small text-cream-2 max-w-2xl">
              Found a problem in our own house? Our{" "}
              <Link href="/legal/responsible-disclosure" className="text-acid-night underline underline-offset-4">
                responsible disclosure policy
              </Link>{" "}
              covers this site and its endpoints — we acknowledge within five business days, and
              we don&apos;t shoot messengers.
            </p>
          </Reveal>
        </div>
      </section>

      <FaqBlock
        items={[
          {
            q: "Where does the agent run from?",
            a: "Harch's agents run from our own infrastructure against the targets you authorize — never from shared or anonymized egress. The harness is designed so every request carries an x-harch-request-id header, and pilot runs will originate from published, fixed addresses you can allowlist: a spike in your logs will never be a mystery.",
          },
          {
            q: "Who can see our findings?",
            a: "Your data is scoped to your workspace. Pilot engagements are founder-led: the people who can see your findings are the people you talk to. No shared databases across customers.",
          },
          {
            q: "What if the agent breaks something?",
            a: "Forbidden actions are blocked by the harness, and rate ceilings prevent load events. If we ever cause an incident despite that, we say so — in writing, immediately, with the run logs attached.",
          },
          {
            q: "Why should we trust a pre-launch company?",
            a: `You shouldn't — not on promises. Read the standard, the status page, and the evaluation guide; then ask us the hard questions at ${SITE.email}. Trust is the thing we are building, in public.`,
          },
        ]}
      />

      <ClosingCta
        title="Verify us before you trust us."
        accent="That's the whole point."
        sub="The evaluation guide was written to be used against us. Start there — then write to us with what it turned up."
      />
    </>
  );
}
