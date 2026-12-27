"use client";

/* The operating loop — Harch runs at every step of shipping.
   Chantier 142 (A1-01/B3-02): the section is now the reference's staged
   walk at desktop — a ~2100px scroll track holding a STICKY two-plane
   composition: the left plane carries the pipeline map with its incident
   strip and the active step's live artifact; the right plane is the 480px
   step list whose rows light as the walk advances (scroll-linked; a click
   pins). Below lg the section keeps the compact mobile grammar: the
   pipeline map, and the accordion whose OPEN body carries the step's
   incident + artifact (A2-03). Illustrative; Meridian is a fictional
   target. */

import { useEffect, useRef, useState } from "react";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { Corners } from "@/components/fx/corners";
import { Terminal } from "@/components/mocks/terminal";
import { FindingDetail } from "@/components/mocks/finding-detail";
import { PrReview } from "@/components/mocks/pr-review";
import { CloudGraph } from "@/components/mocks/cloud-graph";
import { RetestLedger } from "@/components/mocks/retest-ledger";
import { Glyph, TOOL_GLYPHS } from "@/components/fx/glyphs";

/* ---------------------------------------------------------------- data -- */

type RunStep = {
  n: string;
  title: string;
  text: string;
  /* the mobile caption — the reference's mobile band is diagram-first and
     quiet; below lg the open body carries this one line instead of the
     paragraph, and the artifact tells the rest (chantier 143) */
  short: string;
  chip: string;
  surface: 0 | 1 | 2 | 3; // CODE / LIVE APPS / CLOUD / TICKETS
};

const STEPS: RunStep[] = [
  {
    n: "01",
    title: "Map the surface",
    text: "Before the first probe, the agent knows what you own: domains, endpoints, repos, cloud accounts. Scope is drawn from reality, not from a spreadsheet.",
    short: "Scope drawn from reality — domains, endpoints, repos, cloud.",
    chip: "214 endpoints · 04 flows",
    surface: 1,
  },
  {
    n: "02",
    title: "Attack like an adversary",
    text: "Runs are triggered by change — a deploy, a new domain, a merged PR — and every candidate finding is replayed from a clean session before it is allowed to count.",
    short: "Runs trigger on change; findings replay before they count.",
    chip: "reproduced with proof",
    surface: 1,
  },
  {
    n: "03",
    title: "Review every merge",
    text: "The same offensive rules that drive pentests read every pull request — on the exact line, before it merges, not in next quarter's audit.",
    short: "The same rules, on the line, before it merges.",
    chip: "merge held until fixed",
    surface: 0,
  },
  {
    n: "04",
    title: "Trace cloud paths",
    text: "Cloud findings are joined into multi-hop routes — exposure to identity to permission to data — and ranked by what they reach, so you cut at choke points.",
    short: "Exposure joined into routes, ranked by reach.",
    chip: "internet → data · 4 hops",
    surface: 2,
  },
  {
    n: "05",
    title: "Retest until closed",
    text: "A finding is never closed by a human's word. The proof replays on every fix until it fails — only then does the door count as shut.",
    short: "Closed only when the proof fails to replay.",
    chip: "closed by the retest",
    surface: 3,
  },
];

const STEP_MS = 7000;

/* ----------------------------------------------------- pipeline map ---- */

const ACTORS = [
  { label: "Engineers", x: 100, y: 64 },
  { label: "Coding agents", x: 280, y: 42 },
  { label: "Packages", x: 460, y: 64 },
];

const SURFACES = [
  { label: "CODE", x: 82 },
  { label: "LIVE APPS", x: 214 },
  { label: "CLOUD", x: 346 },
  { label: "TICKETS", x: 478 },
];

const HUB = { x: 280, y: 208 };
const SURFACE_Y = 356;

/* the provider row — the reference's destination cards carry their own
   provider lists (its GitHub/Bitbucket, its AWS/Azure/GCP/K8s rows);
   ours ride under the ACTIVE card only, in the same canon the tool strips
   carry (chantier 143) */
const PROVIDERS = [
  "github · gitlab · bitbucket",
  "web · api · flows",
  "aws · azure · gcp · k8s",
  "tracker · editor · mcp",
];

