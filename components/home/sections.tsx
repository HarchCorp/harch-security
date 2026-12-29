import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { Magnetic } from "@/components/fx/magnetic";
import { Logo } from "@/components/fx/logos";
import { WRITING } from "@/lib/content/articles";

/* ------------------------------------------------------------- status -- */

const STATUS_COLS = [
  {
    chip: "In the lab today",
    tone: "ok" as const,
    items: [
      ["Attack engine", "recon → walk → chain → prove, against live web apps and APIs", "probe"],
      ["Proof format", "replayable evidence: requests, impact, origin line, fix, retest", "key"],
      ["Scope enforcement", "authorized targets enforced in code, kill switch on every run", "scope"],
    ],
  },
  {
    chip: "Next — cohort 01",
    tone: "high" as const,
    items: [
      ["Pilot deployments", "continuous runs with the first cohort, early 2027", "users"],
      ["Change triggers", "runs on deploy and merge, not on a calendar", "git"],
      ["Findings dashboard", "one queue: findings, proofs, retests, history", "window"],
    ],
  },
  {
    chip: "Planned",
    tone: "neutral" as const,
    items: [
      ["Cloud attack-path graph", "AWS, Azure, GCP — exposure joined into ranked routes", "cloud"],
      ["Merge gate", "offensive review that holds the pull request", "branch"],
      ["Agent integrations", "findings delivered to editors and coding agents", "route"],
    ],
  },
];

export function StatusStrip() {
  return (
    <section className="bg-paper hairline-b">
      <div className="container-h py-section">
        <Reveal className="max-w-2xl mb-12">
          <p className="kicker mb-5">Where Harch stands</p>
          <h2 className="display-2">
            The state of the build,
            <br />
            <span className="muted">not roadmap theater.</span>
          </h2>
          <p className="mt-6">
            <Link href="/security" className="kicker kicker-acid hover:underline underline-offset-4">
              Full platform status →
            </Link>
          </p>
        </Reveal>

        <div className="grid md:grid-cols-3 gap-5">
          {STATUS_COLS.map((col, i) => (
            <Reveal key={col.chip} delay={i * 90}>
              <div className="panel relative p-6 h-full flex flex-col gap-5">
                <Corners color={i === 0 ? "var(--color-acid-2)" : "var(--color-hairline-2)"} />
                <Chip tone={col.tone}>{col.chip}</Chip>
                <ul className="flex flex-col gap-4">
                  {col.items.map(([k, v, g]) => (
                    <li key={k} className="flex gap-3">
                      <Glyph name={g as GlyphName} size={14} className={`shrink-0 mt-1 ${i === 0 ? "text-ink-2" : "text-ink-3"}`} />
                      <span>
                        <p className="font-display text-[0.9375rem] text-ink">{k}</p>
                        <p className="text-[0.8125rem] muted-2 leading-relaxed mt-1">{v}</p>
                      </span>
                    </li>
                  ))}
                </ul>
                <p className="mt-auto pt-5 border-t border-hairline font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  {i === 0 ? "updated as the build moves" : i === 1 ? "scoped to cohort 01" : "no dates we can't defend"}
                </p>
              </div>
            </Reveal>
          ))}
        </div>

        <Reveal delay={200}>
          <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-2">
            We would rather show you the build than a fantasy. Everything above is updated as the
            work moves — and nothing ships before it exists.
          </p>
        </Reveal>
      </div>
    </section>
  );
}

/* ---------------------------------------------------------- lab notes -- */

/* Chantier 156 — the research band rebuilt to the reference's own featured
   release: ONE card, short — the model release on the left (our own
   agent's model, the way the reference introduces its own), the lab's
   benchmark panel on the right behind a divider, then the three-card row
   of research links. The engagement ledger and the bench are GONE — the
   reference has one part, not two; the numbers below are the lab harness
   in the Meridian canon, marked illustrative, never a marketing claim. */

/* the benchmark — the lab's own harness: runs that ended in a confirmed,
   reproduced flaw. Logos are the models' own marks. */
