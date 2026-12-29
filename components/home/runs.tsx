"use client";

/* ============================================================================
   The operating loop (chantier 154) — rebuilt to the reference's own map:
   three levels and real logos.

   Level one — who ships: developers, coding agents, packages.
   Level two — the hub: Harch's cube, the one door everything crosses.
   Level three — where the work lives: CODE (GitHub, GitLab, VS Code,
   Bitbucket), LIVE APPS, CLOUD (AWS, Google Cloud, Kubernetes, Terraform),
   TICKETS (Jira, Linear, Slack).

   Five cases, the reference's own five: ensure your agents write secure
   code (agents + packages → code), review every pull request (developers +
   agents → code), offensive pentests on your apps (→ live apps), secure
   your cloud (→ cloud), retest vulnerabilities (→ code + tickets). The
   lines that carry each case LIGHT; the rest wait. Illustrative; Meridian
   is a fictional target.
   ========================================================================== */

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
import { Logo, type LogoName } from "@/components/fx/logos";

/* ---------------------------------------------------------------- data -- */

type RunStep = {
  n: string;
  title: string;
  text: string;
  /* the mobile caption — one line, the artifact tells the rest */
  short: string;
  chip: string;
  tools: string[];
  actors: number[]; /* which of the three actors light */
  surfaces: number[]; /* which of the four surfaces light */
};

const STEPS: RunStep[] = [
  {
    n: "01",
    title: "Ensure your agents write secure code",
    text: "The offensive rules ride where your agents write — the editor and the pull request, before the flaw ever ships.",
    short: "The rules ride where your agents write.",
    chip: "the review rides the agent",
    tools: ["editor", "agent hook", "repo index"],
    actors: [1, 2],
    surfaces: [0],
  },
  {
    n: "02",
    title: "Review every pull request",
    text: "Every pull request read on the exact line that changed — and the merge holds until the fix lands.",
    short: "Every merge, checked on the line.",
    chip: "merge held until fixed",
    tools: ["github", "gitlab", "bitbucket"],
    actors: [0, 1],
    surfaces: [0],
  },
  {
    n: "03",
    title: "Offensive pentests on your apps",
    text: "The agent attacks like a real adversary — chained, authenticated, replayed from a clean session. What doesn't reproduce is dropped.",
    short: "Attacked like a real adversary, proved with evidence.",
    chip: "reproduced with proof",
    tools: ["browser", "api client", "replayer"],
    actors: [],
    surfaces: [1],
  },
  {
    n: "04",
    title: "Secure your cloud",
    text: "Cloud findings join into attack paths — exposure to identity to permission to data — and are ranked by what they reach.",
    short: "Exposure joined into routes, ranked by reach.",
    chip: "internet → data · 4 hops",
    tools: ["aws", "gcp", "kubernetes"],
    actors: [],
    surfaces: [2],
  },
  {
    n: "05",
    title: "Retest vulnerabilities",
    text: "A finding closes only when the proof fails to replay. The retest is the referee — not a human's word.",
    short: "Closed only when the proof fails to replay.",
    chip: "closed by the retest",
    tools: ["tracker", "editor", "mcp", "cli"],
    actors: [],
    surfaces: [0, 3],
  },
];

const STEP_MS = 7000;

/* ----------------------------------------------------- pipeline map ---- */

/* level one — who ships */
const ACTORS = [
  { label: "Developers", x: 110, y: 56 },
  { label: "Coding agents", x: 280, y: 44 },
  { label: "Packages", x: 450, y: 56 },
];

/* level three — where the work lives, each card carrying its real marks */
const SURFACES: { label: string; x: number; logos: LogoName[] }[] = [
  { label: "CODE", x: 82, logos: ["github", "gitlab", "vscode", "bitbucket"] },
  { label: "LIVE APPS", x: 214, logos: [] },
  { label: "CLOUD", x: 346, logos: ["aws", "azure", "gcloud", "k8s", "terraform"] },
  { label: "TICKETS", x: 478, logos: ["jira", "linear", "slack"] },
];

