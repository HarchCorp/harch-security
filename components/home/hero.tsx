import { Btn, Signal } from "@/components/ui";
import { ConsoleApp } from "@/components/mocks/console-app";
import { Corners } from "@/components/fx/corners";
import { SignalField } from "@/components/fx/signal-field";
import Link from "next/link";

export function Hero() {
  return (
    <section className="relative overflow-hidden bg-dots-paper hairline-b">
      {/* the signal field — ambient ink-halftone waves with acid live cells */}
      <SignalField />
      {/* soft top fade — keeps the headline crisp without washing the waves */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "linear-gradient(to bottom, color-mix(in srgb, var(--color-paper) 92%, transparent) 0%, color-mix(in srgb, var(--color-paper) 55%, transparent) 26%, transparent 48%)" }}
      />
      <div className="container-h relative pt-14 lg:pt-20 pb-20 lg:pb-24">
        <p className="kicker flex items-center gap-3 mb-7 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
          <Signal size={14} tone="ink-3" className="h-blink" />
          An HarchCorp company — pilot cohort 01 opens early 2027
        </p>

        <h1 className="display-1 text-balance">
          <span className="block h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
            Prove your security
          </span>
          <span className="block h-rise text-[#44403a]" style={{ "--d": "220ms" } as React.CSSProperties}>
            the way an attacker would.
          </span>
        </h1>

        <div className="mt-12 lg:mt-16 grid lg:grid-cols-[1fr_1.35fr] gap-12 lg:gap-14 items-center">
          <div>
            <p className="text-[1.125rem] leading-[1.65] text-ink-2 max-w-xl h-rise" style={{ "--d": "320ms" } as React.CSSProperties}>
              Harch builds autonomous offensive security agents. They attack your applications,
              APIs, code and cloud like a real adversary, chain what they find into attack paths —
              and prove every finding with evidence you can replay yourself.
            </p>
            <div className="mt-9 flex flex-wrap gap-4 h-rise" style={{ "--d": "420ms" } as React.CSSProperties}>
              <Btn href="/contact" dots>Request access</Btn>
              <Btn href="/how-it-works" variant="ghost">How it works</Btn>
            </div>
            <div className="mt-7 h-rise" style={{ "--d": "520ms" } as React.CSSProperties}>
              <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3 leading-relaxed">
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
            </div>
          </div>

          {/* the console — the product you can almost touch */}
          <div className="min-w-0 relative pb-10 lg:pb-6 h-rise" style={{ "--d": "260ms" } as React.CSSProperties}>
            <ConsoleApp />
            <p className="mt-7 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 text-right">
              Illustrative — the Harch console on Meridian, a fictional target
            </p>
          </div>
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
          <div
            key={it.n}
            className={`relative py-8 md:py-10 px-0 md:px-8 ${i > 0 ? "hairline-t md:hairline-t-0 md:border-l border-hairline" : ""}`}
          >
            <Corners color={i === 0 ? "var(--color-acid-2)" : "var(--color-hairline-2)"} className="hidden md:block" />
            <p className="kicker mb-3">{it.n} — {it.title}</p>
            <p className="text-small text-ink-2 leading-relaxed mb-3">{it.text}</p>
            <a href={it.href} className="kicker kicker-acid hover:underline underline-offset-4">
              {it.link} →
            </a>
          </div>
        ))}
      </div>
    </section>
  );
}
