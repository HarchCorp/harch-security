import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  CrossLinker,
  ClosingCta,
  FaqBlock,
} from "@/components/page";
import { Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import continuousPentesting from "@/lib/content/articles/continuous-pentesting";
import aiPenetrationTesting from "@/lib/content/articles/ai-penetration-testing";
import dependencyConfusion from "@/lib/content/articles/dependency-confusion";
import type { ArticleData } from "@/lib/types";

export const metadata: Metadata = {
  title: "Continuous code review",
  description:
    "The same offensive rules that drive Harch's pentests read every pull request — on the exact line, before it merges.",
  alternates: { canonical: "/platform/code-review" },
};

/* ------------------------------------------------------------- content -- */

const HOW = [
  {
    n: "01",
    title: "On open and every push",
    text: "The review re-runs as the branch evolves — findings don't survive stale reviews.",
  },
  {
    n: "02",
    title: "On the exact line",
    text: "Comments point at the line that opens the door, with the why in plain words — not at the file, not at the repo.",
  },
  {
    n: "03",
    title: "Holds the merge",
    text: "Block mode and a required check hold the merge until the finding is fixed or waived with a written reason.",
  },
];

const STEPS = [
  {
    n: "01",
    title: "The comment",
    text: "PR #488, line 41: the invoice lookup is scoped by id alone — any tenant could read any order.",
  },
  {
    n: "02",
    title: "The suggested fix",
    text: "A scoped diff — where: { id, orgId } — your engineer reviews it in seconds.",
  },
  {
    n: "03",
    title: "The gate",
    text: "The check re-runs on the fix. Waivers need a written reason and are visible forever.",
  },
  {
    n: "04",
    title: "The closure",
    text: "When the merge lands, the pentest side re-verifies the same path on the live app.",
  },
];

const DEPS = [
  { n: "01", title: "Typosquats", text: "pdfkitt vs pdfkit — one character between your build and a stranger's code." },
  { n: "02", title: "Install-time scripts", text: "Code that runs before you read it — flagged before the install resolves." },
  { n: "03", title: "Name collisions", text: "Private names nobody claimed publicly — the empty seat a stranger can take." },
];

const TEASERS: { href: string; article: ArticleData }[] = [
  { href: "/guides/continuous-pentesting", article: continuousPentesting },
  { href: "/guides/ai-penetration-testing", article: aiPenetrationTesting },
  { href: "/writing/dependency-confusion", article: dependencyConfusion },
];

const FAQ = [
  {
    q: "Which code hosts does review support?",
    a: "The review is designed for GitHub first — pull requests, required checks, the workflow your engineers already live in. Other hosts come as the pilot cohort matures and asks for them. We would rather go deep on one host than shallow on five.",
  },
  {
    q: "Can developers override the gate?",
    a: "Yes — with a written reason, attached to the finding and visible forever. A gate that can't be waived honestly gets disabled quietly; a waiver that leaves a permanent record makes the next person think first.",
  },
  {
    q: "Does it run SAST too?",
    a: "No. Signature SAST compares your code against a library of known patterns and hands you a list of maybes. Harch's rules are offensive — they reason about what a change lets an attacker do, and point at the exact line that opens the door. The two can coexist; they answer different questions.",
  },
];

/* ----------------------------------------------------------------- page -- */

export default function CodeReviewPage() {
  return (
    <>
      <PageHero
        kicker="Platform — code review"
        title="Caught before it merges."
        titleAccent="Every pull request, read like an attacker."
        sub="New code is where new doors come from. Harch's review — planned, once the core loop proves out — will run the same offensive rules as its pentests on every pull request, flagging the exact line before the change ships."
        status={{
          tone: "neutral",
          label: "Planned",
          note: "Merge review ships after the attack engine and white-box correlation.",
        }}
      />

      {/* A — how review works */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How review works"
            title="On open. On every push."
            accent="On the exact line."
          />
          <FeatureGrid items={HOW} />
        </div>
      </section>

      {/* B — comment to closure */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="From comment to closure"
            title="A finding,"
            accent="not just a comment."
          />
          <div className="grid lg:grid-cols-[1fr_1.1fr] gap-10 lg:gap-14 items-start">
            <div className="hairline-t">
              {STEPS.map((s) => (
                <div key={s.n} className="hairline-b">
                  <FeatureRow n={s.n} title={s.title} text={s.text} />
                </div>
              ))}
            </div>

            {/* illustrative PR diff */}
            <Reveal delay={120}>
              <div className="night border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
                <div className="flex items-center justify-between gap-4 px-4 py-2.5 border-b border-nline">
                  <p className="text-[0.6875rem] text-cream-3">PR #488 — fix order lookup</p>
                  <p className="text-[0.625rem] text-cream-3">src/api/orders.ts:41</p>
                </div>
                <div className="py-3 text-[0.8125rem] leading-[2]">
                  <p className="px-4 text-cream-3">{"const order = await db.findFirst({"}</p>
                  <p className="px-4 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
                  <p className="px-4 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
                  <p className="px-4 text-cream-3">{"});"}</p>
                </div>
                <div className="flex flex-wrap items-center gap-3 px-4 py-2.5 border-t border-nline">
                  <Chip tone="proof" dot={false}>✓ harch: re-verified on live app</Chip>
                  <span className="text-[0.625rem] text-cream-3">waiver: none</span>
                </div>
              </div>
              <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      {/* C — dependencies, planned */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Dependencies, planned"
            title="Your coding agents write code too."
            accent="The same rules, applied to what they install."
            sub="Coding agents now install what an LLM suggests. Harch's dependency guard — planned, after merge review — is designed to flag packages that look like near-misses of known names before they ever reach your build."
          />
          <div className="grid md:grid-cols-3 gap-4">
            {DEPS.map((d, i) => (
              <Reveal key={d.n} delay={i * 90}>
                <div className="panel p-6 h-full">
                  <p className="font-mono text-[0.75rem] text-cream-3 mb-3">{d.n}</p>
                  <p className="font-display text-[1.0625rem] text-cream">{d.title}</p>
                  <p className="text-small text-cream-2/85 leading-relaxed mt-2">{d.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={280}>
            <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-3">
              Planned, not shipped — the dependency guard is designed; merge review comes first.
            </p>
          </Reveal>
        </div>
      </section>

      <CrossLinker current="/platform/code-review" />

      {/* field guides */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">The method behind the rules.</span>
            </h2>
          </Reveal>
          <div className="grid md:grid-cols-3 gap-4">
            {TEASERS.map((t, i) => (
              <Reveal key={t.href} delay={i * 80}>
                <Link
                  href={t.href}
                  className="group panel p-6 h-full flex flex-col justify-between gap-8 hover:border-hairline-2 transition-colors"
                >
                  <div>
                    <p className="kicker mb-3">{t.article.category}</p>
                    <p className="font-display text-[1.0625rem] text-ink leading-snug">
                      {t.article.title}
                    </p>
                    <p className="text-small muted-2 mt-2.5 leading-relaxed">{t.article.dek}</p>
                  </div>
                  <p className="kicker text-ink-3 group-hover:text-ink transition-colors flex items-center gap-2">
                    {t.article.kind === "guide" ? "Read the guide" : "Read the note"}
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Hold the merge until it's fixed."
        accent="Not in next quarter's audit."
        sub="Pilot cohort 01 opens early 2027 — merge review ships once the attack engine and white-box correlation prove out."
      />
    </>
  );
}
