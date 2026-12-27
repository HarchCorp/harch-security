import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";

/* ============================================================================
   ways-cards (chantier 152) — the three modules become LOGIC, not drawings.

   The reference's grammar, measured live: the bordered square frame, the
   corner crop ticks, the dotted iso-paper ground, the 30px title row with
   the arrow at the right edge. What changes is the object inside: each
   illustration is now a working machine the eye can read —
   · black-box: an isometric cube whose face is a grid of empty sockets;
     probes fly in from outside, land in the holes, one finds the door
     (the way in, held in the err tone until the next sweep);
   · white-box: an open stack of code levels; one path travels down through
     every level, node to node, floor lighting as it passes;
   · PR review: the merge queue — cubes arrive on the rail, the gate scans
     each one, the clean pass with a check, the flawed one is held and
     drops into the tray. Patterns follow the reference; the machines are
     ours. Base render = the told story; html.js + motion runs the loop;
   reduced motion keeps the story and parks the loop.
   ========================================================================== */

/* the ordered dither — a 4×4 Bayer matrix over a clipped polygon */
const BAYER = [
  [0, 8, 2, 10],
  [12, 4, 14, 6],
  [3, 11, 1, 9],
  [15, 7, 13, 5],
];

function Dither({
  points,
  level,
  cell = 16,
  w = 384,
  h = 384,
  id,
  opacity = 0.82,
}: {
  points: string;
  level: number;
  cell?: number;
  w?: number;
  h?: number;
  id: string;
  opacity?: number;
}) {
  const coords = points.split(" ").map((p) => p.split(",").map(Number));
  const xs = coords.map((c) => c[0]);
  const ys = coords.map((c) => c[1]);
  const x0 = Math.floor(Math.min(...xs) / cell) * cell;
  const x1 = Math.ceil(Math.max(...xs) / cell) * cell;
  const y0 = Math.floor(Math.min(...ys) / cell) * cell;
  const y1 = Math.ceil(Math.max(...ys) / cell) * cell;
  const cells: React.ReactNode[] = [];
  let k = 0;
  for (let y = y0; y < y1; y += cell) {
    for (let x = x0; x < x1; x += cell) {
      const threshold = BAYER[(y / cell) % 4][(x / cell) % 4] / 16;
      if (threshold < level) {
        cells.push(<rect key={k++} x={x} y={y} width={cell} height={cell} fill="var(--color-ink)" opacity={opacity} />);
      }
    }
  }
  return (
    <g clipPath={`url(#dither-${id})`}>
      {cells}
      <defs>
        <clipPath id={`dither-${id}`}>
          <polygon points={points} />
        </clipPath>
      </defs>
    </g>
  );
}

/* the frame's corner ticks — the reference's crop-mark selection grammar
   riding each card's corners */
function FrameTicks() {
  return (
    <>
      {["tl", "tr", "bl", "br"].map((pos) => {
        const posCls =
          pos === "tl" ? "top-2 left-2 border-t border-l"
          : pos === "tr" ? "top-2 right-2 border-t border-r"
          : pos === "bl" ? "bottom-2 left-2 border-b border-l"
          : "bottom-2 right-2 border-b border-r";
        return (
          <span
            key={pos}
            aria-hidden="true"
            className={`pointer-events-none absolute w-[14px] h-[14px] border-ink-2 opacity-60 ${posCls}`}
          />
        );
      })}
    </>
  );
}

/* the backdrop — the faint engineering-paper grid behind each object,
   the reference's illustrated-area ground (its dotted iso paper) */
function ArtBackdrop({ id }: { id: string }) {
  return (
    <svg viewBox="0 0 384 384" className="absolute inset-0 w-full h-full" aria-hidden="true">
      <defs>
        <pattern id={`artgrid-${id}`} width="16" height="16" patternUnits="userSpaceOnUse">
          <circle cx="8" cy="8" r="0.9" fill="var(--color-ink-3)" opacity="0.35" />
        </pattern>
      </defs>
      <rect x="16" y="16" width="352" height="352" fill={`url(#artgrid-${id})`} opacity="0.55" />
      {/* the ground line the object sits on */}
      <line x1="40" y1="330" x2="344" y2="330" stroke="var(--color-ink-3)" strokeWidth="1" opacity="0.5" />
    </svg>
  );
}

