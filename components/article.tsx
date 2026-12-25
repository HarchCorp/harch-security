import type { ArticleData, ArticleSection } from "@/lib/types";
import { inline } from "@/lib/inline";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import Link from "next/link";

/* ------------------------------------------------------------ section -- */

function Section({ s, i }: { s: ArticleSection; i: number }) {
  switch (s.type) {
    case "h2":
      return <h2 id={`s${i}`}>{s.text}</h2>;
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
        <ol className="!list-none !pl-0 counter-reset-none">
          {s.items.map((it, j) => (
            <li key={j} className="relative pl-9 mb-3">
              <span className="absolute left-0 top-[0.35em] font-mono text-[0.75rem] text-ink-3">
                {String(j + 1).padStart(2, "0")}
              </span>
              {inline(it)}
            </li>
          ))}
        </ol>
      );
    case "table":
      return (
        <figure>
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
          {s.caption && (
            <figcaption className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3 mt-3">
              {s.caption}
            </figcaption>
          )}
        </figure>
      );
    case "code":
      return (
        <figure>
          <pre className="code-block">{s.code}</pre>
          {s.caption && (
            <figcaption className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3 mt-3">
              {s.caption}
            </figcaption>
          )}
        </figure>
      );
    case "callout": {
      const tone = s.tone ?? "acid";
      return (
        <aside
          className={`my-8 border-l-2 p-5 ${
            tone === "warn"
              ? "border-warn bg-paper-2"
              : tone === "ok"
                ? "border-ok bg-paper-2"
                : "border-acid-2 bg-paper-2"
          }`}
        >
          <p className="kicker mb-2">{s.title}</p>
          <p className="!my-0">{inline(s.text)}</p>
        </aside>
      );
    }
    case "steps":
      return (
        <div className="my-10 not-prose">
          {s.title && <p className="kicker mb-4">{s.title}</p>}
          <ol className="!list-none !pl-0 !my-0">
            {s.steps.map((st, j) => (
              <li key={j} className="flex gap-5 py-5 hairline-b">
                <span className="font-display text-[1.75rem] leading-none text-ink-3 shrink-0 w-9" aria-hidden="true">
                  {String(j + 1).padStart(2, "0")}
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

/* ------------------------------------------------------------ article -- */

export function Article({ data }: { data: ArticleData }) {
  const dateFmt = new Date(data.date + "T00:00:00Z").toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
    timeZone: "UTC",
  });

  return (
    <article className="container-h pb-24">
      {/* header */}
      <header className="max-w-3xl mx-auto pt-14 lg:pt-20 pb-10 text-center">
        <Reveal>
          <p className="kicker kicker-acid mb-5">
            {data.category}
          </p>
          <h1 className="display-2 text-balance">{data.title}</h1>
          <p className="mt-5 text-[1.1875rem] text-ink-2 max-w-2xl mx-auto">{data.dek}</p>
          <p className="mt-6 font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3">
            {dateFmt} · {data.readingMinutes} min read
          </p>
          <p className="mt-3 text-[0.875rem] text-ink-2">
            By <span className="text-ink font-medium">Amine Harchelkorane</span> — founder, Harch Security
          </p>
        </Reveal>
      </header>

      {/* key points */}
      <Reveal className="max-w-3xl mx-auto">
        <div className="panel-raised p-6 lg:p-8">
          <p className="kicker mb-4">Key points</p>
          <ul className="!my-0 [&_li]:mt-3.5">
            {data.keyPoints.map((k, i) => (
              <li key={i}>{inline(k)}</li>
            ))}
          </ul>
        </div>
      </Reveal>

      {/* body */}
      <div className="prose-harch max-w-3xl mx-auto mt-12">
        {data.sections.map((s, i) => (
          <Section key={i} s={s} i={i} />
        ))}

        {/* sources */}
        {data.sources && data.sources.length > 0 && (
          <div className="mt-14 hairline-t pt-8">
            <p className="kicker mb-4">Primary sources — {String(data.sources.length).padStart(2, "0")}</p>
            <ul className="!my-0 font-mono text-[0.8125rem]">
              {data.sources.map((src, i) => (
                <li key={i} className="break-words">
                  {inline(`[${src.label}](${src.href})`)}
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* faq */}
        {data.faq && data.faq.length > 0 && (
          <div className="mt-14">
            <p className="kicker mb-4">Questions, answered</p>
            <div className="hairline-t">
              {data.faq.map((f, i) => (
                <details key={i} className="hairline-b group">
                  <summary className="flex items-center justify-between gap-4 cursor-pointer py-4 font-display text-[1.0625rem] text-ink list-none">
                    {f.q}
                    <span
                      className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0"
                      aria-hidden="true"
                    >
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-5 !my-0 text-small">{inline(f.a)}</p>
                </details>
              ))}
            </div>
          </div>
        )}

        {/* related */}
        {data.related && data.related.length > 0 && (
          <div className="mt-14">
            <p className="kicker mb-4">Continue the path</p>
            <div className="grid sm:grid-cols-3 gap-4 not-prose">
              {data.related.map((r, i) => (
                <Link
                  key={i}
                  href={r.href}
                  className="group panel p-5 flex flex-col justify-between gap-6 hover:border-hairline-2 transition-colors"
                >
                  <div>
                    <p className="text-[0.9375rem] text-ink font-medium leading-snug">{r.label}</p>
                    {r.note && <p className="text-[0.8125rem] text-ink-3 mt-1.5 leading-snug">{r.note}</p>}
                  </div>
                  <ArrowRight className="text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1" />
                </Link>
              ))}
            </div>
          </div>
        )}

        {/* CTA */}
        <div className="mt-16 night bg-night rounded-[3px] p-8 lg:p-12 not-prose">
          <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-8">
            <div>
              <p className="kicker kicker-acid mb-3">Put the method to the test</p>
              <p className="display-3 text-cream max-w-lg">
                Point Harch at something you own. See what an attacker would reach.
              </p>
            </div>
            <div className="flex gap-3 shrink-0">
              <Btn href="/contact" variant="primary">Request access</Btn>
            </div>
          </div>
        </div>
      </div>
    </article>
  );
}
