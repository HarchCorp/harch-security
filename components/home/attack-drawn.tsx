import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { PathScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";

/* The attack, drawn (chantier 181) — replaces the old kill-chain section.
   The method told as a cinematic composition: the big path scene on the
   left, the four stations of the run on the right, one real photograph
   carrying the "your data" stakes (data-center roof, credited). No fake
   product UI — the story is the illustration. */

const STATIONS = [
  ["01", "Map the surface", "Every route, role and parameter — the estate as the attacker sees it, ranked by reach."],
  ["02", "Attack like them", "Recon, walk, chain — real techniques against live surfaces, inside the written scope."],
  ["03", "Prove everything", "Request, response, impact, origin line — each finding reproduced, not asserted."],
  ["04", "Guard the fix", "The fix drafted, merged, then retested — a finding only closes when it stays closed."],
];

export function AttackDrawn() {
  return (
    <section className="bg-paper relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <div className="grid lg:grid-cols-[1.1fr_0.9fr] gap-10 lg:gap-16 items-center min-w-0">
          {/* the scene plate — the whole chain on one canvas */}
          <Reveal className="min-w-0 order-2 lg:order-1">
            <div className="relative">
              <div className="media-frame aspect-[16/10] bg-paper-2 w-full">
                <PathScene className="absolute inset-0 w-full h-full" />
              </div>
              {/* the photo chip — the stakes, carried by a real photograph */}
              <div className="hidden sm:block absolute -bottom-7 -right-3 lg:-right-7 w-[28%]">
                <PhotoFrame
                  src="/media/img/cat-data.jpg"
                  alt="Data center roof photograph"
                  tint="soft"
                  scrim
                  className="aspect-[4/3] !shadow-[0_18px_40px_-16px_rgba(26,24,50,0.4)]"
                >
                  <p className="absolute left-3 bottom-2.5 z-[3] font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(11,16,36,0.9)]">
                    your data
                  </p>
                </PhotoFrame>
              </div>
            </div>
          </Reveal>

          {/* the four stations */}
          <div className="order-1 lg:order-2 min-w-0">
            <Reveal>
              <p className="pill-tag">The method</p>
              <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
                The whole chain,
                <br />
                drawn end&nbsp;to&nbsp;end.
              </h2>
              <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2 max-w-[30rem]">
                A pentest is a story with four stations. The agents run all of
                them — and you watch every step with the evidence attached.
              </p>
            </Reveal>

            <div className="mt-8 space-y-0 min-w-0">
              {STATIONS.map(([n, t, b], i) => (
                <Reveal key={n} delay={i * 90}>
                  <div className="flex gap-4 py-4 border-b border-hairline last:border-b-0 group min-w-0">
                    <span className="num-badge !mt-0.5 flex-none">{n}</span>
                    <div className="min-w-0">
                      <h3 className="font-display font-medium text-[1.0625rem] text-ink">{t}</h3>
                      <p className="mt-1 text-small text-ink-2 leading-relaxed">{b}</p>
                    </div>
                  </div>
                </Reveal>
              ))}
            </div>

            <Reveal delay={120}>
              <div className="mt-7 flex flex-wrap gap-3">
                <Btn href="/how-it-works" variant="primary" arrow>
                  How a run works
                </Btn>
                <Link href="/blog/the-offensive-turn" className="btn btn-ghost">
                  Read the letter
                </Link>
              </div>
            </Reveal>
          </div>
        </div>
      </div>
    </section>
  );
}
