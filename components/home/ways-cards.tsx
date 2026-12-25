import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";

/* ============================================================================
   ways-cards (chantier 138) — the reference's band-one grammar, measured
   live: the headline riding the top of the light band, then the three
   equal illustration cards (384×480 each): a bordered square frame holding
   a dithered isometric technical illustration, the title row at 30px with
   the arrow at the right edge, and the one-line sub. The illustrations are
   Harch's own grayscale pixel art — an isometric cube with a door (the
   outside), an open wireframe with layered sheets (the inside), and the
   two lines through one gate (every merge). Patterns follow the
   reference; pixels and words are ours.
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

/* -- 01 · outside — the isometric cube with the door -- */
function OutsideArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="An isometric cube with a dark doorway on its front face">
      <defs>
        <linearGradient id="ob-top" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#d9d9de" />
          <stop offset="1" stopColor="#a8a8b0" />
        </linearGradient>
        <linearGradient id="ob-left" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#7c7c86" />
          <stop offset="1" stopColor="#4a4a52" />
        </linearGradient>
        <linearGradient id="ob-right" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#3f3f46" />
          <stop offset="1" stopColor="#1e1e24" />
        </linearGradient>
      </defs>
      {/* the ambient particle field — probes drifting around the target */}
      {[[36, 108], [330, 96], [352, 200], [30, 252], [340, 300], [26, 336]].map(([x, y], i) => (
        <rect key={`amb-${i}`} x={x} y={y} width="4" height="4" fill="var(--color-ink-3)" opacity={0.25 + (i % 3) * 0.18} />
      ))}
      {/* the shadow — a soft ellipse pooled under the cube */}
      <ellipse cx="192" cy="330" rx="118" ry="22" fill="var(--color-ink)" opacity="0.18" />
      {/* the probe ray, from off the shoulder to the face */}
      <line x1="56" y1="72" x2="152" y2="168" stroke="var(--color-ink-2)" strokeWidth="2" strokeDasharray="6 8" />
      <rect x="44" y="60" width="16" height="16" fill="var(--color-ink)" />
      {/* the ghost cube — a second, offset stack behind the first */}
      <polygon points="192,64 286,112 192,160 98,112" fill="#c7c7cd" opacity="0.55" />
      {/* the cube — three faces in stepped tones, the dither riding as texture */}
      <polygon points="192,96 304,152 192,208 80,152" fill="url(#ob-top)" />
      <polygon points="80,152 192,208 192,320 80,264" fill="url(#ob-left)" />
      <polygon points="192,208 304,152 304,264 192,320" fill="url(#ob-right)" />
      <Dither id="ob-t" points="192,96 304,152 192,208 80,152" level={0.3} opacity={0.3} />
      <Dither id="ob-l" points="80,152 192,208 192,320 80,264" level={0.55} opacity={0.35} />
      <Dither id="ob-r" points="192,208 304,152 304,264 192,320" level={0.8} opacity={0.4} />
      {/* the outlines */}
      <polygon points="192,96 304,152 192,208 80,152" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="80,152 192,208 192,320 80,264" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="192,208 304,152 304,264 192,320" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      {/* the scan band — one bright row sweeping the right face */}
      <polygon points="192,232 272,192 272,208 192,248" fill="#efeff1" opacity="0.85" />
      {/* the door — the way in, solid */}
      <rect x="204" y="224" width="36" height="56" fill="var(--color-night)" />
      <rect x="204" y="224" width="36" height="56" fill="none" stroke="var(--color-ink)" strokeWidth="2" />
      {/* the pedestal cube */}
      <rect x="286" y="272" width="34" height="34" fill="var(--color-ink)" opacity=".9" />
      <rect x="298" y="260" width="34" height="34" fill="var(--color-ink)" opacity=".45" />
    </svg>
  );
}

