import type { Metadata } from "next";
import { SectionHead, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Btn, Chip } from "@/components/ui";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
export const metadata: Metadata = {
  title: "Platform status",
  description:
    "What exists, what's next, and what's planned — the honest state of the Harch build. Updated as the work moves.",
  alternates: { canonical: "/status" },
};

/* ============================================================================
   THE INSTRUMENT — status with its own art direction.
   The display is the ledger statement · the instrument band reads out the
   three states with dots and real item counts · the three-track panel grid
   stays (pre-133 pattern, kept honest) · the reading key and changelog stay.
   ========================================================================== */

const TRACKS: {
  phase: "now" | "next" | "planned";
  chip: string;
  tone: "ok" | "high" | "neutral";
  note: string;
  items: [string, string, GlyphName][];
}[] = [
  {
    phase: "now",
    chip: "In the lab today",
    tone: "ok",
    note: "Under active development — exists as working code, not slideware.",
    items: [
      ["The console, demonstrated", "The operator's workspace as a working reference implementation: the engagement alive at a glance, the runs with a journal player, the findings queue with real filters, the evidence store with its chain-verify walk, the agent roster, the boundary object — a command palette (⌘K) over it all. The interfaces work in your browser; the engine underneath is the operational core, not yet wired to a customer's store.", "terminal"],
      ["The operational core", "The engine behind the product: engagements with scope as hashed, sealed contracts; deny-by-default scope enforcement on every action; persistent run journals with crash recovery (a killed worker resumes from its journal); a hash-chained, tamper-evident evidence record; the finding lifecycle with retest and regression; tenant-scoped access. Real Python, in core/ of the public repo, tested by its own CI — including a kill -9 recovery test and evidence-tamper detection. Not yet customer-facing, and never claimed to be.", "lock"],
      ["Attack engine", "The offensive core for live web apps and APIs: walk flows, tamper inputs, chain findings. Recon → attack → chain, in the harness. The reference loop now runs for real in the core against the owned local estate — a reference implementation, not the autonomous engine yet.", "probe"],
      ["Proof format", "The finding object as we intend it to ship: replayable requests, impact in plain words, origin file:line, suggested fix, retest plan. The core files findings with evidence hashes and computed CVSS vectors from its own runs.", "key"],
      ["Scope enforcement harness", "Authorized targets, rate ceilings, testing windows and kill switches checked in code on every single action — deny-by-default, every denial recorded as a boundary event on a hash-chained record. Working in the core, proven by a test matrix per rule.", "scope"],
      ["This site, open source", "The site you are reading — design, copy, code, and the Meridian demonstration corpus every illustrative number traces to — lives in public at github.com/HarchCorp/harch-security, alongside the operational core in the same repository.", "git"],
      ["The proof standard, published", "The six-clause standard every finding is held to — versioned, public, pre-pilot — published at the lab.", "vault"],
      ["The engagement desk, demonstrated", "The complete customer workflow as a working reference implementation — scope, attestation, live follow, review, evidence, exports, retest — with export generators that run in your browser from the public corpus. The same workflows now exist as tested core code (engagement lifecycle, exports, attestation) on the lab engagement; the desk itself still renders the public corpus, not a customer's.", "scope"],
    ],
  },
  {
    phase: "next",
    chip: "Next — cohort 01",
    tone: "high",
    note: "Ships with the first pilot cohort, opening early 2027.",
    items: [
      ["Pilot deployments", "Continuous runs on real applications with the first cohort — small on purpose, founder-led.", "users"],
      ["Change triggers", "Runs that fire on deploy and merge, not on a calendar.", "git"],
      ["Findings dashboard", "One queue: findings, proofs, retest status, run history — the console this site illustrates.", "window"],
      ["White-box correlation", "Code paths joined with live findings: the line, the change that introduced it, the workload that serves it.", "branch"],
    ],
  },
  {
    phase: "planned",
    chip: "Planned",
    tone: "neutral",
    note: "Designed, sequenced after the core loop proves out. No dates we can't defend.",
    items: [
      ["Cloud attack-path graph", "AWS, Azure, GCP and Kubernetes joined into ranked, multi-hop routes — read-only, verified hop by hop.", "cloud"],
      ["Merge gate", "Offensive review on every pull request: the exact line, suggested fix, hold-the-merge mode.", "branch"],
      ["Dependency guard", "Coding-agent installs checked against near-miss package names before they reach your build.", "hex"],
      ["Delivery integrations", "Findings to tickets, chat, editors and coding agents over MCP — the last mile, built last.", "route"],
    ],
  },
];

const CHANGELOG: [string, string][] = [
  ["2026-12-22", "The offensive turn announced — Harch becomes an autonomous offensive security company. The founder's letter explains the reasoning."],
  ["2026-12-25", "Site v2 ships open source: new platform, new positioning, honest status page. Old post-quantum site retired with gratitude."],
  ["2026-12-27", "The operational core lands open source: engagements with sealed scope contracts, per-action deny-by-default enforcement, durable runs that survive a killed worker, a hash-chained evidence record with tamper detection, the finding lifecycle, and tenant-scoped access — real code, its own test suite and CI, in core/ of the public repo."],
  ["2026-12-27", "The console ships: the operator's workspace — six modules (overview, runs, findings, evidence, agents, scope) over the one canon, with the journal player, the queue's filters, the chain-verify walk and the command palette. Reference implementation, honestly labeled."],
  ["2027 — early", "Pilot cohort 01 opens. Pilot terms are scoped directly with the founder; there is no self-serve flow yet, and we won't pretend otherwise."],
];

