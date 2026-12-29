"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { ReconScene, OrbitScene, PathScene } from "@/components/fx/atlas-scenes";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Tilt } from "@/components/fx/tilt";
import { DrawIn } from "@/components/fx/draw-in";
import { TextSplit } from "@/components/fx/text-split";

/* The statement band (chantier 181 → 186: the ways, alive). One agent,
   three ways in — each card now leans into the pointer (Tilt), carries a
   cursor-tracked warm field (Spotlight), and draws its own scene stroke by
   stroke when it enters the fold (DrawIn). The heading rises word by word.
   The line-art is the story; the interaction is the hum under it. */

const WAYS = [
  {
    index: "01",
    kicker: "From the outside",
    title: "Black-box pentest",
    body: "Your live application, attacked from the outside — the agent walks it like an adversary with no credentials and proves what it finds.",
    href: "/products/black-box-pentest",
    Scene: ReconScene,
    sceneLabel: "Recon illustration: a radar sweep surfacing contacts",
  },
  {
    index: "02",
    kicker: "From the inside",
    title: "White-box & code",
    body: "The same code an attacker would read, read line by line — the origin of every weakness traced to its commit, the fix drafted.",
    href: "/products/white-box-pentest",
    Scene: OrbitScene,
    sceneLabel: "Agents illustration: specialist agents orbiting the Harch signal",
  },
  {
    index: "03",
    kicker: "From the cloud",
    title: "Cloud attack paths",
    body: "IAM, buckets, routes — the combinations that quietly reach your data, joined into ranked attack paths you can act on.",
    href: "/products/cloud-security",
    Scene: PathScene,
    sceneLabel: "Attack path illustration: the route an attacker would really take, lighting up",
  },
];

export function Statement() {
  return (
    <section className="bg-paper-2 relative overflow-hidden">
      <div className="container-h pt-16 md:pt-24 pb-16 md:pb-24">
        <h2 className="display-2 !text-[clamp(2rem,3.33vw,3rem)] !tracking-[-0.0271em] !leading-[1.125] text-ink max-w-[46rem]">
          <TextSplit text="One agent. Three ways in." step={70} as="span" />
          <br />
          <span className="text-ink-3">
            <TextSplit text="Outside, inside, and up in the cloud." step={40} delay={280} as="span" />
          </span>
        </h2>

        <SpotlightGrid className="mt-10 md:mt-14 grid md:grid-cols-3 gap-5 min-w-0">
          {WAYS.map((w, i) => (
            <Reveal key={w.index} delay={i * 110} className="min-w-0">
              <Tilt max={4} className="h-full">
                <Link href={w.href} className="group block h-full min-w-0">
                  <SpotCard className="atlas-card block h-full overflow-hidden min-w-0">
                    {/* the scene plate — drawn into view */}
                    <div className="relative aspect-[16/10] bg-paper border-b border-hairline overflow-hidden">
                      <DrawIn dur={1400}>
                        <w.Scene className="absolute inset-0 w-full h-full transition-transform duration-700 group-hover:scale-[1.05]" />
                      </DrawIn>
                      {/* the corner ticks — the plate's registration marks */}
                      <span aria-hidden="true" className="tick tick-tl" />
                      <span aria-hidden="true" className="tick tick-br" />
                    </div>
                    <div className="p-5 md:p-6 min-w-0">
                      <div className="flex items-center gap-3">
                        <span className="num-badge">{w.index}</span>
                        <p className="kicker !text-[0.625rem]">{w.kicker}</p>
                      </div>
                      <h3 className="mt-3.5 font-display font-medium text-[1.3125rem] text-ink leading-tight">
                        {w.title}
                      </h3>
                      <p className="mt-2 text-small text-ink-2 leading-relaxed">{w.body}</p>
                      <p className="mt-4 inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink">
                        See the way in
                        <ArrowRight className="h-3.5 w-3.5 transition-transform duration-200 group-hover:translate-x-1" />
                      </p>
                    </div>
                  </SpotCard>
                </Link>
              </Tilt>
            </Reveal>
          ))}
        </SpotlightGrid>
      </div>
    </section>
  );
}