/* -- 02 · inside — the open wireframe with the layered sheets -- */
function InsideArt() {
  const sheets: { y: number; tone: string; level: number }[] = [
    { y: 216, tone: "#6e6e78", level: 0.22 },
    { y: 184, tone: "#9a9aa3", level: 0.42 },
    { y: 152, tone: "#c5c5cc", level: 0.62 },
  ];
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="An open wireframe cube holding three dithered code layers">
      <defs>
        <linearGradient id="in-floor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#efeff1" stopOpacity="0.9" />
          <stop offset="1" stopColor="#c7c7cd" stopOpacity="0.25" />
        </linearGradient>
      </defs>
      {/* the ambient field — cells lifted out of the open box, drifting */}
      {[[124, 84], [268, 72], [318, 116], [66, 120], [330, 190], [58, 210]].map(([x, y], i) => (
        <rect key={`lift-${i}`} x={x} y={y} width="5" height="5" fill="var(--color-ink-2)" opacity={0.3 + (i % 3) * 0.14} />
      ))}
      {/* the shadow — the box's pooled footprint */}
      <ellipse cx="192" cy="338" rx="104" ry="18" fill="var(--color-ink)" opacity="0.16" />
      {/* the open cube — outline only, the box is open at the top */}
      <polygon points="192,76 320,140 320,268 192,332 64,268 64,140" fill="none" stroke="var(--color-ink)" strokeWidth="2.5" />
      <line x1="192" y1="76" x2="192" y2="332" stroke="var(--color-ink)" strokeWidth="1" opacity=".25" strokeDasharray="4 8" />
      {/* the floor sheet — the box's own base, fading down */}
      <polygon points="120,276 192,304 264,276 192,248" fill="url(#in-floor)" />
      {/* the three sheets — the layers of the codebase, lighter as they rise,
          each carrying code ticks (the lines a reader sees) */}
      {sheets.map((s, i) => (
        <g key={s.y}>
          <polygon points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} fill={s.tone} />
          <Dither id={`in-${i}`} points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} level={s.level} opacity={0.28} />
          <polygon points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} fill="none" stroke="var(--color-ink)" strokeWidth="1.6" opacity=".65" />
          {/* the pins — each layer held in the frame */}
          <line x1="192" y1={s.y - 48} x2="192" y2={s.y} stroke="var(--color-ink-2)" strokeWidth="1.4" />
          {/* the code ticks — short reading lines riding each sheet */}
          {[0, 1, 2].map((k) => {
            const ox = 118 + k * 26;
            const oy = s.y - 6 + k * 8;
            return <line key={`tick-${i}-${k}`} x1={ox} y1={oy} x2={ox + 12} y2={oy} stroke="var(--color-ink)" strokeWidth="1.2" opacity="0.5" />;
          })}
        </g>
      ))}
      {/* the reader — a cursor cell dropped into the top layer, ringed by
          its focus halo (the reference's selected-object glow) */}
      <circle cx="192" cy="114" r="17" fill="none" stroke="var(--color-ink-3)" strokeWidth="1" strokeDasharray="3 4" opacity="0.7" />
      <rect x="184" y="106" width="16" height="16" fill="var(--color-ink)" />
      <line x1="192" y1="122" x2="192" y2="152" stroke="var(--color-ink-2)" strokeWidth="1.4" strokeDasharray="3 5" />
    </svg>
  );
}