const LEGEND: { label: string; dot: string; tone: "ok" | "high" | "neutral" }[] = [
  { label: "In the lab — working code", dot: "#2e7d4f", tone: "ok" },
  { label: "Next — cohort 01", dot: "#a8681f", tone: "high" },
  { label: "Planned — designed, honest enough to be cut", dot: "#52525b", tone: "neutral" },
];

export default function Status() {
  return (
    <>
      {/* ---------- the instrument hero ---------- */}
      <section className="bg-dots-paper hairline-b relative overflow-hidden">
        <div className="container-h pt-16 lg:pt-24 pb-10 lg:pb-12">
          <div className="max-w-3xl">
            <Reveal>
              <p className="kicker mb-8">Platform status — last reviewed 2026-12-27</p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="font-display font-medium text-[clamp(2.2rem,4.4vw,3.95rem)] leading-[1.05] tracking-[-0.035em] text-ink">
                The state of
                <br />
                the build,
                <br />
                <span className="text-[#3f3f46]">not roadmap</span>
                <br />
                <span className="text-[#3f3f46]">theater.</span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">
                Most roadmap pages are marketing. This one is a ledger: what exists as working
                code, what ships next, and what we are only designing. When something moves,
                this page moves with it.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-7 flex flex-wrap items-center gap-3">
                <span className="inline-flex items-center gap-2.5 border border-hairline-2 px-3.5 py-2 font-mono text-[0.6875rem] tracking-[0.15em] uppercase text-[#52525b]">
                  <span className="w-1.5 h-1.5 rounded-full bg-acid-2" aria-hidden="true" />
                  Pre-pilot
                </span>
                <span className="text-small muted">
                  First cohort opens early 2027 — scoped directly with the founder.
                </span>
              </div>
            </Reveal>
            <Reveal delay={240}>
              <div className="mt-8 flex flex-wrap gap-4">
                <Btn href="/contact" dots>Request access</Btn>
                <Btn href="/writing/the-offensive-turn" variant="ghost">Read the letter</Btn>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ---------- the instrument band — state dots, real counts ---------- */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-10 lg:py-12">
          <Reveal>
            <figure className="legend-card m-0 not-prose max-w-3xl">
              <figcaption className="legend-head">
                <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-acid shrink-0" />
                The instrument — how to read what follows
              </figcaption>
              {LEGEND.map((l, li) => (
                <div key={l.label} className="legend-row">
                  <span className="legend-dot" style={{ background: l.dot }} aria-hidden="true" />
                  <span className="truncate">{l.label}</span>
                  <span className="legend-count">
                    {String(TRACKS[li].items.length).padStart(2, "0")} items
                  </span>
                </div>
              ))}
            </figure>
          </Reveal>
        </div>
      </section>

      {/* ---------- the three tracks (kept honest) ---------- */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section grid lg:grid-cols-3 gap-5">
          {TRACKS.map((t, ti) => (
            <Reveal key={t.phase} delay={ti * 90}>
              <div className="panel p-6 lg:p-7 h-full flex flex-col">
                <Chip tone={t.tone} className="mb-2 self-start">{t.chip}</Chip>
                <p className="text-[0.8125rem] muted-2 leading-relaxed mb-6">{t.note}</p>
                <div className="flex flex-col gap-5">
                  {t.items.map(([k, v, g]) => (
                    <div key={k} className="hairline-t pt-4 first:pt-0 first:border-t-0 flex gap-3">
                      <Glyph name={g} size={14} className={`shrink-0 mt-1 ${ti === 0 ? "text-ink-2" : "text-ink-3"}`} />
                      <span>
                        <p className="font-display text-[0.9375rem] text-ink mb-1.5">{k}</p>
                        <p className="text-[0.8125rem] muted-2 leading-relaxed">{v}</p>
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </Reveal>
          ))}
        </div>
      </section>

      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How to read this page"
            title="In the lab means it runs."
            accent="Planned means it might not."
            sub="We deliberately use three words, not five shades of soon. 'In the lab' is working code behind a door. 'Next' is committed, scoped to cohort 01. 'Planned' is designed — and honest enough to be cut. When a page elsewhere says 'pre-pilot', it means exactly this page: the lab is running, cohort 01 has not opened. Ask us about any line; if we can't defend it, we'll change it."
          />
          <Reveal delay={120}>
            <div className="panel-raised p-6 lg:p-8">
              <p className="kicker mb-5">Recent updates</p>
              <div className="flex flex-col">
                {CHANGELOG.map(([date, text], i) => (
                  <div key={date} className={`grid sm:grid-cols-[130px_1fr] gap-2 sm:gap-6 py-4 ${i > 0 ? "hairline-t" : ""}`}>
                    <span className="font-mono text-[0.75rem] text-ink-3">{date}</span>
                    <span className="text-small text-ink-2 leading-relaxed">{text}</span>
                  </div>
                ))}
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      <ClosingCta
        secondary={{ label: "How it works", href: "/how-it-works" }}
        title="Hold us to this page."
        accent="Every line of it."
        sub="If what we ship in 2027 doesn't match what this page promised in 2026, quote us. We'll have earned the embarrassment."
      />
    </>
  );
}
