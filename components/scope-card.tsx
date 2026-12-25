import { Chip } from "@/components/ui";

/* The honest hero aside — fills the right side of PageHero on desktop.
   Everything it says is true today of the engagement model being built;
   nothing here claims a deployed capability. (chantier 126: solutions heroes
   previously left the right half of the first viewport empty.) */

const LINES = [
  { k: "SCOPE", v: "Authorized targets, in writing, before the first probe" },
  { k: "ACCESS", v: "Read-only by construction — write is never requested" },
  { k: "PROOF", v: "Every finding replays end to end, or it is dropped" },
  { k: "RETEST", v: "A finding closes when the fix holds, not before" },
];

export function ScopeCard({ label = "The engagement, in four lines" }: { label?: string }) {
  return (
    <aside className="panel p-6 flex flex-col gap-5">
      <div className="flex items-center justify-between gap-3">
        <p className="kicker">{label}</p>
        <Chip tone="neutral">Pre-pilot</Chip>
      </div>
      <ul className="flex flex-col gap-4">
        {LINES.map((l) => (
          <li key={l.k} className="hairline-t pt-4 first:border-t-0 first:pt-0">
            <p className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">{l.k}</p>
            <p className="mt-1.5 text-[0.875rem] leading-relaxed text-ink-2">{l.v}</p>
          </li>
        ))}
      </ul>
      <p className="mt-auto pt-4 border-t border-hairline font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 leading-relaxed">
        How an engagement runs — the sequence does not change for scale
      </p>
    </aside>
  );
}