/* ----------------------------------------------------------------------------
   01 · BLACK-BOX — the cube that catches probes.
   The left face is a 4×3 grid of empty sockets. Probes fly in from outside
   along their own lines, land in the holes (the hole flashes as it takes
   the hit), most sweep on — and one probe opens the door: its socket holds
   in the err tone until the next sweep re-finds it.
   ---------------------------------------------------------------------------- */

/* the left-face plane: local (0,0) sits at the face's top corner (80,152);
   local x runs down-right along the top edge, local y runs straight down */
const BB_FACE = { mx: 0.894, my: 0.447, ox: 80, oy: 152 };
const bbGlobal = (lx: number, ly: number): [number, number] => [
  BB_FACE.ox + lx * BB_FACE.mx,
  BB_FACE.oy + lx * BB_FACE.my + ly,
];
/* the socket grid — 4 columns × 3 rows on the face */
const BB_COLS = [3.5, 33.1, 62.7, 92.3];
const BB_ROWS = [8, 44, 80];
const bbHole = (i: number, j: number): [number, number] =>
  bbGlobal(BB_COLS[i] + 12, BB_ROWS[j] + 12);

/* the incoming probes — where each starts (offset from its hole) and when */
const BB_PROBES: { hole: [number, number]; from: [number, number]; delay: number; door?: boolean }[] = [
  { hole: [0, 0], from: [-150, -70], delay: 0 },
  { hole: [1, 1], from: [-175, 15], delay: 0.65 },
  { hole: [3, 0], from: [-120, -105], delay: 1.3 },
  { hole: [0, 2], from: [-160, 60], delay: 1.95 },
  { hole: [3, 2], from: [-135, 25], delay: 2.6 },
  { hole: [1, 0], from: [-185, -35], delay: 3.25 },
  { hole: [2, 1], from: [-205, -95], delay: 3.9, door: true },
];

function BlackBoxArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="A cube whose face is a grid of sockets — probes fly in from outside and land in the holes; one opens the door">
      <defs>
        <linearGradient id="bb-top" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#d9d9de" />
          <stop offset="1" stopColor="#a8a8b0" />
        </linearGradient>
        <linearGradient id="bb-left" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#bdbdc4" />
          <stop offset="1" stopColor="#8f8f98" />
        </linearGradient>
        <linearGradient id="bb-right" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#5a5a63" />
          <stop offset="1" stopColor="#33333b" />
        </linearGradient>
      </defs>

      {/* the ambient field — stray pixels adrift around the target */}
      {[[318, 84], [352, 210], [30, 318], [344, 306], [52, 64]].map(([x, y], i) => (
        <rect key={`amb-${i}`} x={x} y={y} width="4" height="4" fill="var(--color-ink-3)" opacity={0.2 + (i % 3) * 0.14} />
      ))}

      {/* the shadow — a soft ellipse pooled under the cube */}
      <ellipse cx="196" cy="330" rx="124" ry="22" fill="var(--color-ink)" opacity="0.18" />

      {/* the cube — three faces in stepped tones */}
      <polygon points="192,96 304,152 192,208 80,152" fill="url(#bb-top)" />
      <polygon points="80,152 192,208 192,320 80,264" fill="url(#bb-left)" />
      <polygon points="192,208 304,152 304,264 192,320" fill="url(#bb-right)" />
      <Dither id="bb-t" points="192,96 304,152 192,208 80,152" level={0.28} opacity={0.18} />
      <Dither id="bb-r" points="192,208 304,152 304,264 192,320" level={0.8} opacity={0.22} />
      {/* the outlines */}
      <polygon points="192,96 304,152 192,208 80,152" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="80,152 192,208 192,320 80,264" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="192,208 304,152 304,264 192,320" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />

      {/* the socket grid — the left face is the surface under attack:
          4×3 empty holes, each waiting to be probed */}
      <g transform={`matrix(${BB_FACE.mx} ${BB_FACE.my} 0 1 ${BB_FACE.ox} ${BB_FACE.oy})`}>
        {BB_COLS.map((x, i) =>
          BB_ROWS.map((y, j) => {
            const isDoor = i === 2 && j === 1;
            const probe = BB_PROBES.find((p) => p.hole[0] === i && p.hole[1] === j);
            return (
              <g key={`h-${i}-${j}`}>
                <rect x={x} y={y} width="24" height="24" fill="#0c0d10" opacity=".9" />
                <rect x={x} y={y} width="24" height="24" fill="none" stroke="var(--color-ink-2)" strokeWidth="1" opacity=".55" />
                {/* the hit — the socket flashes as it takes the probe */}
                {probe && !isDoor && (
                  <rect x={x} y={y} width="24" height="24" fill="var(--color-ink)" className="wb-holefill" style={{ "--fd": `${probe.delay}s` } as React.CSSProperties} />
                )}
                {/* the door — the socket that opened, held until the next sweep */}
                {isDoor && (
                  <rect x={x} y={y} width="24" height="24" fill="var(--color-err)" className="wb-door" />
                )}
              </g>
            );
          })
        )}
      </g>

      {/* the probes — each flies its own line in from outside and lands */}
      {BB_PROBES.map((p, k) => {
        const [gx, gy] = bbHole(p.hole[0], p.hole[1]);
        return (
          <g key={`p-${k}`} transform={`translate(${gx.toFixed(1)},${gy.toFixed(1)})`}>
            <circle
              r={p.door ? 4 : 3.4}
              fill={p.door ? "var(--color-err)" : "var(--color-ink)"}
              className="wb-fly"
              style={{ "--fx": `${p.from[0]}px`, "--fy": `${p.from[1]}px`, "--fd": `${p.delay}s` } as React.CSSProperties}
            />
          </g>
        );
      })}


      {/* the landing rings — each probe's arrival, a quiet confirmation */}
      {BB_PROBES.map((p, k) => {
        const [gx, gy] = bbHole(p.hole[0], p.hole[1]);
        return (
          <circle
            key={`land-${k}`}
            cx={gx} cy={gy} r={9}
            fill="none" stroke={p.door ? "var(--color-err)" : "var(--color-ink)"} strokeWidth="1.4"
            className="wb-land" style={{ "--fd": `${p.delay}s` } as React.CSSProperties}
          />
        );
      })}

      {/* the misses — probes that find no purchase and sweep past */}
      <g transform="translate(30,74)">
        <circle r="2.6" fill="var(--color-ink-3)" className="wb-missdot" style={{ "--mx": "206px", "--my": "-30px", "--md": "4.7s", "--fd": "1.1s" } as React.CSSProperties} />
      </g>
      <g transform="translate(22,342)">
        <circle r="2.6" fill="var(--color-ink-3)" className="wb-missdot" style={{ "--mx": "200px", "--my": "-104px", "--md": "5.3s", "--fd": "2.9s" } as React.CSSProperties} />
      </g>
    </svg>
  );
}

