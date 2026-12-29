import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  FaqBlock,
  HonestyNote,
} from "@/components/page";
import { HeroPair, Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PrReview } from "@/components/mocks/pr-review";
import { McpOrbit } from "@/components/mocks/mcp-orbit";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /integrations — where Harch's findings are being built to land.
   Honesty first: this is the integration surface under construction for pilot
   cohort 01 (early 2027), not a live catalog. Every category below is framed
   as "being built", every chip is a design target, and no third-party logo
   is borrowed — the site's grammar for naming a tool is a mark and a word.
   ========================================================================== */

export const metadata: Metadata = {
  title: { absolute: "Integrations | Harch" },
  description:
    "Where Harch's findings are being built to land: GitHub and GitLab pull requests, read-only AWS, Azure, GCP and Kubernetes roles, Slack, Linear and Jira, and an MCP server for coding agents. Cloud access is read-only — the surface ships with pilot cohort 01.",
  alternates: { canonical: "/integrations" },
};

/* ------------------------------------------------------------- tool chips -- */

type Tool = { name: string; glyph: GlyphName };

const CODE_TOOLS: Tool[] = [
  { name: "GitHub", glyph: "git" },
  { name: "GitLab", glyph: "git" },
];

const CLOUD_TOOLS: Tool[] = [
  { name: "AWS", glyph: "cloud" },
  { name: "Azure", glyph: "cloud" },
  { name: "GCP", glyph: "cloud" },
  { name: "Kubernetes", glyph: "hex" },
];

const TICKET_TOOLS: Tool[] = [
  { name: "Slack", glyph: "packet" },
  { name: "Linear", glyph: "branch" },
  { name: "Jira", glyph: "branch" },
];

const AGENT_TOOLS: Tool[] = [
  { name: "Claude Code", glyph: "terminal" },
  { name: "Cursor", glyph: "window" },
  { name: "Copilot", glyph: "window" },
  { name: "Codex", glyph: "terminal" },
  { name: "MCP", glyph: "route" },
];

/* 05 — the Defend preview surfaces (chantier 193-e). The reference carries a
   fifth category for its Defend product; ours is honest about what Defend is
   today — a designed capability, previewed on /defend, built after the core
   attack loop. The chips name the surfaces, the rows say what each would do. */
const DEFEND_TOOLS: Tool[] = [
  { name: "Monitor mode", glyph: "probe" },
  { name: "Defend mode", glyph: "hex" },
  { name: "Canary routes", glyph: "route" },
  { name: "Session wall", glyph: "window" },
];

const DEFEND_ROWS = [
  {
    n: "01",
    title: "Watch first, then defend",
    text: "Monitor mode reads the traffic and holds every action; Defend mode is the same harness with the guardrails armed. The switch is designed to be yours — one toggle, one rollback, nothing between you and the off switch.",
  },
  {
    n: "02",
    title: "The decoys that answer probes",
    text: "Canary routes are designed to answer an attacker's probe with a plausible lie — while the session is fingerprinted, tagged and rate-limited behind the scenes. Real users never meet them; scanners never forget them.",
  },
  {
    n: "03",
    title: "Sessions, ranked and replayable",
    text: "Every session the wall sees is a row: live, decoyed or refused — the same replay grammar as the attack findings, pointed the other way. The proof standard does not change because the direction did.",
  },
];

/* ---------------------------------------------------------------- content -- */

const CODE_FEATURES = [
  {
    n: "01",
    title: "The comment on the exact line",
    text: "The finding lands as a pull-request comment pinned to the line that introduced it — severity, impact and reproduction in the thread, not behind a portal link.",
  },
  {
    n: "02",
    title: "The fix ready to commit",
    text: "A suggested diff rides with the finding, written the way the code is written. Review it, commit it, merge it — or push back and let the agent answer with the proof.",
  },
  {
    n: "03",
    title: "The gate that waits",
    text: "The merge can be held until the retest replays the original proof and it fails. A finding closes on a failed replay, not on somebody's word.",
  },
];

const CLOUD_ROWS = [
  {
    n: "01",
    title: "One read-only role per account",
    text: "Attach a role that can look and never touch. Harch reads live policy — exposure, identities, permissions, trusts — and joins it into one graph across accounts.",
  },
  {
    n: "02",
    title: "Paths, not alert counts",
    text: "The deliverable is the route an attacker could actually walk across your accounts and clusters, ranked by what it reaches — not a wall of unranked findings.",
  },
  {
    n: "03",
    title: "Nothing deployed, nothing changed",
    text: "No agents in your estate, no write access, ever. The scope is written down before the first read, and the graph is rebuilt from policy, not interviews.",
  },
];

