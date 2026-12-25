import type { Metadata } from "next";
import { PageHero, SectionHead, FeatureRow, FaqBlock, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Btn, Chip } from "@/components/ui";

export const metadata: Metadata = {
  title: "How it works",
  description:
    "From a URL to a verified fix: how Harch's autonomous offensive security agents map, attack, prove and retest — and what every finding carries.",
  alternates: { canonical: "/how-it-works" },
};

const STEPS = [
  {
    n: "01",
    title: "Map",
    text: "Before the first probe, the agent knows what you own: hosts, endpoints, repos, cloud accounts — and the scope that authorizes the run, in writing.",
  },
  {
    n: "02",
    title: "Attack",
    text: "The agent walks your application like a real adversary: registers, logs in, follows flows, tampers, chains. Candidates that don't reproduce are dropped on the spot.",
  },
  {
    n: "03",
    title: "Prove",
    text: "Every finding lands with its reproduction — the exact requests, the impact in plain words, the origin line and the change that introduced it.",
  },
  {
    n: "04",
    title: "Fix",
    text: "A scoped diff points at the line. Your engineer reviews it, or your coding agent drafts the patch in its own context — the finding object carries everything either needs.",
  },
  {
    n: "05",
    title: "Retest",
    text: "The proof replays after every fix attempt. The finding closes when the replay fails — never because someone clicked resolved.",
  },
];

export default function HowItWorks() {
  return (
    <>
      <PageHero
        kicker="How it works"
        title="From a URL to a verified fix."
        titleAccent="One loop, run on every change."
        sub="Harch's agents are being built to map what you own, attack it like a real adversary, prove what they find, hand you the fix, and retest until the door is actually shut. No step is skipped, and none is taken on faith."
        status={{
          tone: "neutral",
          label: "Pre-pilot — the loop is in active development",
          note: "This page describes how every engagement will run; the status page tracks what exists today.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/platform" variant="ghost">The platform</Btn>
          </>
        }
      />

      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The loop"
            title="Five steps. No faith required."
            accent="Every step leaves evidence behind."
          />
          <div className="grid lg:grid-cols-[1.1fr_1fr] gap-10 items-start">
            <div className="hairline-t">
              {STEPS.map((s) => (
                <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
              ))}
            </div>
            <Reveal delay={120} className="lg:sticky lg:top-24">
              <div className="night rounded-[4px] border border-nline bg-night-2 p-6">
                <p className="kicker kicker-acid mb-4">The run, annotated</p>
                <div className="font-mono text-[0.75rem] leading-[2.1] text-cream-2 flex flex-col">
                  <p><span className="text-cream-3">01</span> <span>surface: checkout.meridian.shop — 214 endpoints</span></p>
                  <p><span className="text-cream-3">02</span> <span className="text-acid-night">walk: guest → register → checkout → orders</span></p>
                  <p><span className="text-cream-3">03</span> <span>chain: order lookup scoped by id alone</span></p>
                  <p><span className="text-cream-3">04</span> <span className="text-acid-night">prove: session B reads tenant A&apos;s order — 200</span></p>
                  <p><span className="text-cream-3">05</span> <span>fix: + orgId scope → src/api/orders.ts:41</span></p>
                  <p><span className="text-cream-3">06</span> <span>retest: replay fails on fix #2 → closed</span></p>
                </div>
                <p className="mt-4 pt-4 border-t border-nline font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                  Illustrative — Meridian is a fictional target
                </p>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Safety, by construction"
            title="An attack on your side"
            accent="still needs rules of engagement."
            sub="Offensive testing is only credible when it is also safe. The rules below are enforced by the run harness itself — not by a policy document nobody reads."
          />
          <div className="grid md:grid-cols-3 gap-5">
            {[
              {
                t: "Authorized in writing",
                d: "Scope is confirmed in writing before the first probe. Production, staging, both — you draw the line, the harness holds it.",
                chip: "scope",
              },
              {
                t: "Rate ceilings and stop conditions",
                d: "Request ceilings, forbidden actions and kill switches live in the run harness. A scope breach stops the run, not a debate.",
                chip: "limits",
              },
              {
                t: "Proof without exfiltration",
                d: "Evidence shows reachability — a count, a name field — never a copy of customer data. Secrets are reported, never stored.",
                chip: "evidence",
              },
            ].map((c, i) => (
              <Reveal key={c.t} delay={i * 90}>
                <div className="panel p-6 h-full">
                  <Chip tone="neutral" className="mb-4">{c.chip}</Chip>
                  <p className="font-display text-[1.0625rem] text-ink mb-2">{c.t}</p>
                  <p className="text-small muted-2 leading-relaxed">{c.d}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220} className="mt-10">
            <p className="text-small muted-2 max-w-2xl">
              The full rules of engagement — what Harch touches, what it stores, and what it never
              does — are written out on the security page. If it isn&apos;t there, we don&apos;t do
              it.
            </p>
          </Reveal>
        </div>
      </section>

      <FaqBlock
        items={[
          {
            q: "Does the agent need credentials?",
            a: "By default, no — production runs are credential-free, like a real outside attacker. Authenticated areas use staging credentials that stay vaulted, and that opt-in is explicit.",
          },
          {
            q: "What happens if the agent finds something catastrophic?",
            a: "It proves reachability without exfiltrating, marks severity honestly, and the finding routes to the owner immediately. Destructive actions — deletion, mass modification, encryption — are forbidden actions in the harness, not guidelines.",
          },
          {
            q: "Can we run it against staging only?",
            a: "Yes. Staging-only is a legitimate starting posture, and many pilot teams start there. Production coverage can be enabled later, per host.",
          },
          {
            q: "When can we actually run this?",
            a: "The attack engine and proof format are in active development; the first pilot cohort opens in early 2027. The status page tracks what exists today, honestly.",
          },
        ]}
      />

      <ClosingCta
        title="See the loop on something you own."
        accent="Then decide if you trust it."
        sub="The pilot is small on purpose. Every deployment gets founder-level attention — and every claim gets tested."
      />
    </>
  );
}
