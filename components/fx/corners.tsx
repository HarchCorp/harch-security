/* Corner pixels — the framing motif. Four small squares that bracket a panel,
   the paper-and-ink answer to the reference site's corner brackets.
   Server-safe: pure markup, colors come from CSS vars. */

export function Corners({
  color,
  className = "",
  offset,
}: {
  color?: string;
  className?: string;
  /** inset of the brackets in px (default -2); the badge spread uses -8 */
  offset?: number;
}) {
  const style = {
    ...(color ? { "--pxc": color } : {}),
    ...(offset !== undefined ? { "--pco": `${offset}px` } : {}),
  } as React.CSSProperties;
  return (
    <span aria-hidden="true" className={`pointer-events-none absolute inset-0 ${className}`} style={style}>
      <i className="px-corner tl" />
      <i className="px-corner tr" />
      <i className="px-corner bl" />
      <i className="px-corner br" />
    </span>
  );
}
