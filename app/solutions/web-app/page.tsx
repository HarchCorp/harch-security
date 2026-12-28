import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureRow, HonestyNote, FaqBlock } from "@/components/page";
import { HeroPair, Btn, ArrowRight, Signal } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";
import { VerifyScene, ReconScene } from "@/components/fx/atlas-scenes";
import { PathSection } from "@/components/solutions/path-section";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /solutions/web-app — web & API pentesting as a solution.
   The need, framed: the findings that reach customer data live in auth,
   sessions and business logic — the classes scanners hedge on. Continuous
   runs, every finding reproduced. The product page
   (/products/web-app-pentesting) carries the product itself.
   Chantier 183: the fold carries a real photographic plate; the proof band
   and the scanner band carry the drawn scenes — no replay mock, no cards.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Web & API Penetration Testing | Harch",
  description:
    "Continuous web and API penetration testing: auth, sessions, business logic and customer-data paths, probed the way an attacker would — every finding carried with proof you can act on.",
  alternates: { canonical: "/solutions/web-app" },
};

/* B — the loop, probe to fix */
const SEQUENCE = [
  {
    n: "01",
    title: "Point it at a target",
    text: "One URL and a scope in writing before the first probe fires. If the paths behind login matter, credentials for a test account ride along — authenticated journeys are where customer data lives.",
  },
  {
    n: "02",
    title: "Probe like an attacker",
    text: "The agent walks the app the way a human adversary does: real user journeys first, then off-script — auth, sessions, object-level authorization, business logic, the API the frontend forgot it exposed.",
  },
  {
    n: "03",
    title: "Reproduce the exploit",
    text: "Every candidate finding is executed and recorded — the request, the response, and what the pair proves. What does not reproduce is dropped, however promising it looked on paper.",
  },
  {
    n: "04",
    title: "Open the fix",
    text: "Findings arrive as the line, the why and a draft diff. After merge, the retest replays the exploit — the finding closes when the replay fails, and reopens if a refactor brings it back.",
  },
];

/* D — what an engagement covers */
const COVERAGE = [
  {
    n: "01",
    title: "Auth, sessions & logic",
    text: "Login, reset and session flows, privilege boundaries, and the business rules an attacker bends — where the findings that reach customer data actually live.",
  },
  {
    n: "02",
    title: "API-native coverage",
    text: "REST and GraphQL, including mutations with no UI route. The surface an attacker sees, not the surface your frontend happens to use.",
  },
  {
    n: "03",
    title: "Browser, terminal & network surfaces",
    text: "The same target read as a browser, an API client and a network observer — because where a vulnerability lives decides how it is found.",
  },
  {
    n: "04",
    title: "Fixes, not just findings",
    text: "Every finding points at the line and carries a proposed diff; the retest closes it when the fix holds. A PDF you have to translate is not the deliverable.",
  },
];

const FAQ = [
  {
    q: "What does a run need from us?",
    a: "A URL and written scope; credentials for an authenticated test account if those journeys are in scope. Nothing deployed, nothing installed. Once the pilot is underway, runs re-trigger on deploys — the report your buyer reads reflects the current build, not last year's.",
  },
  {
    q: "Does continuous testing replace our annual pentest?",
    a: "Where a mandate or a buyer requires an accredited third party, no — and we will not pretend otherwise. Continuous testing is built to hold the line between engagements, keep the estate clean before the auditors arrive, and make the mandated assessment cheaper. Skipping a required assessment would be a comfortable lie, and comfortable lies get found in due diligence.",
  },
  {
    q: "How is production data handled during a run?",
    a: "Proofs are built to demonstrate reach without hoarding data: a 200 on another tenant's order is the finding — the order itself is not kept. Every action the agent takes is recorded against the written scope, and anything outside scope is a bug in Harch, not a requirement of yours.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "Web & API pentesting", href: "/solutions/web-app" },
]);

/* Closing — the money band, with the walkthrough as the door: the primary
   CTA is "Book a call" → /demo (the session page), per this page's brief. */
function CloseBand({
  title,
  accent,
  sub,
  secondary,
}: {
  title: string;
  accent?: string;
  sub: string;
  secondary: { label: string; href: string };
}) {
  return (
    <>
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
      <section className="night bg-night relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            {title}
            {accent && (
              <>
                <br />
                <span className="text-cream-3">{accent}</span>
              </>
            )}
          </h2>
          <p className="mt-5 text-body muted-2 max-w-xl mx-auto">{sub}</p>
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Btn href="/demo" dots>Book a call</Btn>
            <Btn href={secondary.href} variant="ghost">{secondary.label}</Btn>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
        </div>
      </section>
    </>
  );
}

