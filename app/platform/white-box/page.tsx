import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  CrossLinker,
  ClosingCta,
  FaqBlock,
} from "@/components/page";
import { Tour, type TourItem } from "@/components/platform/tour";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScanReport } from "@/components/mocks/scan-report";
import { Terminal } from "@/components/mocks/terminal";
import { FindingDetail } from "@/components/mocks/finding-detail";

/* ============================================================================
   /platform/white-box — the repository, read like an attacker.
   Hero: the scan report as the queue holds it. Then the tour: three stops
   through one scan — trace, report, line. Every mock below is illustrative;
   Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "White-box analysis",
  description:
    "White-box analysis reads your repository the way an attacker would — hunting missing checks and dangerous defaults — and validates what it finds against the live app.",
  alternates: { canonical: "/platform/white-box" },
};

/* --------------------------------------------------------------- data -- */

const FINDINGS = [
  {
    title: "Sharing token accepted after revocation",
    file: "src/sharing/verifyToken.ts:27",
    text: "The revoke path updates the database — the verification path never reads it. Revoked links keep opening the resource.",
  },
  {
    title: "Admin routes mounted without the authz middleware",
    file: "src/admin/router.ts:88",
    text: "The middleware exists. These routes were mounted outside it — any session reaches admin actions.",
  },
  {
    title: "Debug endpoint enabled in production config",
    file: "src/server.ts:12",
    text: "A debug flag meant for staging ships in the production config — and answers on the live host.",
  },
];

const TO_FIX = [
  {
    n: "01",
    title: "Points at the line",
    text: "file:line, the change that introduced it, and the routes that reach it — triage without archaeology.",
  },
  {
    n: "02",
    title: "Tested on the live app",
    text: "A code path that can't be reached, or a check that actually holds, is dropped. The repository alone never has the final word.",
  },
  {
    n: "03",
    title: "A fix to commit",
    text: "A scoped diff with the ownership check restored — reviewable in seconds.",
  },
];

const LINEAGE = [
  {
    n: "01",
    title: "The line",
    text: "src/api/orders.ts:41 — where the flaw was written.",
  },
  {
    n: "02",
    title: "The change",
    text: "PR #482 — the diff that introduced it, linked.",
  },
  {
    n: "03",
    title: "The workload",
    text: "ECS task checkout-7f3b — what actually serves it in production.",
  },
];

const LINEAGE_MOCK: [string, string][] = [
  ["the line", "src/api/orders.ts:41"],
  ["the change", "PR #482 · merged 11 days ago"],
  ["the workload", "ECS task checkout-7f3b"],
];

const GUIDES = [
  {
    href: "/guides/ai-penetration-testing",
    kicker: "Field guide · methodology",
    title: "AI penetration testing, without the magic tricks.",
    note: "What the term should mean — what a machine can do to your web app today, and where a human has to start.",
  },
  {
    href: "/guides/continuous-pentesting",
    kicker: "Field guide · operating model",
    title: "Continuous security, proven by retesting.",
    note: "The annual pentest assumed change once a year. This is the operating model that replaces a snapshot with a state.",
  },
  {
    href: "/guides/cloud-attack-paths",
    kicker: "Field guide · cloud",
    title: "Cloud attack paths: map the route, not the alert count.",
    note: "Alert counts change no decisions. Routes an attacker can actually walk tell you what to fix first.",
  },
];

const FAQ = [
  {
    q: "Is this SAST?",
    a: "No. SAST flags patterns and ranks them by guesswork — hence the wall of warnings. Harch traces paths: who can reach this code, what it controls, whether the live app actually behaves that way. Reachable and real, or dropped.",
  },
  {
    q: "Which languages?",
    a: "The initial focus is TypeScript/JavaScript and Python web frameworks — where the first cohort's code actually lives. More stacks are added as the pilot matures, announced when they hold, not when they're hoped for.",
  },
  {
    q: "Do you need my source code?",
    a: "No — white-box is one way in, not a requirement. With the repository, code findings correlate with live proof and triage gets shorter. Without it, Harch starts from the outside and still proves what it finds.",
  },
];

