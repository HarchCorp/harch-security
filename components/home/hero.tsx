import { Btn, Signal } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { ConsoleApp } from "@/components/mocks/console-app";
import { SignalField } from "@/components/fx/signal-field";
import Link from "next/link";

export function Hero() {
  return (
    <section className="relative overflow-hidden bg-dots-paper hairline-b">
      {/* the signal field — ambient ink-halftone waves with acid live cells.
          Chantier 132: the field is the atmosphere, not a background tint —
          presence up, fade retargeted to the headline only. */}
      <SignalField />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "linear-gradient(to bottom, color-mix(in srgb, var(--color-paper) 30%, transparent) 0%, color-mix(in srgb, var(--color-paper) 8%, transparent) 34%, transparent 58%)" }}
      />
      <div className="container-h relative pt-6 lg:pt-10 text-center">
        <p className="kicker inline-flex items-center justify-center gap-3 mb-4 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
          <Signal size={14} tone="ink-3" className="h-blink" />
          An HarchCorp company — pilot cohort 01 opens early 2027
        </p>

        <h1 className="display-1 !text-[clamp(2.6rem,6vw,5.5rem)] text-balance">
          <span className="block h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
            Prove your security
          </span>
          <span className="block h-rise text-[#413d35]" style={{ "--d": "220ms" } as React.CSSProperties}>
            the way an attacker would.
          </span>
        </h1>

        <p className="mt-5 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-[54rem] mx-auto h-rise" style={{ "--d": "320ms" } as React.CSSProperties}>
          Harch builds autonomous offensive security agents. They attack your applications,
          APIs, code and cloud like a real adversary, chain findings into attack paths —
          and prove every one with evidence you can replay yourself.
        </p>

        <div className="mt-6 flex flex-wrap justify-center gap-4 h-rise" style={{ "--d": "420ms" } as React.CSSProperties}>
          <Btn href="/contact" dots>Request access</Btn>
          <Btn href="/how-it-works" variant="ghost">How it works</Btn>
        </div>

        <p className="mt-4 flex flex-wrap items-center justify-center gap-x-3 gap-y-2 h-rise" style={{ "--d": "520ms" } as React.CSSProperties}>
          <span className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3">
            Every finding reproduces · read-only by design · scope in writing
          </span>
          <span className="font-mono text-ink-3" aria-hidden="true">·</span>
          <Link
            href="/writing/the-offensive-turn"
            className="kicker kicker-acid hover:underline underline-offset-4"
          >
            The letter — why we turned to offense →
          </Link>
        </p>

        {/* the console — the product you can almost touch.
            Chantier 132: one oversized window, centered, running past the
            fold — the viewport itself crops the frame, the floating evidence
            cards break its edges, and the signal field runs on behind it. */}
        <div className="relative mt-8 h-rise" style={{ "--d": "260ms" } as React.CSSProperties}>
          <div className="mx-auto w-full max-w-[980px]">
            <ConsoleApp />
          </div>
          <p className="mt-6 pb-12 lg:pb-16 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 text-center">
            Illustrative — the Harch console on Meridian, a fictional target
          </p>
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