const BENCH_ROWS: { logo: "harrier" | "anthropic" | "openai" | "gemini"; name: string; runs: number; winner?: boolean }[] = [
  { logo: "harrier", name: "Harch Harrier", runs: 42, winner: true },
  { logo: "anthropic", name: "Claude Mythos 5.2", runs: 32 },
  { logo: "openai", name: "GPT-6 SolCodex", runs: 29 },
  { logo: "gemini", name: "Gemini 4 Carbon", runs: 28 },
];
const BENCH_TOTAL = 44;

/* the crosshair corner marks on the bench panel — the reference's
   "+" registration ticks at the four corners of its frame */
function CrossMarks() {
  const base = "absolute font-mono text-[0.75rem] leading-none text-cream-3 select-none";
  return (
    <span aria-hidden="true">
      <span className={`${base} -top-2.5 -left-1.5`}>+</span>
      <span className={`${base} -top-2.5 -right-1.5`}>+</span>
      <span className={`${base} -bottom-3 -left-1.5`}>+</span>
      <span className={`${base} -bottom-3 -right-1.5`}>+</span>
    </span>
  );
}

/* the faint scattered-pixel strip beneath the essay — the reference's
   static glitch noise: deterministic, grayscale, GRID-ALIGNED so it reads
   as deliberate static, never as a broken image */
function GlitchStrip() {
  const cells: { x: number; y: number; o: number }[] = [];
  let seed = 7;
  const rnd = () => {
    seed = (seed * 48271) % 2147483647;
    return seed / 2147483647;
  };
  /* two crisp rows on a 2% grid — a full-bleed strip of signal static */
  for (let col = 0; col < 50; col++) {
    for (const row of [0, 5]) {
      if (rnd() > 0.42) {
        cells.push({ x: col * 2, y: row, o: 0.14 + rnd() * 0.4 });
      }
    }
  }
  return (
    <div aria-hidden="true" className="relative h-[10px] w-full">
      {cells.map((d, i) => (
        <span
          key={i}
          className="absolute bg-[#f1f1f3]"
          style={{ left: `${d.x}%`, top: `${d.y}px`, width: "3px", height: "3px", opacity: d.o }}
        />
      ))}
    </div>
  );
}

/* the model bench — the lab's harness, in numbers: runs that ended in a
   confirmed, reproduced flaw. The winner row carries the acid tone; every
   row carries its model's own mark. */
