/* PixelBand — the reference's signature transition, decoded from the live
   DOM (trident.security, 1440×900): every section seam is bridged by a
   160px band = 40px solid block + an 80px crispEdges SVG carrying TWO rows
   of chunky pixel blocks (each row 40px tall, widths 40–440, viewBox
   -1920 0 5280 80, center-anchored at 5280px wide), the lower row
   partially filling the upper row's gaps. The band's ground is the LIGHT
   side's color; the bricks + solid carry the DARK side's color; the solid
   block always sits flush against the dark side (dark above → normal,
   dark below → scaleY(-1)). For the cream CTA exiting into the night
   footer, the band ground flips to night and the cream carries the bricks
   — the reference's blue→footer gap grammar exactly.

   The brick layout below is a measured transcription of the reference's
   own generated pattern (53 segments) — fixed, deterministic, SSR-safe. */

export type PixelBandProps = {
  /** the color of the bricks + solid block (the "demolition" color) */
  brick: string;
  /** the band's ground color (the quiet side the bricks scatter into) */
  ground: string;
  /** true when the brick side is BELOW the band (dark section follows) */
  flip?: boolean;
  /** omit the solid 40px row (for seams where only the dither reads) */
  solid?: boolean;
};

/* row 0 (y=0..40) — 29 blocks, measured widths */
const ROW_0: [number, number][] = [
  [-1880, 400], [-1440, 80], [-1320, 40], [-1160, 40], [-1080, 40],
  [-1000, 120], [-840, 40], [-760, 40], [-680, 40], [-600, 40],
  [-480, 280], [-160, 40], [-80, 40], [0, 120], [160, 80],
  [280, 440], [760, 40], [840, 320], [1200, 40], [1400, 40],
  [1480, 80], [1640, 40], [1800, 120], [2040, 40], [2280, 40],
  [2480, 280], [2880, 80], [3040, 120], [3240, 120],
];

/* row 1 (y=40..80) — 24 blocks, filling row 0's gaps at the margins
   and mid-band */
const ROW_1: [number, number][] = [
  [-1720, 80], [-1600, 40], [-1520, 40], [-1160, 40], [-960, 40],
  [-760, 40], [-240, 40], [40, 80], [160, 40], [360, 40],
  [480, 120], [840, 40], [960, 40], [1040, 40], [1440, 40],
  [1560, 80], [2080, 40], [2240, 40], [2440, 40], [2640, 40],
  [2800, 40], [2880, 40], [3080, 80], [3280, 80],
];

function d(rows: [number, number][], y: number) {
  return rows
    .map(([x, w]) => `M${x} ${y}h${w}v40h-${w}z`)
    .join("");
}

export function PixelBand({ brick, ground, flip = false, solid = true }: PixelBandProps) {
  return (
    <div
      aria-hidden="true"
      className="relative h-40 w-full overflow-hidden"
      style={{ background: ground, transform: flip ? "scaleY(-1)" : undefined }}
    >
      {solid && (
        <div className="absolute inset-x-0 top-0 h-10" style={{ background: brick }} />
      )}
      <svg
        className="absolute top-10 h-20 max-w-none"
        height={80}
        shapeRendering="crispEdges"
        style={{ left: "calc(50% - 2640px)" }}
        viewBox="-1920 0 5280 80"
        width={5280}
      >
        <path d={d(ROW_0, 0)} fill={brick} />
        <path d={d(ROW_1, 40)} fill={brick} />
      </svg>
    </div>
  );
}
