import { Reveal } from "@/components/reveal";

/* ============================================================================
   Integrations — the delivery surface as a grid of ten tiles (chantier 189).
   The reference's tile grid, kept honest: Harch is pre-pilot, so every tile
   carries "planned" rather than pretending a live sync exists. Text tiles in
   the house mono — no third-party logo assets on the page.
   ========================================================================== */

const SURFACES = [
  { name: "GitHub", kind: "repositories" },
  { name: "GitLab", kind: "repositories" },
  { name: "Bitbucket", kind: "repositories" },
  { name: "Linear", kind: "tickets" },
  { name: "Jira", kind: "tickets" },
  { name: "Slack", kind: "chat" },
  { name: "Claude Code", kind: "coding agents · MCP" },
  { name: "Cursor", kind: "coding agents · MCP" },
  { name: "Copilot", kind: "coding agents · MCP" },
  { name: "Terminal", kind: "harch cli" },
];

export function IntegrationsGrid() {
  return (
    <div>
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-px border border-hairline bg-hairline">
        {SURFACES.map((s, i) => (
          <Reveal key={s.name} delay={i * 40} className="bg-paper">
            <div className="group h-full min-h-[104px] flex flex-col justify-between gap-3 p-4 transition-colors duration-150 hover:bg-paper-2">
              <span className="flex items-center justify-between">
                <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                  planned
                </span>
                <span
                  aria-hidden="true"
                  className="w-1.5 h-1.5 bg-hairline-2 transition-colors duration-150 group-hover:bg-acid-2"
                />
              </span>
              <span>
                <span className="block font-display text-[0.9375rem] leading-snug text-ink">
                  {s.name}
                </span>
                <span className="mt-1 block font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
                  {s.kind}
                </span>
              </span>
            </div>
          </Reveal>
        ))}
      </div>
      <Reveal delay={200}>
        <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Planned surfaces — delivery ships after the core loop proves out; the status page tracks what exists today
        </p>
      </Reveal>
    </div>
  );
}