function ModelBench() {
  return (
    <div className="relative !bg-night !border-nline rounded-[2px] p-6 sm:p-7">
      <CrossMarks />
      <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 mb-5">
        <p className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-acid-night">
          Harrier / model release
        </p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-2">
          runs that ended in a confirmed flaw
        </p>
      </div>
      <div className="flex flex-col">
        {BENCH_ROWS.map((r, i) => {
          const pct = Math.round((r.runs / BENCH_TOTAL) * 1000) / 10;
          const rowCls = `py-[9px] border-t border-nline ${
            r.winner ? "bg-[rgba(255,255,255,.05)] -mx-2.5 px-2.5 border-l-2" : ""
          }`;
          const rowStyle = r.winner ? { borderLeftColor: "var(--color-acid-night)" } : undefined;
          const nameCls = `font-mono text-[0.6875rem] tracking-[0.05em] ${r.winner ? "text-acid-night" : "text-cream-2"}`;
          const scoreCls = `font-mono text-[0.6875rem] ${r.winner ? "text-acid-night" : "text-cream-2"}`;
          return (
            <div key={r.name}>
              {/* mobile — the row stacks: mark + name, the full-width bar */}
              <div className="sm:hidden" style={rowStyle}>
                <div className={rowCls}>
                  <p className="flex items-baseline justify-between gap-3 mb-1">
                    <span className={`min-w-0 truncate inline-flex items-center gap-2 ${nameCls}`}>
                      <BenchMark which={r.logo} winner={!!r.winner} />
                      {r.name}
                    </span>
                    <span className={`shrink-0 ${scoreCls}`}>{r.runs}/{BENCH_TOTAL}</span>
                  </p>
                  <div className="h-[7px] bg-night-3 border border-nline overflow-hidden rounded-[1px]">
                    <div
                      className="segbar segfill-segments h-full"
                      style={
                        {
                          "--w": `${pct}%`,
                          transitionDelay: `${i * 130}ms`,
                          color: r.winner ? "var(--color-acid-night)" : "var(--color-cream-3)",
                        } as React.CSSProperties
                      }
                    />
                  </div>
                  <p className="mt-1 font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3">
                    {pct}% of runs — a confirmed, reproduced flaw
                  </p>
                </div>
              </div>
              {/* sm+ — the reference's table row: mark+name | barcode bar | score | read */}
              <div
                className={`hidden sm:grid grid-cols-[1fr_120px_74px] items-center gap-3 ${rowCls}`}
                style={rowStyle}
              >
                <p className={`min-w-0 leading-tight inline-flex items-center gap-2.5 ${nameCls}`}>
                  <BenchMark which={r.logo} winner={!!r.winner} />
                  <span className="truncate">{r.name}</span>
                </p>
                <div className="h-[7px] bg-night-3 border border-nline overflow-hidden rounded-[1px]">
                  <div
                    className="segbar segfill-segments h-full"
                    style={
                      {
                        "--w": `${pct}%`,
                        transitionDelay: `${i * 130}ms`,
                        color: r.winner ? "var(--color-acid-night)" : "var(--color-cream-3)",
                      } as React.CSSProperties
                    }
                  />
                </div>
                <p className={`text-right font-mono text-[0.625rem] leading-snug ${scoreCls}`}>
                  {r.runs}/{BENCH_TOTAL}
                  <span className="block text-[0.5625rem] text-cream-3">{pct}%</span>
                </p>
              </div>
            </div>
          );
        })}
      </div>
      <p className="mt-5 pt-4 border-t border-nline font-mono text-[0.5625rem] leading-[1.9] tracking-[0.06em] text-cream-2">
        20 web apps · 44 runs per setup · each lab model in its own agent harness · illustrative — the Meridian canon
      </p>
    </div>
  );
}

/* the row marks: Harrier carries the signal square; the others, their own */
function BenchMark({ which, winner }: { which: "harrier" | "anthropic" | "openai" | "gemini"; winner: boolean }) {
  if (which === "harrier") {
    return (
      <span
        aria-hidden="true"
        className={`grid place-items-center w-[20px] h-[20px] rounded-[3px] shrink-0 ${winner ? "bg-acid-night" : "bg-night-3 border border-nline-2"}`}
      >
        <svg width="11" height="11" viewBox="0 0 12 12" fill="none">
          <rect x="1.5" y="1.5" width="3.4" height="3.4" fill={winner ? "var(--color-night)" : "var(--color-cream)"} />
          <rect x="7.1" y="1.5" width="3.4" height="3.4" fill={winner ? "var(--color-night)" : "var(--color-cream)"} opacity=".65" />
          <rect x="1.5" y="7.1" width="3.4" height="3.4" fill={winner ? "var(--color-night)" : "var(--color-cream)"} opacity=".65" />
          <rect x="7.1" y="7.1" width="3.4" height="3.4" fill={winner ? "var(--color-night)" : "var(--color-cream)"} />
        </svg>
      </span>
    );
  }
  const logo = which === "anthropic" ? "anthropic" : which === "openai" ? "openai" : "gemini";
  return (
    <span aria-hidden="true" className="grid place-items-center w-[20px] h-[20px] shrink-0 text-cream-2">
      <Logo name={logo} size={15} />
    </span>
  );
}