const HUB = { x: 280, y: 226 };
const SURFACE_Y = 404;

/* the actor glyphs — one mark each, drawn in place */
function ActorMark({ id, tone }: { id: number; tone: string }) {
  const st = { stroke: tone, strokeWidth: 1.3, fill: "none" } as const;
  if (id === 0)
    /* the developer — a person at the keyboard */
    return (
      <g>
        <circle cx="8" cy="4.4" r="2.6" {...st} />
        <path d="M3 14 A5 5 0 0 1 8 9.4 A5 5 0 0 1 13 14" {...st} />
        <rect x="1.6" y="11.6" width="4.4" height="3" {...st} opacity=".65" />
      </g>
    );
  if (id === 1)
    /* the coding agent — the machine that writes */
    return (
      <g>
        <rect x="3.2" y="5" width="9.6" height="7.4" rx="1.4" {...st} />
        <circle cx="6" cy="8.4" r="1" fill={tone} />
        <circle cx="10.2" cy="8.4" r="1" fill={tone} />
        <path d="M6.6 11.4 H9.6" stroke={tone} strokeWidth="1.1" opacity=".7" />
        <path d="M8 5 V2.4 M6.4 2.4 H12.6" stroke={tone} strokeWidth="1.2" />
        <rect x="12" y="1.6" width="2.6" height="2.2" rx=".5" {...st} />
      </g>
    );
  /* the package — the box with its label */
  return (
    <g>
      <path d="M8 1.8 L13.6 4.6 V11.4 L8 14.2 L2.4 11.4 V4.6 Z" {...st} />
      <path d="M2.4 4.6 L8 7.4 L13.6 4.6 M8 7.4 V14.2" stroke={tone} strokeWidth="1.1" fill="none" opacity=".75" />
    </g>
  );
}

