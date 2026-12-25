import { Btn, Signal } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { ConsoleApp } from "@/components/mocks/console-app";
import { SignalField } from "@/components/fx/signal-field";
import Link from "next/link";

export function Hero() {
  return (
    /* The night hero — the reference's dark hero grammar: a near-black field
       with drifting halftone waves, two soft radial glows for depth, a
       skewed dither streak on the right edge, centered display at the
       measured 64px/500 scale, and the white window breaking the fold. */
    <section className="night relative overflow-hidden bg-night hairline-b">
      <SignalField tone="night" />
      {/* depth — the two radial glows */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          background:
            "radial-gradient(900px 480px at 78% 52%, rgba(255,255,255,0.15), transparent 62%), radial-gradient(720px 420px at 6% 86%, rgba(255,255,255,0.09), transparent 58%)",
        }}
      />
      {/* the dither streak — a skewed dot band fading toward the fold */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute right-0 top-24 hidden lg:block h-[560px] w-[380px] bg-dots-night-dense"
        style={{
          transform: "skewY(-24deg)",
          maskImage: "linear-gradient(90deg, transparent, black 62%)",
          WebkitMaskImage: "linear-gradient(90deg, transparent, black 62%)",
          opacity: 0.75,
        }}
      />
      <div className="container-h relative pt-8 lg:pt-12 text-center">
        {/* the badge — bracket-framed like the reference's trust badge */}
        <div className="relative inline-flex mb-5 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
          <Corners className="hidden sm:block" color="var(--color-cream-2)" offset={-5} />
          <p className="kicker flex items-center justify-center gap-3 px-3">
            <Signal size={14} tone="cream" className="h-blink" />
            An HarchCorp company — pilot cohort 01 opens early 2027
          </p>
        </div>

        <h1 className="display-1 !text-[clamp(2.375rem,4.45vw,4rem)] text-cream text-balance">
          <span className="block h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
            Prove your security
          </span>
          <span className="block h-rise text-cream-2" style={{ "--d": "220ms" } as React.CSSProperties}>
            the way an attacker would.
          </span>
        </h1>

        <p className="mt-6 text-[1.0625rem] leading-[1.6] text-cream-2 max-w-[40rem] mx-auto h-rise" style={{ "--d": "320ms" } as React.CSSProperties}>
          Harch builds autonomous offensive security agents — they attack your apps,
          APIs, code and cloud like a real adversary, and prove every finding with
          evidence you can replay yourself.
        </p>

        <div className="mt-7 flex flex-wrap justify-center gap-4 h-rise" style={{ "--d": "420ms" } as React.CSSProperties}>
          <Btn href="/contact" dots>Request access</Btn>
          <Btn href="/how-it-works" variant="ghost">How it works</Btn>
        </div>

        <p className="mt-5 flex flex-wrap items-center justify-center gap-x-3 gap-y-2 h-rise" style={{ "--d": "520ms" } as React.CSSProperties}>
          <span className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-2">
            Every finding reproduces · read-only by design · scope in writing
          </span>
          <Link
            href="/writing/the-offensive-turn"
            className="kicker kicker-acid hover:underline underline-offset-4"
          >
            The letter — why we turned to offense →
          </Link>
        </p>

        {/* the console — the white window over the night field, running past
            the fold; the viewport crops the frame. */}
        <div className="relative mt-9 h-rise" style={{ "--d": "260ms" } as React.CSSProperties}>
          <div className="mx-auto w-full max-w-[980px]">
            <ConsoleApp />
          </div>
          <p className="mt-6 pb-12 lg:pb-16 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3 text-center">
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
            <Corners color={i === 0 ? "var(--color-ink)" : "var(--color-hairline-2)"} className="hidden md:block" />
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
