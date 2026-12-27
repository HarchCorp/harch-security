/* NavArt — the mega-menu's per-item illustrations: naive pixel drawings,
   little squares on a 10×10 grid, one accent each. The reference's child-
   drawn grammar: not polished icons, small machines. Tone: ink on paper;
   '+' = mid tone, 'x' = the err accent (the one thing that matters). */

export type NavArtName =
  | "blackbox" | "whitebox" | "review" | "cloud"
  | "console" | "walkthrough" | "record" | "desk"
  | "all" | "startups" | "security" | "enterprise"
  | "compare" | "datahand" | "steps" | "engineering"
  | "webapp" | "defend" | "integrations" | "government"
  | "onetime" | "soc2" | "fintech" | "bank" | "health";

/* each picture: 10 rows × 10 cols — '#' ink, '+' mid, 'x' accent, '.' empty */
const PICTURES: Record<NavArtName, string[]> = {
  /* the compare — two ways measured, bar against bar */
  compare: [
    "..........",
    "..#....#..",
    "..#....#..",
    "..#....#..",
    "..#..#.#..",
    "..#..#.#..",
    "..x..#.#..",
    "..######..",
    "..........",
    "..........",
  ],
  /* the handover — a lock in a box, what we touch and keep */
  datahand: [
    "..........",
    "....##....",
    "...#..#...",
    "..######..",
    "..#+..#...",
    "..#.x.#...",
    "..######..",
    "...####...",
    "..........",
    "..........",
  ],
  /* the steps — one step at a time, from URL to fix */
  steps: [
    "..........",
    "......+x..",
    "....####..",
    "....#.....",
    "..####....",
    "..#.......",
    "####......",
    "##........",
    "..........",
    "..........",
  ],
  /* the builders — the brackets the fix lands in */
  engineering: [
    "..........",
    "...#..#...",
    "..#....#..",
    ".....#....",
    "....#.....",
    "...#......",
    "..#....#..",
    "...#..#...",
    "..........",
    "....x.....",
  ],
  /* the cube that catches probes — sockets, one door found */
  blackbox: [
    "+.........",
    "...####...",
    "..#++++#..",
    ".#+..+.#+.",
    ".#+.x..#+.",
    ".#+..+.#+.",
    "..#++++#..",
    "...####...",
    ".+.......+",
    "..........",
  ],
  /* the levels — one route winding down through them to the data */
  whitebox: [
    "..........",
    "...+......",
    ".######...",
    "......+...",
    "...+......",
    ".######...",
    "...+......",
    "......+...",
    ".######...",
    ".......x..",
  ],
  /* the gate — cubes pass, one is held */
  review: [
    ".....#....",
    "..#.#.#...",
    "..#.##.#..",
    ".+.#..#.+.",
    ".+.#++#.+.",
    "..#.##.#..",
    "..#....#..",
    ".....x....",
    "..........",
    "..........",
  ],
  /* the cloud — the bucket that reads public */
  cloud: [
    "..........",
    "...####...",
    "..######..",
    ".########.",
    ".########.",
    "..##..##..",
    "..#....#..",
    "..#.x..#..",
    "..#....#..",
    "..######..",
  ],
  /* the console — the operator's window */
  console: [
    "..........",
    "##########",
    "#.##.##..#",
    "#........#",
    "#.#......#",
    "#..#.....#",
    "#.#.#....#",
    "#........#",
    "##########",
    "..........",
  ],
  /* the walkthrough — one run, replayed */
  walkthrough: [
    "..........",
    "##########",
    "#........#",
    "#..#.....#",
    "#..##....#",
    "#..###...#",
    "#..##....#",
    "#..#.....#",
    "##########",
    "..........",
  ],
  /* the run record — the log, kept */
  record: [
    "..........",
    "..#######.",
    "..#.....##",
    "..#.#.#..#",
    "..#......#",
    "..#.#.#..#",
    "..#......#",
    "..#.#.#..#",
    "..#######.",
    "........x.",
  ],
  /* the engagement desk — the customer's side */
  desk: [
    "..........",
    "..........",
    "##......##",
    ".#......#.",
    ".########.",
    "..........",
    "....++....",
    "...++++...",
    "..######..",
    "..........",
  ],
  /* all solutions — the whole field */
  all: [
    "..........",
    ".##....##.",
    ".##....##.",
    "..........",
    "....x.....",
    "..........",
    ".##....##.",
    ".##....##.",
    "..........",
    "..........",
  ],
  /* startups — the first deal's rocket */
  startups: [
    "....#.....",
    "...###....",
    "...###....",
    "..#####...",
    "..#####...",
    "..#####...",
    ".##...##..",
    ".#..x..#..",
    "....#.....",
    "...#.#....",
  ],
  /* security teams — the shield */
  security: [
    "...####...",
    "..######..",
    ".########.",
    ".##.##.##.",
    ".##.##.##.",
    ".##.##.##.",
    "..######..",
    "...####...",
    "....##....",
    "....x.....",
  ],
  /* enterprise — the estate, floors of it */
  enterprise: [
    "...####...",
    "...#..#...",
    "..######..",
    "..#+#x+#..",
    "..######..",
    "..#+#+#...",
    "..######..",
    "..#+#+#...",
    ".########.",
    "..........",
  ],
  /* the live app — a window attacked from outside, one flaw found */
  webapp: [
    "..........",
    "##########",
    "#.##.##..#",
    "#++++++++#",
    "#........#",
    "#...x....#",
    "#..x.....#",
    "#........#",
    "##########",
    "..........",
  ],
  /* defend — the trap that catches agents, a cage around the intruder */
  defend: [
    "..........",
    "..######..",
    ".#......#.",
    ".#..##..#.",
    ".#.#x.#.#.",
    ".#..##..#.",
    ".#......#.",
    "..#....#..",
    "...####...",
    "..........",
  ],
  /* integrations — the plug that meets its socket, one spark */
  integrations: [
    "..........",
    "..........",
    "..##......",
    ".#++#.....",
    ".#++####..",
    ".#++#xx#..",
    ".#++####..",
    "..##..#...",
    "..........",
    "..........",
  ],
  /* government — the portico, columns under one roof */
  government: [
    "..........",
    "...####...",
    "..######..",
    ".########.",
    ".#..#..#..",
    ".#..#..#..",
    ".#..x..#..",
    ".#..#..#..",
    ".########.",
    "..........",
  ],
  /* one-time pentest — the single report, one exploitable marked */
  onetime: [
    "..........",
    "..######..",
    "..#....##.",
    "..#.....#.",
    "..#..x..#.",
    "..#.....#.",
    "..#..x..#.",
    "..#.....#.",
    "..######..",
    "..........",
  ],
  /* soc 2 — the evidence page, rows a reviewer can trace */
  soc2: [
    "..........",
    ".#######..",
    ".#......#.",
    ".#+.....#.",
    ".#......#.",
    ".#.x....#.",
    ".#......#.",
    ".#+.....#.",
    ".#######..",
    "..........",
  ],
  /* fintech — the coin that must only move for its owner */
  fintech: [
    "..........",
    "...####...",
    "..######..",
    ".##++++##.",
    ".#+x+++##.",
    ".##++++##.",
    "..######..",
    "...####...",
    "..........",
    "..........",
  ],
  /* bank — the vault door, spokes and one seam */
  bank: [
    "..........",
    "..######..",
    ".##....##.",
    ".#..x...#.",
    ".##.##.##.",
    ".##.##.##.",
    ".#......#.",
    ".##....##.",
    "..######..",
    "..........",
  ],
  /* health — the cross over the records */
  health: [
    "..........",
    "....##....",
    "....##....",
    "..######..",
    "..##x###..",
    "..######..",
    "....##....",
    "....##....",
    "..........",
    "..........",
  ],
};

export function NavArt({ name, size = 44, className = "" }: { name: NavArtName; size?: number; className?: string }) {
  const pic = PICTURES[name];
  const CELL = 4;
  /* the tile follows the size it is given — 36 in the mega-menu rows
     (the one-line-note pitch), 40 in the mobile sheet, 44 elsewhere */
  return (
    <span
      aria-hidden="true"
      style={{ width: `${size}px`, height: `${size}px` }}
      className={`grid place-items-center shrink-0 border border-hairline-2 bg-paper-2/70 group-hover:border-ink-3 transition-colors ${className}`}
    >
      <svg viewBox="0 0 40 40" width={size - 12} height={size - 12} shapeRendering="crispEdges">
        {pic.map((row, y) =>
          row.split("").map((c, x) => {
            if (c === ".") return null;
            const fill = c === "#" ? "var(--color-ink)" : c === "+" ? "var(--color-ink-3)" : "var(--color-err)";
            return <rect key={`${x}-${y}`} x={x * CELL} y={y * CELL} width={CELL} height={CELL} fill={fill} opacity={c === "+" ? 0.55 : c === "x" ? 0.9 : 0.92} />;
          })
        )}
      </svg>
    </span>
  );
}
