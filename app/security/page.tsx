import type { Metadata } from "next";
import Link from "next/link";
import { ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Btn, Chip } from "@/components/ui";
import { ScatterField } from "@/components/fx/scatter-field";
import { PhotoFrame } from "@/components/fx/photo";
import { SITE } from "@/lib/site";
/* chantier 186 — the living layer: the display rises word by word, the
   never column previews as a rotating truth line, the rule grids carry
   the cursor's warm field, the disclosure path is copyable, and the FAQ
   becomes the measured Accordion. The FaqBlock's DOM (and its FAQPage
   schema) is mirrored page-locally so the shared component stays
   untouched. */
import { TextSplit } from "@/components/fx/text-split";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";
import { Ticker } from "@/components/fx/ticker";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { CopyChip } from "@/components/fx/copy";
import { Accordion } from "@/components/fx/accordion";

export const metadata: Metadata = {
  title: "Security & trust",
  description:
    "What Harch touches, stores, and never does — plus the honest list of what we don't offer yet. An offensive tool must be a defensible guest.",
  alternates: { canonical: "/security" },
};

/* ============================================================================
   THE COVENANT — security & trust with its own art direction.
   The honesty plaque states the certifications we do not hold · the covenant
   ledger: what Harch does (paper) beside what Harch never does (night),
   one hairline rule at a time · the not-yet list keeps its plaque chips ·
   the ScatterField dissolves the paper into the night section.
   ========================================================================== */

const DOES: { n: string; t: string; d: string }[] = [
  {
    n: "01",
    t: "Authorization, in writing",
    d: "No probe fires before scope is confirmed in writing: targets, environments, ceilings, windows. The run harness refuses targets not on the list — enforcement lives in code, not policy.",
  },
  {
    n: "02",
    t: "Read-only cloud access",
    d: "Cloud accounts connect through one scoped, read-only role per account. Nothing shared, nothing standing, no write access — ever. The graph is drawn from live policy, not interviews.",
  },
  {
    n: "03",
    t: "Ceilings and kill switches",
    d: "Every run carries request-rate ceilings, forbidden-action lists and a kill switch that stops the run cold. A scope breach stops the attack, not a debate.",
  },
  {
    n: "04",
    t: "Evidence shows reach",
    d: "A record count, a name field, a truncated ID — enough to prove impact, never a bulk copy of customer data.",
  },
  {
    n: "05",
    t: "Secrets: reported, never stored",
    d: "Credentials discovered during a run are flagged in place — the value is never persisted, transmitted, or reused after the run ends.",
  },
  {
    n: "06",
    t: "Retention, short and stated",
    d: "Run artifacts are retained for the life of the engagement plus a stated window, then deleted.",
  },
  {
    n: "07",
    t: "No tracking, anywhere",
    d: "This site sets no tracking cookies, embeds no third-party analytics, and runs no ad scripts. Our contact form stores what you type, and nothing else.",
  },
];

const NEVER: { n: string; t: string; d: string }[] = [
  {
    n: "01",
    t: "No probe before authorization",
    d: "A target that is not in the written scope is not touched — the harness refuses it before a request is built.",
  },
  {
    n: "02",
    t: "No write access, ever",
    d: "Not in your cloud, not in your source, not in your data. Read-only is a construction, not a promise.",
  },
  {
    n: "03",
    t: "No destructive actions",
    d: "Deletion, mass modification, encryption — forbidden actions, blocked by the harness, not by a policy document.",
  },
  {
    n: "04",
    t: "No secrets kept",
    d: "Discovered credentials are flagged in place and never persisted, transmitted, or reused.",
  },
  {
    n: "05",
    t: "No bulk data copies",
    d: "Proof shows reachability, not exfiltration — the point of a proof is that a human could do it again.",
  },
  {
    n: "06",
    t: "No dark copies",
    d: "When the retention window closes, the artifacts are deleted. There is no second copy somewhere else.",
  },
  {
    n: "07",
    t: "No certifications sold",
    d: "We are not an audit firm and will not sell you an attestation. Human pentest attestations come from accredited providers — we complement them.",
  },
];

function Sq({ tone = "acid" }: { tone?: "acid" | "acid-night" }) {
  return (
    <span
      aria-hidden="true"
      className={`inline-block w-[7px] h-[7px] shrink-0 ${tone === "acid-night" ? "bg-acid-night" : "bg-acid"}`}
    />
  );
}

/* chantier 186 — the FAQ, page-local: the same heading, the same copy and
   the same FAQPage schema the shared FaqBlock emits, with the Accordion
   carrying the rows (measured open/close, one at a time, keyboard-true). */
