/* The situation path — one animated strip per solutions audience.
   The wire runs node to node; a single packet travels it (SMIL, gated on
   reduced motion via CSS); the terminal node is the acid one — the moment
   the situation resolves into proof. Horizontal on desktop, vertical on
   mobile, labels from each page's own copy. */

export type PathStep = { label: string; sub?: string };

export function SituationPath({
  steps,
  meta,
}: {
  steps: PathStep[];
  meta: string;
}) {
  const n = steps.length;
  const last = n - 1;
  const dur = 3.2 + n * 0.35;

  /* ---------------- desktop: the horizontal strip ---------------- */
  const W = 920;
  const H = 150;
  const x = (i: number) => 70 + (i * (W - 140)) / Math.max(1, n - 1);
  const wireY = 84;
  const wire = `M${x(0)},${wireY} L${x(last)},${wireY}`;

  /* ---------------- mobile: the vertical rail ---------------- */
  const VH = 74 + n * 92;
  const vy = (i: number) => 46 + i * 92;
  const vWire = `M46,${vy(0)} L46,${vy(last)}`;

  return (
    <div className="not-prose">
      <svg
        viewBox={`0 0 ${W} ${H}`}
        className="hidden md:block w-full h-auto"
        role="img"
        aria-label={`The situation path: ${steps.map((s) => s.label).join(", then ")}`}
      >
        <path d={wire} className="path-wire" />
        {/* the last segment, lit — the way out of the situation */}
        <path d={`M${x(last - 1)},${wireY} L${x(last)},${wireY}`} className="path-wire-lit" />

        {/* the traveling packet */}
        <circle r="3.5" className="path-packet">
          <animateMotion dur={`${dur}s`} repeatCount="indefinite" path={wire} />
        </circle>

        {steps.map((s, i) => {
          const cx = x(i);
          const terminal = i === last;
          return (
            <g key={s.label}>
              <rect
                x={cx - 6}
                y={wireY - 6}
                width={12}
                height={12}
                className={terminal ? "fill-acid stroke-acid-2" : "fill-paper stroke-hairline-2"}
                strokeWidth={1.5}
              />
              <text x={cx} y={wireY - 22} textAnchor="middle" className="path-node-label">
                {s.label}
              </text>
              {s.sub ? (
                <text x={cx} y={wireY + 30} textAnchor="middle" className="path-node-sub">
                  {s.sub}
                </text>
              ) : null}
              <text x={cx} y={wireY + 46} textAnchor="middle" className="path-meta">
                {String(i + 1).padStart(2, "0")}
              </text>
            </g>
          );
        })}

        <text x={W - 70} y={20} textAnchor="end" className="path-meta">
          {meta}
        </text>
      </svg>

      <svg
        viewBox={`0 0 300 ${VH}`}
        className="md:hidden w-full h-auto"
        role="img"
        aria-label={`The situation path: ${steps.map((s) => s.label).join(", then ")}`}
      >
        <path d={vWire} className="path-wire" />
        <path d={`M46,${vy(last - 1)} L46,${vy(last)}`} className="path-wire-lit" />
        <circle r="3.5" className="path-packet">
          <animateMotion dur={`${dur}s`} repeatCount="indefinite" path={vWire} />
        </circle>
        {steps.map((s, i) => {
          const cy = vy(i);
          const terminal = i === last;
          return (
            <g key={s.label}>
              <rect
                x={40}
                y={cy - 6}
                width={12}
                height={12}
                className={terminal ? "fill-acid stroke-acid-2" : "fill-paper stroke-hairline-2"}
                strokeWidth={1.5}
              />
              <text x={62} y={cy - 1} className="path-node-label">
                {s.label}
              </text>
              {s.sub ? (
                <text x={62} y={cy + 15} className="path-node-sub">
                  {s.sub}
                </text>
              ) : null}
              <text x={16} y={cy + 3} className="path-meta">
                {String(i + 1).padStart(2, "0")}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
}
