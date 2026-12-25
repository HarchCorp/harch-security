import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureGrid, ClosingCta } from "@/components/page";
import { Reveal } from "@/components/reveal";
import { Btn, ArrowRight } from "@/components/ui";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "About",
  description:
    "Harch Security is operated by HarchCorp and builds autonomous offensive security agents. Why we exist, how we approach the problem, and what we refuse to fake.",
  alternates: { canonical: "/about" },
};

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

export default function About() {
  return (
    <>
      <PageHero
        kicker="About Harch"
        title="Security signals make more sense under attack."
        titleAccent="So we built a company that attacks."
        sub="Harch Security is an autonomous offensive security company. Our agents attack applications, APIs, code and cloud environments the way a real adversary does, chain what they find into attack paths, and prove every finding with evidence you can replay. Harch is operated by HarchCorp and built by a team that would rather prove a thing than promise it."
        ctas={
          <>
            <Btn href="/writing/the-offensive-turn" variant="ghost">Read the founder&apos;s letter</Btn>
            <Btn href="/contact" dots>Contact</Btn>
          </>
        }
      />

      <section className="bg-paper hairline-b">
        <div className="container-h py-section grid lg:grid-cols-[1.2fr_1fr] gap-12 items-start">
          <div>
            <SectionHead
              kicker="Why Harch exists"
              title="The industry answers the wrong question."
              accent="We exist to answer the right one."
            />
            <Reveal className="prose-harch max-w-none">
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
                <Link href="/writing/the-offensive-turn">the founder&apos;s letter</Link>.
              </p>
            </Reveal>
          </div>

          <Reveal delay={120} className="lg:sticky lg:top-24">
            <p className="kicker mb-4">Company facts</p>
            <div className="panel">
              {FACTS.map(([k, v], i) => (
                <div
                  key={k}
                  className={`grid grid-cols-[110px_1fr] gap-4 px-5 py-3.5 ${i > 0 ? "hairline-t" : ""}`}
                >
                  <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3 pt-0.5">
                    {k}
                  </span>
                  <span className="text-[0.875rem] text-ink-2 leading-snug">{v}</span>
                </div>
              ))}
            </div>
          </Reveal>
        </div>
      </section>

      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How we approach the problem"
            title="Four principles. No exceptions."
            sub="These are not values on a wall. They are the tests every capability has to pass before it ships."
          />
          <FeatureGrid
            items={[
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
            ]}
          />
        </div>
      </section>

      <section className="night bg-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The world, not one market"
            title="Built anywhere. Sold everywhere."
            accent="Offense speaks every language."
            sub="An IDOR in Casablanca is an IDOR in San Francisco. Harch is a global company by design: English-first, remote-native, and built to compete with the best teams in the world — wherever they are."
          />
          <Reveal delay={140}>
            <div className="flex flex-wrap gap-4">
              <Link href="/guides" className="btn btn-ghost">
                Read the field guides <ArrowRight />
              </Link>
              <Link href="/status" className="btn btn-ghost">
                Platform status
              </Link>
              <Link href="/security" className="btn btn-ghost">
                Security &amp; trust
              </Link>
            </div>
          </Reveal>
        </div>
      </section>

      <ClosingCta
        title="Build with us, or against us."
        accent="Either way, hold us to the standard."
        sub="The first cohort opens early 2027. If you want in — or want to stress-test our claims before then — write to the founder."
      />
    </>
  );
}
