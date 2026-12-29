import Link from "next/link";
import type { ArticleData, ArticleSection } from "@/lib/types";
import { inline } from "@/lib/inline";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ReadProgress } from "@/components/reading/progress";
import { TocSpy } from "@/components/reading/toc-spy";
import { categoryTail, dateLong, headings, pad2 } from "@/lib/reading";
/* chantier 186 — the one safe addition to the field manual: the guide's
   hand-set h1 rises word by word (the header sits OUTSIDE .prose-harch;
   the working definition, the workflow rail and the exhibits keep their
   own art direction). Everything else is deliberately left as it was. */
import { TextSplit } from "@/components/fx/text-split";

/* ============================================================================
   THE FIELD MANUAL — guides with their own art direction.
   Breadcrumb · two-tone hand-set title · the Working Definition card ·
   numbered sticky ON THIS PAGE index with scroll-spy (mobile: disclosure) ·
   TL;DR panel · numbered kickers · the workflow rail (steps as a connected
   numbered diagram) · exhibit plates · sources ledger · FAQ · path cards.
   ========================================================================== */

function Sq({ className = "" }: { className?: string }) {
  return <span aria-hidden="true" className={`inline-block w-[7px] h-[7px] bg-acid shrink-0 ${className}`} />;
}

/* ------------------------------------------------------ the rail (steps) -- */

function WorkflowRail({
  s,
}: {
  s: Extract<ArticleSection, { type: "steps" }>;
}) {
  const last = s.steps.length - 1;
  return (
    <figure className="exhibit not-prose my-10">
      <div className="exhibit-cap">
        <span>
          <span className="ex-n">The workflow</span>
          {s.title ? ` — ${s.title}` : ""}
        </span>
        <span>sequence · {pad2(s.steps.length)} steps</span>
      </div>
      <ol className="!list-none !my-0 !p-0 relative">
        {/* the connected rail */}
        <span
          aria-hidden="true"
          className="absolute left-[2.4rem] top-[2.2rem] bottom-[2.2rem] w-px bg-hairline"
        />
        {s.steps.map((st, j) => (
          <li key={j} className="relative flex gap-6 py-6 pr-8 pl-6">
            <span
              aria-hidden="true"
              className={`relative z-10 mt-1 w-[13px] h-[13px] shrink-0 border ${
                j === last
                  ? "bg-acid border-acid-2"
                  : "bg-paper border-hairline-2"
              }`}
            />
            <div className="min-w-0">
              <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 mb-1.5">
                Step {pad2(j + 1)}
              </p>
              <p className="font-display text-[1.0625rem] text-ink mb-1">{st.title}</p>
              <p className="!my-0 text-small leading-relaxed max-w-xl">{inline(st.text)}</p>
            </div>
          </li>
        ))}
      </ol>
      <div className="exhibit-foot">
        {pad2(s.steps.length)} steps · the loop re-enters at step {pad2(1)} on every retest
      </div>
    </figure>
  );
}

/* ------------------------------------------------------------ sections -- */

