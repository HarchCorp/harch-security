/* The desk's shared block grammar — the night panes inside the shell.
   Every station composes from these: a ruled pane with an optional header,
   key/value mono rows, and the small annotation line. No new design system:
   the platform window's own classes, reused. */

export function Pane({
  head,
  children,
  className = "",
}: {
  head?: React.ReactNode;
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <div className={`border border-white/10 rounded-[3px] bg-night overflow-hidden ${className}`}>
      {head && (
        <div className="px-4 sm:px-5 py-2.5 border-b border-white/10 bg-white/[0.02]">{head}</div>
      )}
      {children}
    </div>
  );
}

export function PaneHead({ children }: { children: React.ReactNode }) {
  return (
    <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">{children}</p>
  );
}

export function KV({ k, v, tone }: { k: string; v: React.ReactNode; tone?: "ok" | "err" | "acid" }) {
  return (
    <div className="grid grid-cols-[8.5rem_1fr] sm:grid-cols-[10rem_1fr] gap-x-4 gap-y-1 px-4 sm:px-5 py-3 border-b border-white/[0.06] last:border-b-0">
      <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 pt-0.5">{k}</p>
      <p
        className={`font-mono text-[0.75rem] leading-[1.6] ${
          tone === "ok" ? "text-ok-n" : tone === "err" ? "text-err-n" : tone === "acid" ? "text-acid-night" : "text-cream-2"
        }`}
      >
        {v}
      </p>
    </div>
  );
}

export function DeskNote({ children }: { children: React.ReactNode }) {
  return (
    <p className="mt-3 font-mono text-[0.625rem] tracking-[0.08em] uppercase leading-[1.75] text-cream-3">
      {children}
    </p>
  );
}
