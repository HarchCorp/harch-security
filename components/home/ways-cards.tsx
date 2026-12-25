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

/* -- 01 · outside — the isometric cube with the door -- */
function OutsideArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="An isometric dithered cube with a dark doorway on its front face">
      {/* the probe ray, from off the shoulder to the face */}
      <line x1="56" y1="72" x2="152" y2="168" stroke="var(--color-ink-2)" strokeWidth="2" strokeDasharray="6 8" />
      <rect x="44" y="60" width="16" height="16" fill="var(--color-ink)" />
      {/* the cube — top, left, right faces in stepped dither densities */}
      <Dither id="ob-t" points="192,96 304,152 192,208 80,152" level={0.3} />
      <Dither id="ob-l" points="80,152 192,208 192,320 80,264" level={0.55} />
      <Dither id="ob-r" points="192,208 304,152 304,264 192,320" level={0.8} />
      {/* the outlines */}
      <polygon points="192,96 304,152 192,208 80,152" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="80,152 192,208 192,320 80,264" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
      <polygon points="192,208 304,152 304,264 192,320" fill="none" stroke="var(--color-ink)" strokeWidth="2" opacity=".5" />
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
  const sheets: { y: number; level: number }[] = [
    { y: 216, level: 0.22 },
    { y: 184, level: 0.42 },
    { y: 152, level: 0.62 },
  ];
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="An open wireframe cube holding three dithered code layers">
      {/* the open cube — outline only, the box is open at the top */}
      <polygon points="192,76 320,140 320,268 192,332 64,268 64,140" fill="none" stroke="var(--color-ink)" strokeWidth="2.5" />
      <line x1="192" y1="76" x2="192" y2="332" stroke="var(--color-ink)" strokeWidth="1" opacity=".25" strokeDasharray="4 8" />
      {/* the three sheets — the layers of the codebase, denser as they deepen */}
      {sheets.map((s, i) => (
        <g key={s.y}>
          <Dither id={`in-${i}`} points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} level={s.level} />
          <polygon points={`96,${s.y} 192,${s.y + 48} 288,${s.y} 192,${s.y - 48}`} fill="none" stroke="var(--color-ink)" strokeWidth="1.6" opacity=".65" />
          {/* the pins — each layer held in the frame */}
          <line x1="192" y1={s.y - 48} x2="192" y2={s.y} stroke="var(--color-ink-2)" strokeWidth="1.4" />
        </g>
      ))}
      {/* the reader — a single cursor cell dropped into the top layer */}
      <rect x="184" y="106" width="16" height="16" fill="var(--color-ink)" />
      <line x1="192" y1="122" x2="192" y2="152" stroke="var(--color-ink-2)" strokeWidth="1.4" strokeDasharray="3 5" />
    </svg>
  );
}

/* -- 03 · every merge — the two lines through the one gate -- */
function MergeArt() {
  return (
    <svg viewBox="0 0 384 384" className="w-full h-full block" role="img" aria-label="Two branch lines converging through a single gate square">
      {/* the two branches in — dithered bands, the commits as cells */}
      <Dither id="mg-a" points="40,104 200,104 200,136 40,136" level={0.4} />
      <Dither id="mg-b" points="40,248 200,248 200,216 40,216" level={0.4} />
      {/* the elbows into the gate */}
      <line x1="200" y1="120" x2="248" y2="168" stroke="var(--color-ink)" strokeWidth="2" />
      <line x1="200" y1="232" x2="248" y2="184" stroke="var(--color-ink)" strokeWidth="2" />
      {/* the commits — small solid cells riding the lines */}
      {[72, 120, 168].map((x) => (
        <rect key={`ca-${x}`} x={x} y="112" width="16" height="16" fill="var(--color-ink)" />
      ))}
      {[96, 144].map((x) => (
        <rect key={`cb-${x}`} x={x} y="224" width="16" height="16" fill="var(--color-ink)" opacity=".85" />
      ))}
      {/* the gate — the one door every change passes */}
      <rect x="240" y="152" width="48" height="48" fill="var(--color-night)" stroke="var(--color-ink)" strokeWidth="2.5" />
      <rect x="248" y="160" width="8" height="8" fill="var(--color-paper)" />
      <rect x="272" y="184" width="8" height="8" fill="var(--color-paper)" />
      {/* the merged line out — the one that survives the gate */}
      <Dither id="mg-o" points="288,176 344,176 344,192 288,192" level={0.55} />
      <line x1="288" y1="176" x2="344" y2="176" stroke="var(--color-ink)" strokeWidth="1.5" opacity=".5" />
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
    art: <OutsideArt />,
  },
  {
    title: "White-box",
    sub: "Your code, read the way an attacker would.",
    href: "/platform/white-box",
    art: <InsideArt />,
  },
  {
    title: "PR review",
    sub: "Every pull request, checked before it merges.",
    href: "/platform/code-review",
    art: <MergeArt />,
  },
];

export function WaysCards() {
  return (
    <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
      {CARDS.map((c, i) => (
        <Reveal key={c.title} delay={i * 90}>
          <Link href={c.href} className="group block">
            {/* the illustration frame — the reference's bordered square */}
            <div className="border border-hairline-2 bg-paper transition-colors duration-300 group-hover:border-ink-3 overflow-hidden">
              <div className="aspect-square w-full">{c.art}</div>
            </div>
            {/* the title row — 30px sans, the arrow at the right edge */}
            <div className="mt-6 flex items-center justify-between gap-4">
              <h3 className="flex items-center gap-3 text-[1.875rem] leading-[1.2] font-display text-ink font-medium">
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