/* -- 03 · every merge — the two lines through the one gate -- */
function MergeArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="Two branch lines converging through a single gate square">
      <defs>
        <linearGradient id="mg-branch" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#8e8e97" stopOpacity="0.35" />
          <stop offset="1" stopColor="#3f3f46" stopOpacity="0.85" />
        </linearGradient>
        <linearGradient id="mg-out" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#3f3f46" />
          <stop offset="1" stopColor="#101014" />
        </linearGradient>
      </defs>
      {/* the ambient field — commit cells adrift */}
      {[[46, 168], [336, 132], [356, 262], [40, 296], [318, 320]].map(([x, y], i) => (
        <rect key={`mamb-${i}`} x={x} y={y} width="4" height="4" fill="var(--color-ink-3)" opacity={0.22 + (i % 3) * 0.15} />
      ))}
      {/* the two branches in — gradient bands, the commits as cells */}
      <polygon points="40,104 200,104 200,136 40,136" fill="url(#mg-branch)" />
      <polygon points="40,216 200,216 200,248 40,248" fill="url(#mg-branch)" />
      <Dither id="mg-a" points="40,104 200,104 200,136 40,136" level={0.4} opacity={0.25} />
      <Dither id="mg-b" points="40,248 200,248 200,216 40,216" level={0.4} opacity={0.25} />
      {/* the elbows into the gate */}
      <line x1="200" y1="120" x2="248" y2="168" stroke="var(--color-ink)" strokeWidth="2" />
      <line x1="200" y1="232" x2="248" y2="184" stroke="var(--color-ink)" strokeWidth="2" />
      {/* the commits — small solid cells riding the lines, linked by ticks */}
      {[72, 120, 168].map((x) => (
        <g key={`ca-${x}`}>
          <rect x={x} y="112" width="16" height="16" fill="var(--color-ink)" />
          <line x1={x - 9} y1="120" x2={x - 2} y2="120" stroke="var(--color-ink-2)" strokeWidth="1.2" opacity="0.6" />
        </g>
      ))}
      {[96, 144].map((x) => (
        <g key={`cb-${x}`}>
          <rect x={x} y="224" width="16" height="16" fill="var(--color-ink)" opacity=".85" />
          <line x1={x - 9} y1="232" x2={x - 2} y2="232" stroke="var(--color-ink-2)" strokeWidth="1.2" opacity="0.6" />
        </g>
      ))}
      {/* the gate — the one door every change passes, haloed as the
          checkpoint it is */}
      <circle cx="264" cy="176" r="40" fill="none" stroke="var(--color-ink-3)" strokeWidth="1" strokeDasharray="3 4" opacity="0.55" />
      <rect x="240" y="152" width="48" height="48" fill="var(--color-night)" stroke="var(--color-ink)" strokeWidth="2.5" />
      <rect x="248" y="160" width="8" height="8" fill="var(--color-paper)" />
      <rect x="272" y="184" width="8" height="8" fill="var(--color-paper)" />
      {/* the merged line out — the one that survives the gate, its pass
          marks (the checks the gate stamps) riding above it */}
      <polygon points="288,176 344,176 344,192 288,192" fill="url(#mg-out)" />
      <line x1="288" y1="176" x2="344" y2="176" stroke="var(--color-ink)" strokeWidth="1.5" opacity=".5" />
      {[300, 318, 336].map((x) => (
        <path key={`chk-${x}`} d={`M${x} 160 l3 3 5-6`} fill="none" stroke="var(--color-ink)" strokeWidth="1.4" opacity="0.75" />
      ))}
      {/* the held one — dropped at the gate, never passing */}
      <line x1="264" y1="200" x2="264" y2="236" stroke="var(--color-ink-2)" strokeWidth="1.4" strokeDasharray="3 5" />
      <rect x="256" y="236" width="16" height="16" fill="none" stroke="var(--color-ink-2)" strokeWidth="1.6" strokeDasharray="4 4" />
    </svg>
  );
}

const CARDS = [
  {
    title: "Black-box",
    sub: "Your live app, attacked from the outside.",
    href: "/platform/black-box",
    bullet: "bg-ink",
    art: <OutsideArt />,
    backdropId: "outside",
  },
  {
    title: "White-box",
    sub: "Your code, read the way an attacker would.",
    href: "/platform/white-box",
    bullet: "bg-ink-2",
    art: <InsideArt />,
    backdropId: "inside",
  },
  {
    title: "PR review",
    sub: "Every pull request, checked before it merges.",
    href: "/platform/code-review",
    bullet: "bg-ink-3",
    art: <MergeArt />,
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
