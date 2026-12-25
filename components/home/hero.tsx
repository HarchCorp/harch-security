import { Btn, Signal } from "@/components/ui";
import { AgentConsole } from "@/components/mocks/console";
import { Reveal } from "@/components/reveal";
import Link from "next/link";

export function Hero() {
  return (
    <section className="relative overflow-hidden bg-dots-paper hairline-b">
      <div className="container-h pt-14 lg:pt-20 pb-16 lg:pb-20">
        <Reveal>
          <p className="kicker flex items-center gap-3 mb-7">
            <Signal size={14} tone="ink-3" />
            An HarchCorp company — pilot cohort 01 opens early 2027
          </p>
        </Reveal>
        <Reveal delay={60}>
          <h1 className="display-1 text-balance">
            Prove your security
            <br />
            <span className="text-[#44403a]">the way an attacker would.</span>
          </h1>
        </Reveal>

        <div className="mt-12 lg:mt-16 grid lg:grid-cols-[1fr_1.25fr] gap-12 lg:gap-14 items-center">
          <div>
            <Reveal delay={140}>
              <p className="text-[1.125rem] leading-[1.65] text-ink-2 max-w-xl">
                Harch builds autonomous offensive security agents. They attack your applications,
                APIs, code and cloud like a real adversary, chain what they find into attack paths —
                and prove every finding with evidence you can replay yourself.
              </p>
            </Reveal>
            <Reveal delay={220}>
              <div className="mt-9 flex flex-wrap gap-4">
                <Btn href="/contact" dots>Request access</Btn>
                <Btn href="/how-it-works" variant="ghost">How it works</Btn>
              </div>
            </Reveal>
            <Reveal delay={300}>
              <p className="mt-7 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3 leading-relaxed">
                Every finding reproduces · read-only by design · scope in writing
              </p>
              <p className="mt-4">
                <Link
                  href="/writing/the-offensive-turn"
                  className="kicker kicker-acid hover:underline underline-offset-4"
                >
                  Read the letter — why we turned to offense →
                </Link>
              </p>
            </Reveal>
          </div>

          <Reveal delay={180} className="min-w-0">
            <div className="relative">
              <AgentConsole />
              {/* attached annotation: finding of the run */}
              <div className="mt-4 flex items-start gap-4">
                <span className="flex items-center gap-2.5 mt-1.5 shrink-0" aria-hidden="true">
                  <span className="w-2 h-2 rounded-full bg-acid-2" />
                  <span className="w-10 h-px bg-hairline-2" />
                </span>
                <div className="min-w-0">
                  <p className="kicker">Finding 001 — headline result</p>
                  <p className="font-mono text-[0.8125rem] text-ink mt-1.5">
                    IDOR on /api/v1/orders/:id — reproduced with proof · cvss 8.2
                  </p>
                  <p className="mt-1.5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                    Illustrative — Meridian is a fictional target
                  </p>
                </div>
              </div>
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* Positioning strip under the hero */
export function PositioningStrip() {
  const items = [
    {
      n: "01",
      title: "Proof, or it isn't reported",
      text: "A finding only counts when the agent reproduces it end to end. Everything else is dropped.",
      href: "/platform/black-box",
      link: "Black-box pentest",
    },
    {
      n: "02",
      title: "Attack paths, not alert queues",
      text: "Single flaws are noise. Harch chains them into the route an attacker would actually take to your data.",
      href: "/platform/cloud",
      link: "Cloud attack paths",
    },
    {
      n: "03",
      title: "Fixes point at the line",
      text: "Every finding names the file, the line and the change that introduced it — so the right engineer can close it.",
      href: "/platform/white-box",
      link: "White-box analysis",
    },
  ];
  return (
    <section className="bg-paper-2 hairline-b">
      <div className="container-h grid md:grid-cols-3">
        {items.map((it, i) => (
          <Reveal
            key={it.n}
            delay={i * 90}
            className={`py-8 md:py-10 px-0 md:px-8 ${i > 0 ? "hairline-t md:hairline-t-0 md:border-l border-hairline" : ""}`}
          >
            <p className="kicker mb-3">{it.n} — {it.title}</p>
            <p className="text-small text-ink-2 leading-relaxed mb-3">{it.text}</p>
            <a href={it.href} className="kicker kicker-acid hover:underline underline-offset-4">
              {it.link} →
            </a>
          </Reveal>
        ))}
      </div>
    </section>
  );
}
