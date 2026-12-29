"use client";

import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";

/* Chantier 186 — the company ledger, alive. The facts band keeps its
   spec-sheet geometry (the hairline grid, the paper cells) and gains the
   living layer: the grid is a SpotlightGrid, each cell a SpotCard under
   the cursor's warm field, and the mono fact labels resolve from
   mechanical glyphs on hover. Client component: /about keeps its metadata
   and stays server; the facts data crosses the boundary as plain pairs.
   The page's own Reveal wrapper keeps the band's original entrance. */

export function FactsLedger({ facts }: { facts: [string, string][] }) {
  return (
    <SpotlightGrid className="grid sm:grid-cols-2 lg:grid-cols-4 gap-px border border-hairline-2 bg-hairline-2 items-stretch">
      {facts.map(([k, v]) => (
        <SpotCard key={k} className="bg-paper p-6 lg:p-7 min-w-0">
          <p data-fx-host className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-ink-3">
            <Scramble text={k} trigger="hover" duration={420} />
          </p>
          <p className="font-display text-[1.0625rem] leading-[1.45] text-ink mt-3">{v}</p>
        </SpotCard>
      ))}
    </SpotlightGrid>
  );
}
