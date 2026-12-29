import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { SectionHead, ClosingCta } from "@/components/page";
import { Corners } from "@/components/fx/corners";
import { MiniTermCover } from "@/components/mocks/mini-term";
import { WRITING, GUIDES } from "@/lib/content/articles";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { findingById, ENGAGEMENT, RUN_RECORD } from "@/components/canon";
import { SITE } from "@/lib/site";

/* ============================================================================
   /blog — Research. The reference's grammar: the nav's Research link lands
   here, no dropdown. The index carries the writing; below it, the lab's
   published foundations — the standard, the format, the corpus, the
   registers — public on purpose, versioned in the open, nothing invented.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Research",
  description:
    "Harch's published foundations and the writing behind them: the proof standard (v0.1), the finding format, the Meridian demonstration corpus, and essays written to be read critically — with sources.",
  alternates: { canonical: "/blog" },
};

function dateFmt(iso: string) {
  return new Date(iso + "T00:00:00Z").toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
    timeZone: "UTC",
  });
}

/* cover terminals per article — typed when the card scrolls into view */
const COVERS: Record<string, { lines: string[]; label: string }> = {
  "anatomy-of-an-idor": {
    lines: ["same object, two sessions", "the check that should have been there"],
    label: "idor",
  },
  "ssrf-the-door-to-your-cloud": {
    lines: ["the metadata endpoint answered", "from your public app, not your cloud"],
    label: "ssrf",
  },
  "dependency-confusion": {
    lines: ["pkg install looks almost right", "one letter off — the script still runs"],
    label: "supply chain",
  },
  "black-box-white-box-grey-box": {
    lines: ["two sessions, one order — from outside", "the policy no flow ever returns"],
    label: "the lenses",
  },
  "what-a-pentest-report-must-contain": {
    lines: ["two 200s, same order — the proof", "the report is the claim structure"],
    label: "the report",
  },
};

/* each article's own technical mark — the mark names the vulnerability
   class (or the field) the piece dissects */
const KICK_GLYPH: Record<string, GlyphName> = {
  "anatomy-of-an-idor": "users",
  "ssrf-the-door-to-your-cloud": "key",
  "dependency-confusion": "git",
  "the-offensive-turn": "route",
  "cloud-attack-path-analysis": "cloud",
  "continuous-penetration-testing": "retest",
  "ai-penetration-testing": "probe",
  "choosing-an-ai-pentesting-platform": "scope",
  "the-severity-argued": "hex",
  "black-box-white-box-grey-box": "window",
  "what-a-pentest-report-must-contain": "terminal",
};

const F = findingById("F-001");

/* ------------------------------------------------------- the standard -- */

const STANDARD: { id: string; clause: string; body: string }[] = [
  {
    id: "S1",
    clause: "Prove before prioritizing",
    body: "A finding counts only when it is reproduced end to end, from a clean session, twice. A scanner signature is a hypothesis; a reproduced request is a finding. Severity is marked after the proof, never before.",
  },
  {
    id: "S2",
    clause: "Record the evidence",
    body: "Every proof is a set of request/response pairs, on file, replayable by anyone with the authorization to check. Two sessions minimum for object-level flaws: the owner and the outsider, the same object.",
  },
  {
    id: "S3",
    clause: "Name the origin",
    body: "The finding carries the exact file and line that opened the door, and the change that introduced it. A finding that cannot name its origin line is not filed — it goes back to the investigation.",
  },
  {
    id: "S4",
    clause: "Scope the fix",
    body: "The remediation is a diff, not a paragraph. It lands where the flaw lives — the exact route, the exact policy — and the class it belongs to is named so the fix happens once, not per route.",
  },
  {
    id: "S5",
    clause: "Close by retest",
    body: "A finding closes only when the replayed proof fails — and reopens when a later change breaks the fix, cited to the commit that broke it. No finding is closed by a human's word that it looks fixed.",
  },
  {
    id: "S6",
    clause: "Publish the dead ends",
    body: "Candidates that do not reproduce from a clean session are dropped, never reported — and the drops stay on the record. A company that hides what it tested and discarded cannot be audited, only believed.",
  },
];

/* --------------------------------------------------------- the format -- */

