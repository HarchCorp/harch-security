import Link from "next/link";
import { Reveal } from "@/components/reveal";

/* The about band — the reference's closing light band, recomposed to its
   measured grammar (chantier 142, A1-05/A2-06): an ASYMMETRIC 800/400
   grid — the console's findings table on the wide pane, and a composed
   technical object on the right (the trust scope: the dashed scope
   boundary, the crosshair under test, the orbiting assets, the glint)
   with its 19px heading and 336px of text beneath. Selection handles
   frame both panes — the design-tool framing detail. Mobile keeps the
   composed object (the reference invests its mobile height here, not in
   stacked text). */

function Handle({ x, y }: { x: "l" | "r"; y: "t" | "b" }) {
  const cx = x === "l" ? "-4px" : "calc(100% - 4px)";
  const cy = y === "t" ? "-4px" : "calc(100% - 4px)";
  return <i aria-hidden="true" className="absolute w-[9px] h-[9px] bg-ink" style={{ left: cx, top: cy }} />;
}

/* the trust scope object — Harch's own technical illustration: what the
   agent is allowed to touch (the dashed boundary), what it watches (the
   crosshair), what it never crosses (the lock tick), drawn in the
   graphite ramp with a slow glint across the field. */
function TrustScope() {
  return (
    <svg viewBox="0 0 400 240" className="w-full h-auto block" role="img" aria-label="The trust scope diagram — the dashed boundary the agent operates inside, the crosshair target, and the read-only evidence ledger">
      <defs>
        <clipPath id="scope-clip">
          <rect x="24" y="28" width="352" height="184" rx="2" />
        </clipPath>
        <clipPath id="scope-glint">
          <rect x="24" y="28" width="352" height="184" rx="2" />
        </clipPath>
      </defs>
      <rect x="24" y="28" width="352" height="184" rx="2" fill="var(--color-paper-2)" stroke="var(--color-hairline-2)" />
      {/* the scope boundary — dashed, the allowed field */}
      <rect x="56" y="52" width="180" height="120" fill="none" stroke="var(--color-ink-2)" strokeWidth="1" strokeDasharray="5 5" />
      {/* the crosshair under test, centered in the scope */}
      <circle cx="146" cy="112" r="26" fill="none" stroke="var(--color-ink-2)" strokeWidth="1" />
      <circle cx="146" cy="112" r="11" fill="none" stroke="var(--color-ink-3)" strokeWidth="1" />
      <line x1="146" y1="76" x2="146" y2="148" stroke="var(--color-ink-2)" strokeWidth="1" />
      <line x1="110" y1="112" x2="182" y2="112" stroke="var(--color-ink-2)" strokeWidth="1" />
      <circle cx="146" cy="112" r="2.5" fill="var(--color-ink)" />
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
      <g clipPath="url(#scope-glint)">
        <rect x="-60" y="18" width="34" height="204" fill="var(--color-acid)" opacity="0.4" className="h-glint" />
      </g>
    </svg>
  );
}

export function AboutBand() {
  return (
    <section className="bg-paper relative">
      <div className="container-h pt-section pb-4">
        {/* the media block — the asymmetric 800/400 grammar: the wide
            console pane, then the composed trust object with its
            heading + text beneath */}
        <Reveal>
          <div className="grid md:grid-cols-[2fr_1fr] gap-6 md:gap-10 items-start max-w-[76rem] mx-auto">
            <div className="relative border border-hairline-2 bg-white">
              <Handle x="l" y="t" /><Handle x="r" y="t" /><Handle x="l" y="b" /><Handle x="r" y="b" />
              {/* the console surface — the product's own findings table */}
              <div className="px-6 py-5">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 mb-4 flex items-center gap-2">
                  {/* chantier 187 (D) — the sweep is live: the pool says
                      "2h ago", the dot says it runs */}
                  <i className="w-[5px] h-[5px] rounded-full bg-[var(--color-ok)] h-blink inline-block" aria-hidden="true" />
                  Surface › Findings <span className="text-hairline-2">·</span> last swept 2h ago
                </p>
                <div className="space-y-2.5">
                  {[
                    ["01", "IDOR on /api/v1/orders/:id", "reproduced with proof", "warn"],
                    ["02", "Exports bucket grants public read", "reproduced with proof", "err"],
                    ["03", "coupon applied twice at checkout", "dropped — never reproduced", "mute"],
                  ].map(([n, t, s, tone]) => (
                    <div key={n} className="evrow -mx-2 px-2 flex items-center gap-4 border-b border-hairline pb-2.5">
                      <span className="font-mono text-[0.625rem] text-ink-3">{n}</span>
                      <span className="font-mono text-[0.75rem] text-ink truncate">{t}</span>
                      <span
                        className={`ml-auto shrink-0 font-mono text-[0.5625rem] tracking-[0.1em] uppercase flex items-center gap-1.5 ${
                          tone === "err" ? "text-err" : tone === "warn" ? "text-warn" : "text-ink-3/60 line-through decoration-ink-3/40"
                        }`}
                      >
                        <span className="ev-arrow" aria-hidden="true">→</span>
                        {s}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
            {/* the right column — the composed trust object, then the
                19px heading + 336px of text (the reference's
                illustrated-trust grammar) */}
            <div className="flex flex-col gap-5">
              <div className="relative">
                <Handle x="l" y="t" /><Handle x="r" y="b" />
                <TrustScope />
              </div>
              <div className="px-1">
                <h3 className="font-display text-[1.1875rem] text-ink leading-snug">
                  A defensible guest, in writing.
                </h3>
                <p className="mt-2 text-small muted-2 leading-relaxed max-w-[336px]">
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
            reproduces it. <Link href="/about" className="text-ink underline underline-offset-4 decoration-hairline-2 hover:decoration-ink">About Harch</Link>
          </p>
        </Reveal>
      </div>
      {/* the band's own weight — whitespace as composition */}
      <div aria-hidden="true" className="h-28 md:h-32" />
    </section>
  );
}
