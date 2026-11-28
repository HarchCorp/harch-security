/**
 * OperationsCanvas — the establishing shot of the homepage.
 *
 * An original, mathematically precise SVG composition: an environment field
 * of 24×12 cells is swept by a scan front; deterministic cells are findings —
 * detected (amber), then validated (emerald); the evidence rail below records
 * each phase. Pure CSS choreography (keyframes in globals.css), no JS loop,
 * no randomness, disabled wholesale under prefers-reduced-motion.
 *
 * Decorative by design: aria-hidden, no information depends on it.
 */
const COLS = 24;
const ROWS = 12;
const PITCH = 48;
const CYCLE = 12; // seconds — one full sweep

/** Deterministic finding pattern: no RNG, stable across renders. */
function isFinding(row: number, col: number): boolean {
  return (row * COLS + col) % 29 === 0;
}

interface RailMark {
  x: number;
  label: string;
  delay: number;
}

const RAIL: RailMark[] = [
  { x: 24, label: "DETECTED", delay: 0 },
  { x: 576, label: "VALIDATED", delay: 4 },
  { x: 1128, label: "REPORTED", delay: 8 },
];

export function OperationsCanvas({ className = "" }: { className?: string }) {
  const cells: React.ReactNode[] = [];
  const colFlashes: React.ReactNode[] = [];
  const findings: React.ReactNode[] = [];

  for (let col = 0; col < COLS; col++) {
    // Column highlight — lights as the scan front passes it.
    colFlashes.push(
      <rect
        key={`cf-${col}`}
        x={col * PITCH}
        y={0}
        width={PITCH}
        height={ROWS * PITCH}
        fill="#0ea5e9"
        opacity={0}
        style={{
          animation: `ops-colflash ${CYCLE}s linear infinite`,
          animationDelay: `${col * 0.5}s`,
        }}
      />,
    );
  }

  for (let row = 0; row < ROWS; row++) {
    for (let col = 0; col < COLS; col++) {
      const idx = row * COLS + col;
      const cx = col * PITCH + PITCH / 2;
      const cy = row * PITCH + PITCH / 2;
      cells.push(
        <rect
          key={`c-${idx}`}
          x={cx - 3}
          y={cy - 3}
          width={6}
          height={6}
          fill="#3f3f46"
          opacity={0.55}
        />,
      );
      if (isFinding(row, col)) {
        const colDelay = col * 0.5;
        findings.push(
          <g key={`f-${idx}`}>
            {/* detected — amber, at the moment the scan passes this column */}
            <rect
              x={cx - 5}
              y={cy - 5}
              width={10}
              height={10}
              fill="#f59e0b"
              opacity={0}
              style={{
                animation: `ops-detect ${CYCLE}s linear infinite`,
                animationDelay: `${colDelay}s`,
              }}
            />
            {/* validated — emerald, one phase later */}
            <rect
              x={cx - 5}
              y={cy - 5}
              width={10}
              height={10}
              fill="#34d399"
              opacity={0}
              style={{
                animation: `ops-validate ${CYCLE}s linear infinite`,
                animationDelay: `${colDelay + 4}s`,
              }}
            />
          </g>,
        );
      }
    }
  }

  return (
    <svg
      viewBox="0 0 1200 640"
      preserveAspectRatio="xMidYMid slice"
      aria-hidden="true"
      focusable="false"
      className={className}
    >
      {/* environment field */}
      <g>{cells}</g>
      <g>{colFlashes}</g>

      {/* scan front — line + soft leading glow */}
      <g>
        <rect
          x={0}
          y={0}
          width={28}
          height={ROWS * PITCH}
          fill="#0ea5e9"
          opacity={0.08}
          style={{ animation: `ops-sweep ${CYCLE}s linear infinite` }}
        />
        <rect
          x={0}
          y={0}
          width={2}
          height={ROWS * PITCH}
          fill="#7dd3fc"
          opacity={0.9}
          style={{ animation: `ops-sweep ${CYCLE}s linear infinite` }}
        />
      </g>

      {/* findings */}
      <g>{findings}</g>

      {/* coordinate ticks — bottom edge */}
      <g stroke="#3f3f46" strokeWidth={1} opacity={0.7}>
        {Array.from({ length: 13 }, (_, i) => (
          <line key={`t-${i}`} x1={i * 96} y1={ROWS * PITCH + 6} x2={i * 96} y2={ROWS * PITCH + 14} />
        ))}
      </g>

      {/* the evidence rail */}
      <g fontFamily="ui-monospace, monospace" fontSize={11} letterSpacing={2}>
        {RAIL.map((mark) => (
          <g key={mark.label} style={{ animation: `ops-rail ${CYCLE}s linear infinite`, animationDelay: `${mark.delay}s` }}>
            <line
              x1={mark.x}
              y1={ROWS * PITCH + 20}
              x2={mark.x + 72}
              y2={ROWS * PITCH + 20}
              stroke={mark.label === "DETECTED" ? "#f59e0b" : mark.label === "VALIDATED" ? "#34d399" : "#7dd3fc"}
              strokeWidth={1.5}
            />
            <circle
              cx={mark.x}
              cy={ROWS * PITCH + 20}
              r={3}
              fill={mark.label === "DETECTED" ? "#f59e0b" : mark.label === "VALIDATED" ? "#34d399" : "#7dd3fc"}
            />
            <text
              x={mark.x + 84}
              y={ROWS * PITCH + 24}
              fill="#a1a1aa"
            >
              {mark.label}
            </text>
          </g>
        ))}
        {/* rail baseline */}
        <line
          x1={0}
          y1={ROWS * PITCH + 20}
          x2={1200}
          y2={ROWS * PITCH + 20}
          stroke="#27272a"
          strokeWidth={1}
          style={{ animation: "none" }}
        />
      </g>
    </svg>
  );
}
