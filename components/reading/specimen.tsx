import { Corners } from "@/components/fx/corners";
import { pad2, wordCount } from "@/lib/reading";
import type { ArticleData } from "@/lib/types";

/* The specimen — the essay filed as an artifact. A night card with acid
   registration marks, a terminal line, and the honest manifest: the real
   word count, the real date, the real slot in the series. */
export function Specimen({
  data,
  index,
  total,
}: {
  data: ArticleData;
  index: number;
  total: number;
}) {
  const signal = data.category.split("/").slice(1).join("/").trim() || data.category;
  const words = wordCount(data);
  const filed = new Date(data.date + "T00:00:00Z")
    .toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "UTC" })
    .toUpperCase();

  return (
    <figure className="relative m-0 bg-night-2 border border-nline p-6 not-prose">
      <Corners color="var(--color-acid-night)" />
      <figcaption className="sr-only">{data.title} — specimen manifest</figcaption>

      <div className="flex items-center justify-between gap-4 mb-4">
        <span className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-cream-3">
          Essay — specimen
        </span>
        <span className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-acid-night">
          {pad2(index + 1)} / {pad2(total)}
        </span>
      </div>

      <div className="font-mono text-[0.75rem] leading-[1.7] mb-4">
        <span className="text-acid-night">$ </span>
        <span className="text-cream-2">cat essays/{data.slug}.md</span>
      </div>
      <p className="font-mono text-[0.75rem] text-cream-3 mb-4 truncate">
        {data.title}
      </p>

      <div className="specimen-grid">
        <div>
          <span className="spec-label">Filed</span>
          <span className="spec-value">{filed}</span>
        </div>
        <div>
          <span className="spec-label">Read</span>
          <span className="spec-value uppercase">{pad2(data.readingMinutes)} min</span>
        </div>
        <div>
          <span className="spec-label">Signal</span>
          <span className="spec-value uppercase tracking-[0.06em] text-[0.6875rem] leading-[1.7]">
            {signal}
          </span>
        </div>
        <div>
          <span className="spec-label">Words</span>
          <span className="spec-value">{words}</span>
        </div>
      </div>

      <p className="mt-4 font-mono text-[0.5625rem] tracking-[0.18em] uppercase text-cream-3">
        Harch Security — the writing
      </p>
    </figure>
  );
}