/* per-step tool strips — the reference's icon row under each expanded
   accordion body: the tools that surface rides on, mono-chipped */
const STEP_TOOLS: string[][] = [
  ["crawler", "dns", "cert log", "repo index"],
  ["browser", "api client", "session pool", "replayer"],
  ["github", "gitlab", "bitbucket", "self-hosted git"],
  ["aws", "azure", "gcp", "kubernetes"],
  ["tracker", "editor", "mcp", "cli"],
];

/* the incident strip — the reference's alert panel grammar: one line of
   key/value structure + the severity tag, connected to the hub by the red
   branch (the err red reserved for evidence states) */
const INCIDENTS: { keys: [string, string][]; sev: string }[] = [
  { keys: [["source", "the crawl"], ["result", "214 endpoints in scope"]], sev: "info" },
  { keys: [["source", "session B"], ["why", "not the owner"], ["result", "IDOR reproduced"]], sev: "high" },
  { keys: [["source", "PR #482"], ["why", "shell string built"], ["result", "merge held"]], sev: "high" },
  { keys: [["source", "deploy role"], ["why", "read-only, 4 hops"], ["result", "path to data"]], sev: "critical" },
  { keys: [["source", "the retest"], ["result", "proof fails — closed"]], sev: "ok" },
];

function IncidentStrip({ step }: { step: number }) {
  const inc = INCIDENTS[step];
  const sevTone =
    inc.sev === "critical" ? "text-[var(--color-err)] border-[var(--color-err)]"
    : inc.sev === "high" ? "text-[var(--color-err)] border-[var(--color-err)]"
    : inc.sev === "ok" ? "text-[var(--color-ok-n)] border-[var(--color-ok-n)]"
    : "text-cream-2 border-nline-2";
  return (
    <div className="mt-4 border border-white/10 rounded-[3px] bg-white/[0.03] px-3.5 py-3">
      <div className="flex items-center justify-between gap-3 flex-wrap">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
          The incident, structured
        </p>
        <span className={`font-mono text-[0.5625rem] tracking-[0.1em] uppercase border rounded-[2px] px-1.5 py-px ${sevTone}`}>
          severity · {inc.sev}
        </span>
      </div>
      <dl className="mt-2.5 grid grid-cols-[auto_1fr] gap-x-3 gap-y-1.5 font-mono text-[0.625rem]">
        {inc.keys.map(([k, v]) => (
          <div key={k} className="contents">
            <dt className="text-cream-3 tracking-[0.08em] uppercase">{k}</dt>
            <dd className="text-cream">{v}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}

/* the incident as ONE line — the mobile body's quiet grammar (chantier
   143): the severity mark and the result — the punchline of source ·
   why · result — on a single ruled row; the structured box the sm+
   plane carries holds the full chain */
function IncidentLine({ step }: { step: number }) {
  const inc = INCIDENTS[step];
  const tone =
    inc.sev === "critical" || inc.sev === "high"
      ? "var(--color-err)"
      : inc.sev === "ok"
      ? "var(--color-ok)"
      : "var(--color-acid)";
  const [k, v] = inc.keys[inc.keys.length - 1];
  return (
    <p className="flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.06em] uppercase min-w-0">
      <span className="w-1.5 h-1.5 rounded-full shrink-0" style={{ background: tone }} aria-hidden="true" />
      <span className="text-ink-3 truncate">
        {k} · {v}
      </span>
    </p>
  );
}

function Pipeline({ step }: { step: number }) {
  const activeSurface = STEPS[step].surface;
  return (
    <svg
      viewBox="0 0 560 420"
      className="w-full h-auto"
      role="img"
      aria-label="Pipeline map: engineers, coding agents and packages flow through the Harch hub into code, live apps, cloud and tickets"
    >
      <defs>
        <radialGradient id="runs-hub-glow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#ffffff" stopOpacity=".22" />
          <stop offset="100%" stopColor="#ffffff" stopOpacity="0" />
        </radialGradient>
      </defs>
      {/* actor → hub connectors */}
      {ACTORS.map((a) => {
        const midY = (a.y + HUB.y) / 2 + 24;
        return (
          <path
            key={a.label}
            d={`M ${a.x} ${a.y + 20} C ${a.x} ${midY}, ${HUB.x} ${midY - 20}, ${HUB.x} ${HUB.y - 34}`}
            fill="none"
            stroke="#71717a"
            strokeWidth="1.5"
            opacity=".5"
          />
        );
      })}

      {/* hub → surface connectors */}
      {SURFACES.map((s, i) => {
        const midY = (HUB.y + SURFACE_Y) / 2;
        const d = `M ${HUB.x} ${HUB.y + 34} C ${HUB.x} ${midY + 16}, ${s.x} ${midY}, ${s.x} ${SURFACE_Y - 16}`;
        const active = i === activeSurface;
        return (
          <g key={s.label}>
            <path d={d} fill="none" stroke={active ? "var(--color-acid-2)" : "#3f3f46"} strokeWidth={active ? 1.6 : 1.4} style={{ transition: "stroke .45s" }} />
            {active && (
              <path
                d={d}
                fill="none"
                stroke="#f1f1f3"
                strokeWidth="2"
                strokeLinecap="round"
                strokeDasharray="7 220"
                className="h-comet"
                style={{ "--cfrom": 240, "--cto": -30, "--cdur": "2.4s" } as React.CSSProperties}
              />
            )}
          </g>
        );
      })}

      {/* ripple rings around the hub */}
      {[46, 68, 92].map((r, i) => (
        <circle
          key={r}
          cx={HUB.x}
          cy={HUB.y}
          r={r}
          fill="none"
          stroke="var(--color-acid-2)"
          strokeWidth="1"
          opacity={[0.3, 0.16, 0.07][i]}
          className="h-ripple"
          style={{ animationDelay: `${i * 0.8}s` }}
        />
      ))}

      {/* actors */}
      {ACTORS.map((a) => (
        <g key={a.label}>
          <circle cx={a.x} cy={a.y} r="15" fill="#1e1f24" stroke="#71717a" strokeWidth="1.2" />
          <text x={a.x} y={a.y - 24} textAnchor="middle" fontSize="10.5" fill="#71717a" fontFamily="var(--font-mono)" letterSpacing="1">
            {a.label.toUpperCase()}
          </text>
        </g>
      ))}

      {/* hub — the signal mark in a notched square, in its own glow */}
      <circle cx={HUB.x} cy={HUB.y} r="88" fill="url(#runs-hub-glow)" />
      <g>
        <rect x={HUB.x - 27} y={HUB.y - 27} width="54" height="54" rx="4" fill="#f1f1f3" stroke="var(--color-acid-2)" strokeWidth="1.2" />
        {/* 9-cell signal mark, acid */}
        {[
          [HUB.x - 12, HUB.y - 12], [HUB.x, HUB.y - 12], [HUB.x + 12, HUB.y - 12],
          [HUB.x - 12, HUB.y], [HUB.x, HUB.y], [HUB.x + 12, HUB.y],
          [HUB.x - 12, HUB.y + 12], [HUB.x, HUB.y + 12], [HUB.x + 12, HUB.y + 12],
        ].map(([cx, cy], i) => (
          <circle key={i} cx={cx} cy={cy} r="2.6" fill="#ffffff" className="h-blink" style={{ animationDelay: `${i * 0.18}s` }} />
        ))}
      </g>

      {/* surfaces */}
      {SURFACES.map((s, i) => {
        const active = i === activeSurface;
        return (
          <g key={s.label} style={{ transition: "opacity .45s" }} opacity={active ? 1 : 0.62}>
            <rect
              x={s.x - 52} y={SURFACE_Y - 15} width="104" height="30" rx="3"
              fill={active ? "#ffffff" : "#1e1f24"}
              stroke={active ? "#ffffff" : "#3f3f46"}
              strokeWidth="1"
            />
            <text
              x={s.x} y={SURFACE_Y + 4} textAnchor="middle"
              fontSize="10" letterSpacing="1.5"
              fill={active ? "#0c0d10" : "#71717a"}
              fontFamily="var(--font-mono)"
              style={{ transition: "fill .45s" }}
            >
              {s.label}
            </text>
            {active && (
              <text
                x={s.x} y={SURFACE_Y + 30} textAnchor="middle"
                fontSize="9" letterSpacing="0.5"
                fill="#ffffff"
                fontFamily="var(--font-mono)"
                style={{ transition: "opacity .45s" }}
              >
                {STEPS[step].chip}
              </text>
            )}
            {active && (
              <text
                x={s.x} y={SURFACE_Y + 44} textAnchor="middle"
                fontSize="8" letterSpacing="0.4"
                fill="#b9bcc4"
                fontFamily="var(--font-mono)"
                opacity="0.8"
                style={{ transition: "opacity .45s" }}
              >
                {PROVIDERS[i]}
              </text>
            )}
          </g>
        );
      })}

      {/* the red branch — from the hub's right edge down and out toward
          the incident strip below: the reference's link from detection to
          the blocked event (dashed, err tone, evidence semantics) */}
      <path
        d={`M ${HUB.x + 27} ${HUB.y} H 508 V 396`}
        fill="none"
        stroke="var(--color-err-n)"
        strokeWidth="1.2"
        strokeDasharray="3 5"
        opacity="0.6"
      />
      <circle cx="508" cy="396" r="2.4" fill="var(--color-err-n)" opacity="0.8" />
    </svg>
  );
}

/* the per-step outcome artifact — rendered under the pipeline map in the
   sticky left plane at desktop, and inside the OPEN accordion body at
   mobile (one artifact live at a time, always the active step's) */
function StepArtifact({ step }: { step: number }) {
  return (
    <div key={step} className="h-pop">
      {step === 0 && (
        <Terminal
          title="harch — surface map · meridian"
          lines={[
            { t: "cmd", text: "harch surface map --org meridian" },
            { t: "out", text: "domains    checkout.meridian.shop · api.meridian.shop" },
            { t: "out", text: "endpoints  214 mapped · 04 flows walked" },
            { t: "out", text: "repos      04 watched · cloud 03 accounts, read-only" },
            { t: "ok", text: "scope verified — authorized targets only" },
            { t: "accent", text: "surface drawn from reality, not a spreadsheet" },
          ]}
        />
      )}
      {step === 1 && <FindingDetail />}
      {step === 2 && <PrReview />}
      {step === 3 && <CloudGraph />}
      {step === 4 && <RetestLedger />}
    </div>
  );
}

/* ------------------------------------------------- scroll-linked walk -- */

/* The desktop engine: the walk's progress maps linearly onto the five
   steps — 0 when the track's top passes 60% of the viewport, complete
   when its bottom reaches 40%. A click pins; reduced motion changes
   nothing positional (the CSS transitions are what it disables). */
function useScrollSteps(trackRef: React.RefObject<HTMLDivElement | null>, count: number) {
  const [index, setIndex] = useState(0);
  const [pinned, setPinned] = useState(false);

  useEffect(() => {
    const onScroll = () => {
      if (pinned) return;
      const el = trackRef.current;
      if (!el) return;
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight;
      const start = vh * 0.6;
      const end = -(r.height - vh * 0.4);
      const t = (start - r.top) / (start - end);
      const idx = Math.max(0, Math.min(count - 1, Math.floor(t * count)));
      setIndex((cur) => (cur === idx ? cur : idx));
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener("scroll", onScroll);
  }, [pinned, trackRef]);

  const select = (i: number) => {
    setIndex(i);
    setPinned(true);
  };
  return { index, select, pinned };
}

/* ------------------------------------------------------------ section -- */

export function RunsSection() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const trackRef = useRef<HTMLDivElement | null>(null);
  const { index: step, select, pinned, inView } = useAutoAdvance(STEPS.length, STEP_MS, hostRef);
  const walk = useScrollSteps(trackRef, STEPS.length);

  /* below lg the time-based engine drives the accordion; at lg+ the
     scroll-linked walk owns the active step */
  const active = typeof window !== "undefined" && window.innerWidth >= 1024 ? walk.index : step;

  return (
    <section className="bg-paper-2 hairline-b bg-dots-paper">
      <div className="container-h py-section" ref={hostRef}>
        <Reveal className="max-w-3xl mb-10">
          <p className="kicker mb-5">The operating loop</p>
          {/* chantier 142 (A1-01): the h2 drops to the reference's one-line
              32px register — the walk itself carries the weight now */}
          <h2 className="display-2 !text-[clamp(1.75rem,3.1vw,2rem)] !leading-[1.15] !tracking-[-0.02em]">
            Harch runs at every step of shipping.
          </h2>
          <p className="mt-5 text-body muted-2 max-w-2xl hidden lg:block">
            Security that happens once a year is a ritual. Security that happens on every change
            is a habit — and habits are what keep doors closed.
          </p>
          {/* chantier 146 — the walk is the concept; the record is the deep
              dive. One line, one link, every breakpoint. */}
          {/* chantier 147 — the customer's side joins it: one line, one link. */}
          <p className="mt-6">
            <a
              href="/runs/run-041"
              className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
            >
              Read one run, the whole record — map, probes, dropped candidates, the filing
              <ArrowRight className="transition-transform group-hover:translate-x-0.5" />
            </a>
          </p>
          <p className="mt-3">
            <a
              href="/desk"
              className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
            >
              Work the same engagement from the customer's side — scope, review, export, retest
              <ArrowRight className="transition-transform group-hover:translate-x-0.5" />
            </a>
          </p>
        </Reveal>

        {/* ------------------------------------------ the desktop walk --
            The reference's staged composition (measured: a ~2060px scroll
            track holding a sticky two-plane 780px composition): the track
            height is authored, the sticky planes fit the viewport, and the
            step rows light as the walk advances. */}
        <div ref={trackRef} className="hidden lg:block relative lg:h-[2100px]">
          <div className="lg:sticky lg:top-24 grid lg:grid-cols-[1fr_480px] gap-10 items-start">
            {/* the left plane — the pipeline map + the incident + the active
                step's live artifact, all sized to the viewport budget */}
            <div className="lg:max-w-[560px] flex flex-col gap-4 lg:max-h-[calc(100vh-116px)] lg:overflow-hidden">
              <div className="night relative rounded-[4px] border border-nline bg-night-2 p-5 overflow-hidden">
                <Corners color="var(--color-acid-night)" />
                <p className="kicker kicker-acid mb-2">The loop, mapped</p>
                <Pipeline step={active} />
                <IncidentStrip step={active} />
              </div>
              {/* the artifact window — the active step's live mock, capped
                  with a fade so the sticky plane always fits the viewport */}
              <div className="relative h-[196px] overflow-hidden rounded-[4px]">
                <StepArtifact step={active} />
                <div
                  aria-hidden="true"
                  className="pointer-events-none absolute inset-x-0 bottom-0 h-16 bg-gradient-to-b from-transparent via-paper-2/90 to-paper-2"
                />
              </div>
              <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — Meridian is a fictional target
              </p>
            </div>

            {/* the right plane — the 480px step list, the reference's ol
                grammar: number + title rows; the ACTIVE row opens its
                caption + tool strip; rows light as the walk advances */}
            <ol className="hairline-t">
              {STEPS.map((s, i) => {
                const isActive = i === active;
                return (
                  <li key={s.n} className="hairline-b">
                    <button
                      aria-current={isActive ? "step" : undefined}
                      onClick={() => {
                        walk.select(i);
                        select(i);
                      }}
                      className={`group relative w-full flex items-baseline gap-6 pl-2 py-6 text-left transition-opacity duration-300 ${
                        isActive ? "opacity-100" : "opacity-55 hover:opacity-85"
                      }`}
                    >
                      {isActive && (
                        <span aria-hidden="true" className="absolute left-0 top-5 bottom-5 w-[2px] bg-acid" />
                      )}
                      <span className={`font-mono text-[0.8125rem] ${isActive ? "text-ink" : "text-ink-3"}`}>{s.n}</span>
                      <span className="flex-1 min-w-0">
                        <span className={`block font-display text-[1.25rem] ${isActive ? "text-ink" : "text-ink-2"} leading-tight`}>
                          {s.title}
                        </span>
                        {isActive && (
                          <span className="mt-2 block text-small muted-2 leading-relaxed">
                            {s.text}
                          </span>
                        )}
                        {isActive && (
                          <span className="mt-3 flex flex-wrap items-center gap-1.5">
                            {STEP_TOOLS[i].map((tool) => (
                              <span
                                key={tool}
                                className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 border border-hairline rounded-[2px] px-1.5 py-[3px] bg-paper-2/60"
                              >
                                <Glyph name={TOOL_GLYPHS[tool] ?? "probe"} size={11} className="text-ink-3 shrink-0" />
                                {tool}
                              </span>
                            ))}
                            <span className="chip chip-proof ml-1">{s.chip}</span>
                          </span>
                        )}
                      </span>
                    </button>
                  </li>
                );
              })}
              <li className="py-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                {walk.pinned ? "pinned — scroll or click to keep walking" : "the walk follows your scroll — click a step to pin it"}
              </li>
            </ol>
          </div>
        </div>

        {/* ---------------------------------------- the mobile section -- */}
        <div className="lg:hidden">
          <Reveal className="grid gap-8 items-start">
            {/* accordion */}
            <div className="hairline-t">
              {STEPS.map((s, i) => (
                <div key={s.n} className="hairline-b">
                  <button
                    aria-expanded={step === i}
                    onClick={() => select(i)}
                    className={`relative w-full flex items-center gap-5 sm:gap-7 pl-1 sm:pl-2 py-5 text-left transition-opacity duration-300 overflow-hidden ${
                      step === i ? "opacity-100" : "opacity-60 hover:opacity-90"
                    }`}
                  >
                    <span className={`font-mono text-[0.8125rem] ${step === i ? "text-ink" : "text-ink-3"}`}>{s.n}</span>
                    {step === i && (
                      <span aria-hidden="true" className="absolute left-0 top-4 bottom-4 w-[2px] bg-acid" />
                    )}
                    <span className="font-display text-[1.1875rem] sm:text-[1.25rem] text-ink flex-1">{s.title}</span>
                    <span
                      className={`text-ink-3 transition-transform duration-300 ${step === i ? "rotate-45" : ""}`}
                      aria-hidden="true"
                    >
                      <svg width="13" height="13" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.3" />
                      </svg>
                    </span>
                    <AdvanceBar active={step === i} pinned={pinned} inView={inView} interval={STEP_MS} />
                  </button>
                  <div className="acc-panel" data-open={step === i}>
                    <div>
                      {/* the body text — full paragraph on sm+, the one-line
                          caption below sm: the reference's mobile band is
                          diagram-first and quiet, the artifact tells the rest
                          (chantier 143) */}
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-5 text-small muted-2 leading-relaxed max-w-xl hidden sm:block">
                        {s.text}
                      </p>
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-4 sm:hidden text-small muted-2">
                        {s.short}
                      </p>
                      {/* the tool strip — the reference's icon row under the body;
                          every chip carries its mark (chantier 143) */}
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-4 flex flex-wrap gap-1.5">
                        {STEP_TOOLS[i].map((tool) => (
                          <span
                            key={tool}
                            className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 border border-hairline rounded-[2px] px-1.5 py-[3px] bg-paper-2/60"
                          >
                            <Glyph name={TOOL_GLYPHS[tool] ?? "probe"} size={11} className="text-ink-3 shrink-0" />
                            {tool}
                          </span>
                        ))}
                      </p>
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-6">
                        <span className="chip chip-proof">{s.chip}</span>
                      </p>
                      {/* mobile: the step's incident + outcome artifact live
                          INSIDE the open body (the reference's expanded-body
                          grammar) — the incident as the single ruled line
                          below sm, the structured strip above (chantier 143) */}
                      <div className="lg:hidden pl-[50px] sm:pl-[68px] pr-4 pb-6">
                        <div className="sm:hidden pb-4">
                          <IncidentLine step={i} />
                        </div>
                        <div className="hidden sm:block">
                          <IncidentStrip step={i} />
                        </div>
                        <div className="mt-4">
                          <StepArtifact step={i} />
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
              <p className="py-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                {pinned ? "auto-play paused — click a step to pin it" : "click a step to pin it"}
              </p>
            </div>

            {/* the pipeline map rides below the accordion at mobile */}
            <div className="night relative rounded-[4px] border border-nline bg-night-2 p-5 overflow-hidden">
              <Corners color="var(--color-acid-night)" />
              <p className="kicker kicker-acid mb-2">The loop, mapped</p>
              <Pipeline step={step} />
            </div>

            <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </div>
    </section>
  );
}
