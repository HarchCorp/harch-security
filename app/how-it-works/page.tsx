import type { Metadata } from "next";
import Link from "next/link";
import { SectionHead, CrossLinker, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Chip } from "@/components/ui";
import { Journey, type Station } from "@/components/how-it-works/journey";
import { PhotoFrame } from "@/components/fx/photo";
import { ReconScene, VerifyScene, MergeScene, OrbitScene } from "@/components/fx/atlas-scenes";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { CopyChip } from "@/components/fx/copy";
import { Accordion } from "@/components/fx/accordion";

/* ============================================================================
   /how-it-works — the run as a sticky scroll journey: connect, map, prove,
   fix, retest. Chantier 184 — every station rides the Atlas grammar now: the
   run on a real photograph, the map on the drawn radar, the proof and the
   merge gate as line-art scenes, the retest as a proof list on atlas cards.
   The sticky rail + steps structure is untouched. Every simulated surface is
   illustrative; Meridian is a fictional target. The claims stay honest:
   pre-pilot, in active development.
   ========================================================================== */

/* the FAQ the page renders at its foot — one source for the visible
   Accordion and the FAQPage schema below */
const FAQ = [
  {
    q: "Does the agent need credentials?",
    a: "By default, no — production runs are credential-free, like a real outside attacker. Authenticated areas use staging credentials that stay vaulted, and that opt-in is explicit.",
  },
  {
    q: "What happens if the agent finds something catastrophic?",
    a: "It proves reachability without exfiltrating, marks severity honestly, and the finding routes to the owner immediately. Destructive actions — deletion, mass modification, encryption — are forbidden actions in the harness, not guidelines.",
  },
  {
    q: "Can we run it against staging only?",
    a: "Yes. Staging-only is a legitimate starting posture, and many pilot teams start there. Production coverage can be enabled later, per host.",
  },
  {
    q: "When can we actually run this?",
    a: "The attack engine and proof format are in active development; the first pilot cohort opens in early 2027. The status page tracks what exists today, honestly.",
  },
];

/* FAQPage schema — one emission, the same one the visible Accordion carries
   (the machines' grammar: one FAQPage per page) */
const faqLd = {
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: FAQ.map((f) => ({
    "@type": "Question",
    name: f.q,
    acceptedAnswer: { "@type": "Answer", text: f.a },
  })),
};

export const metadata: Metadata = {
  title: "How it works",
  description:
    "From a URL to a verified fix: how Harch's autonomous offensive security agents map, attack, prove and retest — and what every finding carries.",
  alternates: { canonical: "/how-it-works" },
};

/* ------------------------------------------------------- the stations -- */

/* station 05 — the retest as a proof list on atlas cards: every row a
   replay of the proof, ending in the one that fails and closes the
   finding. Illustrative; Meridian is a fictional target. */
function RetestProofList() {
  const rows: [string, string, boolean][] = [
    ["retest 01 · fix attempted", "the proof still reproduces — 200 OK", false],
    ["retest 02 · fix attempted", "the proof still reproduces — 200 OK", false],
    ["retest 03 · fix merged", "GET /api/v1/orders/1043 → 403 · closed by the machine", true],
  ];
  return (
    <div className="flex flex-col gap-2.5 p-1">
      <p className="px-1 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
        Retest · IDOR on /api/v1/orders/:id
      </p>
      {rows.map(([label, result, closed]) => (
        <div key={label} className="atlas-card flex items-center gap-3.5 px-4 py-3 min-w-0">
          <span
            aria-hidden="true"
            className={`inline-block w-[7px] h-[7px] shrink-0 ${closed ? "bg-[#1a1817]" : "bg-warn"}`}
          />
          <p className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-0.5 font-mono text-[0.6875rem] leading-snug w-full min-w-0">
            <span className="text-ink-3 shrink-0">{label}</span>
            <span className={`min-w-0 ${closed ? "text-[#1a1817]" : "text-ink-2"}`}>{result}</span>
          </p>
        </div>
      ))}
      <p className="px-1 pt-1.5 font-mono text-[0.5625rem] text-ink-3 leading-relaxed">
        The replay failed — the door is shut. No one clicked “resolved”.
      </p>
    </div>
  );
}

