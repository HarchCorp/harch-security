import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { TheBench } from "@/components/home/bench";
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
            <Link href="/status" className="kicker kicker-acid hover:underline underline-offset-4">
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

/* Chantier 137 — the research band rebuilt to the reference's own table
   grammar (measured live): one featured card carrying the essay on the
   left and the data panel on the right behind a divider, then the
   three-card row of chips over a hairline. The ledger is the honest
   translation of the reference's bench table — the Meridian canon in
   barcode rows, severity as the bar, the came-back finding as the
   highlighted winner. Nothing is a comparative claim. */

/* chantier 142 (B3-05, §10): the ledger follows the engagement canon —
   F-001 (IDOR, 8.2) and F-002 (exports bucket, 9.1) are the 02 OPEN
   findings the console carries; F-003…005 are among the 12 closed in the
   last 30 days. No surface may disagree with the console. */
const LEDGER = [
  { id: "F-001", name: "IDOR on orders", sub: "checkout-web", sev: 82, score: "8.2", state: "came back · d68", winner: true },
  { id: "F-002", name: "Exports bucket", sub: "cloud · data platform", sev: 91, score: "9.1", state: "open · d34", winner: false },
  { id: "F-003", name: "Invoice download", sub: "billing", sev: 74, score: "7.4", state: "fixed · PR #491", winner: false },
  { id: "F-004", name: "Sign-in rate limit", sub: "identity", sev: 65, score: "6.5", state: "fixed · d12", winner: false },
  { id: "F-005", name: "Verbose errors", sub: "checkout-web", sev: 31, score: "3.1", state: "fixed · d9", winner: false },
];

/* the crosshair corner marks on the ledger panel — the reference's
   "+" registration ticks at the four corners of its bench frame */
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
   static glitch noise, deterministic, grayscale */
function GlitchStrip() {
  const dots: { x: number; y: number; s: number; o: number }[] = [];
  let seed = 7;
  const rnd = () => {
    seed = (seed * 48271) % 2147483647;
    return seed / 2147483647;
  };
  for (let i = 0; i < 46; i++) {
    dots.push({ x: Math.round(rnd() * 92), y: Math.round(rnd() * 8), s: 2 + Math.round(rnd() * 2), o: 0.1 + rnd() * 0.22 });
  }
  return (
    <div aria-hidden="true" className="relative h-[12px] w-full max-w-[240px]">
      {dots.map((d, i) => (
        <span
          key={i}
          className="absolute bg-[#f1f1f3]"
          style={{ left: `${d.x}%`, top: `${d.y}px`, width: `${d.s}px`, height: `${d.s}px`, opacity: d.o }}
        />
      ))}
    </div>
  );
}

function TheLedger() {
  return (
    <div className="relative !bg-night !border-nline rounded-[2px] p-6 sm:p-7">
      <CrossMarks />
      <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 mb-5">
        <p className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-acid-night">
          The engagement ledger
        </p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
          findings that survived the bar, of 214 endpoints walked
        </p>
      </div>
      <div className="flex flex-col">
        {LEDGER.map((r, i) => {
          const rowCls = `py-[9px] border-t border-nline ${
            r.winner ? "bg-[rgba(255,255,255,.05)] -mx-2.5 px-2.5 border-l-2" : ""
          }`;
          const rowStyle = r.winner ? { borderLeftColor: "var(--color-acid-night)" } : undefined;
          const nameCls = `font-mono text-[0.6875rem] tracking-[0.05em] ${r.winner ? "text-acid-night" : "text-cream-2"}`;
          const scoreCls = `font-mono text-[0.6875rem] ${r.winner ? "text-acid-night" : "text-cream-2"}`;
          const bar = (w: string) => (
            <div className="h-[7px] bg-night-3 border border-nline overflow-hidden rounded-[1px]">
              <div
                className="segbar segfill-segments h-full"
                style={
                  {
                    "--w": `${r.sev}%`,
                    transitionDelay: `${i * 130}ms`,
                    color: r.winner ? "var(--color-acid-night)" : "var(--color-cream-3)",
                  } as React.CSSProperties
                }
              />
            </div>
          );
          return (
            <div key={r.id}>
              {/* mobile — the row stacks: name + score, sub, the full-width bar */}
              <div className="sm:hidden" style={rowStyle}>
                <div className={rowCls}>
                  <p className="flex items-baseline justify-between gap-3 mb-1">
                    <span className={`min-w-0 truncate ${nameCls}`}>
                      {r.id} · {r.name}
                    </span>
                    <span className={`shrink-0 ${scoreCls}`}>{r.score}</span>
                  </p>
                  <p className="font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 mb-1.5">{r.sub}</p>
                  {bar("full")}
                </div>
              </div>
              {/* sm+ — the reference's table row: name+sub | barcode bar | score | state */}
              <div
                className={`hidden lg:grid grid-cols-[1fr_84px_44px_108px] items-center gap-3 ${rowCls}`}
                style={rowStyle}
              >
                <p className="min-w-0 leading-tight">
                  <span className={`block ${nameCls}`}>
                    {r.id} · {r.name}
                  </span>
                  <span className="block font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 mt-0.5">{r.sub}</span>
                </p>
                {bar("84")}
                <p className={`text-right ${scoreCls}`}>{r.score}</p>
                <p className="text-right font-mono text-[0.5625rem] uppercase tracking-[0.04em] text-cream-3">{r.state}</p>
              </div>
              {/* md — the three-column variant without the state column */}
              <div
                className={`hidden sm:grid lg:hidden grid-cols-[1fr_96px_52px] items-center gap-3 sm:gap-4 ${rowCls}`}
                style={rowStyle}
              >
                <p className="min-w-0 leading-tight">
                  <span className={`block ${nameCls}`}>
                    {r.id} · {r.name}
                  </span>
                  <span className="block font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 mt-0.5">{r.sub}</span>
                </p>
                {bar("96")}
                <p className={`text-right ${scoreCls}`}>{r.score}</p>
              </div>
            </div>
          );
        })}
      </div>
      <p className="mt-5 pt-4 border-t border-nline font-mono text-[0.5625rem] leading-[1.9] tracking-[0.06em] text-cream-3">
        Meridian is a fictional target · the engagement, reconstructed · severity bars are
        illustrative, the honesty lives in the format
      </p>
    </div>
  );
}