const TICKET_FEATURES = [
  {
    n: "01",
    title: "The ticket with the proof attached",
    text: "A finding files where triage already lives — severity, reproduction and the path it reached carried in the ticket body. The same object the report holds.",
  },
  {
    n: "02",
    title: "Status synced both ways",
    text: "Marked fixed in the tracker, armed for retest in Harch. The replay closes the ticket — and if the flaw comes back, the ticket reopens on its own.",
  },
  {
    n: "03",
    title: "The answer with evidence",
    text: "In chat, the reply is the finding itself: what it reaches, how it reproduces, where it traces to in code. No screenshots of a portal, no 'see attached PDF'.",
  },
];

const AGENT_ROWS = [
  {
    n: "01",
    title: "One MCP server",
    text: "Findings, proofs and retest status are being exposed as tools over MCP — the protocol the coding agents above already speak, in their own context.",
  },
  {
    n: "02",
    title: "The agent that wrote it fixes it",
    text: "Your coding agent reads the finding, drafts the patch and opens the pull request. The retest decides whether it merges — the same standard, applied to the fix.",
  },
  {
    n: "03",
    title: "No claims ahead of testing",
    text: "The named tools are the design targets. Harch claims support for a vendor when the integration is real and tested against them — not before, and not on this page.",
  },
];

const FAQ = [
  {
    q: "Which of these are live today?",
    a: "None of them — and the page would be lying if it implied otherwise. What you see is the integration surface Harch is being built to ship with pilot cohort 01, opening early 2027: the core loop first — findings that reproduce, with proof attached — then the surfaces that act on them. When a named integration is real and tested against the vendor, the status page will say so.",
  },
  {
    q: "Why GitHub and GitLab first?",
    a: "Because depth beats breadth. The review is designed for the real pull-request workflow — a comment on the exact line, a diff ready to commit, a merge gate that waits for the retest. Going deep on two hosts serves that better than going shallow on six. Other hosts arrive as the pilot cohort asks for them.",
  },
  {
    q: "Is cloud access really read-only?",
    a: "Yes — read-only roles per account, no write access, ever. Harch maps what an attacker could reach: exposure, identities, permissions and trusts, joined from live policy into one graph. Nothing is deployed into your estate and nothing is changed in it. The scope is in writing before the first read.",
  },
  {
    q: "What about the tool we use that isn't listed?",
    a: "The delivery layer is designed generic first — a ticket is a title, a body, a severity and an owner, and a finding carries everything each of those needs. Named surfaces arrive as the cohort asks for them. Tell us what your team lives in: the pilot is small enough that your stack shapes the roadmap.",
  },
];

/* ------------------------------------------------------ page-local pieces -- */

/* A tool chip — the site's grammar for naming a third-party tool: one of our
   own marks and a word in mono uppercase. Never a borrowed brand logo. */
function ToolChip({ name, glyph, night = false }: { name: string; glyph: GlyphName; night?: boolean }) {
  return (
    <span
      className={`inline-flex items-center gap-2 border rounded-[2px] px-2.5 py-1.5 font-mono text-[0.6875rem] tracking-[0.1em] uppercase ${
        night
          ? "border-nline bg-night-2 text-cream-2"
          : "border-hairline-2 bg-paper-2/60 text-ink-2"
      }`}
    >
      <Glyph name={glyph} size={12} className={night ? "text-cream-3 shrink-0" : "text-ink-3 shrink-0"} />
      {name}
    </span>
  );
}

/* A category cross-link strip — the bordered link row the compare page uses. */
function CategoryLink({
  href,
  label,
  note,
  night = false,
}: {
  href: string;
  label: string;
  note: string;
  night?: boolean;
}) {
  return (
    <Reveal delay={120} className="mt-10">
      <Link
        href={href}
        className={`group inline-flex items-center gap-3 border rounded-[3px] px-5 py-4 transition-colors ${
          night
            ? "border-nline-2 bg-night-2 hover:border-cream-3"
            : "border-hairline-2 bg-paper hover:border-ink"
        }`}
      >
        <span className={`text-small ${night ? "text-cream-2" : "text-ink-2"}`}>
          <span className={night ? "text-cream" : "text-ink"}>{label}</span> — {note}
        </span>
        <ArrowRight
          className={`${night ? "text-cream-3" : "text-ink-3"} transition-transform group-hover:translate-x-1 shrink-0`}
        />
      </Link>
    </Reveal>
  );
}

/* The closing band — the shared ClosingCta's grammar (pixel band, scatter
   field, centered display, mono pilot line), page-local because this page's
   closing CTA is pointed at the walkthrough (/demo), not /demo. */
function ClosingCta() {
  return (
    <>
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
      <section className="night bg-night relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            Connect one repo.
            <br />
            <span className="text-cream-3">See what it finds.</span>
          </h2>
          <p className="mt-5 text-body muted-2 max-w-xl mx-auto">
            One repository, connected read-only, scope in writing — the smallest honest test of the whole loop. The surfaces on this page arrive with the cohort.
          </p>
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Btn href="/demo" dots>Book the walkthrough</Btn>
            <Btn href="/how-it-works" variant="ghost">How it works</Btn>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
        </div>
      </section>
    </>
  );
}

