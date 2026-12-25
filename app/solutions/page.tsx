import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, HonestyNote, ClosingCta } from "@/components/page";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";

export const metadata: Metadata = {
  title: "Solutions",
  description:
    "Where Harch fits: startups closing their first enterprise deal, security teams that need continuous coverage, engineering teams that want findings as code, and enterprises that lost the map of their estate.",
  alternates: { canonical: "/solutions" },
};

/* ------------------------------------------------------------ the four -- */

const SOLUTIONS = [
  {
    href: "/solutions/startups",
    kicker: "01 — For startups",
    title: "Your first enterprise deal wants a pentest.",
    text: "The security questionnaire arrives with the deal attached — and nobody on the team owns it. Harch is being built so a team of ten answers with continuous, reproduced findings instead of a rushed annual audit.",
  },
  {
    href: "/solutions/security-teams",
    kicker: "02 — For security teams",
    title: "An always-on red team, not a longer queue.",
    text: "You already know the open-finding count is a bad metric. Harch is being built to give your program continuous offensive coverage where every finding survives the question: prove it.",
  },
  {
    href: "/solutions/engineering-teams",
    kicker: "03 — For engineering teams",
    title: "Findings that arrive as code.",
    text: "A ticket that says “possible vulnerability in auth” costs an afternoon of archaeology. Harch is being built so findings arrive as the line, the why, the diff and the test — objects, not prose.",
  },
  {
    href: "/solutions/enterprise",
    kicker: "04 — For enterprise",
    title: "Nobody can draw the estate anymore.",
    text: "After the fifth acquisition, the map of who-can-reach-what lives in nobody's head. Harch is being built to redraw it — read-only, cross-cloud, verified hop by hop.",
  },
];

/* ---------------------------------------------------------- the chooser -- */

const CHOOSER = [
  {
    situation: "An enterprise questionnaire just landed on your desk",
    action: "start with the pentest story",
    href: "/solutions/startups",
  },
  {
    situation: "You own security for a fleet of services",
    action: "start with continuous coverage",
    href: "/solutions/security-teams",
  },
  {
    situation: "You just want to know what an attacker reaches before Friday",
    action: "talk to us directly",
    href: "/contact",
  },
];

export default function SolutionsPage() {
  return (
    <>
      <PageHero
        kicker="Solutions"
        title="One question: how would they get in?"
        titleAccent="Different teams. Same standard of proof."
        sub="Harch is being built for teams that ship and need to know — continuously, with evidence — what an attacker would reach today."
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/how-it-works" variant="ghost">How it works</Btn>
          </>
        }
      />

      {/* the four audiences */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Four situations, one standard"
            title="Where Harch fits."
            accent="Not by industry. By the problem on your desk."
          />
          <div className="grid sm:grid-cols-2 gap-5">
            {SOLUTIONS.map((s, i) => (
              <Reveal key={s.href} delay={i * 80}>
                <Link
                  href={s.href}
                  className="group panel p-7 h-full flex flex-col hover:border-hairline-2 hover:-translate-y-1 transition-all duration-300"
                >
                  <p className="kicker mb-4">{s.kicker}</p>
                  <p className="font-display text-[1.25rem] leading-[1.2] text-ink max-w-md">
                    {s.title}
                  </p>
                  <p className="text-small muted-2 leading-relaxed mt-3 max-w-lg">{s.text}</p>
                  <p className="mt-auto pt-7 kicker kicker-acid flex items-center gap-2 group-hover:underline underline-offset-4">
                    Explore
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* the chooser */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="max-w-3xl mb-10">
            <p className="kicker mb-5">A quicker way in</p>
            <h2 className="display-2">
              Not sure which one you are?
              <br />
              <span className="muted">Start from the sentence that is true today.</span>
            </h2>
          </Reveal>
          <div className="hairline-t">
            {CHOOSER.map((r, i) => (
              <Reveal key={r.href} delay={i * 80}>
                <Link
                  href={r.href}
                  className="group hairline-b flex flex-wrap items-center justify-between gap-x-8 gap-y-3 py-7 px-2 -mx-2 hover:bg-paper/70 transition-colors"
                >
                  <p className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink max-w-xl">
                    {r.situation}
                  </p>
                  <span className="kicker kicker-acid flex items-center gap-2 group-hover:underline underline-offset-4">
                    {r.action}
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </span>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch. The pilot cohort is deliberately small — every deployment gets founder-level attention." />

      <ClosingCta
        title="Tell us what you're defending."
        sub="One paragraph about your application is enough to start the conversation. If the fit is right, you hear back from a founder — not a form letter."
      />
    </>
  );
}
