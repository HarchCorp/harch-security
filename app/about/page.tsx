import type { Metadata } from "next";
import Link from "next/link";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { SITE } from "@/lib/site";
/* chantier 186 — the living layer: the display rises line by line, the
   workshop plate wakes into the keyboard loop on hover, the facts band
   carries the cursor's warm field with labels that resolve from glyphs,
   the letter artifact leans into the pointer and quotes its rule as a
   copy chip, the closing band becomes the interactive lattice. */
import { TextSplit } from "@/components/fx/text-split";
import { Magnetic } from "@/components/fx/magnetic";
import { CopyChip } from "@/components/fx/copy";
import { Constellation } from "@/components/fx/constellation";
import { HoverVideo } from "@/components/fx/hover-video";
import { Tilt } from "@/components/fx/tilt";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { FactsLedger } from "@/components/about/about-interactive";

export const metadata: Metadata = {
  title: "About",
  description:
    "Harch Security is operated by HarchCorp and builds autonomous offensive security agents. Why we exist, how we approach the problem, and what we refuse to fake.",
  alternates: { canonical: "/about" },
};

/* ============================================================================
   THE LEDGER — about with its own art direction.
   The spec-sheet frame (hairlines + acid registration marks) runs the whole
   page · the plate under the opening statement (the workshop, credited —
   chantier 184) · the record: a light facts band, four-column ledger of
   verifiable facts · the founder's letter as a quoted artifact · four
   principles in one continuous bordered strip · a compact framed closing.
   ========================================================================== */

const FACTS: [string, string][] = [
  ["Product", "Autonomous offensive security agents"],
  ["Operator", SITE.operator],
  ["Founder", "Amine Harchelkorane"],
  ["Founded", SITE.founded],
  ["Focus", "Web apps, APIs, code and cloud — attacked like a real adversary"],
  ["Headquarters", "Distributed. Global from day one."],
  ["Website", SITE.domain],
  ["Source", "This site is open source — github.com/HarchCorp/harch-security"],
];

/* The acid "+" registration mark at the frame corners. */
function Plus({ pos }: { pos: "tl" | "tr" | "bl" | "br" }) {
  return <span aria-hidden="true" className={`plus-mark pm-${pos}`} />;
}

