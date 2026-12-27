import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { PixelField } from "@/components/fx/pixel-field";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { SectionHead, ClosingCta } from "@/components/page";
import { RunLog } from "@/components/runs/run-log";
import {
  RUN_RECORD,
  RUN_LEDGER,
  CANDIDATE_LEDGER,
  INVESTIGATION,
  ENGAGEMENT,
  FINDINGS,
  type Finding,
} from "@/components/canon";

export const metadata: Metadata = {
  title: "Run 041 — the operation, on the record",
  description:
    "Read one autonomous security operation end to end: the map, the probe log, the candidates tested and dropped, the investigation that filed F-001, the retests, and the nightly watch. Meridian is a fictional target — the record is the format.",
  alternates: { canonical: "/runs/run-041" },
};

/* ============================================================================
   /runs/run-041 — the run record. The flagship product-depth surface: what
   an autonomous security operation actually looks like, readable end to end.
   The map the agents drew, the operation's own log, the candidates that did
   not survive the clean replay (shown, not hidden), the investigation of
   F-001 from anomaly to filed object, the validation standard, what the
   customer received, and the watch that followed. Everything draws from
   canon.ts — the same story as the report, the console, the demo.
   ========================================================================== */

/* ------------------------------------------------------------ severity -- */

const SEV: Record<string, { label: string; tone: "critical" | "high" | "neutral" | "dropped" }> = {
  critical: { label: "critical", tone: "critical" },
  high: { label: "high", tone: "high" },
  medium: { label: "medium", tone: "neutral" },
  low: { label: "low", tone: "neutral" },
};

/* ------------------------------------------------------- the status map -- */

const STATUS: Record<Finding["status"], string> = {
  open: "open — fix awaited",
  "came-back": "came back — reopened by the run",
  fixed: "closed by retest",
};

/* ----------------------------------------------------------------- page -- */

