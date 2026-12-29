import type { Metadata } from "next";
import Link from "next/link";
import { SectionHead, FeatureRow, HonestyNote } from "@/components/page";
import { Btn, ArrowRight, Signal } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";
import { VerifyScene, ReconScene } from "@/components/fx/atlas-scenes";
import { PathSection } from "@/components/solutions/path-section";
import { SolutionsHero } from "@/components/solutions/hero";
import { SolutionsFaq } from "@/components/solutions/faq";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { DrawIn } from "@/components/fx/draw-in";
import { BeforeAfter } from "@/components/fx/before-after";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { Scramble } from "@/components/fx/scramble";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { Magnetic } from "@/components/fx/magnetic";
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

/* Chantier 186-B — maybes versus exploits: the scanner's hedge against the
   reproduced verdict, as two typographic plates and one seam you drag. Every
   word is copy this page carries. */
function MaybePlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">the scanner&apos;s hedge</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">“possible”</span>
      </div>
      <div className="mt-4 space-y-2.5">
        {["possible vulnerability", "possible vulnerability", "possible vulnerability"].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <div className="h-2.5 rounded-sm bg-ink/12 shrink-0" style={{ width: `${[76, 60, 68][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-2 gap-2.5">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-10 rounded-md border border-hairline bg-paper-2" />
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        a wall of maybes
      </p>
    </div>
  );
}

function ExploitPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">a reproduced verdict</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> request and response recorded
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {["the request", "the response", "what the pair proves", "the line, the why and a draft diff"].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink shrink-0" style={{ width: `${[40, 46, 62, 78][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["request", "response", "retest"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2">
            <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
              <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 truncate">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        what does not reproduce is dropped, however promising it looked on paper
      </p>
    </div>
  );
}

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
      <section id="sec-close" data-rail-section="the door" className="night bg-night relative overflow-hidden">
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
            <Magnetic strength={5} scale>
              <Btn href="/demo" dots>Book a call</Btn>
            </Magnetic>
            <Magnetic strength={4}>
              <Btn href={secondary.href} variant="ghost">{secondary.label}</Btn>
            </Magnetic>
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
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — web & API pentesting"
        title="Pentests that run continuously,"
        titleAccent="with proof you can act on."
        sub="Auth, sessions, business logic and customer-data paths, probed the way an attacker would."
        status={{
          label: "The core loop — first to ship",
          note: "pilot cohort 01 opens early 2027",
        }}
        primary={{ label: "Book a call", href: "/demo" }}
        truth={{
          prefix: "probe like an attacker —",
          items: ["auth", "sessions", "business logic", "customer-data paths", "the API the frontend forgot it exposed"],
        }}
        tiltMax={3}
        visual={
          /* the fold plate — the estate under test as real photography
             (the rack and its switches, credited), the proof promise riding
             over it in glass */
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
                <span className="mt-0.5 flex h-5 w-5 flex-none items-center justify-center rounded-[6px] bg-[#1a1817] text-white">
                  <Signal size={11} />
                </span>
                <p className="min-w-0 font-mono text-[0.6875rem] font-medium tracking-[0.04em] text-ink">
                  Every finding arrives with its proof
                </p>
              </div>
            </div>
            <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
              web apps · APIs — walked end to end
            </p>
          </PhotoFrame>
        }
      />

      {/* THE PATH — from one URL to the closed retest */}
      <PathSection
        id="sec-path"
        railLabel="the path"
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
      <section id="sec-proof" data-rail-section="the standard of proof" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The standard of proof"
            title="Watch the test."
            accent="Then replay the proof."
            sub="Every finding carries its recorded request and response, sealed as a pair — the same evidence your engineer, your buyer's security team and an auditor can each read without a call."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="relative max-w-5xl mx-auto">
              <div className="media-frame aspect-[16/10] bg-paper">
                <DrawIn dur={1600} className="absolute inset-0">
                  <VerifyScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the live chip — the fiber run under the app, drifting INSIDE
                  the plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-fiber.mp4"
                  poster="/media/video/loop-fiber-poster.webp"
                  caption="live · the pair, sealed"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pair, sealed: request, response, retest, hash
            </p>
          </Reveal>
          {/* the proof rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={260}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">every finding carries its recorded request and response, sealed as a pair</span>
              </p>
              <CopyChip value="Every finding carries its recorded request and response, sealed as a pair" label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* B — probe, prove, and hand off the fix */}
      <section id="sec-loop" data-rail-section="how a run works" className="bg-paper hairline-b">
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
      <section id="sec-scanners" data-rail-section="what scanners can't say" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="What scanners can't say"
            title="Real exploits,"
            accent="not a wall of maybes."
            sub="The findings that reach customer data live in object-level checks and business logic — exactly where automated scanners hedge with “possible”. Harch is being built to carry each class to a reproduced verdict, request and response recorded."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper-2">
              <DrawIn dur={1600} className="absolute inset-0">
                <ReconScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the walk: surface mapped, entry points ranked, scope respected
            </p>
          </Reveal>
          {/* maybes versus exploits — one seam you drag (chantier 186-B) */}
          <Reveal delay={260} className="mt-10 min-w-0">
            <p className="max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              Real exploits, not a wall of maybes — drag the seam from the hedge to the verdict:
            </p>
            <div className="relative max-w-[54rem] mt-6">
              <BeforeAfter
                before={<MaybePlate />}
                after={<ExploitPlate />}
                labelBefore="maybes"
                labelAfter="exploits"
                initial={50}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; the pair is replayable line by line
              </p>
            </div>
          </Reveal>
        </div>
      </section>

      {/* D — what an engagement covers */}
      <section id="sec-coverage" data-rail-section="scope of an engagement" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Scope of an engagement"
            title="What a web and API engagement covers."
            sub="Not a scan of the frontend and a shrug at the rest — the engagement is being designed around the surfaces an attacker actually uses."
          />
          {/* the engagement's four surfaces, rotating (chantier 186-B) */}
          <Reveal delay={60}>
            <p className="-mt-6 mb-8 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              an engagement covers —{" "}
              <span className="text-ink">
                <Ticker
                  items={["auth, sessions & logic", "API-native coverage", "browser, terminal & network surfaces", "fixes, not just findings"]}
                  interval={2100}
                />
              </span>
            </p>
          </Reveal>
          <SpotlightGrid className="grid gap-x-6 gap-y-10 md:grid-cols-2 lg:grid-cols-4 min-w-0">
            {COVERAGE.map((c, i) => (
              <Reveal key={c.n} delay={i * 80} className="min-w-0">
                <SpotCard className="h-full min-w-0">
                  <p className="font-mono text-[0.75rem] text-ink-3">{c.n}</p>
                  <p className="mt-3 font-display text-[1.0625rem] text-ink">{c.title}</p>
                  <p className="mt-2 text-small muted-2 leading-relaxed">{c.text}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
          <Reveal delay={260}>
            <p className="mt-12 hairline-t pt-8 flex flex-wrap items-center gap-x-3 gap-y-2 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              The need lives here; the product lives here:
              <Link
                href="/products/web-app-pentesting"
                className="group inline-flex items-center gap-2 text-ink hover:underline underline-offset-4"
              >
                <Scramble text="Web app & API pentesting" trigger="hover" duration={420} />
                <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — web and API testing is the core loop cohort 01 runs first. Pilot terms are scoped directly with the founder." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <CloseBand
        title="Stop shipping unproven risk."
        sub="Point the engine at the application you are least sure about. The walkthrough runs on your scope — or on the demo target first, if you would rather watch."
        secondary={{ label: "The web & API product", href: "/products/web-app-pentesting" }}
      />
    </>
  );
}
