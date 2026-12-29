import Link from "next/link";
import type { ArticleData, ArticleSection } from "@/lib/types";
import { inline } from "@/lib/inline";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ReadProgress } from "@/components/reading/progress";
import { TocSpy } from "@/components/reading/toc-spy";
import { Specimen } from "@/components/reading/specimen";
import { dateLong, headings, pad2, wordCount } from "@/lib/reading";
/* chantier 186 — the one safe addition to the reading room: the essay's
   h1 rises word by word (the header sits OUTSIDE .prose-harch, so the
   prose styles are untouched; the body, the exhibits, the FAQ and the
   rails keep their own art direction). Everything else here is
   deliberately left as it was. */
import { TextSplit } from "@/components/fx/text-split";

/* ============================================================================
   THE READING ROOM — essays with their own art direction.
   Asymmetric hero · the essay filed as a specimen artifact · byline strip ·
   TL;DR numbered panel · drop cap · numbered section kickers with rules ·
   header-strip callouts · exhibits framed as numbered plates · sources ledger ·
   FAQ · path cards · the signed close. One brand, its own composition.
   ========================================================================== */

/* Acid square — the eyebrow bullet. */
function Sq({ className = "" }: { className?: string }) {
  return <span aria-hidden="true" className={`inline-block w-[7px] h-[7px] bg-acid shrink-0 ${className}`} />;
}

/* ---------------------------------------------------------- sections -- */

function Section({
  s,
  id,
  n,
  exhibitNo,
  dropcap,
}: {
  s: ArticleSection;
  id?: string;
  n?: string;
  exhibitNo?: number;
  dropcap?: boolean;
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
      if (s.text.trim().startsWith("— ")) {
        return <p className="signed-line">{inline(s.text.replace(/^\s*—\s*/, "— "))}</p>;
      }
      return <p className={dropcap ? "dropcap" : undefined}>{inline(s.text)}</p>;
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
      return (
        <div className="not-prose my-9">
          {s.title && (
            <p className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3 mb-4">{s.title}</p>
          )}
          <ol className="!list-none !pl-0 !my-0">
            {s.steps.map((st, j) => (
              <li key={j} className="flex gap-5 py-5 hairline-b">
                <span className="font-mono text-[0.75rem] tracking-[0.1em] text-ink-3 shrink-0 w-9 pt-1.5" aria-hidden="true">
                  {pad2(j + 1)}
                </span>
                <div>
                  <p className="font-display text-[1.0625rem] text-ink mb-1.5">{st.title}</p>
                  <p className="!my-0 text-small">{inline(st.text)}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      );
    default:
      return null;
  }
}

/* ------------------------------------------------------------ reader -- */

export function EssayReader({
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
  const words = wordCount(data);

  /* Exhibit numbering runs in document order. */
  let exNo = 0;
  /* The drop cap lands on the first paragraph of the piece (after the first h2). */
  let firstBodyPara = true;

  return (
    <article className="pb-24">
      <ReadProgress />

      {/* ---------- the hero — asymmetric, filed left ---------- */}
      <header className="bg-dots-paper-wide hairline-b relative overflow-hidden">
        <div className="container-h pt-10 lg:pt-14 pb-8 lg:pb-10">
          <div className="grid lg:grid-cols-[minmax(0,1fr)_420px] gap-10 lg:gap-14 items-start">
            <div className="min-w-0">
              <Reveal>
                <p className="kicker kicker-acid mb-6 flex items-center gap-3">
                  <Sq />
                  {data.category}
                </p>
              </Reveal>
              <Reveal delay={60}>
                <h1 className="font-display font-medium text-[clamp(2.4rem,3.8vw,3.625rem)] leading-[1.02] tracking-[-0.025em] text-ink [text-wrap:balance]">
                  <TextSplit text={data.title} step={45} as="span" />
                </h1>
              </Reveal>
              <Reveal delay={140}>
                <p className="mt-5 text-[1.1875rem] leading-[1.55] text-ink-2 max-w-[30rem]">{data.dek}</p>
              </Reveal>
            </div>
            <Reveal delay={180} className="min-w-0">
              <Specimen data={data} index={index} total={total} />
            </Reveal>
          </div>
        </div>
      </header>

      {/* ---------- the byline strip ---------- */}
      <div className="container-h">
        <dl className="grid grid-cols-2 lg:grid-cols-4 gap-y-4 m-0 hairline-t hairline-b">
          {[
            ["Written by", "Amine Harchelkorane — founder"],
            ["Published", dateFmt],
            ["Reading", `${pad2(data.readingMinutes)} min · ${words} words`],
            ["Essay", `${pad2(index + 1)} / ${pad2(total)} — the writing`],
          ].map(([k, v], i) => (
            <div key={k} className={`py-3 pr-6 ${i > 0 ? "lg:border-l lg:border-hairline lg:pl-6" : ""}`}>
              <dt className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">{k}</dt>
              <dd className="m-0 mt-1 font-display text-[0.9375rem] text-ink leading-snug">{v}</dd>
            </div>
          ))}
        </dl>
      </div>

      {/* ---------- the body — contents rail + reading column ---------- */}
      <div className="container-h mt-10 lg:mt-12">
        <div className="grid lg:grid-cols-[232px_minmax(0,1fr)] gap-12 lg:gap-16 items-start">
          <aside className="hidden lg:block lg:sticky lg:top-24">
            <p className="kicker mb-5 flex items-center gap-3">
              <Sq />
              Contents
            </p>
            <TocSpy items={toc} />
            <div className="mt-8 pt-5 hairline-t">
              <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-ink-3 leading-[2]">
                Amine Harchelkorane
                <br />
                writes every piece
                <br />
                published here.
              </p>
            </div>
          </aside>

          <div className="min-w-0 max-w-[42rem]">
            {/* TL;DR — the numbered panel */}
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
                const isH2 = s.type === "h2";
                const isCodeTable = s.type === "code" || s.type === "table";
                let exhibitNo: number | undefined;
                if (isCodeTable) {
                  exNo += 1;
                  exhibitNo = exNo;
                }
                const h = toc.find((t) => t.id === `s${i}`);
                let dropcap = false;
                if (firstBodyPara && s.type === "p" && !s.text.trim().startsWith("— ")) {
                  dropcap = true;
                  firstBodyPara = false;
                }
                return (
                  <Section
                    key={i}
                    s={s}
                    id={h?.id}
                    n={h?.n}
                    exhibitNo={exhibitNo}
                    dropcap={dropcap}
                  />
                );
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

            {/* FAQ */}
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

            {/* the path — where this piece leads */}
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

            {/* the close — the method, put to the test */}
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
