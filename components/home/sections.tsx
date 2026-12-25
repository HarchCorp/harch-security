import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { WRITING } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

/* ------------------------------------------------------------- status -- */

const STATUS_COLS = [
  {
    chip: "In the lab today",
    tone: "ok" as const,
    items: [
      ["Attack engine", "recon → walk → chain → prove, against live web apps and APIs"],
      ["Proof format", "replayable evidence: requests, impact, origin line, fix, retest"],
      ["Scope enforcement", "authorized targets enforced in code, kill switch on every run"],
    ],
  },
  {
    chip: "Next — cohort 01",
    tone: "high" as const,
    items: [
      ["Pilot deployments", "continuous runs with the first cohort, early 2027"],
      ["Change triggers", "runs on deploy and merge, not on a calendar"],
      ["Findings dashboard", "one queue: findings, proofs, retests, history"],
    ],
  },
  {
    chip: "Planned",
    tone: "neutral" as const,
    items: [
      ["Cloud attack-path graph", "AWS, Azure, GCP — exposure joined into ranked routes"],
      ["Merge gate", "offensive review that holds the pull request"],
      ["Agent integrations", "findings delivered to editors and coding agents"],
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
                  {col.items.map(([k, v]) => (
                    <li key={k}>
                      <p className="font-display text-[0.9375rem] text-ink">{k}</p>
                      <p className="text-[0.8125rem] muted-2 leading-relaxed mt-1">{v}</p>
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

/* tiny terminal covers for the compact cards — two typed lines each */
function MiniTermCover({ lines, label }: { lines: [string, string]; label: string }) {
  return (
    <div className="night rounded-[3px] border border-nline bg-night overflow-hidden mb-4">
      <div className="flex items-center justify-between px-3 py-1.5 border-b border-nline">
        <span className="flex gap-1.5" aria-hidden="true">
          <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
          <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
          <i className="w-1.5 h-1.5 rounded-full bg-acid-night/70" />
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-2">{label}</span>
      </div>
      <div className="px-3 py-2.5 font-mono text-[0.5625rem] leading-[2]">
        <p className="h-type-loop text-acid-night" style={{ "--d": "200ms", "--tdur": "0.8s" } as React.CSSProperties}>
          ▸ {lines[0]}
        </p>
        <p className="h-type-loop text-cream-2" style={{ "--d": "640ms", "--tdur": "0.8s" } as React.CSSProperties}>
          {"  "}{lines[1]}
        </p>
      </div>
    </div>
  );
}

/* the honest bar — a diagram of the standard, not a scoreboard */
const FUNNEL = [
  { label: "Candidates the agents observe", w: "100%", tone: "text-cream-3", note: "every odd behavior, every open door candidate" },
  { label: "Replayed from a clean session", w: "56%", tone: "text-cream-2", note: "no finding rides on a hunch or a stale session" },
  { label: "Reproduced with a proof of concept", w: "22%", tone: "text-acid-night", note: "the exact requests, recorded" },
  { label: "Reported to you", w: "18%", tone: "text-acid-night", note: "the rest is dropped — not padded into your queue" },
];

function TheBar() {
  return (
    <div className="panel !bg-night-2 !border-nline relative rounded-[4px] p-6 sm:p-7">
      <Corners />
      <p className="kicker kicker-acid mb-1">The bar — what a candidate must survive</p>
      <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mb-6">
        Diagram of the standard, not a scoreboard
      </p>
      <div className="flex flex-col gap-5">
        {FUNNEL.map((f, i) => (
          <div key={f.label}>
            <p className="flex flex-wrap items-baseline justify-between gap-x-4 mb-2">
              <span className={`font-mono text-[0.6875rem] ${i === FUNNEL.length - 1 ? "text-acid-night" : "text-cream-2"}`}>
                {String(i + 1).padStart(2, "0")} · {f.label}
              </span>
              <span className="font-mono text-[0.5625rem] text-cream-3">{f.note}</span>
            </p>
            <div className="h-[10px] rounded-[2px] bg-night-3 border border-nline overflow-hidden">
              <div
                className={`segbar segfill-segments h-full ${f.tone}`}
                style={{ "--w": f.w, transitionDelay: `${i * 140}ms`, color: i >= 2 ? "var(--color-acid-night)" : "var(--color-cream-3)" } as React.CSSProperties}
              />
            </div>
          </div>
        ))}
      </div>
      <p className="mt-6 pt-5 border-t border-nline font-mono text-[0.625rem] leading-[1.9] text-cream-3">
        No comparative benchmarks until we can defend them in public. When we publish numbers,
        they will carry the method, the harness and the failures — the way our field guides ask
        of every vendor, us included.
      </p>
    </div>
  );
}

export function LabNotes() {
  const featured = WRITING[0];
  const rest = WRITING.slice(1, 4);
  const covers: [string, string, string][] = [
    ["pkg install looks almost right", "one letter off — the script still runs", "supply chain"],
    ["the metadata endpoint answered", "from your public app, not from your cloud", "ssrf"],
    ["same object, two sessions", "the check that should have been there", "idor"],
  ];
  return (
    <section className="night bg-night hairline-b-0">
      <div className="container-h py-section">
        <Reveal className="flex flex-wrap items-end justify-between gap-6 mb-12">
          <div className="max-w-2xl">
            <p className="kicker kicker-acid mb-5">Notes from the lab</p>
            <h2 className="display-2 text-cream">
              Essays on the offense
              <br />
              <span className="text-cream-2">we are encoding.</span>
            </h2>
          </div>
          <Link href="/writing" className="btn btn-ghost">All writing</Link>
        </Reveal>

        <div className="grid lg:grid-cols-[1.35fr_1fr] gap-5">
          {/* featured: the letter */}
          <Reveal>
            <Link
              href={`/writing/${featured.slug}`}
              className="group panel !bg-night-2 !border-nline relative p-7 sm:p-9 flex flex-col h-full hover:!border-nline-2 transition-colors"
            >
              <Corners color="var(--color-acid-night)" />
              <p className="kicker kicker-acid mb-4">{featured.category} · {featured.date}</p>
              <p className="font-display text-[1.5rem] sm:text-[1.75rem] text-cream leading-tight max-w-lg">
                <span className="h-underline">{featured.title}</span>
              </p>
              <p className="text-body muted-2 mt-4 max-w-xl">{featured.dek}</p>
              <ul className="mt-8 border-t border-nline pt-6 font-mono text-[0.75rem] text-cream-2 leading-[2]">
                {featured.keyPoints.slice(0, 5).map((kp) => (
                  <li key={kp} className="flex gap-3"><span className="text-acid-night">·</span> {kp}</li>
                ))}
              </ul>
              <p className="mt-auto pt-8 kicker text-cream-2 group-hover:text-acid-night transition-colors flex items-center gap-2">
                Read the letter <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </p>
            </Link>
          </Reveal>

          <div className="flex flex-col gap-5">
            {/* the honest bar */}
            <Reveal delay={80}>
              <TheBar />
            </Reveal>

            {/* compact research cards with terminal covers */}
            {rest.map((a, i) => (
              <Reveal key={a.slug} delay={120 * (i + 1)}>
                <Link
                  href={`/writing/${a.slug}`}
                  className="group panel !bg-night-2 !border-nline p-5 sm:p-6 hover:!border-nline-2 transition-colors"
                >
                  <MiniTermCover lines={[covers[i][0], covers[i][1]]} label={covers[i][2]} />
                  <span className="flex items-start justify-between gap-4">
                    <span>
                      <span className="kicker block mb-2.5">{a.category} · {a.date}</span>
                      <span className="font-display text-[1.0625rem] text-cream leading-snug block">
                        {a.title}
                      </span>
                    </span>
                    <ArrowRight className="mt-1 shrink-0 text-cream-3 group-hover:text-acid-night transition-all group-hover:translate-x-1" />
                  </span>
                </Link>
              </Reveal>
            ))}
          </div>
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

export function FinalCta() {
  return (
    <section className="bg-acid text-ink relative overflow-hidden">
      <div
        aria-hidden="true"
        className="absolute inset-0 opacity-100"
        style={{
          backgroundImage:
            "linear-gradient(to right, rgba(26,24,21,.09) 1px, transparent 1px), linear-gradient(to bottom, rgba(26,24,21,.09) 1px, transparent 1px)",
          backgroundSize: "56px 56px",
        }}
      />
      <div className="container-h relative py-section text-center">
        {/* No Reveal — the final CTA renders unconditionally (chantier 126). */}
        <p className="kicker mb-6">Pilot cohort 01 — early 2027</p>
        <h2 className="display-2 max-w-5xl mx-auto !text-[clamp(1.9rem,3.5vw,3rem)]">
          Could an agent break into your app?
          <br />
          <span className="text-ink-2">Be among the first to know.</span>
        </h2>
        <p className="mt-6 text-[1.125rem] text-ink-2 max-w-xl mx-auto">
          Tell us about your application. If you&apos;re a fit for the first cohort, we&apos;ll
          show you what an attacker could reach — before anyone else tries.
        </p>
        <div className="mt-10 flex flex-wrap justify-center gap-4">
          <Btn href="/contact" variant="inverse" dots>Request access</Btn>
          <a
            href={`mailto:${SITE.email}`}
            className="btn"
            style={{ background: "transparent", border: "1.5px solid rgba(26,24,21,.55)", color: "#1a1815", fontWeight: 500 }}
          >
            or email the founder
          </a>
        </div>
        <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink">
          Read-only access · scope in writing · no lock-in · no invented numbers
        </p>
      </div>
    </section>
  );
}