/* ----------------------------------------------------------------------------
   02 · WHITE-BOX — the path through the levels.
   The codebase as an open stack: three levels, one inside the other. A
   single route enters at the top, walks each level node-to-node, drops
   through the open sides, and exits at the data. The floor under review
   lights as the route crosses it.
   ---------------------------------------------------------------------------- */

/* the levels — three slabs stacked inside the open box, top to bottom */
const WB_LEVELS = [
  { y: 120, tone: "#c5c5cc", skirt: "#a3a3ac", skirt2: "#787882", dither: 0.6 },
  { y: 168, tone: "#a8a8b0", skirt: "#8a8a93", skirt2: "#63636c", dither: 0.4 },
  { y: 216, tone: "#8d8d96", skirt: "#6e6e78", skirt2: "#4e4e57", dither: 0.22 },
];
/* the route — in through the left wall, down-right across the top level,
   a vertical drop between levels, up the winding on the middle level, down
   the left gap, across the bottom level, out through the right wall to the
   data. Legs on a level follow its own diagonals (slope ±.5); drops are
   vertical, through the open gaps between the slabs. */
const WB_PATH =
  "M -34 132 L 116 112 L 148 124 L 212 156 L 212 204 L 124 160 L 124 208 L 208 250 L 262 268 L 316 300";
/* the waypoints the route stops at, level by level */
const WB_NODES: [number, number][] = [
  [148, 124], [212, 156],
  [212, 204], [124, 160],
  [124, 208], [208, 250],
];

function WhiteBoxArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="An open stack of code levels — one route travels down through every level, node to node, to the data">
      {/* the ambient field — cells lifted out of the open box, drifting */}
      {[[124, 60], [312, 96], [330, 250], [54, 108], [70, 300]].map(([x, y], i) => (
        <rect key={`lift-${i}`} x={x} y={y} width="5" height="5" fill="var(--color-ink-2)" opacity={0.24 + (i % 3) * 0.12} />
      ))}
      {/* the shadow — the box's pooled footprint */}
      <ellipse cx="192" cy="338" rx="106" ry="18" fill="var(--color-ink)" opacity="0.16" />

      {/* the open cube — outline only, the box is open at the top. The
          outline carries two PORTALS: breaches where the route enters
          (top-left edge) and exits (bottom-right edge) — the box is
          open to the route, not sealed. */}
      <path
        d="M 192 76 L 320 140 L 320 268 L 297 279.5 M 279 288.5 L 64 268 L 64 140 L 112 115 M 130 107 L 192 76"
        fill="none" stroke="var(--color-ink)" strokeWidth="2.5"
      />
      <line x1="192" y1="76" x2="192" y2="332" stroke="var(--color-ink)" strokeWidth="1" opacity=".25" strokeDasharray="4 8" />

      {/* the levels — each a floor of the codebase. Painter's order:
          bottom floor first, the floors above paint over it — the stack
          reads as slabs, not as concentric blobs. Each level carries its
          own thickness: the top diamond plus the extruded front skirt. */}
      {[...WB_LEVELS].reverse().map((s, ri) => {
        const i = WB_LEVELS.length - 1 - ri;
        const th = 13; /* the slab's extrusion */
        return (
          <g key={s.y}>
            {/* the skirt — the slab's visible side faces */}
            <polygon points={`96,${s.y} 192,${s.y + 48} 192,${s.y + 48 + th} 96,${s.y + th}`} fill={s.skirt} />
            <polygon points={`192,${s.y + 48} 288,${s.y} 288,${s.y + th} 192,${s.y + 48 + th}`} fill={s.skirt2} />
            {/* the top face */}
            <polygon points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} fill={s.tone} />
            <Dither id={`wb-${i}`} points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} level={s.dither} opacity={0.24} />
            <polygon points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} fill="none" stroke="var(--color-ink)" strokeWidth="1.5" opacity=".6" />
            {/* the code ticks — short reading lines riding each level */}
            {[0, 1, 2].map((k) => {
              const ox = 122 + k * 26;
              const oy = s.y - 8 + k * 8;
              return <line key={`tick-${i}-${k}`} x1={ox} y1={oy} x2={ox + 12} y2={oy} stroke="var(--color-ink)" strokeWidth="1.2" opacity="0.45" />;
            })}
          </g>
        );
      })}
      {/* the level under review lights as the route crosses it */}
      <polygon points="96,120 192,168 288,120 192,72" fill="none" stroke="var(--color-ink)" strokeWidth="2.4" className="wb-lvl1" />
      <polygon points="96,168 192,216 288,168 192,120" fill="none" stroke="var(--color-ink)" strokeWidth="2.4" className="wb-lvl2" />
      <polygon points="96,216 192,264 288,216 192,168" fill="none" stroke="var(--color-ink)" strokeWidth="2.4" className="wb-lvl3" />

      {/* the route — the base trace, the comet, the runner */}
      <path d={WB_PATH} fill="none" stroke="var(--color-ink-3)" strokeWidth="2.2" opacity=".6" />
      <path d={WB_PATH} pathLength="100" fill="none" stroke="var(--color-ink)" strokeWidth="3.2" strokeLinecap="round" className="wb-comet" />
      <circle r="4.4" fill="var(--color-ink)" className="wb-run">
        <animateMotion dur="6s" repeatCount="indefinite" path={WB_PATH} />
      </circle>

      {/* the waypoints — the stations the route walks */}
      {WB_NODES.map(([x, y], i) => (
        <rect
          key={`n-${i}`}
          x={x - 4.5} y={y - 4.5} width="9" height="9"
          fill="var(--color-paper)" stroke="var(--color-ink)" strokeWidth="1.6"
          className="h-blink" style={{ animationDelay: `${i * 0.55}s` }}
        />
      ))}

      {/* the source — the repo the route reads, riding the route's entry */}
      <g transform="translate(24,120)">
        <rect x="-8" y="-8" width="16" height="16" fill="var(--color-ink)" />
        <path d="M-3.5 -2 H0 C3 0 1.5 2 4 2" fill="none" stroke="var(--color-paper)" strokeWidth="1.3" />
        <circle cx="-3.5" cy="-2" r="1.5" fill="var(--color-paper)" />
        <circle cx="4" cy="2" r="1.5" fill="var(--color-paper)" />
      </g>
      {/* the destination — the data the route reaches, at the route's end */}
      <g transform="translate(330,304)">
        <rect x="-10" y="-10" width="20" height="20" fill="none" stroke="var(--color-ink)" strokeWidth="2" />
        <rect x="-5" y="-5" width="10" height="10" fill="var(--color-ink)" />
      </g>
    </svg>
  );
}