export default function About() {
  return (
    <>
      {/* ---------- the hero, inside the spec-sheet frame ---------- */}
      <section id="sec-about-ledger" data-rail-section="the ledger" className="bg-paper hairline-b relative overflow-hidden">
        <div className="frame-page bg-dots-paper-wide container-h pt-14 lg:pt-[5.5rem] pb-12 lg:pb-14">
          <Plus pos="tl" />
          <Plus pos="tr" />
          <Plus pos="bl" />
          <Plus pos="br" />
          <div className="max-w-[56rem]">
            <Reveal>
              <p className="kicker mb-7 flex items-center gap-3">
                <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-acid shrink-0" />
                <span className="kicker-acid">About Harch</span>
                <span className="text-ink-3">— the company, the method, the ledger</span>
              </p>
            </Reveal>
            <Reveal delay={60}>
              <h1 className="display-ledger">
                <TextSplit text="Security signals" step={60} as="span" className="block" />
                <TextSplit text="make more sense" step={45} delay={240} as="span" className="block" />
                <span className="text-ink-2">
                  <TextSplit text="under attack." step={40} delay={480} as="span" className="block" />
                </span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-9 text-[1.0625rem] leading-[1.7] text-ink-2 max-w-none">
                Harch Security is an autonomous offensive security company. Our agents attack
                applications, APIs, code and cloud environments the way a real adversary does,
                chain what they find into attack paths, and prove every finding with evidence you
                can replay. Harch is operated by HarchCorp and built by a team that would rather
                prove a thing than promise it.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-10 flex flex-wrap gap-4">
                <Magnetic strength={5} scale>
                  <Btn href="/blog/the-offensive-turn" dots>Read the founder&apos;s letter</Btn>
                </Magnetic>
                <Magnetic strength={4}>
                  <Btn href="/demo" variant="ghost">Contact</Btn>
                </Magnetic>
              </div>
            </Reveal>
            {/* the workshop plate — one real surface under the opening
                statement, inside the spec-sheet frame (chantier 184);
                chantier 186: the poster wakes into the keyboard loop when
                the pointer arrives — the build in progress, living */}
            <Reveal delay={260}>
              <HoverVideo
                src="/media/video/loop-keyboard.mp4"
                poster="/media/video/loop-keyboard-poster.webp"
                caption="the workshop — where the agents are built"
                className="mt-12 aspect-[16/7] md:aspect-[16/6]"
              />
            </Reveal>
          </div>
        </div>
      </section>

      {/* ---------- the record — the light facts band (the reference's
            about page runs all-light; the facts sit in bordered cells) ---------- */}
      <section id="sec-about-facts" data-rail-section="company facts" className="bg-paper hairline-b">
        <div className="container-h py-10 lg:py-12">
          <Reveal>
            <p className="kicker kicker-acid mb-6 flex items-center gap-3">
              <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-ink shrink-0" />
              Company facts — the whole record
            </p>
          </Reveal>
          <Reveal delay={100}>
            {/* chantier 186 — the cells ride the SpotlightGrid: each card a
                SpotCard, the labels resolving from glyphs on hover (client) */}
            <FactsLedger facts={FACTS} />
          </Reveal>
          <Reveal delay={160}>
            <p className="mt-4 font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-ink-3">
              No invented facts — every line above is verifiable on this site.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------- why Harch exists — asymmetric pair ---------- */}
      <section id="sec-about-why" data-rail-section="why harch exists" className="bg-paper hairline-b">
        <div className="container-h py-section grid lg:grid-cols-[1fr_1.4fr] gap-12 lg:gap-16 items-start">
          <Reveal>
            <p className="kicker mb-6">Why Harch exists</p>
            <h2 className="display-2">
              The industry answers
              <br />
              the wrong question.
              <br />
              <span className="muted">We answer the right one.</span>
            </h2>
          </Reveal>
          <Reveal delay={120} className="prose-harch max-w-none">
            <p>
              Security teams are not drowning because they lack tools. They are drowning
              because the tools describe <strong>intentions</strong>: inventories, maturity
              scores, counters of findings. None of them answer the question that matters
              at 2 a.m.: <strong>how would an attacker actually get in, and what would they
              reach?</strong>
            </p>
            <p>
              The only honest answer to that question is an attack. A human pentest gives you
              one, twice a year, at a price that buys depth but not cadence. A scanner gives
              you cadence but flags maybes nobody can reproduce. The gap between the two —
              <strong> deep, continuous, proven offense</strong> — is exactly the kind of
              problem autonomous agents are built for.
            </p>
            <p>
              So Harch turned. We were a cryptography-first security company; we are becoming
              an offensive one. The decision, and the reasoning, is in{" "}
              <Link href="/blog/the-offensive-turn">the founder&apos;s letter</Link>.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ---------- the founder's letter, as an artifact ---------- */}
      <section id="sec-about-letter" data-rail-section="the letter" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <Reveal>
            {/* chantier 186 — the artifact leans into the pointer, and the
                rule it carries is a live copy chip (the payload is the
                quote itself, verbatim) */}
            <Tilt max={3}>
            <figure className="relative m-0 border border-hairline bg-paper-2 not-prose max-w-4xl">
              <div className="flex items-center justify-between gap-4 border-b border-hairline px-6 lg:px-8 py-3.5">
                <span className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">
                  Artifact — the founder&apos;s letter
                </span>
                <span className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">
                  Dec 22, 2026
                </span>
              </div>
              <blockquote className="px-6 lg:px-8 py-8 m-0">
                <p className="!my-0 font-display text-[1.5rem] lg:text-[1.75rem] leading-[1.3] text-ink max-w-2xl">
                  “A finding counts only when it is reproduced end to end. What does not
                  reproduce is dropped, not reported.”
                </p>
              </blockquote>
              <figcaption className="border-t border-hairline px-6 lg:px-8 py-4 flex flex-wrap items-center justify-between gap-3">
                <span className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">
                  Amine Harchelkorane — founder, Harch Security
                </span>
                <span className="flex flex-wrap items-center gap-4">
                  <CopyChip value="A finding counts only when it is reproduced end to end. What does not reproduce is dropped, not reported." label="copy the rule" />
                  <Link
                    href="/blog/the-offensive-turn"
                    className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-[#52525b] font-medium inline-flex items-center gap-2"
                  >
                    Read the letter
                    <ArrowRight className="w-3.5 h-3.5" />
                  </Link>
                </span>
              </figcaption>
            </figure>
            </Tilt>
          </Reveal>
        </div>
      </section>

      {/* ---------- four principles — one continuous bordered strip ---------- */}
      <section id="sec-about-principles" data-rail-section="the principles" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <Reveal className="max-w-3xl mb-12">
            <p className="kicker mb-5">How we approach the problem</p>
            <h2 className="display-2">
              Four principles.
              <br />
              <span className="muted">No exceptions.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl">
              These are not values on a wall. They are the tests every capability has to pass
              before it ships.
            </p>
          </Reveal>
          <Reveal delay={120}>
            <SpotlightGrid className="grid sm:grid-cols-2 gap-px border border-hairline bg-hairline items-stretch">
              {[
                {
                  n: "01",
                  title: "Prove before prioritizing",
                  text: "A finding counts only when the agent reproduces it end to end. What doesn't reproduce is dropped, not reported. No maybes in your queue.",
                },
                {
                  n: "02",
                  title: "Preserve the path",
                  text: "Single flaws are noise. The chain — how the agent got in, what it reached — is what you actually have to cut. Harch keeps the story, not just the symptom.",
                },
                {
                  n: "03",
                  title: "Retest the fix",
                  text: "A finding closes when the replayed proof fails — never because a human clicked resolved. Reality closes findings; software just watches.",
                },
                {
                  n: "04",
                  title: "Honesty as strategy",
                  text: "No invented benchmarks, no logo walls, no 'autonomous' that means cron. We publish our standards and a guide designed to be used against us.",
                },
              ].map((p) => (
                <SpotCard key={p.n} className="bg-paper p-7 lg:p-9 min-w-0">
                  <p className="font-display font-medium text-[2.75rem] leading-none tracking-[-0.02em] text-ink-3">
                    {p.n}
                  </p>
                  <p className="font-display text-[1.125rem] text-ink mt-5">{p.title}</p>
                  <p className="text-[0.9375rem] leading-[1.65] muted-2 mt-2.5">{p.text}</p>
                </SpotCard>
              ))}
            </SpotlightGrid>
          </Reveal>
        </div>
      </section>

      {/* ---------- the world — compact, framed ---------- */}
      <section id="sec-about-world" data-rail-section="the world" className="bg-paper">
        <div className="container-h py-16 lg:py-20">
          <Reveal>
            <div className="border border-hairline bg-paper-2 p-7 lg:p-10 flex flex-col lg:flex-row lg:items-center justify-between gap-8">
              <div className="max-w-xl">
                <p className="kicker mb-4">The world, not one market</p>
                <p className="font-display text-[1.5rem] leading-[1.25] text-ink">
                  Built anywhere. Sold everywhere.{" "}
                  <span className="text-ink-3">Offense speaks every language.</span>
                </p>
                <p className="mt-4 text-small muted-2 leading-relaxed">
                  An IDOR in Casablanca is an IDOR in San Francisco. Harch is a global company by
                  design: English-first, remote-native, and built to compete with the best teams
                  in the world — wherever they are.
                </p>
              </div>
              <div className="flex flex-wrap gap-3 shrink-0">
                <Btn href="/resources" variant="ghost">Field guides</Btn>
                <Btn href="/security" variant="ghost">Security &amp; trust</Btn>
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      {/* ---------- the closing, framed ---------- */}
      <section id="sec-about-close" data-rail-section="build with us" className="night bg-night relative overflow-hidden">
        {/* chantier 186 — the estate lattice: the nodes lean away from
            the cursor behind the framed close (the home's final-cta field) */}
        <div aria-hidden="true" className="absolute inset-0">
          <Constellation tone="night" density={22} className="h-full" linkDist={140} />
        </div>
        <div className="container-h py-16 lg:py-20 relative">
          <div className="border border-nline p-8 lg:p-12 flex flex-col lg:flex-row lg:items-end justify-between gap-8">
            <div className="max-w-xl">
              <p className="kicker kicker-acid mb-4">Build with us, or against us</p>
              <p className="font-display text-[1.75rem] leading-[1.2] text-cream">
                Either way, <span className="text-cream-3">hold us to the standard.</span>
              </p>
              <p className="mt-4 text-small text-cream-2 leading-relaxed">
                The first cohort opens early 2027. If you want in — or want to stress-test our
                claims before then — write to the founder.
              </p>
            </div>
            <div className="flex gap-3 shrink-0">
              <Magnetic strength={5} scale>
                <Btn href="/demo" variant="primary">Request access</Btn>
              </Magnetic>
              <Btn href="/security" variant="ghost">Status</Btn>
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
