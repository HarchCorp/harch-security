import Link from "next/link";
import { Reveal } from "@/components/reveal";

/* The about band — the reference's closing light band: the media block of
   screenshot panes framed by selection-handle squares (the design-tool
   framing detail), then the centered four-line about paragraph with its
   one link. The panes carry the product's own surfaces: the console's
   findings table and the crosshatch of the kill chain's field. */

function Handle({ x, y }: { x: "l" | "r"; y: "t" | "b" }) {
  const cx = x === "l" ? "-4px" : "calc(100% - 4px)";
  const cy = y === "t" ? "-4px" : "calc(100% - 4px)";
  return <i aria-hidden="true" className="absolute w-[9px] h-[9px] bg-ink" style={{ left: cx, top: cy }} />;
}

export function AboutBand() {
  return (
    <section className="bg-paper relative">
      <div className="container-h pt-section pb-4">
        {/* the media block — two panes, selection handles on each */}
        <Reveal>
          <div className="grid md:grid-cols-[1.9fr_1fr] gap-4 max-w-[76rem] mx-auto">
            <div className="relative border border-hairline-2 bg-white">
              <Handle x="l" y="t" /><Handle x="r" y="t" /><Handle x="l" y="b" /><Handle x="r" y="b" />
              {/* the console surface — the product's own findings table */}
              <div className="px-6 py-5">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 mb-4">
                  Surface › Findings <span className="text-hairline-2">·</span> last swept 2h ago
                </p>
                <div className="space-y-2.5">
                  {[
                    ["01", "IDOR on /api/v1/orders/:id", "reproduced with proof", "err"],
                    ["02", "Exports bucket grants public read", "reproduced with proof", "warn"],
                    ["03", "coupon applied twice at checkout", "dropped — never reproduced", "mute"],
                  ].map(([n, t, s, tone]) => (
                    <div key={n} className="flex items-center gap-4 border-b border-hairline pb-2.5">
                      <span className="font-mono text-[0.625rem] text-ink-3">{n}</span>
                      <span className="font-mono text-[0.75rem] text-ink truncate">{t}</span>
                      <span
                        className={`ml-auto shrink-0 font-mono text-[0.5625rem] tracking-[0.1em] uppercase ${
                          tone === "err" ? "text-err" : tone === "warn" ? "text-warn" : "text-ink-3/60 line-through decoration-ink-3/40"
                        }`}
                      >
                        {s}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
            <div className="flex flex-col gap-4">
              {/* the lattice pane — the field's crosshatch fading into dots */}
              <div
                className="relative h-[132px] border border-hairline-2 bg-paper-2"
                style={{
                  backgroundImage:
                    "repeating-linear-gradient(45deg, transparent 0 9px, var(--color-paper-3) 9px 10px), repeating-linear-gradient(-45deg, transparent 0 9px, var(--color-paper-3) 9px 10px)",
                  maskImage: "radial-gradient(120% 120% at 70% 20%, black 30%, transparent 92%)",
                  WebkitMaskImage: "radial-gradient(120% 120% at 70% 20%, black 30%, transparent 92%)",
                }}
              />
              <div className="relative flex-1 border border-hairline-2 bg-white">
                <Handle x="l" y="t" /><Handle x="r" y="b" />
                <p className="px-4 py-3 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3">
                  Report — F-001 · CVSS 8.2 · proven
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
