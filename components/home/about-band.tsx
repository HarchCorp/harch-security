import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";

/* The about band, Atlas edition (chantier 181) — the fake findings table
   is gone; the wide pane is now a real photograph of the workspace that
   builds the engine (credited), and the composed trust-scope object stays
   — Harch's own technical illustration, re-inked to the signal. */

function TrustScope() {
  return (
    <svg viewBox="0 0 400 240" className="w-full h-auto block" role="img" aria-label="The trust scope diagram — the dashed boundary the agent operates inside, the crosshair target, and the read-only evidence ledger">
      <defs>
        <clipPath id="scope-glint-a">
          <rect x="24" y="28" width="352" height="184" rx="2" />
        </clipPath>
      </defs>
      <rect x="24" y="28" width="352" height="184" rx="2" fill="var(--color-paper-2)" stroke="var(--color-hairline-2)" />
      {/* the scope boundary — dashed, the allowed field */}
      <rect x="56" y="52" width="180" height="120" fill="none" stroke="#2244ee" strokeOpacity=".55" strokeWidth="1" strokeDasharray="5 5" />
      {/* the crosshair under test, centered in the scope */}
      <circle cx="146" cy="112" r="26" fill="none" stroke="var(--color-ink-2)" strokeWidth="1" />
      <circle cx="146" cy="112" r="11" fill="none" stroke="var(--color-ink-3)" strokeWidth="1" />
      <line x1="146" y1="76" x2="146" y2="148" stroke="var(--color-ink-2)" strokeWidth="1" />
      <line x1="110" y1="112" x2="182" y2="112" stroke="var(--color-ink-2)" strokeWidth="1" />
      <circle cx="146" cy="112" r="2.5" fill="#2244ee" />
      {/* the assets orbiting the scope — watched, not touched */}
      {[
        [212, 74, 7], [248, 96, 5], [228, 140, 6], [196, 62, 5], [262, 128, 4],
      ].map(([cx, cy, r], i) => (
        <circle key={i} cx={cx} cy={cy} r={r} fill="none" stroke="var(--color-ink-3)" strokeWidth="1" />
      ))}
      <path d="M212 74 L248 96 L228 140 L196 62" fill="none" stroke="var(--color-hairline-2)" strokeWidth="1" />
      {/* the evidence ledger — read-only rows right of the scope */}
      <g>
        {[0, 1, 2, 3].map((i) => (
          <line key={i} x1="276" y1={70 + i * 16} x2={340 - (i % 2) * 22} y2={70 + i * 16} stroke="var(--color-ink-3)" strokeWidth="2" opacity="0.75" />
        ))}
        <rect x="276" y="62" width="72" height="72" fill="none" stroke="var(--color-hairline-2)" />
        <line x1="276" y1="138" x2="348" y2="138" stroke="var(--color-ink-3)" strokeWidth="1" strokeDasharray="2 3" />
        <text x="268" y="154" fontSize="8" fontFamily="var(--font-mono)" letterSpacing="1.1" fill="var(--color-ink-3)">EVIDENCE — READ-ONLY</text>
      </g>
      {/* the corner registration ticks on the scope */}
      {[[56, 52], [236, 52], [56, 172], [236, 172]].map(([x, y], i) => (
        <path key={i} d={`M${x - 5} ${y} h10 M${x} ${y - 5} v10`} stroke="var(--color-ink)" strokeWidth="1" />
      ))}
      {/* the labels */}
      <text x="56" y="44" fontSize="8.5" fontFamily="var(--font-mono)" letterSpacing="1.4" fill="var(--color-ink-2)">SCOPE — IN WRITING</text>
      <text x="56" y="196" fontSize="8.5" fontFamily="var(--font-mono)" letterSpacing="1.4" fill="var(--color-ink-3)">TARGET UNDER TEST</text>
      {/* the glint — the slow diagonal sweep across the field */}
      <g clipPath="url(#scope-glint-a)">
        <rect x="-60" y="18" width="34" height="204" fill="#2244ee" opacity="0.35" className="h-glint" />
      </g>
    </svg>
  );
}

export function AboutBand() {
  return (
    <section className="bg-paper relative">
      <div className="container-h pt-section pb-4">
        <Reveal>
          <div className="grid md:grid-cols-[2fr_1fr] gap-6 md:gap-10 items-start max-w-[76rem] mx-auto min-w-0">
            {/* the wide pane — the real workspace photograph */}
            <div className="min-w-0">
              <PhotoFrame
                src="/media/img/company-about.jpg"
                alt="Modern office workspace photograph"
                tint="soft"
                className="aspect-[16/10]"
              >
                <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-white/85">
                  HarchCorp — the workspace that builds the engine
                </p>
              </PhotoFrame>
            </div>
            {/* the right column — the composed trust object, then the
                19px heading + text beneath */}
            <div className="flex flex-col gap-5 min-w-0">
              <div className="relative min-w-0">
                <TrustScope />
              </div>
              <div className="px-1">
                <h3 className="font-display text-[1.1875rem] text-ink leading-snug">
                  A defensible guest, in writing.
                </h3>
                <p className="mt-2 text-small text-ink-2 leading-relaxed max-w-[336px]">
                  Scope agreed before the run, read-only access to what was named, and every
                  finding held to the proof that reproduces it.
                </p>
              </div>
            </div>
          </div>
        </Reveal>

        {/* the about paragraph — centered, four lines, one link */}
        <Reveal delay={120}>
          <p className="mt-14 mx-auto max-w-[47.5rem] text-center text-[1rem] leading-[1.7] text-ink-2">
            Harch Security (harchsecurity.tech) builds autonomous offensive security
            agents, operated by HarchCorp. The agents attack web applications and APIs
            from the outside, read code the way an attacker reads it, review every
            GitHub pull request before it merges, and map cloud attack paths across AWS,
            Azure, GCP and Kubernetes — and every finding arrives with the proof that
            reproduces it.{" "}
            <Link href="/about" className="text-ink underline underline-offset-4 decoration-hairline-2 hover:decoration-[#2244ee]">
              About Harch
            </Link>
          </p>
        </Reveal>
      </div>
      <div aria-hidden="true" className="h-24 md:h-28" />
    </section>
  );
}