const SECURITY_FAQ = [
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
];

function SecurityFaq({ items }: { items: { q: string; a: string }[] }) {
  const faqJsonLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
  return (
    <section id="sec-trust-answers" data-rail-section="the answers" className="bg-paper hairline-b">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(faqJsonLd) }}
      />
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions, answered</p>
            <h2 className="display-3">
              The honest answers.
            </h2>
          </Reveal>
          <Reveal delay={100}>
            <Accordion items={items} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}

export default function Security() {
  return (
    <>
      {/* ---------- the hero — clean paper, the rules in writing, one real
            photograph in the empty right column (the identity theme,
            credited — chantier 184) ---------- */}
      <section id="sec-trust-rules" data-rail-section="the rules" className="bg-paper hairline-b relative overflow-hidden">
        <span aria-hidden="true" className="absolute bottom-[-3px] left-0 w-[7px] h-[7px] bg-acid-2 z-[1]" />
        <span aria-hidden="true" className="absolute bottom-[-3px] right-0 w-[7px] h-[7px] bg-acid-2 z-[1]" />
        <div className="container-h pt-16 lg:pt-24 pb-12 lg:pb-16">
          <div className="grid lg:grid-cols-[minmax(0,48rem)_minmax(15rem,20rem)] gap-10 lg:gap-16 lg:items-center">
            <div className="max-w-3xl min-w-0">
            <Reveal>
              <p className="kicker kicker-acid mb-6 flex items-center gap-2.5">
                <Sq />
                Security &amp; trust — the rules of engagement, in writing
              </p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="font-display font-medium text-[clamp(2.4rem,3.6vw,3.4rem)] leading-[1.05] tracking-[-0.02em] text-ink">
                <TextSplit text="What Harch touches," step={55} as="span" className="block" />
                <span className="text-[#3f3f46]">
                  <TextSplit text="stores, and never does." step={40} delay={280} as="span" className="block" />
                </span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-8 text-[1.125rem] leading-[1.6] text-ink-2 max-w-none lg:max-w-[44rem]">
                An offensive security tool is a guest with sharp tools. Guests earn trust with
                rules, written down and enforced — not with adjectives. This page is our rules
                of engagement, and our honest limits.
              </p>
            </Reveal>

            {/* the honesty plaque */}
            <Reveal delay={200}>
              <div className="mt-9 border border-hairline bg-paper-2 px-6 py-5 max-w-none lg:max-w-[38rem]">
                <p data-fx-host className="flex items-center gap-2.5 font-mono text-[0.75rem] tracking-[0.12em] uppercase text-ink font-medium">
                  <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-warn shrink-0" />
                  <Scramble text="No certifications — yet" trigger="hover" duration={420} />
                </p>
                <p className="mt-2 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3 leading-[1.8]">
                  When we hold one, you read it here the same day.
                </p>
              </div>
            </Reveal>

            <Reveal delay={240}>
              <div className="mt-9 flex flex-wrap gap-4">
                <Magnetic strength={5} scale>
                  <Btn href={`mailto:${SITE.email}`} dots>Ask us the hard questions</Btn>
                </Magnetic>
                <Magnetic strength={4}>
                  <Btn href="#disclosure" variant="ghost">Responsible disclosure</Btn>
                </Magnetic>
              </div>
            </Reveal>
            {/* chantier 186 — the never column, previewed as the rotating
                truth line under the CTAs (the ledger below carries all
                seven rules, in full, side by side) */}
            <Reveal delay={280}>
              <p className="mt-6 inline-flex flex-wrap items-center gap-x-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3">
                <span className="text-ink-2">the never column —</span>{" "}
                <span className="text-ink">
                  <Ticker items={NEVER.slice(0, 6).map((r) => r.t)} interval={2100} />
                </span>
              </p>
            </Reveal>
            </div>

            {/* the identity plate — the theme under the rules: authorization
                is an identity question, settled in writing before any probe */}
            <Reveal delay={180} className="min-w-0">
            <PhotoFrame
              src="/media/img/cat-identity.jpg"
              alt="Identity photograph — a biometric identity station"
              tint="soft"
              scrim
              className="aspect-[4/3]"
            >
              <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/90 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
                identity — in writing, before the first probe
              </p>
            </PhotoFrame>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ---------- the covenant ledger — does (paper) vs never (night) ---------- */}
      <section id="sec-trust-ledger" data-rail-section="the ledger" className="bg-paper hairline-b">
        <div className="container-h py-14 lg:py-16">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-6">The ledger</p>
            <h2 className="display-2">
              What Harch does.
              <br />
              <span className="muted">What Harch never does.</span>
            </h2>
          </Reveal>
          <Reveal delay={100}>
            <div className="grid lg:grid-cols-2 border border-hairline">
              {/* DOES — paper */}
              <div className="bg-paper min-w-0 lg:border-r lg:border-hairline">
                <div className="covenant-head bg-paper-2 text-ink border-hairline">
                  <Sq />
                  Does — the paper column
                </div>
                {DOES.map((r) => (
                  <div key={r.n} className="covenant-row">
                    <span className="font-mono text-[0.6875rem] text-ink-3">{r.n}</span>
                    <span>
                      <span className="block font-display text-[1.0625rem] text-ink mb-1">{r.t}</span>
                      <span className="block text-[0.875rem] leading-[1.6] muted-2">{r.d}</span>
                    </span>
                  </div>
                ))}
              </div>
              {/* NEVER — night */}
              <div className="night bg-night min-w-0">
                <div className="covenant-head bg-night-2 !text-cream-2 border-nline">
                  <Sq tone="acid-night" />
                  Never — the night column
                </div>
                {NEVER.map((r) => (
                  <div key={r.n} className="covenant-row !text-cream-2 border-nline">
                    <span className="font-mono text-[0.6875rem] text-cream-3">{r.n}</span>
                    <span>
                      <span className="block font-display text-[1.0625rem] text-cream mb-1">{r.t}</span>
                      <span className="block text-[0.875rem] leading-[1.6] text-cream-2/80">{r.d}</span>
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      {/* ---------- evidence handling — the four rules ---------- */}
      <section id="sec-trust-evidence" data-rail-section="evidence handling" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-5">Evidence handling</p>
            <h2 className="display-2">
              Proof without exfiltration.
              <br />
              <span className="muted">Reachability, not copies.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              The point of a proof is that a human could do it again — not that we took your
              customers&apos; data for a walk.
            </p>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-2 gap-5 items-stretch">
            {[
              ["Evidence shows reach", "A record count, a name field, a truncated ID — enough to prove impact, never a bulk copy of customer data."],
              ["Secrets: reported, never stored", "Credentials discovered during a run are flagged in place — the value is never persisted, transmitted, or reused after the run ends."],
              ["Retention, short and stated", "Run artifacts — requests, responses, findings — are retained for the life of the engagement plus a stated window, then deleted. No dark copies."],
              ["No tracking, anywhere", "This site sets no tracking cookies, embeds no third-party analytics, and runs no ad scripts. Our contact form stores what you type, and nothing else."],
            ].map(([t, d], i) => (
              <Reveal key={t} delay={i * 80} className="h-full">
                <SpotCard className="panel p-6 h-full">
                  <p className="font-display text-[1.0625rem] text-ink mb-2">{t}</p>
                  <p className="text-small muted-2 leading-relaxed">{d}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      {/* ---------- the engagement operating model — how the operation runs ---------- */}
      <section id="sec-trust-operation" data-rail-section="the operation" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-5">The engagement, as an operation</p>
            <h2 className="display-2">
              How a run is governed,
              <br />
              <span className="muted">from kickoff to exit.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              The pilot is founder-led, and that is stated rather than hidden. What follows is
              the operating model an engagement runs on — the same discipline a large vendor
              offers, sized honestly for cohort 01.
            </p>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-2 gap-5 items-stretch">
            {[
              {
                n: "01",
                t: "Kickoff — the rules land first",
                d: "Scope in writing: targets, environments, rate ceilings, forbidden actions, the kill switch. The named contacts on both sides are exchanged before the first probe — you will never wonder who is on the other end of a run.",
              },
              {
                n: "02",
                t: "The cadence — findings with hours, not seasons",
                d: "Runs fire on change and on schedule; findings arrive as objects with evidence, not as a quarter-end PDF. The retest ledger updates as your fixes merge — the state of your queue is a fact, not a meeting.",
              },
              {
                n: "03",
                t: "Escalation — a human, reachable",
                d: "A critical finding pages a human on your side and ours, immediately, with the proof attached. Anything that looks like an incident during a run — ours or yours — stops the run first and is discussed second.",
              },
              {
                n: "04",
                t: "The exit — nothing lingers",
                d: "The engagement ends with the report, the coverage statement, and the retest ledger — and the retention clock starts on every artifact. Secrets were never stored; the rest is deleted on the stated date, and there is no dark copy.",
              },
            ].map((r, i) => (
              <Reveal key={r.n} delay={i * 80} className="h-full">
                <SpotCard className="panel p-6 h-full">
                  <p className="flex items-baseline gap-3 mb-3">
                    <span className="font-mono text-[0.6875rem] text-ink-3">{r.n}</span>
                    <span className="font-display text-[1.0625rem] text-ink">{r.t}</span>
                  </p>
                  <p className="text-small muted-2 leading-relaxed">{r.d}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
          {/* the paperwork, today — the buyer panel asked for the contractual
              surface; the honest answer is: negotiated written terms now, the
              standard templates when there is infrastructure to template */}
          <Reveal delay={140}>
            <p className="mt-8 font-mono text-[0.625rem] leading-[1.9] text-ink-3 max-w-3xl">
              The paperwork, today: pilot engagements run on directly negotiated written terms —
              scope, ceilings, named contacts, retention window — signed by the founder, with
              breach or incident notification in writing within 24 hours. A standard DPA and
              processing terms arrive when there is platform infrastructure beyond hosting to
              cover — they get their own line in the ledger below the day they exist, not after.
            </p>
          </Reveal>
          {/* chantier 147 — the operating model, made tangible on the desk */}
          {/* chantier 186 — the desk link leans toward the cursor */}
          <Reveal delay={180}>
            <p className="mt-4">
              <Magnetic strength={3}>
                <Link
                  href="/demo"
                  className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
                >
                  The operating model made tangible — the engagement desk, station by station
                  <span aria-hidden="true" className="transition-transform group-hover:translate-x-0.5">→</span>
                </Link>
              </Magnetic>
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------- the data handling ledger — where things live ---------- */}
      <section id="sec-trust-data" data-rail-section="where data lives" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-5">The data handling ledger</p>
            <h2 className="display-2">
              Where every byte lives,
              <br />
              <span className="muted">and for how long.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              Trust pages that stop at adjectives are brochures. This one itemizes: the
              infrastructure, the stores, the windows — including the parts that are simply a
              young company using standard infrastructure, said plainly.
            </p>
          </Reveal>
          <Reveal>
            <div className="border border-hairline rounded-[3px] bg-paper overflow-hidden">
              <div className="hidden sm:grid grid-cols-[14rem_1fr] gap-4 px-5 py-2.5 border-b border-hairline bg-paper-2">
                {["the surface", "where it lives · how long"].map((h) => (
                  <p key={h} className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                    {h}
                  </p>
                ))}
              </div>
              {[
                ["This website", "Served by Vercel as a static build. No analytics, no tracking cookies, no third-party scripts — the network tab is the audit. Server logs exist for a short operational window."],
                ["Contact & lead data", "Stored in the Harch lead store — what you type in the form, nothing else. Used for the exchange that prompted it, never sold or listed."],
                ["Run artifacts", "Scoped to the engagement workspace: requests, responses, findings, run history. The pilot default we propose: engagement life + 30 days, unless your written terms say otherwise — then deleted, no dark copies."],
                ["Evidence & secrets", "Evidence shows reach, not copies. Secrets discovered during a run are flagged in place and never persisted, transmitted, or reused."],
                ["The corpus & the standard", "The demonstration corpus, the standard, and this site's code are public in the open repo — versioned in git, readable by anyone, changed in the open."],
              ].map(([k, v]) => (
                <div key={k} className="grid sm:grid-cols-[14rem_1fr] gap-x-4 gap-y-1.5 px-5 py-4 border-b border-hairline last:border-b-0">
                  <p className="font-mono text-[0.6875rem] text-ink">{k}</p>
                  <p className="text-[0.8125rem] text-ink-2 leading-[1.65]">{v}</p>
                </div>
              ))}
              <div className="px-5 py-3 border-t border-hairline bg-paper-2">
                <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                  As the platform grows, sub-processors get their own line here — named, dated, and linked — the day they exist, not after.
                </p>
              </div>
            </div>
          </Reveal>
          <Reveal delay={100}>
            <p className="mt-5 text-small muted max-w-2xl">
              The full legal text lives at <Link href="/privacy" className="link-h">privacy</Link>, the
              reporting path at <Link href="#disclosure" className="link-h">responsible disclosure</Link> — and the
              methods the runs are held to are published at <Link href="/blog" className="link-h">the research</Link>.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------- the not-yet list — the ScatterField dissolves into night ---------- */}
      <section id="sec-trust-notyet" data-rail-section="not yet" className="night bg-night bg-dots-night hairline-b-0 relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-section relative">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker kicker-acid mb-5">Honesty, itemized</p>
            <h2 className="display-2 text-cream">
              What we don&apos;t offer —
              <br />
              <span className="text-cream-3">yet. Said in writing.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              Most vendors bury their limits in an FAQ nobody reads. We put ours on the
              security page, in the first person.
            </p>
          </Reveal>
          <div className="grid md:grid-cols-3 gap-5">
            {[
              ["SOC 2 / ISO 27001", "Not held today. It is on the plan, and this page changes the day an audit passes — not the day we schedule one."],
              ["On-prem / air-gapped", "Not offered. Harch runs in the cloud, and our pilots' data handling is governed by this page. Self-hosting may come as the platform matures; we won't rush it."],
              ["Compliance attestation", "We are not an audit firm and will not sell you a certification. Human pentest attestations, where you need them, come from accredited providers — we complement them."],
            ].map(([t, d], i) => (
              <Reveal key={t} delay={i * 90}>
                <div data-fx-host className="panel !bg-night-2 !border-nline p-6 h-full">
                  <Chip tone="dropped" dot={false} className="mb-4">not yet</Chip>
                  <p className="font-display text-[1.0625rem] text-cream mb-2">
                    <Scramble text={t} trigger="hover" duration={480} />
                  </p>
                  <p className="text-small text-cream-2/85 leading-relaxed">{d}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220} className="mt-10">
            <p className="text-small text-cream-2 max-w-2xl">
              Found a problem in our own house? Our{" "}
              <Link href="#disclosure" className="text-acid-night underline underline-offset-4">
                responsible disclosure policy
              </Link>{" "}
              covers this site and its endpoints — we acknowledge within five business days, and
              we don&apos;t shoot messengers.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------- responsible disclosure — the policy, anchored ---------- */}
      <section id="disclosure" data-rail-section="disclosure" className="bg-paper hairline-b scroll-mt-[90px]">
        <div className="container-h py-14 lg:py-20">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-6">Responsible disclosure</p>
            <h2 className="display-2">
              Report it.
              <br />
              <span className="muted">We won&apos;t shoot the messenger.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              An offensive security company that can&apos;t take its own medicine is a costume.
              This policy covers our own house — the same standard of proof, applied to us.
            </p>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-2 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden items-stretch">
            {[
              {
                h: "Scope",
                ps: [
                  `This policy applies to ${SITE.domain} and its public endpoints (this website, its API routes, and the surfaces it serves). It does not extend to third-party infrastructure we do not operate, and it does not authorize testing of any Harch customer, pilot or otherwise — their assets are theirs.`,
                ],
              },
              {
                h: "How to report",
                ps: [
                  `Email ${SITE.email} with the subject "DISCLOSURE", or use the session form with the topic "Security incident". Describe the finding, reproduction steps, and impact. A security.txt file lives at /.well-known/security.txt for tooling. You can expect an acknowledgment within five business days — usually faster.`,
                ],
              },
              {
                h: "Our commitments",
                ps: [
                  "We acknowledge within five business days. We do not pursue legal action against good-faith researchers who avoid privacy violations, service degradation, and data exfiltration, and who give us a reasonable window before public disclosure.",
                  "We will tell you how we intend to fix the issue, and we will credit you on this page when it is fixed — if you want the credit.",
                ],
              },
              {
                h: "Safe harbor",
                ps: [
                  "If you act in good faith — respect our users' data, avoid disruption, and report promptly — you are within this policy. If you find something that exfiltrates data as part of the proof, stop there and describe the reachability instead: we practice what our evidence policy preaches.",
                ],
              },
            ].map((b, i) => (
              <Reveal key={b.h} delay={i * 70} className="h-full">
                <SpotCard className="bg-paper-2 px-5 sm:px-6 py-6 h-full">
                  <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink mb-3">{b.h}</p>
                  {b.ps.map((p, j) => (
                    <p key={j} className={`text-[0.875rem] text-ink-2 leading-[1.7] ${j > 0 ? "mt-3" : ""}`}>{p}</p>
                  ))}
                  {b.h === "How to report" && (
                    /* chantier 186 — the reporting path, copyable: the email
                       and the security.txt path, both verbatim page text */
                    <div className="mt-4 flex flex-wrap items-center gap-2.5">
                      <CopyChip value={SITE.email} label="copy the email" />
                      <CopyChip value="/.well-known/security.txt" label="copy the path" />
                    </div>
                  )}
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      <SecurityFaq items={SECURITY_FAQ} />

      <ClosingCta
        title="Verify us before you trust us."
        accent="That's the whole point."
        sub="The evaluation guide was written to be used against us. Start there — then write to us with what it turned up."
      />
    </>
  );
}