/* ------------------------------------------------- the tour — three stops -- */

const TOUR: TourItem[] = [
  {
    id: "read-trace",
    label: "Read like an attacker",
    h3: "Read like an attacker.",
    blurb:
      "The agent walks your source the way an attacker reconnoitres it: from the routes inward, hunting the missing check and the dangerous default — then makes the source prove the path is real.",
    explore: "/guides/ai-penetration-testing",
    chip: "WHITE-BOX — CODE TRACE",
    mock: (
      <Terminal
        title="harch trace — meridian/payments-api"
        lines={[
          { t: "cmd", text: 'harch trace --repo meridian/payments-api --suspect "order lookup"' },
          { t: "out", text: "walking the routes that reach src/api/orders.ts…" },
          { t: "out", text: "GET /api/v1/orders/:id → requireSession → findFirst({ id })" },
          { t: "dim", text: "40 routes traced · 03 reach the lookup without an owner check" },
          { t: "err", text: "candidate: where: { id: req.params.id } — orgId never consulted" },
          { t: "ok", text: "candidate held — reachable by any signed-in tenant, live-checked" },
        ]}
      />
    ),
  },
  {
    id: "read-report",
    label: "One report, traced",
    h3: "One report, traced.",
    blurb:
      "Candidates become findings only when the trace through the source makes them real — file, line, and what the line fails to check. New, fixed, still there, came back: the delta since the last scan, no archaeology.",
    explore: "/platform/black-box",
    chip: "WHITE-BOX — SCAN REPORT",
    mock: (
      <Terminal
        title="harch scan — meridian/payments-api · scan #14"
        lines={[
          { t: "cmd", text: "harch scan --repo meridian/payments-api" },
          { t: "out", text: "1,204 files read · routes traced from handler to query" },
          { t: "err", text: "critical — SQL built from the raw query string · src/search/orders.ts:88" },
          { t: "err", text: "high — IDOR on /api/v1/orders/:id · src/api/orders.ts:41" },
          { t: "dim", text: "medium — verbose stack traces on unhandled errors · middleware/error.ts:19" },
          { t: "ok", text: "03 confirmed, each replayed before it counted · 28m" },
        ]}
      />
    ),
  },
  {
    id: "read-line",
    label: "From finding to line",
    h3: "From finding to line.",
    blurb:
      "What survives lands as a case file — the line it was written on, the requests that prove it on the live app, and a fix to commit. The repository alone never has the final word.",
    explore: "/platform/code-review",
    chip: "WHITE-BOX — FINDING 001",
    mock: <FindingDetail />,
  },
];

/* --------------------------------------------------------------- page -- */