/* ----------------------------------------------------------------------------
   03 · PR REVIEW — the gate on the merge queue.
   Commits arrive from two branches, merge onto the rail, and pass the gate.
   The gate scans each cube: the clean pass with a check; the flawed one is
   held at the gate, marked, and drops into the tray — it never merges.
   ---------------------------------------------------------------------------- */

const GATE = { x: 200, y: 176 };

function MergeGateArt() {
  const cube = (err = false) => (
    <>
      <rect x="-11" y="-11" width="22" height="22" fill="var(--color-paper)" stroke="var(--color-ink)" strokeWidth="1.8" />
      {/* the payload mark inside the cube */}
      <line x1="-5" y1="-3" x2="5" y2="-3" stroke="var(--color-ink)" strokeWidth="1.3" opacity=".65" />
      <line x1="-5" y1="3" x2="1" y2="3" stroke="var(--color-ink)" strokeWidth="1.3" opacity=".65" />
      {err && (
        <>
          {/* the flawed payload — the whole cube turns evidence-red */}
          <rect x="-11" y="-11" width="22" height="22" fill="var(--color-err)" opacity=".16" className="wb-err" style={{ "--fd": "1.4s" } as React.CSSProperties} />
          <rect x="-11" y="-11" width="22" height="22" fill="none" stroke="var(--color-err)" strokeWidth="2" className="wb-err" style={{ "--fd": "1.4s" } as React.CSSProperties} />
          {/* the verdict — held */}
          <path d="M -6 -19 l 9 9 M 3 -19 l -9 9" stroke="var(--color-err)" strokeWidth="2" strokeLinecap="round" className="wb-err" style={{ "--fd": "1.4s" } as React.CSSProperties} />
        </>
      )}
      {!err && (
        /* the verdict — passed */
        <path d="M -6 -15 l 3.5 3.5 l 7.5 -8.5" fill="none" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" className="wb-check" style={{ "--fd": "0s" } as React.CSSProperties} />
      )}
    </>
  );
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="The merge queue — cubes arrive from two branches, the gate scans each one: clean cubes pass, the flawed one is held and never merges">
      {/* the ambient field — commit cells adrift */}
      {[[44, 66], [340, 108], [352, 268], [30, 210]].map(([x, y], i) => (
        <rect key={`mamb-${i}`} x={x} y={y} width="4" height="4" fill="var(--color-ink-3)" opacity={0.2 + (i % 3) * 0.13} />
      ))}

      {/* the two branches in — the commits that want to merge */}
      <path d="M 36 128 C 76 128, 90 152, 112 176" fill="none" stroke="var(--color-ink-3)" strokeWidth="1.8" />
      <path d="M 36 224 C 76 224, 90 200, 112 176" fill="none" stroke="var(--color-ink-3)" strokeWidth="1.8" />
      {[[46, 128], [76, 131], [46, 224], [76, 221]].map(([x, y], i) => (
        <g key={`cc-${i}`}>
          <rect x={x - 7} y={y - 7} width="14" height="14" fill="var(--color-ink)" opacity={i % 2 === 0 ? 0.9 : 0.55} />
          {i > 0 && i % 2 === 0 && <line x1={x - 20} y1={y} x2={x - 8} y2={y} stroke="var(--color-ink-2)" strokeWidth="1.2" opacity=".6" />}
        </g>
      ))}

      {/* the rail — the one line every change must cross, with its ties */}
      <line x1="112" y1={GATE.y} x2="344" y2={GATE.y} stroke="var(--color-ink)" strokeWidth="2.2" opacity=".9" />
      {[132, 152, 246, 266, 286, 306, 326].map((x) => (
        <line key={`tie-${x}`} x1={x} y1={GATE.y + 5} x2={x} y2={GATE.y + 10} stroke="var(--color-ink-3)" strokeWidth="1.4" opacity=".55" />
      ))}
      {/* the junction — where the two branches become the one queue */}
      <rect x="108" y={GATE.y - 4} width="8" height="8" fill="var(--color-ink)" />
      <path d="M 344 169 l 11 7 l -11 7" fill="none" stroke="var(--color-ink)" strokeWidth="2.2" />

      {/* the gate — the scanner every cube passes under: a full frame the
          rail crosses, posts thicker than the rail, beam sweeping inside */}
      <line x1={GATE.x - 12} y1="118" x2={GATE.x - 12} y2="234" stroke="var(--color-ink)" strokeWidth="3" />
      <line x1={GATE.x + 12} y1="118" x2={GATE.x + 12} y2="234" stroke="var(--color-ink)" strokeWidth="3" />
      <line x1={GATE.x - 12} y1="118" x2={GATE.x + 12} y2="118" stroke="var(--color-ink)" strokeWidth="3" />
      <line x1={GATE.x - 12} y1="234" x2={GATE.x + 12} y2="234" stroke="var(--color-ink)" strokeWidth="3" />
      {/* the scan — the beam that sweeps every cube in the gate */}
      <line x1={GATE.x - 14} y1={GATE.y} x2={GATE.x + 14} y2={GATE.y} stroke="var(--color-ink)" strokeWidth="2.4" className="wb-scanline" />

      {/* the held tray — where the flawed cube drops, never merging.
          The drop line ties the tray to the gate: what is held at the
          gate lands here. */}
      <line x1={GATE.x} y1={GATE.y + 8} x2={GATE.x} y2={GATE.y + 18} stroke="var(--color-ink-3)" strokeWidth="1.2" strokeDasharray="2 3" opacity=".7" />
      <rect x={GATE.x - 19} y={GATE.y + 20} width="38" height="38" fill="none" stroke="var(--color-ink-3)" strokeWidth="1.4" strokeDasharray="5 4" opacity=".9" />
      <line x1={GATE.x - 19} y1={GATE.y + 58} x2={GATE.x + 19} y2={GATE.y + 58} stroke="var(--color-ink-3)" strokeWidth="1.4" opacity=".9" />

      {/* the queue — clean cubes pass with a check */}
      <g transform={`translate(${GATE.x},${GATE.y})`}>
        <g className="wb-cube-pass" style={{ transform: "translate(148px,0)", "--fd": "0s" } as React.CSSProperties}>
          {cube(false)}
        </g>
        <g className="wb-cube-pass" style={{ transform: "translate(148px,0)", "--fd": "2.8s" } as React.CSSProperties}>
          {cube(false)}
        </g>
        {/* the held cube — scanned, marked, dropped into the tray */}
        <g className="wb-cube-hold" style={{ transform: "translate(0,39px)", "--fd": "1.4s" } as React.CSSProperties}>
          {cube(true)}
        </g>
      </g>
    </svg>
  );
}

