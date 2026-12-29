import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureGrid,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ReconScene } from "@/components/fx/atlas-scenes";
import { AttackPath } from "@/components/mocks/attack-path";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { Magnetic } from "@/components/fx/magnetic";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Tilt } from "@/components/fx/tilt";
import { Scramble } from "@/components/fx/scramble";
import { CopyChip } from "@/components/fx/copy";
import { Constellation } from "@/components/fx/constellation";
import { Accordion } from "@/components/fx/accordion";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /attack — the Attack family: the mega-menu's first group. Four ways in —
   the live app, the source, every pull request, the cloud — and one list of
   proven findings behind them. Every simulated window on this page is
   illustrative; Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch Attack: AI Pentests for Apps, Code, Cloud",
  description:
    "AI agents pentest your live apps signed in as your users, read your code, review every pull request and map your cloud. Four ways in, one list of proven findings — every finding shows how it was found.",
  alternates: { canonical: "/attack" },
};

/* --------------------------------------------------------------- data -- */

/* the four ways in — the same four the mega-menu's first group carries */
const WAYS = [
  {
    n: "01",
    title: "Web & API pentest",
    clause: "signed in as your users",
    text: "AI agents test your live application from the outside — signed in as your users, walking signup, reset and checkout like an attacker who bought an account.",
    href: "/products/web-app-pentesting",
  },
  {
    n: "02",
    title: "Source-code review",
    clause: "every flaw traced through source",
    text: "Your repository, read the way an attacker reads it. A candidate becomes a finding only when the trace through your source makes it real.",
    href: "/products/white-box-pentest",
  },
  {
    n: "03",
    title: "PR review",
    clause: "held at the merge until it is fixed",
    text: "Every pull request, checked with the same offensive rules. The comment lands on the exact line, with the fix scoped — and the merge waits until it lands.",
    href: "/products/pr-review",
  },
  {
    n: "04",
    title: "Cloud security",
    clause: "one graph, ranked by reach",
    text: "A read-only walk of your estate — exposure, identities and permissions joined into multi-hop routes, ranked by what an attacker can actually reach.",
    href: "/products/cloud-security",
  },
];

/* safe by default — the rules the harness enforces, not a policy PDF */
const SAFE = [
  {
    n: "01",
    title: "Scope in writing",
    text: "The run resolves only to hosts you authorized in writing. The first probe fires after confirmation — never before, never outside the list.",
  },
  {
    n: "02",
    title: "No destructive actions",
    text: "Deletes, drops and mass writes are off by default. The agents' job is proof of reach, not damage — and out-of-bounds behavior stops the run.",
  },
  {
    n: "03",
    title: "Rate ceilings",
    text: "Request rates are capped by the harness, so production stays up while it is being tested. The ceiling is enforced in code, not promised in a PDF.",
  },
  {
    n: "04",
    title: "Least access",
    text: "Production runs are credential-free by default; staging credentials can be vaulted for logged-in flows. The agents get the least access the proof needs — and no more.",
  },
  {
    n: "05",
    title: "Evidence retained",
    text: "Every request the agents send is retained with its finding, so the trail of how it was found survives the fix — for you and for your auditors.",
  },
  {
    n: "06",
    title: "A kill switch on every run",
    text: "Any rule the harness catches being broken stops the run cold. You can stop it yourself, from the console, at any moment — no questions asked.",
  },
];

const FAQ = [
  {
    q: "What exists today, honestly?",
    a: "The attack engine for live web applications — the first way in — is in the lab, in active development. The other three are being built behind it, in order: source review, pull-request review, cloud. The pilot cohort opens early 2027, and pilot terms are scoped directly with the founder. A demo shows you exactly where the build stands, on the day you take it.",
  },
  {
    q: "Does this replace our human pentests?",
    a: "No. Harch is being built to sit between human engagements: continuous coverage while the code changes, and a cleaner estate when the auditors arrive. Compliance-mandated assessments still need accredited humans — replacing them is not the plan, and pretending otherwise would be a comfortable lie.",
  },
  {
    q: "Will the agents touch our users' data?",
    a: "Production runs are credential-free by default, and staging credentials can be vaulted so logged-in flows are exercised without touching your users' accounts. What a finding carries is the requests that reproduce it and the impact in plain words — not extracts of your users' data.",
  },
  {
    q: "How do we start?",
    a: "Request access and tell us about the application — a URL, a repository, a cloud account. If it is a fit for cohort 01, the first runs start within days of the scope being signed, and every finding lands with its proof attached.",
  },
];

/* FAQPage schema — the same one the visible Accordion carries (one
   emission, the machines' grammar) */
const faqLd = {
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: FAQ.map((f) => ({
    "@type": "Question",
    name: f.q,
    acceptedAnswer: { "@type": "Answer", text: f.a },
  })),
};

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Attack", href: "/attack" },
]);

/* --------------------------------------------------------------- page -- */