const FORMAT: { field: string; carries: string; example: string }[] = [
  { field: "id · title", carries: "the identity, as the customer's queue will file it", example: F ? `F-001 — ${F.title}` : "F-001" },
  { field: "severity · cvss · cwe", carries: "marked after the proof, honestly", example: F ? `high · ${F.cvss} · ${F.cwe}` : "high · 8.2 · CWE-284" },
  { field: "summary · impact · reach", carries: "plain words: what it is, what it exposes, who can use it", example: F ? `${F.impact}` : "order history, all tenants" },
  { field: "repro · replayCmd", carries: "the steps, and the one command that replays the proof", example: F ? "curl — the same four requests, on file" : "curl" },
  { field: "evidence[]", carries: "request/response pairs — the owner and the outsider, on the record", example: F ? `${F.evidence.length} pairs · ${F.evidence.map((e) => e.label).join(" · ")}` : "3 pairs" },
  { field: "code{ file · line }", carries: "the origin line, and the change that introduced it", example: F ? `${F.code.file}:${F.code.line} — ${F.code.introducedIn.split("·")[0].trim()}` : "src/api/orders.ts:41" },
  { field: "remediation[]", carries: "the scoped fix, ready to commit", example: F ? `${F.remediation.length} steps — orgId in the where clause` : "3 steps" },
  { field: "history[]", carries: "custody: found → fixed → retested → came back, each with its date", example: F ? `${F.history.length} entries — run 041 to the reopen 21d ago` : "4 entries" },
];

/* ------------------------------------------------------------ corpus -- */

const CORPUS: [string, string][] = [
  ["what it is", "one file — canon.ts — in the public repo, holding the whole Meridian engagement: the five findings, the two dropped candidates, the run ledger, the day-by-day record"],
  ["what it feeds", "every simulated surface on this site draws from it: the sample report, the product mocks, the demo instrument — one story, no surface can contradict another"],
  ["how it is versioned", "in the open — the git history of the repo is the corpus changelog, every change reviewable"],
  ["what it is not", "a measured result. Meridian is a fictional target; the corpus is the format's reference implementation, labeled illustrative wherever it appears"],
  ["what the pilot adds", "real targets, the same format — findings customers replay themselves, at which point results get published with consent, not before"],
];

/* ------------------------------------------------------------ the page -- */