export default function RunRecordPage() {
  return (
    <>
      {/* ------------------------------------------------------------- hero --
          the demo hero's grammar: the night field, the centered display, then
          the platform window in flow. Here the window is the run header — the
          platform's run detail, not a marketing panel. */}
      <section className="night bg-night relative overflow-hidden">
        <PixelField variant="hero" beamDeg={26} />
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0"
          style={{
            background:
              "radial-gradient(760px 420px at 50% 24%, rgba(255,255,255,0.11), transparent 62%), radial-gradient(820px 560px at 12% 92%, rgba(255,255,255,0.14), transparent 64%)",
          }}
        />
        <div className="container-h relative z-[2] pt-14 lg:pt-20 pb-10 lg:pb-14 text-center">
          <div className="relative inline-flex mb-6 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
            <Corners className="hidden sm:block" color="var(--color-cream-2)" offset={-6} />
            <p className="flex items-center justify-center gap-2.5 px-3.5 font-mono text-[0.75rem] tracking-[0.08em] uppercase text-cream-2">
              <span className="hidden sm:inline">The run record — illustrative demo, one source of truth</span>
              <span className="sm:hidden">The run record</span>
            </p>
          </div>
          <h1 className="display-xl text-cream text-balance mx-auto h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
            One run,
            <br />
            <span className="text-[#c5c7cd]">the whole record.</span>
          </h1>
          <p
            className="mt-6 text-[1.0625rem] leading-[1.65] text-cream-2 max-w-[40rem] mx-auto h-rise"
            style={{ "--d": "220ms" } as React.CSSProperties}
          >
            This is what an autonomous security operation reads like: the map the agents drew,
            the probes, the candidates tested and dropped, the investigation that turned one odd
            response into a filed finding — and the watch that never left.
          </p>
          <p
            className="mt-7 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3 h-rise"
            style={{ "--d": "300ms" } as React.CSSProperties}
          >
            Illustrative — Meridian is a fictional target · the record is the format being built for cohort 01
          </p>
          {/* the console bridge — the reading register meets the working
              register: the same run 041, live in the console's journal player */}
          <div className="mt-6 h-rise" style={{ "--d": "380ms" } as React.CSSProperties}>
            <Link
              href="/console/runs/run-041"
              className="inline-flex items-center gap-2.5 rounded-[3px] border border-white/20 bg-white/[0.04] px-4 py-2.5 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-cream-2 transition-colors hover:border-white/50 hover:text-cream"
            >
              <i className="h-1.5 w-1.5 rounded-full bg-ok-n" aria-hidden="true" />
              work this run in the console — the journal player ↗
            </Link>
          </div>
        </div>

        {/* the run header — the platform's own grammar: a run detail pane */}
        <div className="container-h relative z-[2] pb-16 lg:pb-20">
          <Reveal delay={120}>
            <div className="mx-auto max-w-5xl night bg-night-2 rounded-[5px] border border-white/10 overflow-hidden shadow-[0_40px_80px_-32px_rgba(0,0,0,0.45)]">
              <Corners />
              <div className="flex items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-white/10 bg-night">
                <p className="flex items-center gap-2.5 font-mono text-[0.6875rem] tracking-[0.1em] text-cream-2 min-w-0">
                  <i className="w-1.5 h-1.5 rounded-full bg-ok-n shrink-0" aria-hidden="true" />
                  <span className="truncate">
                    run {RUN_RECORD.id} <span className="text-cream-3">·</span> {RUN_RECORD.engagement}{" "}
                    <span className="text-cream-3">·</span> {RUN_RECORD.target}
                  </span>
                </p>
                <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">demo</span>
              </div>

              <div className="grid sm:grid-cols-2 lg:grid-cols-4 divide-y sm:divide-y-0 divide-x-0 lg:divide-x divide-white/10">
                {[
                  ["state", RUN_RECORD.state],
                  ["requests", `${RUN_RECORD.requests} · ceiling 60/min enforced`],
                  ["duration", RUN_RECORD.duration],
                  ["candidates", `${RUN_RECORD.candidates.tested} tested · ${RUN_RECORD.candidates.reported} reported · ${RUN_RECORD.candidates.dropped} dropped`],
                ].map(([k, v]) => (
                  <div key={k} className="px-4 sm:px-5 py-4 border-b sm:border-b-0 border-white/[0.06] last:border-b-0 lg:border-b-0">
                    <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-1.5">{k}</p>
                    <p className="font-mono text-[0.75rem] text-cream-2 leading-[1.5]">{v}</p>
                  </div>
                ))}
              </div>

              <div className="px-4 sm:px-5 py-3 border-t border-white/10 bg-night flex flex-wrap items-center gap-x-6 gap-y-1.5">
                {RUN_RECORD.operators.map((o) => (
                  <p key={o.name} className="font-mono text-[0.625rem] text-cream-3">
                    <span className="text-acid-night">{o.name}</span>
                    <span className="text-cream-3"> — {o.role}</span>
                  </p>
                ))}
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      {/* --------------------------------------------------------- the map --
          what the agents discovered before the first probe fired */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="01 · the map"
            title="What the agents discovered, first."
            accent="Scope drawn from reality, not from a spreadsheet."
            sub="Before the first probe, the run walks the application the way a curious user would — registers, logs in, follows the real flows — and joins what it can reach with what is actually deployed. The scope is what exists, not what a document says exists."
          />
          <Reveal>
            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
              {[
                { k: "endpoints", v: String(ENGAGEMENT.endpoints), note: "every reachable route, walked and enumerated", glyph: "endpoint" as GlyphName },
                { k: "flows", v: String(ENGAGEMENT.flows).padStart(2, "0"), note: "register · sign-in · checkout · order history", glyph: "route" as GlyphName },
                { k: "repos watched", v: String(ENGAGEMENT.repos).padStart(2, "0"), note: "code correlated to findings by file and line", glyph: "git" as GlyphName },
                { k: "cloud accounts", v: String(ENGAGEMENT.cloudAccounts).padStart(2, "0"), note: "read-only role — write access never requested", glyph: "cloud" as GlyphName },
              ].map((c) => (
                <div key={c.k} className="bg-paper px-5 py-6">
                  <p className="flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-3">
                    <Glyph name={c.glyph} size={12} className="text-ink-3 shrink-0" />
                    {c.k}
                  </p>
                  <p className="display-2 !text-[2rem] leading-none text-ink">{c.v}</p>
                  <p className="mt-3 text-[0.8125rem] text-ink-2 leading-[1.55]">{c.note}</p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={100}>
            <div className="mt-8 grid md:grid-cols-2 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
              {RUN_RECORD.roles.map((r) => (
                <div key={r.name} className="bg-paper px-5 py-4 flex items-baseline gap-4">
                  <p className="font-mono text-[0.75rem] text-ink shrink-0">{r.name}</p>
                  <p className="font-mono text-[0.6875rem] text-ink-3 leading-[1.6]">{r.role}</p>
                </div>
              ))}
            </div>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              The harness roster — every role operates inside the written scope; the ceiling stops the run, not a debate.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ----------------------------------------------- the operation log -- */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="02 · the operation log"
            title="The operation as it happened."
            accent="Phase by phase, day by day — nothing summarized away."
            sub="Filter the record by phase. Read the run the way an operator would: what was mapped, what was probed, what was proven, what was filed, what was retested. The dropped candidates stay in the log — a record that hides its dead ends is not a record."
          />
          <RunLog />
        </div>
      </section>

      {/* -------------------------------------------- the candidates ledger -- */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="03 · the candidates ledger"
            title="What was tested and not reported."
            accent="The drop rate is the honesty."
            sub="Seven candidates were tested. Five reproduced from a clean session and were reported. Two did not — and they are on this page anyway, because the way a company handles its dead ends says more than the way it handles its wins."
          />
          <Reveal>
            <div className="mb-8 grid grid-cols-3 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden max-w-xl">
              {[
                ["tested", RUN_RECORD.candidates.tested],
                ["reported", RUN_RECORD.candidates.reported],
                ["dropped", RUN_RECORD.candidates.dropped],
              ].map(([k, v]) => (
                <div key={k} className="bg-paper px-4 sm:px-5 py-5 text-center">
                  <p className="display-2 !text-[1.75rem] leading-none text-ink">{v}</p>
                  <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">{k} candidates</p>
                </div>
              ))}
            </div>
          </Reveal>
          <div className="grid md:grid-cols-2 gap-5">
            {CANDIDATE_LEDGER.map((c, i) => (
              <Reveal key={c.id} delay={i * 90}>
                <div className="h-full border border-hairline rounded-[3px] bg-paper-2 px-5 py-6">
                  <div className="flex items-center justify-between gap-3 mb-3">
                    <p className="font-mono text-[0.75rem] text-ink">{c.id}</p>
                    <Chip tone="dropped">{c.verdict}</Chip>
                  </div>
                  <p className="text-[0.9375rem] text-ink leading-[1.5] mb-3">{c.title}</p>
                  <p className="text-[0.8125rem] text-ink-2 leading-[1.65]">{c.why}</p>
                  <p className="mt-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">{c.when}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={120}>
            <p className="mt-8 text-[0.9375rem] text-ink-2 leading-[1.65] max-w-3xl">
              The opposite rule also holds: nothing reaches the customer&apos;s queue on a maybe. A
              candidate that reproduces twice from clean sessions becomes a finding with a file —
              and a record of every request it took. The two dead ends above were cheaper than
              the one they prevented: a false positive costs a team&apos;s trust once and never gives
              it back.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ------------------------------------------------ the investigation -- */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="04 · the investigation"
            title="How one odd response became F-001."
            accent="The detective work, on the record."
            sub="Findings do not arrive — they are investigated. This is F-001's genesis as the log preserved it: from a curious walk to a filed object with evidence, an origin line, and a retest armed."
          />
          <div className="max-w-3xl">
            {INVESTIGATION.map((s, i) => (
              <Reveal key={s.k} delay={i * 50}>
                <div className={`grid grid-cols-[7.5rem_1fr] sm:grid-cols-[9rem_1fr] gap-4 sm:gap-6 py-7 ${i > 0 ? "border-t border-hairline" : ""}`}>
                  <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 pt-1">
                    {String(i + 1).padStart(2, "0")} · {s.k}
                  </p>
                  <div className="min-w-0">
                    <p className="text-[1.0625rem] text-ink leading-[1.4] mb-2.5">{s.title}</p>
                    <p className="text-[0.9375rem] text-ink-2 leading-[1.7]">{s.body}</p>
                    {s.k === "the experiment" && (
                      /* the two-session proof, compact — the same pairs the report carries */
                      <div className="mt-5 grid sm:grid-cols-2 gap-3">
                        {[
                          { label: "session A · owner", code: "200 OK · order 1043", tone: "ok" as const },
                          { label: "session B · not the owner", code: "200 OK · same order", tone: "err" as const },
                        ].map((e) => (
                          <div key={e.label} className={`border rounded-[3px] px-4 py-3 ${e.tone === "err" ? "border-err/40 bg-err/[0.04]" : "border-hairline bg-paper"}`}>
                            <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-1.5">{e.label}</p>
                            <p className={`font-mono text-[0.75rem] ${e.tone === "err" ? "text-err" : "text-ink"}`}>{e.code}</p>
                          </div>
                        ))}
                        <p className="sm:col-span-2 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
                          GET /api/v1/orders/1043 · the full pairs replay at /demo and file at /report
                        </p>
                      </div>
                    )}
                  </div>
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------------------------- the validation -- */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="05 · the validation"
            title="What makes a finding a finding."
            accent="Five clauses — the same standard on every surface."
            sub="This is the proof standard the whole site is held to, stated as the run applied it to F-001. The standard is published at the lab, versioned, and open to being judged against."
          />
          <Reveal>
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
              {[
                ["the exploit worked", "the two-session proof — not a scan signature, an executed request"],
                ["two sessions reproduced it", "replayed from clean sessions, twice — no state contamination"],
                ["the origin line is named", "src/api/orders.ts:41 — the change that introduced it, cited"],
                ["the fix is scoped", "one where-clause, PR-ready — not a paragraph of advice"],
                ["the retest says so", "closed only when the replay fails — reopened when it comes back"],
                ["the dropped stay dropped", "C-017 and C-021 never reached the queue — and are public anyway"],
              ].map(([t, d]) => (
                <div key={t} className="bg-paper px-5 py-6">
                  <p className="font-mono text-[0.6875rem] text-ink mb-2.5">{t}</p>
                  <p className="text-[0.8125rem] text-ink-2 leading-[1.6]">{d}</p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={100}>
            <div className="mt-8 flex flex-wrap gap-4">
              <Btn href="/demo" dots>
                Replay the proof yourself
              </Btn>
              <Btn href="/report" variant="ghost">
                Read the filed findings <ArrowRight className="ml-1.5" />
              </Btn>
              <Btn href="/lab" variant="ghost">
                The standard, published <ArrowRight className="ml-1.5" />
              </Btn>
            </div>
          </Reveal>
        </div>
      </section>

      {/* ----------------------------------------------------- the filing -- */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="06 · the filing"
            title="What the customer received."
            accent="Five objects — not a PDF."
            sub="The run's deliverable is a set of finding objects: each with replayable evidence, an origin line, a scoped fix, and a retest ledger that closes it by machine. Read them as the customer does — filterable, expandable, printable."
          />
          <Reveal>
            <div className="border border-hairline rounded-[3px] bg-paper overflow-hidden">
              {/* the ledger header */}
              <div className="hidden sm:grid grid-cols-[5rem_1fr_7rem_11rem_9rem] gap-4 px-5 py-2.5 border-b border-hairline bg-paper-2">
                {["id", "finding", "severity", "status", "first seen"].map((h) => (
                  <p key={h} className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                    {h}
                  </p>
                ))}
              </div>
              {FINDINGS.map((f) => {
                const sev = SEV[f.severity];
                return (
                  <Link
                    key={f.id}
                    href={`/report#${f.id.toLowerCase()}`}
                    className="group grid sm:grid-cols-[5rem_1fr_7rem_11rem_9rem] gap-x-4 gap-y-1.5 items-center px-5 py-4 border-b border-hairline last:border-b-0 hover:bg-paper-2 transition-colors"
                  >
                    <p className="font-mono text-[0.75rem] text-ink group-hover:text-acid-2 transition-colors">{f.id}</p>
                    <p className="text-[0.875rem] text-ink-2 leading-[1.5] min-w-0">{f.title}</p>
                    <div>
                      <Chip tone={sev.tone}>{sev.label} {f.cvss}</Chip>
                    </div>
                    <p className={`font-mono text-[0.625rem] tracking-[0.06em] ${f.status === "fixed" ? "text-ok" : "text-err"}`}>
                      {STATUS[f.status]}
                    </p>
                    <p className="font-mono text-[0.625rem] text-ink-3">{f.firstSeen}</p>
                  </Link>
                );
              })}
              <div className="px-5 py-3 border-t border-hairline bg-paper-2 flex flex-wrap items-center justify-between gap-2">
                <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                  05 reported · 02 open · 03 closed by retest · 12 retests run, 11 passed
                </p>
                <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                  one class named — missing tenant scope, fixed once and tested everywhere
                </p>
              </div>
            </div>
          </Reveal>
          <Reveal delay={80}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target · the same five findings file at /report
            </p>
          </Reveal>
          {/* chantier 147 — the customer's side of the same filing */}
          <Reveal delay={120}>
            <p className="mt-3">
              <Link
                href="/desk"
                className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
              >
                Work the same five findings from the customer&apos;s side — the engagement desk
                <ArrowRight className="transition-transform group-hover:translate-x-0.5" />
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------------------------------------------------- the watch -- */}
      <section className="night bg-night relative overflow-hidden">
        <div className="container-h py-16 lg:py-20 relative z-[2]">
          <SectionHead
            night
            kicker="07 · the watch"
            title="The run ended. The watch didn't."
            accent="Closed by the machine, reopened by reality."
            sub="A finding stays shut only while the replay keeps failing. When a refactor reverted the orgId check 21 days ago, the nightly run re-opened F-001 by itself — citing the commit. That is the product working as designed: nothing closes on a human's word, and nothing reopens on a rumor."
          />
          <Reveal>
            <div className="border border-white/10 rounded-[3px] overflow-hidden">
              <div className="hidden sm:grid grid-cols-[6.5rem_10rem_8rem_1fr_8rem] gap-4 px-5 py-2.5 border-b border-white/10 bg-white/[0.02]">
                {["run", "role", "when", "what it did", "state"].map((h) => (
                  <p key={h} className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                    {h}
                  </p>
                ))}
              </div>
              {RUN_LEDGER.map((r) => (
                <div
                  key={r.id}
                  className={`grid sm:grid-cols-[6.5rem_10rem_8rem_1fr_8rem] gap-x-4 gap-y-1.5 items-baseline px-5 py-4 border-b border-white/[0.06] last:border-b-0 ${
                    r.id === "run 041" ? "bg-white/[0.03]" : ""
                  }`}
                >
                  <p className={`font-mono text-[0.75rem] ${r.id === "run 041" ? "text-acid-night" : "text-cream-2"}`}>{r.id}</p>
                  <p className="font-mono text-[0.625rem] text-cream-3">{r.role}</p>
                  <p className="font-mono text-[0.625rem] text-cream-3">{r.when}</p>
                  <p className="text-[0.8125rem] text-cream-2 leading-[1.55] min-w-0">{r.event}</p>
                  <p className={`font-mono text-[0.5625rem] tracking-[0.1em] uppercase ${r.state === "watching" ? "text-warn-n" : "text-ok-n"}`}>
                    {r.state === "watching" ? "watching" : "complete"}
                  </p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={100}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              The engagement&apos;s named runs — the nightly sweeps between them carry the same rules and the same ceiling.
            </p>
          </Reveal>
          <Reveal delay={140}>
            <div className="mt-10 flex flex-wrap gap-4">
              <Btn href="/how-it-works" dots>
                The engagement, day by day
              </Btn>
              <Btn href="/report" variant="ghost">
                The report it produced
              </Btn>
            </div>
          </Reveal>
        </div>
      </section>

      <ClosingCta
        title="Want a run like this on something you own?"
        accent="Cohort 01 is where the record stops being illustrative."
        sub="Your target, our agents, one written scope — and a run record like this one, on your application, with your findings in it."
        secondary={{ label: "The platform status", href: "/status" }}
      />
    </>
  );
}
