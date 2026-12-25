"use client";

/* MiniTermCover — a small simulated terminal that types its lines on scroll.
   Used as the "cover art" of writing/research cards. All content illustrative. */

export function MiniTermCover({
  lines,
  label,
  wide = false,
  delay0 = 200,
}: {
  lines: string[];
  label: string;
  wide?: boolean;
  delay0?: number;
}) {
  return (
    <div className="night rounded-[3px] border border-nline bg-night overflow-hidden">
      <div className="flex items-center justify-between px-3 py-1.5 border-b border-nline">
        <span className="flex gap-1.5" aria-hidden="true">
          <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
          <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
          <i className="w-1.5 h-1.5 rounded-full bg-acid-night/70" />
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-2">{label}</span>
      </div>
      <div className={`px-3 py-2.5 font-mono text-[0.5625rem] leading-[2] ${wide ? "sm:text-[0.6875rem]" : ""}`}>
        {lines.map((l, i) => (
          <p
            key={l}
            className="h-type-loop break-words"
            style={
              {
                "--d": `${delay0 + i * 440}ms`,
                "--tdur": `${Math.max(0.6, l.length / 40)}s`,
                color: i === 0 ? "var(--color-acid-night)" : "var(--color-cream-2)",
              } as React.CSSProperties
            }
          >
            {i === 0 ? `▸ ${l}` : `  ${l}`}
          </p>
        ))}
      </div>
    </div>
  );
}