export default function ResearchIndex() {
  const featured = WRITING[0];
  const rest = WRITING.slice(1);

  return (
    <>
      {/* ------------------------------------------------------------- hero --
          the published-document register: paper, the plaque, the display. */}
      <section className="bg-dots-paper hairline-b relative overflow-hidden">
        <div className="container-h pt-12 lg:pt-16 pb-10 lg:pb-12">
          <div className="max-w-3xl">
            <Reveal>
              <div className="relative inline-flex mb-6">
                <Corners offset={-5} />
                <p className="flex items-center gap-2.5 px-3 font-mono text-[0.75rem] tracking-[0.08em] uppercase text-ink-2">
                  Research — public on purpose
                </p>
              </div>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="display-1-paired">
                The writing,
                <br />
                <span className="text-[#3f3f46]">and the record behind it.</span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-7 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-2xl">
                The strongest security companies earn technical authority by publishing: their
                tools, their reports, their policies — versioned, verifiable, out in the open.
                Harch is pre-pilot, so the research page publishes only what exists today and
                can be substantiated: the writing, the standard every finding is held to, the
                format that carries one, and the demonstration corpus every number on this
                site traces to. No invented research, no benchmark nobody can audit.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-8 flex flex-wrap items-center gap-3">
                <Chip tone="proof">standard v0.1 — pre-pilot</Chip>
                <span className="text-small muted">
                  Published here, versioned in the open repo — judged against, not admired.
                </span>
              </div>
            </Reveal>
            {/* the research index — the artifacts lead, stated as an inventory */}
            <Reveal delay={260}>
              <div className="mt-8 border-t border-hairline pt-3 pb-3 border-b flex flex-wrap gap-x-10 gap-y-2.5">
                {[
                  ["the writing", `${WRITING.length} essays · ${GUIDES.length} guides`, "#writing"],
                  ["the standard", "6 clauses · v0.1", "#standard"],
                  ["the format", "8 fields · one object", "#format"],
                  ["the corpus", "1 file · public", "#corpus"],
                ].map(([k, v, href]) => (
                  <a
                    key={k}
                    href={href}
                    className="group flex items-baseline gap-2.5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase"
                  >
                    <span className="text-ink-3 group-hover:text-ink-2 transition-colors">{k}</span>
                    <span className="text-ink group-hover:text-acid-2 transition-colors">{v}</span>
                  </a>
                ))}
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------- the writing -- */}
      <section id="writing" className="bg-paper hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          {/* featured — the reference's split plate: left text block on the
              paper, right a large dithered halftone panel bleeding right */}
          <Reveal>
            <Link
              href={`/blog/${featured.slug}`}
              className="group relative grid lg:grid-cols-[1.1fr_1.15fr] gap-10 items-center not-prose"
            >
              <div className="min-w-0">
                <p className="flex items-center gap-2.5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3 mb-4">
                  <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-ink" />
                  {featured.category} · {dateFmt(featured.date)}
                </p>
                <p className="font-display font-medium text-[2.25rem] lg:text-[2.75rem] leading-[1.08] tracking-[-0.02em] text-ink">
                  <span className="h-underline">{featured.title}</span>
                </p>
                <p className="mt-4 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-xl">{featured.dek}</p>
                <p className="mt-7 kicker text-ink-2 group-hover:text-ink transition-colors flex items-center gap-2">
                  Read the letter <ArrowRight className="transition-transform group-hover:translate-x-1" />
                </p>
                <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  {featured.readingMinutes} min read
                </p>
              </div>
              {/* the dither plate — the paper-world halftone, bleeding right */}
              <div className="plate-wrap relative min-w-0 h-[180px] sm:h-[260px] lg:h-[420px] lg:-mr-14 overflow-hidden" aria-hidden="true">
                <div
                  className="plate-mask absolute inset-0 bg-dots-paper-dense"
                  style={{
                    maskImage:
                      "radial-gradient(120% 140% at 78% 30%, black 12%, rgba(0,0,0,.72) 46%, transparent 78%)",
                    WebkitMaskImage:
                      "radial-gradient(120% 140% at 78% 30%, black 12%, rgba(0,0,0,.72) 46%, transparent 78%)",
                  }}
                />
                <div
                  className="absolute inset-0"
                  style={{
                    background:
                      "radial-gradient(60% 70% at 70% 34%, rgba(16,16,20,0.05), transparent 70%), radial-gradient(45% 55% at 82% 62%, rgba(16,16,20,0.09), transparent 72%), linear-gradient(160deg, transparent 30%, rgba(16,16,20,0.03) 90%)",
                  }}
                />
                {/* the plate's tag — the reference's small overlay chip */}
                <div className="absolute bottom-4 left-4 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2 bg-paper/85 border border-hairline px-2.5 py-1.5">
                  <span aria-hidden="true" className="inline-block w-[5px] h-[5px] bg-ink" />
                  Harch — research · plate 01
                </div>
              </div>
            </Link>
          </Reveal>

          <div className="mt-6 grid md:grid-cols-3 gap-5">
            {rest.map((a, i) => {
              const cover = COVERS[a.slug] ?? { lines: [a.category, a.title], label: a.category };
              return (
                <Reveal key={a.slug} delay={i * 80}>
                  <Link
                    href={`/blog/${a.slug}`}
                    className="group panel p-5 h-full flex flex-col hover:border-hairline-2 hover:-translate-y-1 transition-all duration-300"
                  >
                    <MiniTermCover lines={cover.lines} label={cover.label} />
                    <p className="kicker mb-3 mt-4 flex items-center gap-2">
                      <Glyph name={KICK_GLYPH[a.slug] ?? "probe"} size={13} className="text-acid-2 shrink-0" />
                      {a.category}
                    </p>
                    <p className="font-display text-[1.0625rem] text-ink leading-snug">{a.title}</p>
                    <p className="mt-2.5 text-[0.8125rem] muted-2 leading-relaxed">{a.dek}</p>
                    <p className="mt-auto pt-5 flex items-center justify-between gap-3">
                      <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                        {dateFmt(a.date)} · {a.readingMinutes} min
                      </span>
                      <ArrowRight className="text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1 shrink-0" />
                    </p>
                  </Link>
                </Reveal>
              );
            })}
          </div>

          <Reveal delay={200} className="mt-14 hairline-t pt-10">
            <div className="grid sm:grid-cols-3 gap-8">
              <div>
                <p className="kicker kicker-acid mb-3">How we stay honest</p>
                <p className="text-small muted-2 leading-relaxed">
                  A finding counts only when reproduced end to end. We publish standards, not
                  invented numbers. The pilot is small on purpose.
                </p>
              </div>
              <div>
                <p className="kicker kicker-acid mb-3">Why essays, not research claims</p>
                <p className="text-small muted-2 leading-relaxed">
                  We write about well-known vulnerability classes — public knowledge, cited
                  properly. Novel research claims will come with proofs, when we have them.
                </p>
              </div>
              <div>
                <p className="kicker kicker-acid mb-3">Follow along</p>
                <p className="text-small muted-2 leading-relaxed">
                  New essays land in the <a href="/blog/feed.xml" className="link-h">RSS feed</a> as
                  they publish. No newsletter, no tracking, no noise.
                </p>
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      {/* --------------------------------------------------- the standard -- */}
      <section id="standard" className="bg-paper-2 hairline-b scroll-mt-[90px]">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="01 · the proof standard"
            title="What makes a finding a finding."
            accent="Six clauses — versioned, public, judgeable."
            sub="This is the standard the entire site is held to, stated as the method the agents apply. It is published the way the strongest research teams publish their policies: numbered, dated, versioned — and enforced in code, not in a policy PDF. v1.0 ships with the pilot, holding the same clauses against real targets."
          />
          <div className="grid md:grid-cols-2 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
            {STANDARD.map((s, i) => (
              <Reveal key={s.id} delay={i * 60} className="h-full">
                <div className="bg-paper px-5 sm:px-6 py-6 h-full">
                  <div className="flex items-baseline gap-3 mb-2.5">
                    <p className="font-mono text-[0.6875rem] text-ink-3">{s.id}</p>
                    <p className="font-mono text-[0.8125rem] text-ink">{s.clause}</p>
                  </div>
                  <p className="text-[0.875rem] text-ink-2 leading-[1.7]">{s.body}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={120}>
            <div className="mt-6 flex flex-wrap items-center gap-x-8 gap-y-2 border-t border-b border-hairline pt-3 pb-3">
              {[
                ["version", "v0.1 — pre-pilot"],
                ["status", "held on every surface of this site today"],
                ["next", "v1.0 — the pilot cohort, real targets, same clauses"],
              ].map(([k, v]) => (
                <span key={k} className="flex items-baseline gap-2.5 font-mono text-[0.625rem] tracking-[0.1em] uppercase">
                  <span className="text-ink-3">{k}</span>
                  <span className="text-ink">{v}</span>
                </span>
              ))}
            </div>
          </Reveal>
          <Reveal delay={140}>
            <p className="mt-4 font-mono text-[0.625rem] leading-[1.9] text-ink-3 max-w-3xl">
              Definitions, so the clauses can be judged: <span className="text-ink-2">a clean session</span> is
              a fresh login that minted nothing before the test — no tokens, no cookies, no prior
              state. <span className="text-ink-2">Twice</span> is two independent replays, not one
              repeated request. <span className="text-ink-2">Severity</span> is marked after the
              proof, from measured reach and required privilege — CVSS-scored, not
              mood-scored. <span className="text-ink-2">A dropped candidate</span> is a tested
              hypothesis that failed the clean replay — the drop is the evidence the filter works.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------------------------------------------------- the format -- */}
      <section id="format" className="bg-paper hairline-b scroll-mt-[90px]">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="02 · the finding format"
            title="One object, complete."
            accent="The deliverable is a schema, not a PDF."
            sub="The report format Harch is being built to deliver, field by field — rendered here against finding F-001 from the demonstration corpus. The format is the product: operable, filterable, printable, replayable. It lives in the open repo beside the corpus it draws from."
          />
          <Reveal>
            <div className="border border-hairline rounded-[3px] bg-paper-2 overflow-hidden">
              <div className="hidden md:grid grid-cols-[13rem_1fr_1.1fr] gap-4 px-5 py-2.5 border-b border-hairline bg-paper">
                {["the field", "what it carries", "F-001, from the corpus"].map((h) => (
                  <p key={h} className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                    {h}
                  </p>
                ))}
              </div>
              {FORMAT.map((r) => (
                <div key={r.field} className="grid md:grid-cols-[13rem_1fr_1.1fr] gap-x-4 gap-y-1.5 px-5 py-3.5 border-b border-hairline last:border-b-0">
                  <p className="font-mono text-[0.6875rem] text-ink">{r.field}</p>
                  <p className="text-[0.8125rem] text-ink-3 leading-[1.6]">{r.carries}</p>
                  <p className="font-mono text-[0.6875rem] text-ink leading-[1.6] break-words">{r.example}</p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={80}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — F-001 is from the Meridian demonstration corpus · the schema is in the public repo
            </p>
          </Reveal>
        </div>
      </section>

      {/* ------------------------------------------------------ the corpus -- */}
      <section id="corpus" className="bg-paper-2 hairline-b scroll-mt-[90px]">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="03 · the demonstration corpus"
            title="One source of truth, in the open."
            accent="Every number on this site traces to one file."
            sub="Harch's pre-pilot artifact is the corpus, and it is not a benchmark: no measured results, no ground truth, no performance claim. It is the format's reference implementation — the Meridian engagement as one versioned dataset in the public repo, clearly labeled illustrative — so that every number on this site has a citable origin and the format has something to be checked against. When the pilot runs, real targets produce real findings in the same format; results get published with consent, and not before."
          />
          <Reveal>
            <div className="grid lg:grid-cols-2 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
              {CORPUS.map(([k, v]) => (
                <div key={k} className="bg-paper px-5 sm:px-6 py-6">
                  <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-2.5">{k}</p>
                  <p className="text-[0.9375rem] text-ink-2 leading-[1.7]">{v}</p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={100}>
            <div className="mt-8 grid sm:grid-cols-3 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden max-w-3xl">
              {[
                ["findings", "05 reported · 02 open · 03 closed by retest"],
                ["record", `${ENGAGEMENT.endpoints} endpoints · run ledger ${RUN_RECORD.id} → 061`],
                ["license to verify", "the repo is public — read it, diff it, hold us to it"],
              ].map(([k, v]) => (
                <div key={k} className="bg-paper px-4 py-5">
                  <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-2">{k}</p>
                  <p className="font-mono text-[0.75rem] text-ink leading-[1.55]">{v}</p>
                </div>
              ))}
            </div>
          </Reveal>
          <Reveal delay={140}>
            <div className="mt-8 flex flex-wrap gap-4">
              <Btn href={`${SITE.repo}/blob/main/components/canon.ts`} external dots>
                The corpus file, in the open
              </Btn>
              <Btn href={SITE.repo} external variant="ghost">
                The whole repo <ArrowRight className="ml-1.5" />
              </Btn>
            </div>
          </Reveal>
        </div>
      </section>

      {/* ------------------------------------------------- reproducibility -- */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="04 · reproducibility"
            title="Verify us. That is the point."
            accent="Claims you can check, in three registers."
            sub="A security company that cannot be checked is asking to be believed. Every register below is verifiable today — not at some future certification, now."
          />
          <div className="grid md:grid-cols-3 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
            {[
              {
                k: "the artifacts",
                g: "git" as GlyphName,
                t: "The site, the standard, the format and the corpus live in one public repo. Every number on every page traces to the corpus; the git history is the changelog; nothing is published that the repo cannot back.",
              },
              {
                k: "the instrument",
                g: "probe" as GlyphName,
                t: "The replay is not a video — it is the evidence, re-staged. Every finding carries the command that reproduces it; in the pilot you run it against your own target, with your own sessions, and watch the same pairs land.",
              },
              {
                k: "the conduct",
                g: "scope" as GlyphName,
                t: "What Harch touches, stores and never does is on the security page — and the not-yet list stays until it is untrue. The repo is the source of truth for what exists, updated as the work moves, not as the market wishes.",
              },
            ].map((c, i) => (
              <Reveal key={c.k} delay={i * 80} className="h-full">
                <div className="bg-paper-2 px-5 sm:px-6 py-6 h-full">
                  <p className="flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-4">
                    <Glyph name={c.g} size={12} className="text-ink-3 shrink-0" />
                    {c.k}
                  </p>
                  <p className="text-[0.875rem] text-ink-2 leading-[1.75]">{c.t}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={120}>
            <div className="mt-8 flex flex-wrap gap-4">
              <Btn href="/security" variant="ghost">
                The covenant <ArrowRight className="ml-1.5" />
              </Btn>
              <Btn href="/resources" variant="ghost">
                The field guides <ArrowRight className="ml-1.5" />
              </Btn>
            </div>
          </Reveal>
        </div>
      </section>

      <ClosingCta
        title="Hold us to it."
        accent="The standard is public — the pilot is where it meets your code."
        sub="Cohort 01 is small on purpose: your target, our agents, findings you can replay yourself — filed against the standard above, or not filed at all."
        secondary={{ label: "The sample report", href: "/products/pentest#sample-report" }}
      />
    </>
  );
}
