"use client";

/* DealDesk — the buyer's security review, answered by objects (chantier 130).
   The startup scenario: the enterprise deal arrives with a questionnaire.
   Harch's answer is not adjectives — it is the engagement's artifacts: a
   live run, findings with proof, retests that close. One question at a time
   (auto-advances, click pins), and the right panel plays the artifact it
   points at. Every answer links into the sample report — the same objects,
   one story.

   Illustrative — Meridian is a fictional target. */

import { useRef } from "react";
import { Corners } from "@/components/fx/corners";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";

type QA = {
  q: string;
  asks: string;
  answer: string;
  artifact: {
    label: string;
    lines: string[];
    tone?: "err" | "ok" | "warn";
  };
  link: { href: string; label: string };
};

const QUESTIONS: QA[] = [
  {
    q: "Do you run penetration testing against production?",
    asks: "the buyer's security review, item 12",
    answer:
      "Continuously, against what is actually deployed — scope in writing, production included when you say so. The run walks your live app like a real adversary and reports only what reproduces.",
    artifact: {
      label: "engagement HR-041 · run 061 · today",
      lines: [
        "target      checkout.meridian.shop · api.meridian.shop",
        "surface     214 endpoints · 04 flows · 04 repos",
        "harness     60 req/min ceiling · no destructive actions",
        "queue       02 open · 03 closed by retest",
      ],
      tone: "ok",
    },
    link: { href: "/products/pentest#sample-report#summary", label: "read the engagement summary" },
  },
  {
    q: "How do you verify a vulnerability is fixed?",
    asks: "the buyer's security review, item 14",
    answer:
      "The recorded proof replays after every fix attempt — the same requests, the same expectations. A finding closes when the replay fails, never because someone clicked resolved. If a later change reopens the door, the run reopens the finding.",
    artifact: {
      label: "F-003 · invoice download · closed by retest",
      lines: [
        "2026-11-27  PR #491 merged — render scoped to tenant",
        "2026-11-27  retest armed — replay F-003 proof",
        "  GET /api/v1/invoices/INV-2291.pdf  →  403 tenant_scope_denied",
        "verdict     replay failed → closed by the machine",
      ],
      tone: "ok",
    },
    link: { href: "/products/pentest#sample-report#f-003", label: "read the case file" },
  },
  {
    q: "Attach your most recent penetration test report.",
    asks: "the buyer's security review, item 17",
    answer:
      "The report is a living object, not a PDF from last year: every finding carries its evidence, its origin line, its fix and its retest — exportable as data the day you ask for it. Screenshots age; replays don't.",
    artifact: {
      label: "report export · as designed for cohort 01",
      lines: [
        `{ "id": "F-001", "severity": "high", "cvss": 8.2,`,
        `  "status": "came-back", "endpoint": "/api/v1/orders/:id",`,
        `  "proof": "on file · replayable", "origin": "src/api/orders.ts:41" }`,
        "",
        "05 findings · 02 dropped candidates — the queue is auditable",
      ],
    },
    link: { href: "/products/pentest#sample-report#findings", label: "open the sample report" },
  },
  {
    q: "What happens if a fix regresses later?",
    asks: "the buyer's security review, item 19",
    answer:
      "The next run catches it and the finding reopens — with the new evidence cited, no human in the loop. It happened on Meridian: a refactor quietly dropped a tenant check twenty-five days after the fix, and the run re-opened the door the same day.",
    artifact: {
      label: "F-001 · came back · reopened by the run",
      lines: [
        "day 21   fix merged (PR #512) → retest passed → closed",
        "day 47   refactor reverts the orgId check",
        "         replay: GET /api/v1/orders/1043 → 200 OK",
        "verdict  reopened — evidence cited to the commit",
      ],
      tone: "err",
    },
    link: { href: "/products/pentest#sample-report#f-001", label: "read F-001's history" },
  },
  {
    q: "What access do you need to our systems?",
    asks: "the buyer's security review, item 22",
    answer:
      "A URL you own and a scope in writing. Cloud attaches through a read-only role — write access is never requested. Rate ceilings, forbidden actions and a kill switch are enforced by the run harness, not by a policy PDF.",
    artifact: {
      label: "connect · the scope line the harness holds",
      lines: [
        "harch connect --target checkout.meridian.shop",
        "ownership   verified — DNS + written scope on file",
        "cloud       read-only role attached · write never requested",
        "limits      60 req/min · destructive actions forbidden",
      ],
      tone: "ok",
    },
    link: { href: "/security", label: "the rules of engagement" },
  },
];

