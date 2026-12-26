/* ============================================================================
   glyphs.tsx (chantier 143) — the site's technical mark alphabet.

   The reference's decisive lead was glyph-level density: dozens of small,
   meaningful technical marks riding its surfaces. This is Harch's own
   alphabet — eighteen mono-weight marks in one design language (square
   terminals, hairline strokes, one pixel accent each), drawn in
   currentColor so every tone context (ink on paper, cream on night, acid
   evidence) inherits automatically. Each mark has a job — no decorative
   shapes: a mark names a thing (a probe, a vault, a retest loop) the way
   an engineering drawing names a part.
   ========================================================================== */

export type GlyphName =
  | "map"
  | "probe"
  | "window"
  | "endpoint"
  | "branch"
  | "cloud"
  | "retest"
  | "vault"
  | "packet"
  | "scope"
  | "key"
  | "git"
  | "globe"
  | "hex"
  | "terminal"
  | "users"
  | "route"
  | "lock";

const S = 16; /* one drawing space, scaled by the size prop */

export function Glyph({
  name,
  size = 14,
  className = "",
  label,
}: {
  name: GlyphName;
  size?: number;
  className?: string;
  label?: string;
}) {
  return (
    <svg
      width={size}
      height={size}
      viewBox={`0 0 ${S} ${S}`}
      className={className}
      role={label ? "img" : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      fill="none"
    >
      {MARKS[name]()}
    </svg>
  );
}

/* each mark — stroke inherits currentColor; the one pixel accent is a
   filled square that reads at any size */
const MARKS: Record<GlyphName, () => React.ReactNode> = {
  /* the surface map — a grid with the two live points and their link */
  map: () => (
    <>
      <rect x="1.5" y="1.5" width="13" height="13" strokeWidth="1.2" stroke="currentColor" opacity=".55" />
      <line x1="5.5" y1="5.5" x2="10.5" y2="10.5" stroke="currentColor" strokeWidth="1" opacity=".8" />
      <rect x="4" y="4" width="3" height="3" fill="currentColor" />
      <rect x="9" y="9" width="3" height="3" fill="currentColor" opacity=".55" />
    </>
  ),
  /* the probe — a crosshair; the center dot is the finding */
  probe: () => (
    <>
      <circle cx="8" cy="8" r="5.5" stroke="currentColor" strokeWidth="1.2" />
      <line x1="8" y1="0.5" x2="8" y2="4" stroke="currentColor" strokeWidth="1.2" />
      <line x1="8" y1="12" x2="8" y2="15.5" stroke="currentColor" strokeWidth="1.2" />
      <line x1="0.5" y1="8" x2="4" y2="8" stroke="currentColor" strokeWidth="1.2" />
      <line x1="12" y1="8" x2="15.5" y2="8" stroke="currentColor" strokeWidth="1.2" />
      <rect x="7" y="7" width="2" height="2" fill="currentColor" />
    </>
  ),
  /* the browser window — three chrome dots over one content rule */
  window: () => (
    <>
      <rect x="1.5" y="2.5" width="13" height="11" rx="1" stroke="currentColor" strokeWidth="1.2" />
      <line x1="1.5" y1="5.5" x2="14.5" y2="5.5" stroke="currentColor" strokeWidth="1" opacity=".7" />
      <circle cx="3.6" cy="4" r=".7" fill="currentColor" />
      <circle cx="5.4" cy="4" r=".7" fill="currentColor" opacity=".6" />
      <circle cx="7.2" cy="4" r=".7" fill="currentColor" opacity=".35" />
      <rect x="3.5" y="7.5" width="5" height="1.4" fill="currentColor" opacity=".5" />
      <rect x="3.5" y="10" width="8" height="1.4" fill="currentColor" opacity=".25" />
    </>
  ),
  /* the endpoint — a bracketed route with the live method mark */
  endpoint: () => (
    <>
      <path d="M5 3.5 H2.5 V12.5 H5" stroke="currentColor" strokeWidth="1.2" />
      <path d="M11 3.5 H13.5 V12.5 H11" stroke="currentColor" strokeWidth="1.2" />
      <rect x="6.5" y="7" width="3" height="2" fill="currentColor" />
      <line x1="6.5" y1="11" x2="9.5" y2="11" stroke="currentColor" strokeWidth="1" opacity=".5" />
    </>
  ),
  /* the branch — two lines through one point (a merge, a fork) */
  branch: () => (
    <>
      <path d="M2.5 4 H6 C9 4 8 8 11 8 H13.5" stroke="currentColor" strokeWidth="1.2" />
      <path d="M2.5 12 H6 C9 12 8 8 11 8" stroke="currentColor" strokeWidth="1.2" opacity=".6" />
      <circle cx="2.5" cy="4" r="1.4" fill="currentColor" />
      <circle cx="2.5" cy="12" r="1.4" fill="currentColor" opacity=".55" />
      <circle cx="13.5" cy="8" r="1.4" fill="currentColor" />
    </>
  ),
  /* the cloud — one contour, two accounts inside */
  cloud: () => (
    <>
      <path
        d="M4.5 11.5 A3 3 0 0 1 4.2 5.6 A3.4 3.4 0 0 1 10.7 4.8 A2.9 2.9 0 0 1 12.4 11.5 Z"
        stroke="currentColor"
        strokeWidth="1.2"
      />
      <rect x="5.5" y="8" width="1.6" height="1.6" fill="currentColor" opacity=".5" />
      <rect x="8" y="8" width="1.6" height="1.6" fill="currentColor" opacity=".8" />
    </>
  ),
  /* the retest — the loop that closes; the check is the pass */
  retest: () => (
    <>
      <path
        d="M12.8 7.2 A5 5 0 1 1 8 3 a5 5 0 0 1 4.8 4.2"
        stroke="currentColor"
        strokeWidth="1.2"
      />
      <path d="M6.2 8 L7.6 9.4 L10.4 6.4" stroke="currentColor" strokeWidth="1.3" />
      <rect x="11.2" y="5.8" width="2" height="2" fill="currentColor" opacity=".7" />
    </>
  ),
  /* the vault — the data square with its inner seal */
  vault: () => (
    <>
      <rect x="2.5" y="2.5" width="11" height="11" rx="1" stroke="currentColor" strokeWidth="1.2" />
      <rect x="5.5" y="5.5" width="5" height="5" fill="currentColor" opacity=".85" />
      <rect x="7" y="7" width="2" height="2" fill="currentColor" opacity=".35" />
    </>
  ),
  /* the packet — a packet in flight with its trail */
  packet: () => (
    <>
      <rect x="9" y="6" width="3.4" height="3.4" fill="currentColor" />
      <line x1="1.5" y1="8.7" x2="7.5" y2="8.7" stroke="currentColor" strokeWidth="1.1" opacity=".7" />
      <line x1="3.5" y1="5.8" x2="6.5" y2="5.8" stroke="currentColor" strokeWidth="1" opacity=".4" />
      <line x1="3.5" y1="11.4" x2="6.5" y2="11.4" stroke="currentColor" strokeWidth="1" opacity=".4" />
    </>
  ),
  /* the scope — the dashed authorization fence with the check */
  scope: () => (
    <>
      <rect x="2" y="2" width="12" height="12" rx="1" stroke="currentColor" strokeWidth="1.2" strokeDasharray="2.6 2" />
      <path d="M5.4 8.2 L7 9.8 L10.8 6.2" stroke="currentColor" strokeWidth="1.3" />
    </>
  ),
  /* the key — one bit, rotated shaft */
  key: () => (
    <>
      <circle cx="5" cy="5" r="2.8" stroke="currentColor" strokeWidth="1.2" />
      <path d="M7 7 L13 13 M10.8 10.8 L12.6 9 M9.2 9.2 L11 7.4" stroke="currentColor" strokeWidth="1.2" />
      <rect x="4.4" y="4.4" width="1.4" height="1.4" fill="currentColor" />
    </>
  ),
  /* the git — a commit between two links */
  git: () => (
    <>
      <line x1="2" y1="8" x2="14" y2="8" stroke="currentColor" strokeWidth="1.2" />
      <rect x="6.4" y="6.4" width="3.2" height="3.2" stroke="currentColor" strokeWidth="1.2" fill="none" />
      <rect x="7" y="7" width="2" height="2" fill="currentColor" opacity=".7" />
      <rect x="1.4" y="7.4" width="1.2" height="1.2" fill="currentColor" />
      <rect x="13.4" y="7.4" width="1.2" height="1.2" fill="currentColor" />
    </>
  ),
  /* the globe — a meridian grid; the equator dot is the entry */
  globe: () => (
    <>
      <circle cx="8" cy="8" r="6.2" stroke="currentColor" strokeWidth="1.2" />
      <ellipse cx="8" cy="8" rx="6.2" ry="2.6" stroke="currentColor" strokeWidth=".9" opacity=".7" />
      <path d="M8 1.8 V14.2" stroke="currentColor" strokeWidth=".9" opacity=".7" />
      <rect x="7.3" y="7.3" width="1.4" height="1.4" fill="currentColor" />
    </>
  ),
  /* the hex cluster — the container cell, three of a mesh */
  hex: () => (
    <>
      <path d="M8 2 L11.4 4 V7.2 L8 9.2 L4.6 7.2 V4 Z" stroke="currentColor" strokeWidth="1.1" />
      <path d="M3 10.4 L4.7 11.4 V13.4 L3 14.4 L1.3 13.4 V11.4 Z" stroke="currentColor" strokeWidth=".9" opacity=".55" />
      <path d="M13 10.4 L14.7 11.4 V13.4 L13 14.4 L11.3 13.4 V11.4 Z" stroke="currentColor" strokeWidth=".9" opacity=".55" />
      <rect x="7.3" y="5.4" width="1.4" height="1.4" fill="currentColor" />
    </>
  ),
  /* the terminal — the prompt with its block cursor */
  terminal: () => (
    <>
      <rect x="1.5" y="2.5" width="13" height="11" rx="1" stroke="currentColor" strokeWidth="1.2" />
      <path d="M4 5.5 L6.2 7.5 L4 9.5" stroke="currentColor" strokeWidth="1.1" />
      <rect x="7.4" y="9" width="1.6" height="1.6" fill="currentColor" />
      <line x1="9.6" y1="10.6" x2="12" y2="10.6" stroke="currentColor" strokeWidth="1" opacity=".5" />
    </>
  ),
  /* the users — two sessions, the IDOR's two sides */
  users: () => (
    <>
      <circle cx="5.4" cy="5.4" r="2.5" stroke="currentColor" strokeWidth="1.2" />
      <path d="M1.8 13.4 A3.6 3.6 0 0 1 5.4 9.8 A3.6 3.6 0 0 1 9 13.4" stroke="currentColor" strokeWidth="1.1" />
      <circle cx="11" cy="5" r="2" stroke="currentColor" strokeWidth="1.1" opacity=".6" />
      <path d="M8.4 12.6 A3 3 0 0 1 11 10.2 A3 3 0 0 1 13.6 12.6" stroke="currentColor" strokeWidth="1" opacity=".6" />
    </>
  ),
  /* the route — ingress to egress through two hops */
  route: () => (
    <>
      <rect x="1.4" y="6.2" width="2.4" height="3.6" fill="currentColor" opacity=".55" />
      <rect x="6.8" y="6.2" width="2.4" height="3.6" stroke="currentColor" strokeWidth="1.1" />
      <rect x="12.2" y="6.2" width="2.4" height="3.6" fill="currentColor" />
      <path d="M3.8 8 H6.8 M9.2 8 H12.2" stroke="currentColor" strokeWidth="1.1" />
    </>
  ),
  /* the lock — closed; the shackle is the unproven part */
  lock: () => (
    <>
      <rect x="3" y="7" width="10" height="7" rx="1" stroke="currentColor" strokeWidth="1.2" />
      <path d="M5.2 7 V5 A2.8 2.8 0 0 1 10.8 5 V7" stroke="currentColor" strokeWidth="1.2" />
      <rect x="7.3" y="9.4" width="1.4" height="2.2" fill="currentColor" />
    </>
  ),
};

/* ------------------------------------------------------------ tool glyph -- */
/* the run tool-chip mapping — every tool row gets its own mark, so a chip
   carries an icon AND a word (the reference's grammar) */
export const TOOL_GLYPHS: Record<string, GlyphName> = {
  crawler: "probe",
  dns: "globe",
  "cert log": "key",
  "repo index": "git",
  browser: "window",
  "api client": "endpoint",
  "session pool": "users",
  replayer: "packet",
  github: "git",
  gitlab: "git",
  bitbucket: "git",
  "self-hosted git": "git",
  aws: "cloud",
  azure: "cloud",
  gcp: "cloud",
  kubernetes: "hex",
  tracker: "branch",
  editor: "window",
  mcp: "route",
  cli: "terminal",
};