const STATIONS: Station[] = [
  {
    n: "01",
    word: "Connect",
    domain: "checkout.meridian.shop",
    glyph: "key",
    crumb: "Harch console › meridian › connect",
    paras: [
      "Give Harch a URL you own and a scope in writing. The harness holds the line you draw — production, staging or both — and the first probe never fires before authorization is confirmed.",
      "Cloud accounts attach through a read-only role; write access is never requested, never implied. Rate ceilings, forbidden actions and a kill switch come with the connection — not with a policy PDF.",
    ],
    mock: (
      /* the run, on real ground — the cabling plate (chantier 184); 186:
         the server-room loop rides a parallax chip inside the plate */
      <PhotoFrame
        src="/media/img/interlude-cabling.jpg"
        alt="Server room cabling — the run, scoped and watched"
        tint="soft"
        scrim
        className="aspect-[16/10]"
      >
        <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
          the run — scoped, rate-capped, watched
        </p>
        <Parallax speed={14} className="hidden sm:block absolute bottom-3 right-3 z-[4] w-[124px] lg:w-[136px]">
          <HoverVideo
            src="/media/video/loop-serverroom.mp4"
            poster="/media/video/loop-serverroom-poster.webp"
            caption="the run, watched"
            className="aspect-[4/3] !rounded-[10px]"
          />
        </Parallax>
      </PhotoFrame>
    ),
  },
  {
    n: "02",
    word: "Map",
    domain: "214 endpoints · 04 flows",
    glyph: "map",
    crumb: "Harch console › meridian › surface map",
    paras: [
      "Before the first probe, the agent walks the application the way a curious user would: it registers, logs in, follows the real flows and enumerates every route it can reach.",
      "Endpoints, flows, repos and cloud accounts land in one map — scope drawn from what is actually deployed, not from a spreadsheet that went stale last quarter.",
    ],
    mock: (
      /* the surface, drawn — the radar (chantier 184; 186: it draws in) */
      <div className="media-frame aspect-[16/10] bg-paper-2">
        <DrawIn dur={1500}>
          <ReconScene className="absolute inset-0 w-full h-full" />
        </DrawIn>
      </div>
    ),
  },
  {
    n: "03",
    word: "Prove",
    domain: "finding 001 · checkout.meridian.shop",
    glyph: "probe",
    crumb: "Harch console › meridian › findings › 001",
    paras: [
      "Two sessions, one order. The agent proves the flaw end to end — tenant B reading tenant A's order history — and records the exact requests, so the proof replays for anyone who doubts it.",
      "Impact is written in plain words and severity is marked honestly. Candidates that don't reproduce from a clean session are dropped on the spot — nothing reaches your queue on a maybe.",
    ],
    mock: (
      /* the seal — request, response, the evidence chain (chantier 184) */
      <div className="media-frame aspect-[16/10] bg-paper-2">
        <DrawIn dur={1600}>
          <VerifyScene className="absolute inset-0 w-full h-full" />
        </DrawIn>
      </div>
    ),
  },
  {
    n: "04",
    word: "Fix",
    domain: "meridian/billing · PR #491",
    glyph: "branch",
    crumb: "Harch console › meridian › pr 491 › review",
    paras: [
      "The comment lands on the exact line that opened the door, with a scoped diff ready to commit. Your engineer reviews it — or your coding agent drafts the patch in its own context.",
      "The finding object carries everything either needs: the proof, the origin line, the change that introduced it. And at the merge, the gate holds until the flaw is actually fixed.",
    ],
    mock: (
      /* the gate, drawn — the branch held at the merge (chantier 184) */
      <div className="media-frame aspect-[16/10] bg-paper-2">
        <DrawIn dur={1500}>
          <MergeScene className="absolute inset-0 w-full h-full" />
        </DrawIn>
      </div>
    ),
  },
  {
    n: "05",
    word: "Retest",
    domain: "finding 001 · retest ledger",
    glyph: "retest",
    crumb: "Harch console › meridian › findings › 001 › retests",
    paras: [
      "The proof replays after every fix attempt — the same requests, the same expectations. A fix that doesn't hold is called out in plain text, not forgiven.",
      "A finding closes when the replay fails, never because someone clicked resolved. The door counts as shut when the machine can no longer open it.",
    ],
    mock: <RetestProofList />,
  },
];