export default function AttackPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      {/* chantier 186 — the fold: the rail id wraps the hero; both CTAs pull
          to the cursor; the radar draws in and the keyboard loop rides a
          parallax chip inside the plate */}
      <section id="sec-fold" data-rail-section="the fold">
        <PageHero
          title="Test your apps"
          titleAccent="the way an attacker would."
          sub="AI agents pentest your live apps signed in as your users, read your code, review every pull request and map your cloud. Every finding shows how it was found."
          status={{
            tone: "neutral",
            label: "Pre-pilot — cohort 01 opens early 2027",
            note: "the attack engine for live web apps is in active development",
          }}
          ctas={
            <>
              <Magnetic strength={5} scale>
                <Link href="/demo" className="btn-hero btn-hero-fill">
                  Request access
                </Link>
              </Magnetic>
              <Magnetic strength={4}>
                <Link href="/how-it-works" className="btn-hero btn-hero-line">
                  How it works
                </Link>
              </Magnetic>
            </>
          }
          visual={
            <Reveal className="relative">
              {/* the Atlas plate — the outside view, drawn: the radar sweeps
                  the surface while the keyboard chip carries the agents'
                  vantage (chantier 186: drawn in + parallax chip inside) */}
              <div className="media-frame aspect-[16/10] bg-paper-2 w-full">
                <DrawIn dur={1700}>
                  <ReconScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
                <Parallax speed={16} className="hidden sm:block absolute bottom-3 right-3 z-[4] w-[132px] lg:w-[148px]">
                  <HoverVideo
                    src="/media/video/loop-keyboard.mp4"
                    poster="/media/video/loop-keyboard-poster.webp"
                    caption="signed in as your users"
                    className="aspect-[4/3] !rounded-[10px]"
                  />
                </Parallax>
              </div>
            </Reveal>
          }
        />
      </section>

      {/* A — the four ways in */}
      <section id="sec-ways" data-rail-section="four ways in" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The four ways in"
            title="Four ways in,"
            accent="one list of proven findings."
            sub="From the outside in: the live application, its source, every pull request, the cloud underneath. However the agents get in, what lands is the same — a finding that shows how it was found."
          />
          {/* chantier 186 — the way cards carry the cursor's warm field; the
              first and last lean into the pointer */}
          <SpotlightGrid className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {WAYS.map((w, i) => {
              const card = (
                <SpotCard className="h-full">
                  <Link
                    href={w.href}
                    className="group panel p-6 h-full flex flex-col hover:border-hairline-2 transition-colors"
                  >
                    <p className="font-mono text-[0.75rem] mb-3 text-ink-3">{w.n}</p>
                    <p className="font-display text-[1.0625rem] text-ink">{w.title}</p>
                    <p className="text-[0.8125rem] text-ink-3 mt-1">{w.clause}</p>
                    <p className="text-small muted-2 mt-2.5 leading-relaxed">{w.text}</p>
                    <p className="mt-auto pt-5 kicker kicker-acid flex items-center gap-2">
                      Explore
                      <ArrowRight className="transition-transform group-hover:translate-x-1" />
                    </p>
                  </Link>
                </SpotCard>
              );
              return (
                <Reveal key={w.href} delay={i * 80}>
                  {/* the first and last ways lean into the pointer (2 of 4) */}
                  {i === 0 || i === 3 ? <Tilt max={4} className="h-full">{card}</Tilt> : card}
                </Reveal>
              );
            })}
          </SpotlightGrid>
          {/* chantier 186 — the proof line resolves glyph by glyph under the
              pointer; all four stay visible, no copy moves */}
          <Reveal delay={280}>
            <p className="mt-8 flex flex-wrap gap-x-6 gap-y-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              {["Reproduced", "Traced through source", "Held at the merge", "Ranked by reach"].map((t) => (
                <span key={t} data-fx-host className="cursor-default">
                  <Scramble text={t} trigger="hover" duration={420} />
                </span>
              ))}
            </p>
          </Reveal>
        </div>
      </section>

      {/* the light body breaks into the night kill-chain band */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the kill chain: components/home/kill-chain.tsx carries a baked-in
          homepage header and takes no props, so the chaining story here is
          told with the AttackPath window under this section's own headline.
          Chantier 186 — the night band gets the estate lattice: the nodes
          lean away from the cursor while the chain is read. */}
      <section id="sec-chain" data-rail-section="the kill chain" className="night bg-night bg-dots-night relative overflow-hidden">
        <div aria-hidden="true" className="absolute inset-0">
          <Constellation tone="night" density={18} className="h-full" linkDist={130} />
        </div>
        <div className="container-h py-section relative">
          <SectionHead
            night
            kicker="The kill chain"
            title="See what one flaw can reach."
            accent="The chain is what you cut."
            sub="One over-privileged role is a medium finding. The same role holding a route from the open web to your customers' invoices is a high one. Harch is being built to keep the chain — how it got in, what it reached — and to name the cheapest place to cut it."
          />
          <Reveal delay={140}>
            <AttackPath />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — Meridian is a fictional target · the retest replays the path after the fix
            </p>
          </Reveal>
          <Reveal delay={280}>
            <p className="mt-6 text-body muted-2 max-w-2xl">
              A single flaw is noise; the chain is the story. The finding names its choke point, the draft fix closes it there, and the retest replays the whole path after the merge — proof the cut held, not a promise.
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      {/* C — safe by default */}
      <section id="sec-rules" data-rail-section="rules of engagement" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Rules of engagement"
            title="Safe by default."
            accent="Enforced by the harness, not a policy PDF."
            sub="Everything the agents do runs inside a harness that enforces the rules you set — before the first probe fires, not after an incident report. The defaults are the careful ones; making them less careful has to be your decision, in writing."
          />
          <FeatureGrid items={SAFE} />
          {/* chantier 186 — the first rule of engagement, copyable: the exact
              sentence the first card states */}
          <Reveal delay={200} className="mt-8">
            <div className="flex flex-wrap items-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                the first rule — <span className="text-ink">the run resolves only to hosts you authorized in writing</span>
              </p>
              <CopyChip value="The run resolves only to hosts you authorized in writing." label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Harch is pre-pilot — the attack engine for live web apps is in the lab today; cohort 01 opens early 2027." />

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

      <ClosingCta
        title="See what an attacker would reach."
        accent="Then cut the chain."
        sub="Request access and point Harch at something you own. If it is a fit for cohort 01, the first findings land with their proof attached."
        secondary={{ label: "How it works", href: "/how-it-works" }}
      />
    </>
  );
}
