/* Corner pixels — the framing motif. Four small squares that bracket a panel,
   the paper-and-ink answer to the reference site's corner brackets.
   Server-safe: pure markup, colors come from CSS vars. */

export function Corners({
  color,
  className = "",
}: {
  color?: string;
  className?: string;
}) {
  const style = color ? ({ "--pxc": color } as React.CSSProperties) : undefined;
  return (
    <span aria-hidden="true" className={`pointer-events-none absolute inset-0 ${className}`} style={style}>
      <i className="px-corner tl" />
      <i className="px-corner tr" />
      <i className="px-corner bl" />
      <i className="px-corner br" />
    </span>
  );
}
