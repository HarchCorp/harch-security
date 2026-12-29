import { Reveal } from "@/components/reveal";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";

/* ScannerClasses (chantier 185) — the classes scanners can't reach, kept as a
   concept and cleaned of every fake route: three real finding classes, phrased
   generically, as plain atlas-cards. No verb+route boxes, no fake request
   text — the class names and the shape of the proof are the content. Renders
   on night sections (both hosts are night bands), so the ink tones are the
   cream set.
   
   Chantier 186 — the cards gain the cursor-tracked warm field
   (SpotlightGrid + SpotCard) and the registration ticks. Content untouched. */

const CLASSES = [
  {
    n: "01",
    title: "IDOR on object references",
    text: "The endpoint checks the session but never the owner — one tenant asks for another tenant's object and the response hands it over. Proven with two sessions and one object, not guessed from a pattern.",
  },
  {
    n: "02",
    title: "Mass assignment on parameters",
    text: "The request body carries a field the interface never offered — a role, a price, a flag — and the model accepts it. Authority the session never held, arriving as ordinary input.",
  },
  {
    n: "03",
    title: "Chained business-logic flaws",
    text: "Two harmless flaws in sequence become one that is not: a limit bent, then a refund replayed. No single line is wrong — the chain is, and it takes an attacker's intent to walk it.",
  },
] as const;

export function ScannerClasses({ className = "" }: { className?: string }) {
  return (
    <SpotlightGrid className={`grid md:grid-cols-3 gap-4 min-w-0 ${className}`}>
      {CLASSES.map((c, i) => (
        <Reveal key={c.n} delay={i * 90} className="min-w-0">
          <SpotCard className="atlas-card h-full p-5 md:p-6 flex flex-col gap-3 min-w-0">
            <span aria-hidden="true" className="tick tick-tl" />
            <span aria-hidden="true" className="tick tick-br" />
            <p className="font-mono text-[0.75rem] text-cream-3">{c.n}</p>
            <p className="font-display text-[1.0625rem] text-cream leading-snug">{c.title}</p>
            <p className="text-small text-cream-2/85 leading-relaxed">{c.text}</p>
          </SpotCard>
        </Reveal>
      ))}
    </SpotlightGrid>
  );
}