export function LabNotes() {
  const featured = WRITING[0];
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
            href="/writing"
            className="btn btn-notch !bg-[var(--color-acid-night)] !text-[var(--color-night)] !border-transparent hover:!bg-white"
          >
            All writing
          </Link>
        </Reveal>

        {/* the featured card — one frame, the essay left, the ledger right */}
        <Reveal>
          <div className="panel !bg-night-2 !border-nline relative rounded-[2px] grid lg:grid-cols-[1fr_1.15fr]">
            <div className="p-7 sm:p-9 flex flex-col">
              <p className="mb-5">
                <span className="inline-flex items-center gap-2 border border-nline rounded-[2px] px-2.5 py-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase">
                  <span className="w-[6px] h-[6px] bg-[var(--color-acid-night)] inline-block" aria-hidden="true" />
                  <span className="text-acid-night">ESSAY</span>
                  <span className="text-cream-3">/ THE PIVOT · 2026-12-22</span>
                </span>
              </p>
              <p className="font-display text-[1.75rem] sm:text-[2rem] leading-[1.1]">
                <span className="text-[#c5c7cd]">The offensive</span>
                <br />
                <span className="text-cream">turn.</span>
              </p>
              <p className="text-[0.9375rem] muted-2 leading-[1.7] mt-4 max-w-[30rem]">
                Why Harch is becoming an autonomous offensive security company — and why we
                would rather prove things than promise them.
              </p>
              <Link
                href={`/writing/${featured.slug}`}
                className="mt-7 kicker text-cream-2 hover:text-acid-night transition-colors inline-flex items-center gap-2 w-fit"
              >
                Read the letter <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
              <div className="mt-auto pt-6">
                <GlitchStrip />
              </div>
            </div>
            <div className="lg:border-l lg:border-nline p-6 sm:p-7 lg:pl-8 flex flex-col gap-4">
              <TheLedger />
              {/* the bench — the lab's second instrument, stacked under the
                  ledger: what the findings passed, not just where they stand
                  (chantier 143 — the reference's bench grammar, honest) */}
              <TheBench />
            </div>
          </div>
        </Reveal>

        {/* the three-card row — the reference's table row: chips over the
            hairline, two-line titles, the arrow at the right edge */}
        <div className="mt-6 grid sm:grid-cols-3 border-t border-nline">
          {cards.map((c, i) => (
            <Reveal key={c.slug} delay={i * 90} className={`border-nline ${i > 0 ? "sm:border-l" : ""}`}>
              <Link href={`/writing/${c.slug}`} className="group flex flex-col gap-3 p-5 sm:p-6 h-full hover:bg-[rgba(255,255,255,.03)] transition-colors">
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

/* the trust scene — line-art objects that draw themselves in, with a glint
   sweep across the proof seal. Ink on paper, mono labels. */
function TrustScene() {
  return (
    <svg
      viewBox="0 0 340 300"
      className="w-full h-auto"
      role="img"
      aria-label="A scope sheet with checked lines, a read-only key, and a proof seal swept by a glint"
    >
      {/* scope sheet */}
      <g>
        <rect x="26" y="40" width="130" height="170" rx="3" fill="var(--color-paper)" stroke="var(--color-ink-2)" strokeWidth="1.2" className="h-shake-target" />
        <text x="38" y="62" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1.5">SCOPE — IN WRITING</text>
        {[84, 106, 128, 150, 172].map((y, i) => (
          <g key={y}>
            <path
              d={`M 38 ${y - 4} l 4 4 l 7 -8`}
              fill="none"
              stroke="var(--color-acid-2)"
              strokeWidth="1.6"
              className="draw-line"
              style={{ "--len": 20, transitionDelay: `${400 + i * 160}ms` } as React.CSSProperties}
            />
            <line x1="56" y1={y} x2="140" y2={y} stroke="var(--color-hairline-2)" strokeWidth="1.4" className="draw-line" style={{ "--len": 90, transitionDelay: `${480 + i * 160}ms` } as React.CSSProperties} />
          </g>
        ))}
        {/* the glint sweep host sits on the sheet */}
        <rect x="26" y="40" width="130" height="170" rx="3" fill="none" />
      </g>

      {/* read-only key */}
      <g>
        <circle cx="236" cy="96" r="22" fill="var(--color-paper)" stroke="var(--color-ink-2)" strokeWidth="1.2" />
        <circle cx="236" cy="96" r="9" fill="none" stroke="var(--color-ink-2)" strokeWidth="1.4" className="draw-line" style={{ "--len": 60 } as React.CSSProperties} />
        <line x1="252" y1="112" x2="306" y2="166" stroke="var(--color-ink-2)" strokeWidth="3" strokeLinecap="round" />
        <line x1="292" y1="152" x2="300" y2="160" stroke="var(--color-ink-2)" strokeWidth="3" strokeLinecap="round" />
        <line x1="302" y1="162" x2="310" y2="170" stroke="var(--color-ink-2)" strokeWidth="3" strokeLinecap="round" />
        <text x="236" y="62" textAnchor="middle" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1.5">READ-ONLY</text>
      </g>

      {/* proof seal */}
      <g>
        <circle cx="180" cy="212" r="34" fill="var(--color-paper)" stroke="var(--color-ink)" strokeWidth="1.6" />
        <circle cx="180" cy="212" r="28" fill="none" stroke="var(--color-acid-2)" strokeWidth="1" strokeDasharray="2 2" className="draw-line" style={{ "--len": 180, transitionDelay: "200ms" } as React.CSSProperties} />
        <path d="M 168 212 l 8 8 l 16 -16" fill="none" stroke="var(--color-ink)" strokeWidth="2.4" strokeLinecap="round" className="draw-line" style={{ "--len": 40, transitionDelay: "600ms" } as React.CSSProperties} />
        <text x="180" y="266" textAnchor="middle" fontSize="9" fill="var(--color-ink-3)" fontFamily="var(--font-mono)" letterSpacing="1.5">PROOF, NOT PROMISES</text>
        {/* glint */}
        <clipPath id="seal-clip">
          <circle cx="180" cy="212" r="34" />
        </clipPath>
        <g clipPath="url(#seal-clip)">
          <rect x="-40" y="176" width="26" height="72" fill="var(--color-acid)" opacity=".5" className="h-glint" />
        </g>
      </g>
    </svg>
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
        <div className="grid md:grid-cols-[1.1fr_1fr] gap-12 items-start">
          <div className="grid gap-10">
            {TRUST.map((t, i) => (
              <Reveal key={t.n} delay={i * 90}>
                <p className="font-mono text-[0.75rem] text-ink-3 mb-3">{t.n}</p>
                <p className="font-display text-[1.0625rem] text-ink mb-2">{t.title}</p>
                <p className="text-small muted-2 leading-relaxed">{t.text}</p>
              </Reveal>
            ))}
          </div>
          <Reveal delay={140}>
            <div className="panel relative p-6 sm:p-8 overflow-hidden">
              <Corners color="var(--color-acid-2)" />
              <TrustScene />
              <p className="mt-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3 text-center">
                Scope in writing · read-only access · evidence that proves reach, never copies data
              </p>
            </div>
          </Reveal>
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
        {/* No Reveal — the final CTA renders unconditionally (chantier 126).
           chantier 139: the band's measured height is 464px at 1440 — the
           reference's own proportion for its one loud strip. */}
        <h2 className="display-2 max-w-4xl mx-auto !text-[clamp(1.9rem,4.2vw,3rem)]">
          Could an agent break into your app?
          <br />
          <span className="text-ink-3">Be among the first to know.</span>
        </h2>
        <p className="mt-5 text-[1.125rem] text-ink-2 max-w-[42rem] mx-auto">
          Tell us about your application — we&apos;ll show you what an attacker could reach.
        </p>
        <div className="mt-9 flex flex-wrap justify-center gap-4">
          <Btn href="/contact" dots className="btn-notch">
            Request access
          </Btn>
        </div>
        <p className="mt-7 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">
          Read-only access · scope in writing · no invented numbers
        </p>
      </div>
    </section>
  );
}