export function LabNotes() {
  const rest = WRITING.slice(1, 4);
  /* each card's own technical mark — the reference's research rows carry
      a per-article glyph; ours name the vulnerability class each essay
      dissects (chantier 143) */
  const cards: { slug: string; kick: [string, string]; title: string; date: string; glyph: GlyphName }[] = [
    { slug: rest[0].slug, kick: ["IDOR", "ACCESS CONTROL"], title: "Anatomy of an IDOR.", date: rest[0].date, glyph: "users" },
    { slug: rest[1].slug, kick: ["SSRF", "CLOUD DOORS"], title: "SSRF: the door onto your cloud.", date: rest[1].date, glyph: "key" },
    { slug: rest[2].slug, kick: ["SUPPLY CHAIN", "PACKAGES"], title: "Dependency confusion.", date: rest[2].date, glyph: "git" },
  ];
  return (
    <section className="night bg-night bg-dots-night hairline-b-0 relative overflow-hidden">
      {/* the lab's ambient glow — atmosphere, never decoration */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "radial-gradient(700px 360px at 84% 12%, rgba(241,241,243,.06), transparent 70%), radial-gradient(560px 300px at 10% 88%, rgba(241,241,243,.04), transparent 70%)" }}
      />
      <div className="container-h py-[clamp(4.5rem,9vw,8.5rem)]">
        {/* the header row — the reference's measured grammar: one line,
            two tones, the filled accent button on the right */}
        <Reveal className="flex flex-wrap items-end justify-between gap-6 mb-12">
          <h2 className="display-2 text-cream">
            Notes <span className="text-[#c5c7cd]">from the lab.</span>
          </h2>
          <Link
            href="/blog"
            className="btn btn-notch !bg-[var(--color-acid-night)] !text-[var(--color-night)] !border-transparent hover:!bg-white"
          >
            All writing
          </Link>
        </Reveal>

        {/* the featured card — one frame, the release left, the bench right */}
        <Reveal>
          <div className="panel !bg-night-2 !border-nline relative rounded-[2px] grid lg:grid-cols-[1fr_1.15fr]">
            <div className="p-7 sm:p-9 flex flex-col">
              <p className="mb-5">
                <span className="inline-flex items-center gap-2 border border-nline rounded-[2px] px-2.5 py-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase">
                  <span className="w-[6px] h-[6px] bg-[var(--color-acid-night)] inline-block" aria-hidden="true" />
                  <span className="text-acid-night">HARRIER</span>
                  <span className="text-cream-3">/ MODEL RELEASE · 2026-12</span>
                </span>
              </p>
              <p className="font-display text-[1.75rem] sm:text-[2rem] leading-[1.1]">
                <span className="text-[#c5c7cd]">Introducing</span>
                <br />
                <span className="text-cream">Harch Harrier.</span>
              </p>
              <p className="text-[0.9375rem] muted-2 leading-[1.7] mt-4 max-w-[30rem]">
                The model behind Harch&rsquo;s agents. It finds real vulnerabilities, proves
                each one, and writes the fix.
              </p>
              <Link
                href="/blog"
                className="mt-7 kicker text-cream-2 hover:text-acid-night transition-colors inline-flex items-center gap-2 w-fit"
              >
                Read the model card <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
              <div className="mt-auto pt-6 -mx-7 sm:-mx-9">
                <GlitchStrip />
              </div>
            </div>
            <div className="lg:border-l lg:border-nline p-6 sm:p-7 lg:pl-8 flex flex-col gap-4">
              <ModelBench />
            </div>
          </div>
        </Reveal>

        {/* the three-card row — the reference's table row: chips over the
            hairline, two-line titles, the arrow at the right edge */}
        <div className="mt-6 grid sm:grid-cols-3 border-t border-nline">
          {cards.map((c, i) => (
            <Reveal key={c.slug} delay={i * 90} className={`border-nline ${i > 0 ? "sm:border-l" : ""}`}>
              <Link href={`/blog/${c.slug}`} className="group flex flex-col gap-3 p-5 sm:p-6 h-full hover:bg-[rgba(255,255,255,.03)] transition-colors">
                <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase flex items-center gap-2">
                  <Glyph name={c.glyph} size={13} className="text-acid-night shrink-0" />
                  <span className="text-acid-night">{c.kick[0]}</span>
                  <span className="text-cream-3"> / {c.kick[1]}</span>
                </p>
                <p className="font-display text-[1.125rem] text-cream leading-snug">{c.title}</p>
                <p className="mt-auto flex items-center justify-between gap-3">
                  <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">{c.date}</span>
                  <ArrowRight className="text-cream-3 group-hover:text-acid-night transition-all group-hover:translate-x-1" />
                </p>
              </Link>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}

/* -------------------------------------------------------------- trust -- */

const TRUST = [
  {
    n: "01",
    title: "Read-only by design",
    text: "Cloud accounts connect through a read-only role. Harch maps what it can reach before the first probe goes out — write access is never requested, never implied.",
  },
  {
    n: "02",
    title: "Scope enforced in code",
    text: "Every probe checks the authorized target list before it fires. Kill switches and rate ceilings are part of the run harness, not a policy PDF.",
  },
  {
    n: "03",
    title: "Proof without exfiltration",
    text: "Evidence shows that data is reachable — a record count, a name field — never a copy of the data itself. Secrets found in a run are reported, never stored.",
  },
];

/* the trust objects (chantier 160) — three small square illustrations,
   settled like the reference's: a little 3D, a soft shadow, one living
   detail each. Read-only watches; the scope aims; the proof seals. */
function TrustArt({ which }: { which: 0 | 1 | 2 }) {
  return (
    <div className="relative border border-hairline-2 bg-paper overflow-hidden">
      <div className="aspect-square w-full relative">
        {/* the dotted iso-paper ground — fills the square, baseline where the objects sit */}
        <svg viewBox="0 0 240 240" className="absolute inset-0 w-full h-full" aria-hidden="true">
          <defs>
            <pattern id={`trustgrid-${which}`} width="16" height="16" patternUnits="userSpaceOnUse">
              <circle cx="8" cy="8" r="0.9" fill="var(--color-ink-3)" opacity="0.32" />
            </pattern>
          </defs>
          <rect x="12" y="12" width="216" height="216" fill={`url(#trustgrid-${which})`} opacity="0.5" />
          <line x1="24" y1="152" x2="216" y2="152" stroke="var(--color-ink-3)" strokeWidth="1" opacity="0.5" />
        </svg>

        {which === 0 && (
          /* READ-ONLY — the cube, watched: the eye above, the one-way arrow */
          <svg viewBox="0 -30 240 240" className="absolute inset-0 w-full h-full" role="img" aria-label="A cube under a watching eye — read, never written">
            <ellipse cx="120" cy="152" rx="52" ry="10" fill="var(--color-ink)" opacity="0.16" />
            <polygon points="120,84 156,102 120,120 84,102" fill="#d9d9de" />
            <polygon points="84,102 120,120 120,152 84,134" fill="#bdbdc4" />
            <polygon points="120,120 156,102 156,134 120,152" fill="#787882" />
            <polygon points="120,84 156,102 120,120 84,102" fill="none" stroke="var(--color-ink)" strokeWidth="1.6" opacity=".55" />
            <polygon points="84,102 120,120 120,152 84,134" fill="none" stroke="var(--color-ink)" strokeWidth="1.6" opacity=".55" />
            <polygon points="120,120 156,102 156,134 120,152" fill="none" stroke="var(--color-ink)" strokeWidth="1.6" opacity=".55" />
            {/* the eye — it reads, it never writes */}
            <path d="M 96 52 Q 120 34 144 52 Q 120 70 96 52 Z" fill="var(--color-paper)" stroke="var(--color-ink)" strokeWidth="1.8" />
            <circle cx="120" cy="52" r="7" fill="var(--color-ink)" className="h-blink" />
            <circle cx="122.5" cy="49.5" r="2" fill="var(--color-paper)" />
            <line x1="120" y1="62" x2="120" y2="78" stroke="var(--color-ink-2)" strokeWidth="1.2" strokeDasharray="2 3" opacity=".7" />
            {/* the one-way arrow — in, never out */}
            <line x1="84" y1="166" x2="168" y2="166" stroke="var(--color-ink-3)" strokeWidth="1.4" />
            <path d="M 160 161 l 10 5 l -10 5" fill="none" stroke="var(--color-ink-3)" strokeWidth="1.4" />
            <text x="176" y="170" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1">READ</text>
          </svg>
        )}

        {which === 1 && (
          /* SCOPE — the written boundary, the target inside it */
          <svg viewBox="0 -30 240 240" className="absolute inset-0 w-full h-full" role="img" aria-label="A dashed boundary with the target inside — scope in writing">
            <rect x="52" y="36" width="136" height="108" fill="none" stroke="var(--color-ink-2)" strokeWidth="1.6" strokeDasharray="6 6" />
            {[["", 58, 30], ["", 182, 30], ["", 58, 150], ["", 182, 150]].map(([, x, y], i) => (
              <path key={i} d={`M${(x as number) - 5} ${y} h10 M${x} ${(y as number) - 5} v10`} stroke="var(--color-ink)" strokeWidth="1.1" />
            ))}
            <circle cx="120" cy="90" r="26" fill="none" stroke="var(--color-ink-2)" strokeWidth="1.3" />
            <circle cx="120" cy="90" r="11" fill="none" stroke="var(--color-ink-3)" strokeWidth="1.1" />
            <line x1="120" y1="56" x2="120" y2="124" stroke="var(--color-ink-2)" strokeWidth="1.1" />
            <line x1="86" y1="90" x2="154" y2="90" stroke="var(--color-ink-2)" strokeWidth="1.1" />
            <circle cx="120" cy="90" r="3.5" fill="var(--color-ink)" />
            <circle cx="120" cy="90" r="26" fill="none" stroke="var(--color-ink-3)" strokeWidth="1" className="h-ping" />
            {/* the orbiting assets — watched, outside the line */}
            {[[196, 58, 5], [206, 122, 4], [40, 130, 4.5]].map(([cx, cy, r], i) => (
              <circle key={i} cx={cx as number} cy={cy as number} r={r as number} fill="none" stroke="var(--color-ink-3)" strokeWidth="1.1" />
            ))}
            <text x="52" y="170" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1.4">SCOPE — IN WRITING</text>
          </svg>
        )}

        {which === 2 && (
          /* PROOF — the seal, the check, the glint: reach shown, never copied */
          <svg viewBox="0 -30 240 240" className="absolute inset-0 w-full h-full" role="img" aria-label="A seal with a check, swept by a glint — proof without exfiltration">
            {/* the seal's shadow — a little weight, like the cube's
                (chantier 187 E: cy 148→152, the shared ground line) */}
            <ellipse cx="120" cy="152" rx="40" ry="8" fill="var(--color-ink)" opacity="0.14" />
            <circle cx="120" cy="86" r="42" fill="var(--color-paper)" stroke="var(--color-ink)" strokeWidth="1.8" />
            <circle cx="120" cy="86" r="34" fill="none" stroke="var(--color-acid-2)" strokeWidth="1" strokeDasharray="2 2" className="draw-line" style={{ "--len": 214 } as React.CSSProperties} />
            <path d="M 104 86 l 11 11 l 22 -22" fill="none" stroke="var(--color-ink)" strokeWidth="3" strokeLinecap="round" className="draw-line" style={{ "--len": 48, transitionDelay: "400ms" } as React.CSSProperties} />
            {/* the digest — the evidence’s fingerprint, never the data */}
            {[104, 118, 132].map((x, i) => (
              <line key={x} x1={x} y1={132} x2={x + (i === 1 ? 14 : 10)} y2={132} stroke="var(--color-ink-3)" strokeWidth="1.6" opacity=".7" />
            ))}
            <text x="120" y="170" textAnchor="middle" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1.4">PROOF, NOT PROMISES · SHA-256</text>
            <clipPath id="trust-seal-clip">
              <circle cx="120" cy="86" r="42" />
            </clipPath>
            <g clipPath="url(#trust-seal-clip)">
              <rect x="60" y="44" width="26" height="84" fill="var(--color-acid)" opacity=".45" className="h-glint" />
            </g>
          </svg>
        )}
      </div>
    </div>
  );
}

export function TrustBar() {
  return (
    <section className="bg-paper-2 hairline-b">
      <div className="container-h py-section">
        <Reveal className="max-w-3xl mb-14">
          <p className="kicker mb-5">Security that holds itself to the same bar</p>
          <h2 className="display-2">
            An offensive tool must be
            <br />
            <span className="muted">a defensible guest.</span>
          </h2>
        </Reveal>
        {/* the three objects — one per clause, settled like the reference's.
            Chantier 187 (B/E): each card gains the house .lift grammar
            (1px rise + shadow on hover-capable pointers) and the three
            frames' baselines are harmonized — labels at y=170, ground
            shadows at cy=152 on every object (the 180 measured ~80%
            margin parity; the last 20 was these two baselines). */}
        <div className="grid md:grid-cols-3 gap-6">
          {TRUST.map((t, i) => (
            <Reveal key={t.n} delay={i * 90}>
              <div className="lift flex flex-col gap-5">
                <TrustArt which={i as 0 | 1 | 2} />
                <div>
                  <p className="font-mono text-[0.75rem] text-ink-3 mb-2">{t.n}</p>
                  <p className="font-display text-[1.125rem] text-ink mb-2">{t.title}</p>
                  <p className="text-small muted-2 leading-relaxed">{t.text}</p>
                </div>
              </div>
            </Reveal>
          ))}
        </div>
        <Reveal delay={220} className="mt-12 hairline-t pt-8 flex flex-wrap items-center justify-between gap-4">
          <p className="font-mono text-[0.75rem] text-ink-2 max-w-xl leading-relaxed">
            Certifications: <span className="text-ink">none yet.</span> SOC 2 and friends will be
            earned, and announced here the day they hold — not before.
          </p>
          <Link href="/security" className="kicker kicker-acid hover:underline underline-offset-4">
            What Harch touches, stores, and never does →
          </Link>
        </Reveal>
      </div>
    </section>
  );
}

/* ---------------------------------------------------------------- faq -- */

const FAQ = [
  {
    q: "Is Harch a vulnerability scanner?",
    a: "No. A scanner compares what it sees against a library of known signatures and hands you a list of maybes. Harch's agents behave like an attacker: they walk your application, chain findings into paths, and every finding ships with the requests that prove it. What doesn't reproduce is dropped, not reported.",
  },
  {
    q: "What actually exists today?",
    a: "The attack engine and the proof format are in active development, and the first pilot cohort opens in early 2027. This site describes the platform we are building and the standard it will be held to — the platform status page tracks what exists, what's next, and what's planned.",
  },
  {
    q: "How do you stay inside scope?",
    a: "Scope is enforced in code, not policy: every probe checks the authorized target list before it fires, runs carry rate ceilings and kill switches, and cloud connections are read-only by construction. Authorization is documented in writing before the first run.",
  },
  {
    q: "Will this replace our pentest vendor?",
    a: "It complements them. Continuous offensive testing catches what changes between human engagements — but compliance-mandated assessments still need accredited humans, and we will happily hand them a cleaner estate to test. Our field guide on evaluating AI pentesting vendors asks these questions of us too.",
  },
  {
    q: "What does it cost?",
    a: "The pilot program is scoped directly with the founder — there is no self-serve pricing yet, and we will not pretend otherwise. Pilot terms are simple: your feedback, our attention, and no lock-in.",
  },
  {
    q: "Who is behind Harch?",
    a: "Harch Security is operated by HarchCorp and founded by Amine Harchelkorane. The company is new, global from day one, and this website — like our standards — is open source.",
  },
];

export function Faq() {
  const faqJsonLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
  return (
    <section className="bg-paper hairline-b">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(faqJsonLd) }}
      />
      <div className="container-h py-section">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <div className="lg:sticky lg:top-28 lg:self-start">
              <p className="kicker mb-5">Questions, answered</p>
              <h2 className="display-2">
                Ask us anything.
                <br />
                <span className="muted">We prefer it.</span>
              </h2>
              <p className="mt-5 text-small muted-2 max-w-sm">
                The skeptical questions are the useful ones — half of this site exists because we
                asked them of ourselves first.
              </p>
            </div>
          </Reveal>
          <Reveal delay={120}>
            <div className="hairline-t">
              {FAQ.map((f, i) => (
                <details key={i} className="hairline-b group">
                  <summary className="flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink list-none">
                    {f.q}
                    <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0 mt-1" aria-hidden="true">
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-6 text-small muted-2 leading-relaxed max-w-2xl">{f.a}</p>
                </details>
              ))}
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* ----------------------------------------------------------- final cta -- */

/* Chantier 137 — the CTA strip at the reference's measured proportions:
   464px tall, the pixel-staircase edge rising out of the night ground,
   edge rails, one notched accent button, one line of sub. No kicker, no
   disclaimer wall — the reference's economy. */

/* the band's ground — the strip pops against the dark page the way the
   reference's saturated blue strip pops against its night ground: the
   graphite translation is the cream band with ink type, the pixel
   staircase rising out of the night gap above it. */
function BandGround() {
  return (
    <span aria-hidden="true" className="absolute inset-0 overflow-hidden block">
      <span
        className="absolute inset-0 block"
        style={{
          backgroundImage:
            "linear-gradient(to right, rgba(16,16,20,.05) 1px, transparent 1px), linear-gradient(to bottom, rgba(16,16,20,.05) 1px, transparent 1px)",
          backgroundSize: "56px 56px",
        }}
      />
    </span>
  );
}

export function FinalCta() {
  return (
    <section className="relative z-[1] bg-[var(--color-cream)] text-ink shadow-[0_-40px_80px_-52px_rgba(0,0,0,0.35)]">
      {/* the top edge is the page's PixelBand seam (chantier 139: the
          two-row brick dither lives in page.tsx, above this section) */}
      {/* chantier 142 (B1-09): the closing gesture carries the site's
          deepest shadow register — the band lifts off the night seam
          above it (the reference spends its biggest 80px shadow here) */}
      {/* the edge rails — the reference's vertical hairlines at the margins */}
      <span aria-hidden="true" className="pointer-events-none absolute inset-y-0 left-5 w-px bg-[rgba(16,16,20,.2)]" />
      <span aria-hidden="true" className="pointer-events-none absolute inset-y-0 right-5 w-px bg-[rgba(16,16,20,.2)]" />
      <BandGround />
      <div className="container-h relative py-[clamp(5.25rem,6.4vw,6.25rem)] text-center">
        {/* chantier 188 — the closing gesture re-enters the choreography:
           a soft gated arrival (html.js + reduced-motion safe) and the
           button carries the house's magnetic pull. chantier 139: the
           band's measured height is 464px at 1440 — the reference's own
           proportion for its one loud strip. */}
        <Reveal>
          <h2 className="display-2 max-w-4xl mx-auto !text-[clamp(1.9rem,4.2vw,3rem)]">
            Could an agent break into your app?
            <br />
            <span className="text-ink-3">Be among the first to know.</span>
          </h2>
        </Reveal>
        <Reveal delay={120}>
          <p className="mt-5 text-[1.125rem] text-ink-2 max-w-[42rem] mx-auto">
            Tell us about your application — we&apos;ll show you what an attacker could reach.
          </p>
        </Reveal>
        <Reveal className="mt-9 flex flex-wrap justify-center gap-4" delay={180}>
          <Magnetic strength={0.22} range={10}>
            <Btn href="/demo" dots className="btn-notch">
              Request access
            </Btn>
          </Magnetic>
        </Reveal>
        <p className="mt-7 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">
          Read-only access · scope in writing · no invented numbers
        </p>
      </div>
    </section>
  );
}
