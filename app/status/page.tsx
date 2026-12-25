import type { Metadata } from "next";
import { PageHero, SectionHead, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Btn, Chip } from "@/components/ui";

export const metadata: Metadata = {
  title: "Platform status",
  description:
    "What exists, what's next, and what's planned — the honest state of the Harch build. Updated as the work moves.",
  alternates: { canonical: "/status" },
};

const TRACKS: {
  phase: "now" | "next" | "planned";
  chip: string;
  tone: "ok" | "high" | "neutral";
  note: string;
  items: [string, string][];
}[] = [
  {
    phase: "now",
    chip: "In the lab today",
    tone: "ok",
    note: "Under active development — exists as working code, not slideware.",
    items: [
      ["Attack engine", "The offensive core for live web apps and APIs: walk flows, tamper inputs, chain findings. Recon → attack → chain, in the harness."],
      ["Proof format", "The finding object as we intend it to ship: replayable requests, impact in plain words, origin file:line, suggested fix, retest plan."],
      ["Scope enforcement harness", "Authorized targets checked in code on every probe; rate ceilings and kill switches on every run."],
      ["This site, open source", "The site you are reading — design, copy, code — lives in public at github.com/HarchCorp/harch-security."],
    ],
  },
  {
    phase: "next",
    chip: "Next — cohort 01",
    tone: "high",
    note: "Ships with the first pilot cohort, opening early 2027.",
    items: [
      ["Pilot deployments", "Continuous runs on real applications with the first cohort — small on purpose, founder-led."],
      ["Change triggers", "Runs that fire on deploy and merge, not on a calendar."],
      ["Findings dashboard", "One queue: findings, proofs, retest status, run history — the console this site illustrates."],
      ["White-box correlation", "Code paths joined with live findings: the line, the change that introduced it, the workload that serves it."],
    ],
  },
  {
    phase: "planned",
    chip: "Planned",
    tone: "neutral",
    note: "Designed, sequenced after the core loop proves out. No dates we can't defend.",
    items: [
      ["Cloud attack-path graph", "AWS, Azure, GCP and Kubernetes joined into ranked, multi-hop routes — read-only, verified hop by hop."],
      ["Merge gate", "Offensive review on every pull request: the exact line, suggested fix, hold-the-merge mode."],
      ["Dependency guard", "Coding-agent installs checked against near-miss package names before they reach your build."],
      ["Delivery integrations", "Findings to tickets, chat, editors and coding agents over MCP — the last mile, built last."],
    ],
  },
];

const CHANGELOG: [string, string][] = [
  ["2026-12-22", "The offensive turn announced — Harch becomes an autonomous offensive security company. The founder's letter explains the reasoning."],
  ["2026-12-25", "Site v2 ships open source: new platform, new positioning, honest status page. Old post-quantum site retired with gratitude."],
  ["2027 — early", "Pilot cohort 01 opens. Pilot terms are scoped directly with the founder; there is no self-serve flow yet, and we won't pretend otherwise."],
];

export default function Status() {
  return (
    <>
      <PageHero
        kicker="Platform status — last reviewed 2026-12-25"
        title="The state of the build,"
        titleAccent="not roadmap theater."
        sub="Most roadmap pages are marketing. This one is a ledger: what exists as working code, what ships next, and what we are only designing. When something moves, this page moves with it."
        status={{ tone: "ok", label: "Pre-pilot", note: "First cohort opens early 2027 — scoped directly with the founder." }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/writing/the-offensive-turn" variant="ghost">Read the letter</Btn>
          </>
        }
      />

      <section className="bg-paper hairline-b">
        <div className="container-h py-section grid lg:grid-cols-3 gap-5">
          {TRACKS.map((t, ti) => (
            <Reveal key={t.phase} delay={ti * 90}>
              <div className="panel p-6 lg:p-7 h-full flex flex-col">
                <Chip tone={t.tone} className="mb-2 self-start">{t.chip}</Chip>
                <p className="text-[0.8125rem] muted-2 leading-relaxed mb-6">{t.note}</p>
                <div className="flex flex-col gap-5">
                  {t.items.map(([k, v]) => (
                    <div key={k} className="hairline-t pt-4 first:pt-0 first:border-t-0">
                      <p className="font-display text-[0.9375rem] text-ink mb-1.5">{k}</p>
                      <p className="text-[0.8125rem] muted-2 leading-relaxed">{v}</p>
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