/* ------------------------------------------------ what one bug can reach -- */

const REACH: [string, string][] = [
  ["the door", "IDOR on /api/v1/orders/:id — reachable by any registered account, no privilege required"],
  ["the reach", "every tenant's order history — names, addresses, payment references"],
  ["the origin", "written in src/api/orders.ts:41 · merged in PR #482"],
  ["the close", "the retest, not a human's word"],
];

/* --------------------------------------------------------------- page -- */

export default function HowItWorks() {
  return (
    <>
      {/* Chantier 137 — the hero at the reference's how-it-works grammar:
          the loud band, the left-aligned two-line display, the right
          column of sub + one pill CTA, the bracket eyebrow, the dashed
          process ruler strip under the fold. */}
      <section id="sec-fold" data-rail-section="the fold" className="night bg-band text-cream relative overflow-hidden">
        <div
          aria-hidden="true"
          className="absolute inset-0"
          style={{
            backgroundImage:
              "linear-gradient(to right, rgba(255,255,255,.06) 1px, transparent 1px), linear-gradient(to bottom, rgba(255,255,255,.06) 1px, transparent 1px)",
            backgroundSize: "56px 56px",
          }}
        />
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0"
          style={{
            background:
              "radial-gradient(900px 480px at 78% 30%, rgba(255,255,255,0.08), transparent 62%)",
          }}
        />
        <div className="container-h relative pt-10 lg:pt-14 pb-12 lg:pb-16">
          <div className="grid lg:grid-cols-[1.25fr_1fr] gap-10 lg:gap-16 items-start">
            <div className="min-w-0">
              <Reveal>
                <p className="font-mono text-[0.6875rem] tracking-[0.16em] uppercase text-cream-2">
                  [ How it works ]
                </p>
              </Reveal>
              <Reveal delay={60}>
                <h1 className="display-xl text-cream text-balance mt-5">
                  <TextSplit text="From a URL" step={85} as="span" className="block" />
                  <span className="text-[#c5c7cd] block">
                    <TextSplit text="to a verified fix." step={65} delay={220} as="span" />
                  </span>
                </h1>
              </Reveal>
            </div>
            <div className="min-w-0 lg:pt-9">
              <Reveal delay={140}>
                <p className="text-[1.0625rem] leading-[1.65] text-cream-2 max-w-[27rem]">
                  Agents map what you own, attack it like a real adversary, prove what they
                  find, hand you the fix — and retest until the door is actually shut.
                </p>
              </Reveal>
              <Reveal delay={200}>
                <div className="mt-6 flex flex-wrap gap-3">
                  <Magnetic strength={5} scale>
                    <Link href="/demo" className="btn-hero btn-hero-fill">
                      Request access
                    </Link>
                  </Magnetic>
                </div>
              </Reveal>
              <Reveal delay={240}>
                <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-2 leading-relaxed">
                  Pre-pilot · how every engagement will run
                </p>
              </Reveal>
              {/* chantier 186 — the station words rotate; the loop names itself */}
              <Reveal delay={280}>
                <p className="mt-2.5 flex items-center gap-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                  <span>the stations —</span>
                  <span className="text-cream-2">
                    <Ticker items={["connect", "map", "prove", "fix", "retest"]} interval={1500} />
                  </span>
                </p>
              </Reveal>
            </div>
          </div>
        </div>
        {/* the process ruler — the reference's dashed tick strip, inset to
            the container margins so it reads as a ruler, not a torn edge */}
        <div aria-hidden="true" className="relative pb-0">
          <div
            className="mx-auto h-[2px] w-[calc(100%-3rem)] max-w-[1280px]"
            style={{
              backgroundImage:
                "repeating-linear-gradient(to right, rgba(255,255,255,.5) 0 12px, transparent 12px 30px)",
            }}
          />
        </div>
      </section>

      {/* chantier 142 (A3-02): the tone seams get the estate's own band
          grammar — the page-size dither at every night↔light transition,
          exactly like the 12 sibling interiors */}
      <PixelBand size="page" brick="var(--color-band)" ground="var(--color-paper)" solid={false} />

      {/* the journey — connect, map, prove, fix, retest. The sticky scroll
          deck is this page's pinned step story — the StickyStack role, held
          by the Journey itself (chantier 186 wires the scenes, not a second
          sticky deck). */}
      <section id="sec-loop" data-rail-section="five stations">
        <Journey
          stations={STATIONS}
          intro={{
            kicker: "The loop",
            title: "Five stations. No faith required.",
            accent: "Every one leaves evidence behind.",
          }}
        />
      </section>

      {/* the engagement, live — the loop, drawn */}
      <section id="sec-engagement" data-rail-section="the engagement" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker kicker-acid mb-4">The engagement, live</p>
            <h2 className="display-3">
              <TextSplit text="After the run starts," step={70} as="span" />{" "}
              <span className="text-[#3f3f46]">
                <TextSplit text="you watch it work." step={55} delay={280} as="span" />
              </span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              Through an engagement&apos;s life, agents map, candidates become verified
              findings, fixes land, retests decide — and the ledger never lies about
              where anything stands. This is the loop the console is being built
              around: every row an object, every state change cited.
            </p>
          </Reveal>
          <Reveal delay={120}>
            {/* the loop, drawn — the specialists orbit the signal (chantier
                184: the scene replaces the simulated console; 186: drawn in) */}
            <div className="media-frame aspect-[16/10] bg-paper">
              <DrawIn dur={1700}>
                <OrbitScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
            </div>
          </Reveal>
          <Reveal delay={200}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the loop as it is being built · Meridian is a fictional target
            </p>
          </Reveal>
          {/* chantier 146 — the loop is the summary; the record is the
              document. One line, one link — both magnetic now (186). */}
          <Reveal delay={240}>
            <p className="mt-5">
              <Magnetic strength={3}>
                <Link
                  href="/demo"
                  className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
                >
                  Read the run, end to end — the whole record
                  <span aria-hidden="true" className="transition-transform group-hover:translate-x-0.5">→</span>
                </Link>
              </Magnetic>
            </p>
          </Reveal>
          {/* chantier 147 — and the customer's side of the same engagement. */}
          <Reveal delay={280}>
            <p className="mt-3">
              <Magnetic strength={3}>
                <Link
                  href="/demo"
                  className="group inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink hover:text-acid-2 transition-colors"
                >
                  Work it from the customer&apos;s side — the engagement desk
                  <span aria-hidden="true" className="transition-transform group-hover:translate-x-0.5">→</span>
                </Link>
              </Magnetic>
            </p>
          </Reveal>
        </div>
      </section>

      {/* what one bug can reach — the impact ledger */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" solid={false} />
      <section id="sec-reach" data-rail-section="one bug" className="night bg-night bg-dots-night">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker kicker-acid mb-4">What one bug can reach</p>
            <h2 className="display-3 text-cream">
              <TextSplit text="One open door is a story," step={70} as="span" />{" "}
              <span className="text-cream-2">
                <TextSplit text="not a count." step={55} delay={300} as="span" />
              </span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              Finding 001 is one flaw on one endpoint. Followed to the end, it reaches every
              tenant&apos;s order history — and reach decides priority: the top of the queue,
              not a backlog of counters.
            </p>
          </Reveal>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-px border border-nline bg-nline rounded-[3px] overflow-hidden">
            {REACH.map(([k, v], i) => (
              <Reveal key={k} delay={i * 70} className="h-full">
                <div data-fx-host className="bg-night-2 px-5 py-5 h-full">
                  <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3 mb-2">
                    <Scramble text={k} trigger="hover" duration={420} />
                  </p>
                  <p className="font-mono text-[0.8125rem] text-acid-night leading-relaxed break-words">{v}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={300}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      {/* safety, by construction — kept: the rules of engagement */}
      <section id="sec-safety" data-rail-section="rules of engagement" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Safety, by construction"
            title="An attack on your side"
            accent="still needs rules of engagement."
            sub="Offensive testing is only credible when it is also safe. The rules below are enforced by the run harness itself — not by a policy document nobody reads."
          />
          {/* chantier 186 — the rule cards carry the cursor's warm field */}
          <SpotlightGrid className="grid md:grid-cols-3 gap-5">
            {[
              {
                t: "Authorized in writing",
                d: "Scope is confirmed in writing before the first probe. Production, staging, both — you draw the line, the harness holds it.",
                chip: "scope",
              },
              {
                t: "Rate ceilings and stop conditions",
                d: "Request ceilings, forbidden actions and kill switches live in the run harness. A scope breach stops the run, not a debate.",
                chip: "limits",
              },
              {
                t: "Proof without exfiltration",
                d: "Evidence shows reachability — a count, a name field — never a copy of customer data. Secrets are reported, never stored.",
                chip: "evidence",
              },
            ].map((c, i) => (
              <Reveal key={c.t} delay={i * 90}>
                <SpotCard className="panel p-6 h-full">
                  <Chip tone="neutral" className="mb-4">{c.chip}</Chip>
                  <p className="font-display text-[1.0625rem] text-ink mb-2">{c.t}</p>
                  <p className="text-small muted-2 leading-relaxed">{c.d}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
          {/* chantier 186 — the harness rule, copyable: the exact sentence the
              second card states */}
          <Reveal delay={220} className="mt-8">
            <div className="flex flex-wrap items-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                the harness rule — <span className="text-ink">a scope breach stops the run, not a debate</span>
              </p>
              <CopyChip value="A scope breach stops the run, not a debate." label="copy the rule" />
            </div>
          </Reveal>
          <Reveal delay={220} className="mt-10">
            <p className="text-small muted-2 max-w-2xl">
              The full rules of engagement — what Harch touches, what it stores, and what it never
              does — are written out on the security page. If it isn&apos;t there, we don&apos;t do
              it.
            </p>
          </Reveal>
        </div>
      </section>

      {/* chantier 186 — the FAQ keeps its exact copy and schema, and gains
          the measured Accordion in place of the static details list */}
      <section id="sec-questions" data-rail-section="the questions" className="bg-paper hairline-b">
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqLd) }} />
        <div className="container-h py-16 lg:py-20">
          <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
            <Reveal>
              <p className="kicker mb-5">Questions, answered</p>
              <h2 className="display-3">
                The honest answers.
              </h2>
            </Reveal>
            <Reveal delay={100}>
              <Accordion items={FAQ} tone="paper" />
            </Reveal>
          </div>
        </div>
      </section>

      <CrossLinker />

      <ClosingCta
        title="See the loop on something you own."
        accent="Then decide if you trust it."
        sub="The pilot is small on purpose. Every deployment gets founder-level attention — and every claim gets tested."
      />
    </>
  );
}