export function DealDesk({ className = "" }: { className?: string }) {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const answerRef = useRef<HTMLDivElement | null>(null);
  const { index, select, pinned, inView } = useAutoAdvance(QUESTIONS.length, 7000, hostRef);
  const qa = QUESTIONS[index];

  /* on mobile the answer panel sits below the list — a tap scrolls it into view */
  const pick = (i: number) => {
    select(i);
    if (
      answerRef.current &&
      typeof window.matchMedia === "function" &&
      !window.matchMedia("(min-width: 64rem)").matches &&
      typeof IntersectionObserver !== "undefined"
    ) {
      const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.setTimeout(() => {
        answerRef.current?.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
      }, 60);
    }
  };

  return (
    <div
      ref={hostRef}
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
      } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
          <span className="text-cream">meridian</span> — vendor security review · answered
        </p>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          <span className="chip-dot" aria-hidden="true" />
          illustrative demo
        </span>
      </div>

      <div className="grid lg:grid-cols-[1fr_1.15fr]">
        {/* the questionnaire — one question at a time */}
        <div className="border-b lg:border-b-0 lg:border-r border-nline">
          {QUESTIONS.map((item, i) => {
            const on = i === index;
            return (
              <button
                key={item.q}
                type="button"
                onClick={() => pick(i)}
                aria-pressed={on}
                className={`relative w-full text-left px-4 sm:px-5 py-4 border-b border-nline transition-colors ${
                  on ? "bg-night-3" : "hover:bg-night-3/50"
                }`}
              >
                <p
                  className={`font-mono text-[0.5625rem] tracking-[0.12em] uppercase mb-1.5 ${
                    on ? "text-acid-night" : "text-cream-3"
                  }`}
                >
                  {item.asks}
                </p>
                <p
                  className={`text-[0.9375rem] leading-snug ${
                    on ? "text-cream" : "text-cream-2"
                  }`}
                >
                  {item.q}
                </p>
                <AdvanceBar active={on} pinned={pinned} inView={inView} interval={7000} color="var(--color-acid-night)" />
              </button>
            );
          })}
        </div>

        {/* the answer — an artifact, not an adjective */}
        <div ref={answerRef} className="min-w-0 px-4 sm:px-5 py-5 lg:py-8 lg:self-center scroll-mt-[100px]">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            the answer, on record
          </p>
          <p key={qa.q} className="h-pop mt-3 text-[0.9375rem] text-cream-2 leading-relaxed" style={{ "--d": "0ms" } as React.CSSProperties}>
            {qa.answer}
          </p>

          <div
            key={qa.artifact.label}
            className="h-pop mt-5 border border-nline rounded-[3px] overflow-hidden"
            style={{ "--d": "80ms" } as React.CSSProperties}
          >
            <p className="px-3.5 py-1.5 bg-night text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 border-b border-nline font-mono">
              {qa.artifact.label}
            </p>
            <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5 !rounded-none !border-0 !m-0">{qa.artifact.lines.join("\n")}</pre>
          </div>

          <a
            href={qa.link.href}
            className="h-pop inline-block mt-4 font-mono text-[0.625rem] text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night transition-colors"
            style={{ "--d": "140ms" } as React.CSSProperties}
          >
            {qa.link.label} →
          </a>
        </div>
      </div>

      {/* window footer */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          every answer is an artifact of one engagement — the same objects from the run to the report
        </p>
      </div>
    </div>
  );
}