const CARDS = [
  {
    title: "Black-box",
    sub: "Your live app, attacked from the outside.",
    href: "/products/black-box-pentest",
    bullet: "bg-ink",
    art: <BlackBoxArt />,
    backdropId: "outside",
  },
  {
    title: "White-box",
    sub: "Your code, read the way an attacker would.",
    href: "/products/white-box-pentest",
    bullet: "bg-ink-2",
    art: <WhiteBoxArt />,
    backdropId: "inside",
  },
  {
    title: "PR review",
    sub: "Every pull request, checked before it merges.",
    href: "/products/pr-review",
    bullet: "bg-ink-3",
    art: <MergeGateArt />,
    backdropId: "merge",
  },
];

export function WaysCards() {
  return (
    <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
      {CARDS.map((c, i) => (
        <Reveal key={c.title} delay={i * 90}>
          <Link href={c.href} className="group block">
            {/* the illustration frame — the reference's bordered square,
                its corner crop ticks, and the dotted iso-paper ground */}
            <div className="relative border border-hairline-2 bg-paper transition-colors duration-300 group-hover:border-ink-3 overflow-hidden">
              <div className="aspect-square w-full">
                <ArtBackdrop id={c.backdropId} />
                {c.art}
              </div>
              <FrameTicks />
            </div>
            {/* the title row — 30px sans, the bullet square, the arrow at
                the right edge (the reference's own title grammar) */}
            <div className="mt-6 flex items-center justify-between gap-4">
              <h3 className="flex items-center gap-3 text-[1.875rem] leading-[1.2] font-display text-ink font-medium">
                <span aria-hidden="true" className={`inline-block w-[10px] h-[10px] ${c.bullet} group-hover:bg-ink transition-colors`} />
                {c.title}
              </h3>
              <ArrowRight className="shrink-0 text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1" />
            </div>
            <p className="mt-2 text-[1rem] text-ink-2">{c.sub}</p>
          </Link>
        </Reveal>
      ))}
    </div>
  );
}
