import type { Metadata } from "next";
import { Reveal } from "@/components/reveal";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { PixelField } from "@/components/fx/pixel-field";
import { SectionHead, ClosingCta } from "@/components/page";
import { DeskShell } from "@/components/desk/desk-shell";

export const metadata: Metadata = {
  title: "The engagement desk — the customer's side of the record",
  description:
    "Work one Harch engagement from the customer's side: define and authorize the scope, follow the operation while it runs, review and challenge findings, receive the evidence package, export it into your pipeline, and watch every retest. A working reference implementation — Meridian is a fictional target; the format is the product being built for cohort 01.",
  alternates: { canonical: "/desk" },
};

/* ============================================================================
   /desk — the engagement desk. The customer's side of the record: the same
   HR-041 the run record tells, seen from the other side of the table. Seven
   stations — scope · attestation · follow · review · evidence · export ·
   retest — one working surface, hash-routed, drawn entirely from canon.ts.
   Below the desk: the honesty block (what is demonstrated vs what is being
   built — the distinction this page exists to keep honest), the cross-links,
   the close.
   ========================================================================== */

export default function DeskPage() {
  return (
    <>
      {/* ------------------------------------------------------------- hero --
          the run record's grammar: the night field, the centered display, then
          the platform window in flow — here the window is the desk itself. */}
      <section className="night bg-night relative overflow-hidden">
        <PixelField variant="hero" beamDeg={24} />
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0"
          style={{
            background:
              "radial-gradient(760px 420px at 50% 24%, rgba(255,255,255,0.11), transparent 62%), radial-gradient(820px 560px at 12% 92%, rgba(255,255,255,0.14), transparent 64%)",
          }}
        />
        <div className="container-h relative z-[2] pt-14 lg:pt-20 pb-10 lg:pb-14 text-center">
          <div className="relative inline-flex mb-6 h-rise" style={{ "--d": "40ms" } as React.CSSProperties}>
            <Corners className="hidden sm:block" color="var(--color-cream-2)" offset={-6} />
            <p className="flex items-center justify-center gap-2.5 px-3.5 font-mono text-[0.75rem] tracking-[0.08em] uppercase text-cream-2">
              <span className="hidden sm:inline">The engagement desk — reference implementation, illustrative</span>
              <span className="sm:hidden">The engagement desk</span>
            </p>
          </div>
          <h1 className="display-xl text-cream text-balance mx-auto h-rise" style={{ "--d": "120ms" } as React.CSSProperties}>
            The other side
            <br />
            <span className="text-[#c5c7cd]">of the table.</span>
          </h1>
          <p
            className="mt-6 text-[1.0625rem] leading-[1.65] text-cream-2 max-w-[40rem] mx-auto h-rise"
            style={{ "--d": "220ms" } as React.CSSProperties}
          >
            This is what using Harch looks like: the scope you write and authorize, the boundary the
            machine can prove it respected, the operation you follow while it runs, the findings you
            review and challenge, the evidence you receive, the files you export — and the retest that
            never takes a human&apos;s word.
          </p>
          <p
            className="mt-7 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-2 h-rise"
            style={{ "--d": "300ms" } as React.CSSProperties}
          >
            Illustrative — Meridian is a fictional target · the workflow is the format being built for cohort 01
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------ the desk -- */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h pt-10 lg:pt-14 pb-16 lg:pb-20">
          <Reveal>
            <DeskShell />
          </Reveal>
          <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            Illustrative — one source of truth, the same HR-041 as the run record, the report and the console · nothing stored, nothing sent
          </p>
        </div>
      </section>

      {/* ------------------------------------------- the honesty block --
          the mandate's own principle, first-class: demonstrated vs being built */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="the honesty block"
            title="What this desk demonstrates."
            accent="And what it does not."
            sub="A simulated workflow must never pass for a real capability. This block is the boundary, stated in one place: the left column exists and works today; the right column is what cohort 01 is for. Nothing on this page pretends a customer sat here."
          />
          <Reveal>
            <div className="grid md:grid-cols-2 gap-5">
              {/* demonstrated now */}
              <div className="border border-hairline rounded-[3px] bg-paper-2 overflow-hidden">
                <div className="px-5 py-3 border-b border-hairline bg-paper flex items-center justify-between gap-3">
                  <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">demonstrated now — real today</p>
                  <Chip tone="ok">works in your browser</Chip>
                </div>
                <ul className="px-5 py-4 divide-y divide-hairline/60">
                  {[
                    "The complete customer workflow as a working reference implementation — scope, attestation, follow, review, evidence, export, retest — every control on the desk actually functions.",
                    "The export generators are real: the JSON, CSV and Markdown files are generated in your browser, from the public demonstration corpus, and download as files.",
                    "Every number on the desk traces to the corpus (canon.ts) — one file, in the open repo, versioned in git.",
                    "The formats — the scope object, the attestation letter, the finding package — are published specs, judgeable against the industry's equivalents.",
                  ].map((t) => (
                    <li key={t.slice(0, 24)} className="py-3 text-[0.875rem] text-ink-2 leading-[1.6] first:pt-0 last:pb-0">
                      {t}
                    </li>
                  ))}
                </ul>
              </div>
              {/* being built */}
              <div className="border border-hairline rounded-[3px] bg-paper-2 overflow-hidden">
                <div className="px-5 py-3 border-b border-hairline bg-paper flex items-center justify-between gap-3">
                  <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">being built — cohort 01, not yet real</p>
                  <Chip tone="neutral">the pilot&apos;s to prove</Chip>
                </div>
                <ul className="px-5 py-4 divide-y divide-hairline/60">
                  {[
                    "This desk wired to a real engagement: your scope signed in the platform, your nightly runs streaming into the follow, your findings in the queue. The engine for that — engagements, scope enforcement, run journals, evidence chain — is built and tested in the repository’s operational core (core/); the wiring from this page to a real customer’s store is the pilot’s work.",
                    "The exports carrying real engagement data; the attestation letter exported signed, for your auditors; scoped share links with expiry. The core already generates the package (JSON, CSV, MD) and the sealed attestation artifact from its own store — for its lab engagement; carrying a customer’s data is cohort 01’s.",
                    "Integrations into the trackers your team already runs (Jira, ServiceNow) — the CSV already speaks the import shape.",
                    "No customer has used this desk. No engagement has run through it. The pilot cohort is where that stops being true — and until then, this column stays here.",
                  ].map((t) => (
                    <li key={t.slice(0, 24)} className="py-3 text-[0.875rem] text-ink-2 leading-[1.6] first:pt-0 last:pb-0">
                      {t}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </Reveal>
          <Reveal delay={100}>
            <p className="mt-6 text-[0.9375rem] text-ink-2 leading-[1.65] max-w-3xl">
              The distinction is the product&apos;s honesty: a platform that demos workflows it does not
              yet run for customers is claiming capability it cannot back. This desk shows the design
              working end to end on the demonstration corpus — and says, in plain words, which parts of
              the experience are engineering you can verify today and which are the pilot&apos;s to
              earn. One line further: the machinery underneath this workflow — enforced scope, the run
              journal with crash recovery, the hash-chained evidence, the finding lifecycle, tenant
              access — now exists as tested, open-source code in the repository&apos;s
              {' '}<a href="/status" className="text-ink underline decoration-hairline underline-offset-4 hover:text-accent-2 transition-colors">operational core</a>;
              what it does not have yet is a customer.
            </p>
          </Reveal>
        </div>
      </section>

      {/* ------------------------------------------------- the cross-links -- */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <SectionHead
            kicker="one corpus, both sides"
            title="The desk is half the record."
            accent="The other surfaces hold the rest."
            sub="The same HR-041, told from every side: the operator's record, the filed findings, the standard the desk is held to, and the conduct it enforces."
          />
          <div className="grid md:grid-cols-2 xl:grid-cols-4 gap-px border border-hairline bg-hairline rounded-[3px] overflow-hidden">
            {[
              {
                href: "/console",
                k: "the operator's console",
                v: "The console — the workspace this desk answers to: the runs with their journal player, the findings queue, the evidence store with its verify walk, the agents, the boundary.",
              },
              {
                href: "/runs/run-041",
                k: "the operator's record",
                v: "The run record — the map, the probe log, the candidates dropped, the investigation, the watch. What the machine did, minute by minute.",
              },
              {
                href: "/report",
                k: "the filed objects",
                v: "The report reader — the five findings read as a customer reads them: evidence pairs, attack paths, remediation, custody.",
              },
              {
                href: "/lab",
                k: "the standard",
                v: "The lab — the proof standard v0.1 and the finding format, published and versioned. The rules the desk plays by.",
              },
              {
                href: "/security",
                k: "the conduct",
                v: "The covenant — the engagement as an operation, the data handling ledger, the not-yet list. What Harch will and will never do.",
              },
            ].map((c, i) => (
              <Reveal key={c.href} delay={i * 80} className="h-full">
                <a href={c.href} className="group block bg-paper px-5 py-6 h-full hover:bg-paper-2 transition-colors">
                  <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-2">{c.k}</p>
                  <p className="text-[0.875rem] text-ink-2 leading-relaxed">{c.v}</p>
                  <p className="mt-4 font-mono text-[0.625rem] text-ink group-hover:text-acid-2 transition-colors">open →</p>
                </a>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <ClosingCta
        title="Want a desk like this on your engagement?"
        accent="Cohort 01 is where the desk stops being illustrative."
        sub="Your scope, your nightly runs, your findings in the queue — the same workflow, running on something you own."
        secondary={{ label: "The run it works on", href: "/runs/run-041" }}
      />
    </>
  );
}