function Section({
  s,
  id,
  n,
  exhibitNo,
}: {
  s: ArticleSection;
  id?: string;
  n?: string;
  exhibitNo?: number;
}) {
  switch (s.type) {
    case "h2":
      return (
        <div id={id} className="sec-head">
          <span className="sec-num">{n}</span>
          <h2 className="sec-title">{s.text}</h2>
          <span className="sec-rule" aria-hidden="true" />
        </div>
      );
    case "h3":
      return <h3>{s.text}</h3>;
    case "p":
      return <p>{inline(s.text)}</p>;
    case "ul":
      return (
        <ul>
          {s.items.map((it, j) => (
            <li key={j}>{inline(it)}</li>
          ))}
        </ul>
      );
    case "ol":
      return (
        <ol className="!list-none !pl-0 !my-4">
          {s.items.map((it, j) => (
            <li key={j} className="relative pl-9 mb-3">
              <span className="absolute left-0 top-[0.3em] font-mono text-[0.75rem] text-ink-3">
                {pad2(j + 1)}
              </span>
              {inline(it)}
            </li>
          ))}
        </ol>
      );
    case "table":
      return (
        <figure className="exhibit not-prose">
          <div className="exhibit-cap">
            <span>
              <span className="ex-n">Exhibit {pad2(exhibitNo ?? 1)}</span>
              {s.caption ? ` — ${s.caption}` : ""}
            </span>
            <span>{s.rows.length} rows</span>
          </div>
          <table>
            <thead>
              <tr>
                {s.head.map((h, j) => (
                  <th key={j} scope="col">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {s.rows.map((r, j) => (
                <tr key={j}>
                  {r.map((c, k) => (
                    <td key={k}>{inline(c)}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </figure>
      );
    case "code":
      return (
        <figure className="exhibit not-prose">
          <div className="exhibit-cap">
            <span>
              <span className="ex-n">Exhibit {pad2(exhibitNo ?? 1)}</span>
              {s.caption ? ` — ${s.caption}` : ""}
            </span>
            <span>{s.lang ?? "shell"}</span>
          </div>
          <pre className="code-block">{s.code}</pre>
        </figure>
      );
    case "callout":
      return (
        <aside className="callout-box not-prose">
          <div className="callout-band">
            <Sq />
            {s.title}
          </div>
          <div className="callout-body">{inline(s.text)}</div>
        </aside>
      );
    case "steps":
      return <WorkflowRail s={s} />;
    default:
      return null;
  }
}

/* ------------------------------------------------------------- reader -- */

export function GuideReader({
  data,
  index,
  total,
}: {
  data: ArticleData;
  index: number;
  total: number;
}) {
  const toc = headings(data);
  const dateFmt = dateLong(data.date);
  const tail = categoryTail(data.category).toUpperCase();
  const h1Split = data.title.includes(", ") ? data.title.indexOf(", ") + 1 : -1;
  const h1A = h1Split > 0 ? data.title.slice(0, h1Split) : data.title;
  const h1B = h1Split > 0 ? data.title.slice(h1Split) : "";

  let exNo = 0;

  return (
    <article className="guide pb-24">
      <ReadProgress />

      {/* ---------- breadcrumb ---------- */}
      <div className="container-h pt-8">
        <p className="font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 flex items-center gap-2">
          <Link href="/" className="hover:text-ink transition-colors">Home</Link>
          <span aria-hidden="true" className="text-ink-3">/</span>
          <Link href="/resources" className="hover:text-ink transition-colors">Guides</Link>
          <span aria-hidden="true" className="text-ink-3">/</span>
          <span className="text-ink">{tail}</span>
        </p>
      </div>

      {/* ---------- the hero — hand-set title + the Working Definition ---------- */}
      <header className="container-h pt-10 lg:pt-14 pb-10 lg:pb-12 bg-paper hairline-b">
        <div className="grid lg:grid-cols-[minmax(0,1fr)_400px] gap-10 lg:gap-14 items-start">
          <div className="min-w-0">
            <Reveal delay={60}>
              <h1 className="font-display font-medium text-[clamp(2.4rem,3.8vw,3.625rem)] leading-[1.04] tracking-[-0.02em] text-ink">
                <span className="block [text-wrap:balance]">
                  <TextSplit text={h1A} step={45} as="span" />
                </span>
                {h1B && (
                  <span className="block text-ink-3 [text-wrap:balance]">
                    <TextSplit text={h1B} step={40} delay={220} as="span" />
                  </span>
                )}
              </h1>
            </Reveal>
            <Reveal delay={120}>
              <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.15em] uppercase text-ink-2">
                A field guide — the working definition, the method, the traps.
              </p>
            </Reveal>
          </div>

          {/* the Working Definition card */}
          <Reveal delay={180} className="min-w-0">
            <figure className="m-0 border border-hairline bg-paper-2 not-prose">
              <div className="flex items-center gap-3 border-b border-hairline px-5 py-3">
                <Sq />
                <span className="font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink font-medium">
                  Working definition
                </span>
              </div>
              <div className="px-5 py-5">
                <p className="!my-0 text-[1.0625rem] leading-[1.55] text-ink">{data.dek}</p>
              </div>
              <div className="grid grid-cols-[1.25fr_1fr] border-t border-hairline">
                {[
                  ["By", "Amine Harchelkorane"],
                  ["Read", `${pad2(data.readingMinutes)} min`],
                  ["Published", dateFmt],
                  ["Series", `${pad2(index + 1)} / ${pad2(total)}`],
                ].map(([k, v], i) => (
                  <div
                    key={k}
                    className={`px-5 py-3.5 ${i % 2 === 1 ? "border-l border-hairline" : ""} ${i > 1 ? "border-t border-hairline" : ""}`}
                  >
                    <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">{k}</p>
                    <p className="m-0 mt-1 font-mono text-[0.75rem] tracking-[0.04em] text-ink leading-snug">{v}</p>
                  </div>
                ))}
              </div>
            </figure>
          </Reveal>
        </div>
      </header>

      {/* ---------- the body — index rail + reading column ---------- */}
      <div className="container-h">
        <div className="grid lg:grid-cols-[240px_minmax(0,1fr)] gap-12 lg:gap-16 items-start">
          <aside className="lg:sticky lg:top-24">
            <p className="kicker mb-5 flex items-center gap-3">
              <Sq />
              On this page
            </p>
            <div className="hidden lg:block">
              <TocSpy items={toc} />
            </div>
            <details className="lg:hidden border border-hairline bg-paper px-4 py-1 open:bg-paper-2">
              <summary className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink py-2.5 cursor-pointer list-none flex items-center justify-between">
                {pad2(toc.length)} sections
                <span className="text-ink-3" aria-hidden="true">+</span>
              </summary>
              <div className="pb-3 pt-1">
                <TocSpy items={toc} />
              </div>
            </details>
          </aside>

          <div className="min-w-0 max-w-[40rem]">
            {/* TL;DR */}
            <Reveal>
              <section className="tldr not-prose" aria-label="Key points">
                <div className="tldr-band">
                  <Sq />
                  TL;DR — {pad2(data.keyPoints.length)} things this piece settles
                </div>
                {data.keyPoints.map((k, i) => (
                  <div key={i} className="tldr-row">
                    <span className="tldr-num">{pad2(i + 1)}</span>
                    <p className="!my-0">{inline(k)}</p>
                  </div>
                ))}
              </section>
            </Reveal>

            {/* the reading column */}
            <div className="read-body mt-14">
              {data.sections.map((s, i) => {
                const isCodeTable = s.type === "code" || s.type === "table";
                let exhibitNo: number | undefined;
                if (isCodeTable) {
                  exNo += 1;
                  exhibitNo = exNo;
                }
                const h = toc.find((t) => t.id === `s${i}`);
                return <Section key={i} s={s} id={h?.id} n={h?.n} exhibitNo={exhibitNo} />;
              })}
            </div>

            {/* the sources ledger */}
            {data.sources && data.sources.length > 0 && (
              <div className="mt-14 not-prose">
                <div className="flex items-baseline justify-between gap-4 mb-2">
                  <p className="kicker flex items-center gap-3">
                    <Sq />
                    Primary sources
                  </p>
                  <span className="font-mono text-[0.625rem] tracking-[0.12em] text-ink-3">
                    {pad2(data.sources.length)} listed
                  </span>
                </div>
                <div className="hairline-t">
                  {data.sources.map((src, i) => (
                    <div key={i} className="src-row">
                      <span className="font-mono text-[0.6875rem] text-ink-3">[{i + 1}]</span>
                      <span className="font-mono text-[0.8125rem] leading-[1.6] break-words">
                        {inline(`[${src.label}](${src.href})`)}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* FAQ — numbered */}
            {data.faq && data.faq.length > 0 && (
              <div className="mt-14">
                <p className="kicker mb-4 flex items-center gap-3">
                  <Sq />
                  Questions, answered
                </p>
                <div className="hairline-t">
                  {data.faq.map((f, i) => (
                    <details key={i} className="hairline-b group">
                      <summary className="flex items-center justify-between gap-4 cursor-pointer py-4 font-display text-[1.0625rem] text-ink list-none">
                        <span className="flex gap-4 items-baseline">
                          <span className="font-mono text-[0.6875rem] text-ink-3">{pad2(i + 1)}</span>
                          {f.q}
                        </span>
                        <span
                          className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0"
                          aria-hidden="true"
                        >
                          <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                            <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                          </svg>
                        </span>
                      </summary>
                      <p className="pb-5 !my-0 pl-8 text-small">{inline(f.a)}</p>
                    </details>
                  ))}
                </div>
              </div>
            )}

            {/* the path */}
            {data.related && data.related.length > 0 && (
              <div className="mt-14 not-prose">
                <p className="kicker mb-4 flex items-center gap-3">
                  <Sq />
                  The path
                </p>
                <div className="hairline-t">
                  {data.related.map((r, i) => (
                    <Link
                      key={i}
                      href={r.href}
                      className="group grid grid-cols-[1fr_auto] gap-4 items-center hairline-b py-5"
                    >
                      <span>
                        <span className="font-display text-[1.0625rem] text-ink leading-snug block group-hover:underline underline-offset-4 decoration-1">
                          {r.label}
                        </span>
                        {r.note && (
                          <span className="block mt-1 text-[0.8125rem] text-ink-3 leading-snug">{r.note}</span>
                        )}
                      </span>
                      <ArrowRight className="text-ink-3 group-hover:text-ink group-hover:translate-x-1 transition-all" />
                    </Link>
                  ))}
                </div>
              </div>
            )}

            {/* the close */}
            <div className="mt-16 night bg-night border border-nline p-8 lg:p-10 not-prose">
              <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-8">
                <div>
                  <p className="kicker kicker-acid mb-3">Put the method to the test</p>
                  <p className="font-display text-[1.55rem] leading-[1.2] text-cream max-w-md">
                    Point Harch at something you own. See what an attacker would reach.
                  </p>
                </div>
                <div className="flex gap-3 shrink-0">
                  <Btn href="/demo" variant="primary">Request access</Btn>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </article>
  );
}