function Pipeline({ step }: { step: number }) {
  const st = STEPS[step];
  const actorOn = (i: number) => st.actors.includes(i);
  const surfaceOn = (i: number) => st.surfaces.includes(i);
  return (
    <svg
      viewBox="0 0 560 462"
      className="w-full h-auto"
      role="img"
      aria-label="The loop, mapped: developers, coding agents and packages flow through the Harch cube into code, live apps, cloud and tickets"
    >
      <defs>
        <radialGradient id="runs-hub-glow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#ffffff" stopOpacity=".2" />
          <stop offset="100%" stopColor="#ffffff" stopOpacity="0" />
        </radialGradient>
      </defs>

      {/* level one → the hub: a line per actor, lit when the case carries it.
          The lit line rides a glow underlay — a wide soft stroke beneath the
          core, so the path reads as luminous the way the reference's does. */}
      {ACTORS.map((a, i) => {
        const midY = (a.y + HUB.y) / 2 + 26;
        const d = `M ${a.x} ${a.y + 22} C ${a.x} ${midY}, ${HUB.x} ${midY - 24}, ${HUB.x} ${HUB.y - 52}`;
        const active = actorOn(i);
        return (
          <g key={a.label}>
            {active && (
              <path d={d} fill="none" stroke="#ffffff" strokeWidth="8" opacity="0.1" strokeLinecap="round" style={{ transition: "opacity .45s" }} />
            )}
            {active && (
              <path d={d} fill="none" stroke="#ffffff" strokeWidth="4.2" opacity="0.22" strokeLinecap="round" style={{ transition: "opacity .45s" }} />
            )}
            <path d={d} fill="none" stroke={active ? "#f1f1f3" : "#5c5c66"} strokeWidth={active ? 1.8 : 1.3} style={{ transition: "stroke .45s" }} />
            {active && (
              <path
                d={d}
                fill="none"
                stroke="#ffffff"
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

      {/* the hub → level three: a line per surface, lit when the case lands
          there — leaving from beneath the name plate, the one door. */}
      {SURFACES.map((s, i) => {
        const midY = (HUB.y + SURFACE_Y) / 2;
        const d = `M ${HUB.x} ${HUB.y + 84} C ${HUB.x} ${midY + 18}, ${s.x} ${midY}, ${s.x} ${SURFACE_Y - 20}`;
        const active = surfaceOn(i);
        return (
          <g key={s.label}>
            {active && (
              <path d={d} fill="none" stroke="#ffffff" strokeWidth="8" opacity="0.1" strokeLinecap="round" style={{ transition: "opacity .45s" }} />
            )}
            {active && (
              <path d={d} fill="none" stroke="#ffffff" strokeWidth="4.2" opacity="0.22" strokeLinecap="round" style={{ transition: "opacity .45s" }} />
            )}
            <path d={d} fill="none" stroke={active ? "#f1f1f3" : "#5c5c66"} strokeWidth={active ? 1.8 : 1.3} style={{ transition: "stroke .45s" }} />
            {active && (
              <path
                d={d}
                fill="none"
                stroke="#ffffff"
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

      {/* level one — who ships */}
      {ACTORS.map((a, i) => {
        const active = actorOn(i);
        return (
          <g key={a.label} style={{ transition: "opacity .45s" }} opacity={active ? 1 : 0.62}>
            <circle cx={a.x} cy={a.y} r="17" fill="#1e1f24" stroke={active ? "#f1f1f3" : "#71717a"} strokeWidth={active ? 1.5 : 1.2} />
            <g transform={`translate(${a.x - 8}, ${a.y - 8})`}>
              <ActorMark id={i} tone={active ? "#f1f1f3" : "#a1a1aa"} />
            </g>
            <text x={a.x} y={a.y - 27} textAnchor="middle" fontSize="10" fill={active ? "#f1f1f3" : "#71717a"} fontFamily="var(--font-mono)" letterSpacing="1">
              {a.label.toUpperCase()}
            </text>
          </g>
        );
      })}

      {/* level two — the hub: Harch's cube, the one door everything crosses */}
      <circle cx={HUB.x} cy={HUB.y} r="96" fill="url(#runs-hub-glow)" />
      <g>
        {/* the cube — three faces in the graphite ramp */}
        <polygon points={`${HUB.x},${HUB.y - 52} ${HUB.x + 58},${HUB.y - 23} ${HUB.x},${HUB.y + 6} ${HUB.x - 58},${HUB.y - 23}`} fill="#f1f1f3" />
        <polygon points={`${HUB.x - 58},${HUB.y - 23} ${HUB.x},${HUB.y + 6} ${HUB.x},${HUB.y + 52} ${HUB.x - 58},${HUB.y + 23}`} fill="#c9c9ce" />
        <polygon points={`${HUB.x},${HUB.y + 6} ${HUB.x + 58},${HUB.y - 23} ${HUB.x + 58},${HUB.y + 23} ${HUB.x},${HUB.y + 52}`} fill="#9d9da6" />
        <polygon points={`${HUB.x},${HUB.y - 52} ${HUB.x + 58},${HUB.y - 23} ${HUB.x},${HUB.y + 6} ${HUB.x - 58},${HUB.y - 23}`} fill="none" stroke="var(--color-acid-2)" strokeWidth="1.2" />
        <polygon points={`${HUB.x - 58},${HUB.y - 23} ${HUB.x},${HUB.y + 6} ${HUB.x},${HUB.y + 52} ${HUB.x - 58},${HUB.y + 23}`} fill="none" stroke="var(--color-acid-2)" strokeWidth="1.2" />
        <polygon points={`${HUB.x},${HUB.y + 6} ${HUB.x + 58},${HUB.y - 23} ${HUB.x + 58},${HUB.y + 23} ${HUB.x},${HUB.y + 52}`} fill="none" stroke="var(--color-acid-2)" strokeWidth="1.2" />
        {/* the signal mark — nine cells riding the cube's TOP face,
            laid on the face's own iso grid */}
        {[-1, 0, 1].map((i) =>
          [-1, 0, 1].map((j) => {
            const cx = HUB.x + (i - j) * 11.6;
            const cy = HUB.y - 23 + (i + j) * 5.8 + 0;
            const k = (i + 1) * 3 + (j + 1);
            return <circle key={k} cx={cx} cy={cy} r="2.7" fill="#0c0d10" className="h-blink" style={{ animationDelay: `${k * 0.18}s` }} />;
          })
        )}
        {/* the hub's name — a plate set tight under the cube's bottom vertex,
            the door every line leaves from; the fan starts beneath it, so
            nothing ever crosses the name */}
        <rect x={HUB.x - 31} y={HUB.y + 58} width="62" height="18" rx="2" fill="#141519" stroke="var(--color-nline)" strokeWidth="1" />
        <text x={HUB.x} y={HUB.y + 70.5} textAnchor="middle" fontSize="9.5" fill="#f1f1f3" fontFamily="var(--font-mono)" letterSpacing="2">
          HARCH
        </text>
      </g>

      {/* level three — where the work lives, each card with its real marks */}
      {SURFACES.map((s, i) => {
        const active = surfaceOn(i);
        const w = 118;
        return (
          <g key={s.label} style={{ transition: "opacity .45s" }} opacity={active ? 1 : 0.78}>
            <rect
              x={s.x - w / 2} y={SURFACE_Y - 22} width={w} height="44" rx="3"
              fill={active ? "#ffffff" : "#1e1f24"}
              stroke={active ? "#ffffff" : "#3f3f46"}
              strokeWidth="1"
            />
            <text
              x={s.x} y={SURFACE_Y - 7} textAnchor="middle"
              fontSize="9" letterSpacing="1.5"
              fill={active ? "#0c0d10" : "#a1a1aa"}
              fontFamily="var(--font-mono)"
              style={{ transition: "fill .45s" }}
            >
              {s.label}
            </text>
            {s.logos.length > 0 ? (
              <g>
                {s.logos.map((name, k) => {
                  /* the row centers on the card's own axis — the true 14px
                     mark width, a 22px pitch that tightens to 20 when a
                     fifth mark joins, so the CLOUD row (AWS · Azure · GCP ·
                     K8s · Terraform) breathes too */
                  const n = s.logos.length;
                  const pitch = n >= 5 ? 20 : 22;
                  const x0 = s.x - ((n - 1) * pitch + 14) / 2;
                  return (
                    <g key={name} transform={`translate(${x0 + k * pitch}, ${SURFACE_Y + 3})`} className={active ? "text-night" : "text-cream"}>
                      <Logo name={name} size={14} />
                    </g>
                  );
                })}
              </g>
            ) : (
              /* live apps — the globe, the open web */
              <g transform={`translate(${s.x - 8}, ${SURFACE_Y - 2})`} stroke={active ? "#0c0d10" : "#a1a1aa"} strokeWidth="1.2" fill="none">
                <circle cx="8" cy="8" r="6.6" />
                <ellipse cx="8" cy="8" rx="6.6" ry="2.6" />
                <line x1="8" y1="1.4" x2="8" y2="14.6" />
                <path d="M2.2 5 H13.8 M2.2 11 H13.8" strokeWidth="0.9" opacity=".7" />
              </g>
            )}
            {/* the step's proof chip — once per step, under the LAST surface
                it lands on (a case that lands twice tells its story once) */}
            {active && i === Math.max(...st.surfaces) && (
              <text
                x={s.x} y={SURFACE_Y + 42} textAnchor="middle"
                fontSize="9" letterSpacing="0.5"
                fill="#f1f1f3"
                fontFamily="var(--font-mono)"
                style={{ transition: "opacity .45s" }}
              >
                {st.chip}
              </text>
            )}
          </g>
        );
      })}
    </svg>
  );
}

/* the per-step outcome artifact — rendered under the pipeline map in the
   sticky left plane at desktop (the compact cuts, sized for the walk window),
   and inside the OPEN accordion body at mobile in full (one artifact live at
   a time, always the active step's) */
function StepArtifact({ step, compact = false }: { step: number; compact?: boolean }) {
  return (
    <div key={step} className="h-pop">
      {step === 0 && (
        <Terminal
          title="harch — agent review · meridian"
          lines={[
            { t: "cmd", text: "harch review --agent --watch src/" },
            { t: "out", text: "agent   cursor · src/api/orders.ts" },
            { t: "out", text: "rule    object authorization — org scope" },
            { t: "err", text: "found   missing orgId check — before the PR" },
            { t: "ok", text: "fix suggested — one line, scoped by orgId" },
            { t: "accent", text: "the fix lands with the agent, not the calendar" },
          ]}
        />
      )}
      {step === 1 && <PrReview compact={compact} />}
      {step === 2 && <FindingDetail compact={compact} />}
      {step === 3 && <CloudGraph />}
      {step === 4 && <RetestLedger />}
    </div>
  );
}

/* ------------------------------------------------- scroll-linked walk -- */

/* The desktop engine: the walk's progress maps linearly onto the five
   steps — 0 when the track's top passes 60% of the viewport, complete
   when its bottom reaches 40%. A click pins; reduced motion changes
   nothing positional (the CSS transitions are what it disables).
   Chantier 187 (C): the same handler now also writes the CONTINUOUS
   progress (0..1) as a --walk-p custom property — a direct style write,
   never React state, so the sticky plane answers every pixel of scroll
   through the .walk-rail / .walk-strip layers. The audit's dead zone
   (~50–60% of the track advancing nothing) dies here. */
function useScrollSteps(trackRef: React.RefObject<HTMLDivElement | null>, count: number) {
  const [index, setIndex] = useState(0);
  const [pinned, setPinned] = useState(false);

  useEffect(() => {
    let raf = 0;
    const onScroll = () => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        const el = trackRef.current;
        if (!el) return;
        const r = el.getBoundingClientRect();
        const vh = window.innerHeight;
        const start = vh * 0.6;
        const end = -(r.height - vh * 0.4);
        const t = Math.max(0, Math.min(1, (start - r.top) / (start - end)));
        /* the continuous layer — direct DOM write, no re-render */
        el.style.setProperty("--walk-p", t.toFixed(4));
        if (pinned) return;
        const idx = Math.max(0, Math.min(count - 1, Math.floor(t * count)));
        setIndex((cur) => (cur === idx ? cur : idx));
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
    };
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
     scroll-linked walk owns the active step. chantier 188: the
     breakpoint is read from matchMedia inside an effect — reading
     window at render was a hydration coin-flip (server renders mobile,
     desktop hydrates). */
  const [isDesktop, setIsDesktop] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia("(min-width: 1024px)");
    const apply = () => setIsDesktop(mq.matches);
    apply();
    mq.addEventListener("change", apply);
    return () => mq.removeEventListener("change", apply);
  }, []);
  const active = isDesktop ? walk.index : step;

  return (
    <section className="bg-paper-2 hairline-b bg-dots-paper">
      <div className="container-h py-section" ref={hostRef}>
        <Reveal className="max-w-3xl mb-10">
          <p className="kicker mb-5">The operating loop</p>
          <h2 className="display-2 !text-[clamp(1.75rem,3.1vw,2rem)] !leading-[1.15] !tracking-[-0.02em]">
            Harch runs at every step of shipping.
          </h2>
          <p className="mt-5 text-body muted-2 max-w-2xl hidden lg:block">
            Security that happens once a year is a ritual. Security that happens on every change
            is a habit — and habits are what keep doors closed.
          </p>
          {/* chantier 180 v3 (B3): the two links read as one authored
              pair, not two loose paragraphs drifting in the pale field
              (full-page audit, weak moment #2) */}
          <div className="mt-7 flex flex-wrap items-center gap-x-7 gap-y-2.5">
            <a
              href="/demo"
              className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
            >
              Read one run, the whole record
              <ArrowRight className="transition-transform group-hover:translate-x-0.5" />
            </a>
            <a
              href="/demo"
              className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
            >
              Work the same engagement from the customer&rsquo;s side
              <ArrowRight className="transition-transform group-hover:translate-x-0.5" />
            </a>
          </div>
        </Reveal>

        {/* ------------------------------------------ the desktop walk --
            The staged composition: an authored scroll track holding a sticky
            two-plane layout — the map with the active step's live artifact
            on the left, the step list lighting as the walk advances. */}
        <div ref={trackRef} className="hidden lg:block relative lg:h-[2100px]">
          <div className="lg:sticky lg:top-24 grid lg:grid-cols-[1fr_480px] gap-10 items-start">
            {/* the left plane — the map + the active step's live artifact */}
            <div className="lg:max-w-[560px] flex flex-col gap-4">
              <div className="night relative rounded-[4px] border border-nline bg-night-2 px-5 py-4 overflow-hidden">
                <Corners color="var(--color-acid-night)" />
                <p className="kicker kicker-acid mb-2">The loop, mapped</p>
                <div className="max-w-[490px]">
                  <Pipeline step={active} />
                </div>
              </div>
              {/* the artifact window — the active step's live mock, at its
                  own full height: nothing clipped, no fade to fake a frame.
                  Chantier 187 (C): the .walk-strip hairline along its top
                  edge advances with every scroll pixel — the window keeps
                  answering between step swaps. */}
              <div className="relative">
                <div className="walk-strip rounded-[4px] overflow-hidden">
                  <StepArtifact step={active} compact />
                </div>
              </div>
              <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — Meridian is a fictional target
              </p>
            </div>

            {/* the right plane — the step list, rows light as the walk
                advances. Chantier 187 (C): the .walk-rail on its left edge
                carries the continuous progress — between two step swaps
                the rail still moves, the dead zone is gone. */}
            <ol className="hairline-t relative">
              <span aria-hidden="true" className="walk-rail" style={{ left: "-18px" }}>
                <i />
              </span>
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
                      className={`group relative w-full flex items-baseline gap-6 pl-2 py-6 text-left transition-[opacity,transform] duration-300 ${
                        isActive ? "opacity-100" : "opacity-80 hover:opacity-100 hover:translate-x-0.5"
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
                            {s.tools.map((tool) => (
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
            {/* the map rides above the accordion at mobile */}
            <div className="night relative rounded-[4px] border border-nline bg-night-2 px-5 py-4 overflow-hidden">
              <Corners color="var(--color-acid-night)" />
              <p className="kicker kicker-acid mb-2">The loop, mapped</p>
              <Pipeline step={step} />
            </div>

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
                    <span className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink flex-1">{s.title}</span>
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
                      {/* the body — one line below sm, the paragraph above */}
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-5 text-small muted-2 leading-relaxed max-w-xl hidden sm:block">
                        {s.text}
                      </p>
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-4 sm:hidden text-small muted-2">
                        {s.short}
                      </p>
                      {/* the tool strip */}
                      <p className="pl-[50px] sm:pl-[68px] pr-4 pb-4 flex flex-wrap gap-1.5">
                        {s.tools.map((tool) => (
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
                      {/* the step's outcome artifact lives in the open body */}
                      <div className="lg:hidden pl-[50px] sm:pl-[68px] pr-4 pb-6">
                        <StepArtifact step={i} />
                      </div>
                    </div>
                  </div>
                </div>
              ))}
              <p className="py-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                {pinned ? "auto-play paused — click a step to pin it" : "click a step to pin it"}
              </p>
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