export default function WebAppSolutionPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — web & API pentesting"
        title="Pentests that run continuously,"
        titleAccent="with proof you can act on."
        sub="Auth, sessions, business logic and customer-data paths, probed the way an attacker would."
        status={{
          tone: "neutral",
          label: "The core loop — first to ship",
          note: "pilot cohort 01 opens early 2027",
        }}
        ctas={<HeroPair primary="Book a call" primaryHref="/demo" />}
        visual={
          /* the fold plate — the estate under test as real photography
             (the rack and its switches, credited), the proof promise riding
             over it in glass (the products fold grammar, chantier 183) */
          <PhotoFrame
            src="/media/img/cat-network.jpg"
            alt="Server rack with network switches and patch cables"
            tint="soft"
            scrim
            priority
            className="aspect-[16/10]"
          >
            <div className="glass-strong absolute top-4 left-4 right-auto z-[4] px-4 py-3 max-w-[15rem] sm:max-w-[16rem]">
              <div className="flex items-start gap-2.5">
                <span className="mt-0.5 flex h-5 w-5 flex-none items-center justify-center rounded-[6px] bg-[#2244ee] text-white">
                  <Signal size={11} />
                </span>
                <p className="min-w-0 font-mono text-[0.6875rem] font-medium tracking-[0.04em] text-ink">
                  Every finding arrives with its proof
                </p>
              </div>
            </div>
            <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(11,16,36,0.8)]">
              web apps · APIs — walked end to end
            </p>
          </PhotoFrame>
        }
      />

      {/* THE PATH — from one URL to the closed retest */}
      <PathSection
        eyebrow="The path — from one URL to the closed retest"
        title="Point it at a target,"
        accent="and the loop runs itself."
        steps={[
          { label: "The target", sub: "one URL" },
          { label: "The probe", sub: "like an attacker" },
          { label: "The proof", sub: "reproduced" },
          { label: "The fix", sub: "a diff, not a doc" },
        ]}
        foot="Illustrative — the engagement sequence. Continuous means it re-runs on every deploy, not every renewal date."
      />

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* A — watch the test, then replay the proof */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The standard of proof"
            title="Watch the test."
            accent="Then replay the proof."
            sub="Every finding carries its recorded request and response, sealed as a pair — the same evidence your engineer, your buyer's security team and an auditor can each read without a call."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper max-w-5xl mx-auto">
              <VerifyScene className="absolute inset-0 w-full h-full" />
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pair, sealed: request, response, retest, hash
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* B — probe, prove, and hand off the fix */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How a run works"
            title="Probe, prove,"
            accent="and hand off the fix."
            sub="The loop Harch is being built around — the same four beats for a checkout flow and a financial API. What changes between targets is the attack surface, never the standard."
          />
          <div className="max-w-3xl hairline-t">
            {SEQUENCE.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} />
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* C — real exploits, not a wall of maybes */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="What scanners can't say"
            title="Real exploits,"
            accent="not a wall of maybes."
            sub="The findings that reach customer data live in object-level checks and business logic — exactly where automated scanners hedge with “possible”. Harch is being built to carry each class to a reproduced verdict, request and response recorded."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper-2">
              <ReconScene className="absolute inset-0 w-full h-full" />
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the walk: surface mapped, entry points ranked, scope respected
            </p>
          </Reveal>
        </div>
      </section>

      {/* D — what an engagement covers */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Scope of an engagement"
            title="What a web and API engagement covers."
            sub="Not a scan of the frontend and a shrug at the rest — the engagement is being designed around the surfaces an attacker actually uses."
          />
          <div className="grid gap-x-6 gap-y-10 md:grid-cols-2 lg:grid-cols-4">
            {COVERAGE.map((c, i) => (
              <Reveal key={c.n} delay={i * 80}>
                <p className="font-mono text-[0.75rem] text-ink-3">{c.n}</p>
                <p className="mt-3 font-display text-[1.0625rem] text-ink">{c.title}</p>
                <p className="mt-2 text-small muted-2 leading-relaxed">{c.text}</p>
              </Reveal>
            ))}
          </div>
          <Reveal delay={260}>
            <p className="mt-12 hairline-t pt-8 flex flex-wrap items-center gap-x-3 gap-y-2 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              The need lives here; the product lives here:
              <Link
                href="/products/web-app-pentesting"
                className="group inline-flex items-center gap-2 text-ink hover:underline underline-offset-4"
              >
                Web app &amp; API pentesting
                <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — web and API testing is the core loop cohort 01 runs first. Pilot terms are scoped directly with the founder." />

      <FaqBlock items={FAQ} />

      <CloseBand
        title="Stop shipping unproven risk."
        sub="Point the engine at the application you are least sure about. The walkthrough runs on your scope — or on the demo target first, if you would rather watch."
        secondary={{ label: "The web & API product", href: "/products/web-app-pentesting" }}
      />
    </>
  );
}