export default function WhiteBoxPage() {
  return (
    <>
      <PageHero
        kicker="Platform — white-box"
        title="Your code, read like an attacker."
        titleAccent="Paths and intent, not warning walls."
        sub="The agent is being built to read your repository hunting for the missing check, the dangerous default, the path from input to impact — and to test what it finds against the live app before it counts."
        status={{
          tone: "high",
          label: "Next — cohort 01",
          note: "Correlation of code paths with live findings ships with the first cohort.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/status" variant="ghost">Platform status</Btn>
          </>
        }
        visual={<ScanReport />}
      />

      {/* the window — the report as the queue holds it */}

      {/* the tour — three stops through one scan */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The read — route to line"
            title="One scan,"
            accent="traced stop by stop."
            sub="The agent is being built to read the repository the way an attacker would — three stops through the same scan, from the route to the line."
          />
          <Reveal className="mb-10 -mt-4">
            <p className="flex flex-wrap items-center gap-3">
              <Chip tone="neutral">Next — cohort 01</Chip>
              <span className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
                every window below illustrates the design — Meridian is a fictional target
              </span>
            </p>
          </Reveal>
          <Tour items={TOUR} />
        </div>
      </section>

      {/* A — the difference */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The difference"
            title="Real paths,"
            accent="not a wall of SAST warnings."
            sub="Static tools flag patterns and drown you. Harch traces intent: who can reach this code, what it controls, and whether the live app actually behaves that way."
          />
          <div className="grid md:grid-cols-3 gap-4">
            {FINDINGS.map((f, i) => (
              <Reveal key={f.file} delay={i * 90}>
                <div className="panel p-6 h-full flex flex-col">
                  <p className="kicker mb-4">Finding · white-box</p>
                  <p className="font-display text-[1.0625rem] text-ink leading-snug">{f.title}</p>
                  <p className="font-mono text-[0.8125rem] text-ink mt-2.5 break-words">{f.file}</p>
                  <p className="text-small muted-2 leading-relaxed mt-3">{f.text}</p>
                  <div className="mt-auto pt-5">
                    <Chip tone="proof">checked on the live app</Chip>
                  </div>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={260}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — from finding to fix */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="From finding to fix"
            title="Points at the line."
            accent="Tests it live. Hands you the diff."
            sub="The finding names its line, survives the live check, and arrives with a diff — no archaeology, no backlog grooming."
          />
          <FeatureGrid items={TO_FIX} />
        </div>
      </section>

      {/* C — provenance */}
      <section className="night bg-night bg-grid-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Provenance"
            title="From the line it was written on,"
            accent="to the machine that runs it."
            sub="Every code finding keeps its full lineage — so the fix goes to the team that owns the surface, not to whoever triages the queue."
          />
          <div className="grid lg:grid-cols-[1.15fr_1fr] gap-10 items-start">
            <div className="hairline-t">
              {LINEAGE.map((s) => (
                <div key={s.n} className="hairline-b">
                  <FeatureRow night n={s.n} title={s.title} text={s.text} />
                </div>
              ))}
            </div>
            <Reveal delay={160} className="lg:sticky lg:top-24">
              <div className="panel p-6 sm:p-7">
                <p className="kicker kicker-acid mb-5">Lineage — as the queue holds it</p>
                <div className="flex flex-col font-mono text-[0.75rem]">
                  {LINEAGE_MOCK.map(([k, v]) => (
                    <div key={k} className="flex flex-wrap justify-between gap-x-6 gap-y-1 py-3 border-t border-nline">
                      <span className="text-cream-3">{k}</span>
                      <span className="text-cream text-right break-words">{v}</span>
                    </div>
                  ))}
                  <p className="py-3 border-t border-nline text-cream-3">
                    fix routed to the team that owns the surface
                  </p>
                </div>
                <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                  Illustrative — Meridian is a fictional target
                </p>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      <CrossLinker current="/platform/white-box" />

      {/* guides teaser */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-2xl">
            <p className="kicker mb-4">Field guides</p>
            <h2 className="display-3">
              Read the field guides. <span className="muted">Written for skeptics, not believers.</span>
            </h2>
          </Reveal>
          <div className="grid md:grid-cols-3 gap-4">
            {GUIDES.map((g, i) => (
              <Reveal key={g.href} delay={i * 80}>
                <Link
                  href={g.href}
                  className="group panel p-6 h-full flex flex-col hover:border-hairline-2 transition-colors"
                >
                  <p className="kicker mb-3">{g.kicker}</p>
                  <p className="font-display text-[1.0625rem] text-ink leading-snug">{g.title}</p>
                  <p className="text-small muted-2 mt-2.5 leading-relaxed">{g.note}</p>
                  <p className="mt-auto pt-5 kicker kicker-acid flex items-center gap-2">
                    Read the guide
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <FaqBlock items={FAQ} />
      <ClosingCta
        title="Read your code like an attacker."
        accent="Before an attacker does."
        sub="Connect a repository and a live URL — white-box ships with cohort 01, early 2027."
      />
    </>
  );
}