/* the chips row every category opens with — the tools, plus the status */
function ToolRow({ tools, night = false }: { tools: Tool[]; night?: boolean }) {
  return (
    <Reveal delay={80} className="mb-12 flex flex-wrap items-center gap-2">
      {tools.map((t) => (
        <ToolChip key={t.name} name={t.name} glyph={t.glyph} night={night} />
      ))}
      <Chip tone="neutral" className="ml-1">planned — cohort 01</Chip>
    </Reveal>
  );
}

/* ------------------------------------------------------------------ page -- */

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Integrations", href: "/integrations" },
]);

export default function IntegrationsPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        title="Findings land where you work."
        titleAccent="Harch drafts fixes. You merge."
        sub="Harch's AI agents pentest your apps, review your code and map your cloud. Cloud access is read-only."
        status={{
          tone: "ok",
          label: "Pre-pilot — cohort 01",
          note: "the integration surface being built — no live integrations claimed",
        }}
        ctas={<HeroPair primary="Book the walkthrough" primaryHref="/demo" secondary="See how it works" secondaryHref="/how-it-works" />}
        visual={<PrReview />}
      />

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* 01 — CODE */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="01 — Code"
            title="PR comments on the exact line."
            accent="Fixes ready to commit."
            sub="GitHub and GitLab are the first surfaces being built. The review lands inside the pull request itself, where the change is still cheap to fix — the window above shows the shape of it."
          />
          <ToolRow tools={CODE_TOOLS} />
          <FeatureGrid items={CODE_FEATURES} />
          <CategoryLink href="/products/pr-review" label="Continuous code review" note="the product this surface serves" />
        </div>
      </section>

      {/* 02 — CLOUD */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="02 — Cloud"
            title="Read-only roles."
            accent="One graph."
            sub="AWS, Azure, GCP and Kubernetes — each account connects through a role that can look and never touch, and the estate joins into a single graph instead of four consoles."
          />
          <ToolRow tools={CLOUD_TOOLS} />
          <div className="max-w-3xl hairline-t">
            {CLOUD_ROWS.map((r) => (
              <div key={r.n} className="hairline-b">
                <FeatureRow n={r.n} title={r.title} text={r.text} />
              </div>
            ))}
          </div>
          <CategoryLink href="/products/cloud-security" label="Cloud attack paths" note="the graph this surface feeds" />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* 03 — TICKETS & CHAT */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="03 — Tickets & chat"
            title="Findings filed where"
            accent="triage already lives."
            sub="Slack, Linear and Jira — the finding arrives as a ticket with the proof attached, answers land in the channel with the evidence inline, and closure follows the retest."
          />
          <ToolRow tools={TICKET_TOOLS} night />
          <FeatureGrid night items={TICKET_FEATURES} />
          <CategoryLink href="/how-it-works" label="How a run lands" note="from the first probe to the closed retest" night />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* 04 — AGENTS & DEV TOOLS */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="04 — Agents & dev tools"
            title="Findings and proof,"
            accent="exposed as tools."
            sub="One MCP server is being built so the agents that write your code can read what attacks it — findings, proofs and retest status, delivered as tools in their own context."
          />
          <ToolRow tools={AGENT_TOOLS} />
          <div className="grid lg:grid-cols-[1fr_1.05fr] gap-10 lg:gap-14 items-center">
            <Reveal delay={120} className="min-w-0">
              <McpOrbit />
            </Reveal>
            <div className="min-w-0">
              {AGENT_ROWS.map((r) => (
                <FeatureRow key={r.n} n={r.n} title={r.title} text={r.text} />
              ))}
            </div>
          </div>
          <CategoryLink href="/products/agents" label="Agents & integrations" note="the delivery layer, in depth" />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* 05 — DEFEND, PREVIEW (chantier 193-e) — the fifth category the
          reference carries. Ours says plainly what Defend is: designed,
          previewed on /defend, built after the core attack loop ships. */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="05 — Defend, preview"
            title="The same harness,"
            accent="pointed the other way."
            sub="Defend is the attack loop worn as armor: monitor mode that watches, canary routes that answer probes with lies, a session wall that replays what it refused. The preview below is the design — the capability ships after the core attack loop does."
          />
          <ToolRow tools={DEFEND_TOOLS} night />
          <div className="max-w-3xl hairline-t">
            {DEFEND_ROWS.map((r) => (
              <div key={r.n} className="hairline-b">
                <FeatureRow n={r.n} title={r.title} text={r.text} night />
              </div>
            ))}
          </div>
          <CategoryLink href="/defend" label="The Defend preview" note="the capability page, with the console as designed" night />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      <HonestyNote text="Every surface on this page is being built for pilot cohort 01 — early 2027. Nothing here is a live integration, and we don't claim it is." />

      <FaqBlock items={FAQ} />

      <ClosingCta />
    </>
  );
}
