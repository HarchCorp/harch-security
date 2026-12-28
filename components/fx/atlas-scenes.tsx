/* Atlas scenes — the animated line-art illustrations: the attack, drawn.
   Premium blue-ink SVG on paper (no terminal chrome, no fake product UI).
   Motion: CSS keyframes from globals (.radar-sweep) + SMIL packets along
   paths (the house .probe grammar); every scene reads perfectly static too
   (prefers-reduced-motion kills the packets and the sweep). */

/* ------------------------------------------------------------------ recon --
   The radar: concentric range rings, a slow sweep, contacts surfacing. */
export function ReconScene({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 300" className={`atlas-svg ${className}`} role="img" aria-label="Recon illustration: a radar sweep surfacing contacts" fill="none">
      <defs>
        <radialGradient id="rs-sweep" cx="50%" cy="50%" r="50%" fx="50%" fy="50%">
          <stop offset="0%" stopColor="#2244ee" stopOpacity=".24" />
          <stop offset="100%" stopColor="#2244ee" stopOpacity="0" />
        </radialGradient>
      </defs>
      {/* range rings */}
      <circle cx="180" cy="150" r="118" className="wire" />
      <circle cx="180" cy="150" r="86" className="wire" />
      <circle cx="180" cy="150" r="54" className="wire" />
      <line x1="62" y1="150" x2="298" y2="150" className="wire" strokeDasharray="3 5" />
      <line x1="180" y1="32" x2="180" y2="268" className="wire" strokeDasharray="3 5" />
      {/* the sweep */}
      <g className="radar-sweep" style={{ transformBox: "fill-box" }}>
        <path d="M180 150 L180 32 A118 118 0 0 1 262 91 Z" fill="url(#rs-sweep)" />
        <line x1="180" y1="150" x2="262" y2="91" stroke="#2244ee" strokeWidth="1.4" />
      </g>
      {/* contacts */}
      <circle cx="230" cy="112" r="4.5" className="node-active" />
      <circle cx="230" cy="112" r="9" stroke="#2244ee" strokeOpacity=".4" fill="none" />
      <circle cx="140" cy="196" r="3.5" className="node-soft" />
      <circle cx="196" cy="182" r="3.5" className="node-soft" />
      <circle cx="180" cy="150" r="4" className="node-active" />
      {/* labels */}
      <text x="322" y="96" className="label">surface mapped</text>
      <text x="322" y="150" className="label">entry points ranked</text>
      <text x="322" y="204" className="label">scope respected</text>
      <line x1="302" y1="92" x2="316" y2="92" className="wire" />
      <line x1="302" y1="146" x2="316" y2="146" className="wire" />
      <line x1="302" y1="200" x2="316" y2="200" className="wire" />
    </svg>
  );
}

/* ------------------------------------------------------------------ paths --
   The attack path: your estate as a node field, the real path lighting up,
   a packet riding it end to end. */
export function PathScene({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 300" className={`atlas-svg ${className}`} role="img" aria-label="Attack path illustration: the route an attacker would really take, lighting up" fill="none">
      <path id="ps-route" d="M52 236 C 128 236, 150 128, 226 128 S 318 172, 356 84 L 430 62" className="wire-active" strokeDasharray="5 6" />
      {/* quiet estate wires */}
      <path d="M52 236 C 120 236, 168 196, 226 196 S 340 236, 420 210" className="wire" />
      <path d="M226 196 C 260 180, 300 230, 420 262" className="wire" />
      {/* nodes */}
      <circle cx="52" cy="236" r="7" className="node-active" />
      <circle cx="226" cy="128" r="6" className="node-active" />
      <circle cx="226" cy="196" r="5" className="node" />
      <circle cx="356" cy="84" r="7" className="node-active" />
      <circle cx="420" cy="62" r="7" className="node-active" />
      <circle cx="420" cy="210" r="5" className="node" />
      <circle cx="420" cy="262" r="5" className="node" />
      <circle cx="356" cy="84" r="13" stroke="#2244ee" strokeOpacity=".35" fill="none" />
      {/* the packet */}
      <circle r="3.4" className="packet">
        <animateMotion dur="4.6s" repeatCount="indefinite" rotate="auto">
          <mpath href="#ps-route" />
        </animateMotion>
      </circle>
      {/* labels */}
      <text x="40" y="264" className="label">your api</text>
      <text x="204" y="112" className="label">weak link</text>
      <text x="316" y="112" className="label">the data</text>
      <text x="386" y="46" className="label" style={{fill:"#2244ee"}}>exposure</text>
    </svg>
  );
}

/* ----------------------------------------------------------------- verify --
   The proof: a request/response pair sealed by a hash, the seal spinning. */
export function VerifyScene({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 300" className={`atlas-svg ${className}`} role="img" aria-label="Evidence illustration: a finding sealed request-to-retest" fill="none">
      {/* request card */}
      <rect x="46" y="64" width="176" height="112" rx="12" className="node" />
      <text x="66" y="92" className="label">request · owner</text>
      <line x1="66" y1="104" x2="202" y2="104" className="wire" />
      <line x1="66" y1="120" x2="186" y2="120" className="wire" strokeDasharray="3 4" />
      <line x1="66" y1="136" x2="194" y2="136" className="wire" strokeDasharray="3 4" />
      {/* retest card */}
      <rect x="258" y="64" width="176" height="112" rx="12" className="node" />
      <text x="278" y="92" className="label">response · outsider</text>
      <line x1="278" y1="104" x2="414" y2="104" className="wire" />
      <line x1="278" y1="120" x2="398" y2="120" className="wire" strokeDasharray="3 4" />
      <line x1="278" y1="136" x2="408" y2="136" className="wire" strokeDasharray="3 4" />
      {/* the seal between them */}
      <line x1="222" y1="120" x2="258" y2="120" className="wire-active" />
      <circle cx="240" cy="120" r="17" className="node-active" />
      <path d="M233 120 l5 5 l10 -10" stroke="#fff" strokeWidth="2.4" strokeLinecap="round" fill="none" />
      {/* hash trail below */}
      <path d="M240 137 C 240 200, 140 208, 108 236" className="wire-active" strokeDasharray="5 6" />
      <circle cx="108" cy="236" r="5" className="node-active" />
      <text x="126" y="240" className="label" style={{fill:"#2244ee"}}>sha-256 · evidence chain</text>
      <text x="46" y="268" className="label">replayable by your engineers, line by line</text>
    </svg>
  );
}

/* ------------------------------------------------------------------ merge --
   The gate: the branch and the trunk converge into one checked merge
   circle; a packet rides the branch into the gate. */
export function MergeScene({ className = "" }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 480 300"
      className={`atlas-svg ${className}`}
      role="img"
      aria-label="Merge gate illustration: two branch lines converging into a checked merge"
      fill="none"
    >
      {/* main — carries what lands */}
      <path d="M40 220 H 180 C 260 220, 310 204, 348 162" className="wire" />
      {/* the branch — the pull request under review */}
      <path id="merge-gate-branch" d="M40 84 H 180 C 260 84, 310 100, 348 138" className="wire-active" strokeDasharray="5 6" />
      {/* what clears the gate merges */}
      <path d="M374 150 H 440" className="wire-active" strokeDasharray="5 6" />
      {/* the commits — two on the branch, one on main */}
      <circle cx="110" cy="84" r="7" className="node" />
      <circle cx="158" cy="84" r="7" className="node" />
      <circle cx="110" cy="220" r="7" className="node" />
      {/* the gate — checked, holding the merge */}
      <circle cx="360" cy="150" r="13" className="node-active" />
      <path d="M353.5 150 l4.5 4.5 l9 -9" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" fill="none" />
      {/* the packet — the review riding the branch into the gate */}
      <circle r="3" className="packet">
        <animateMotion dur="5s" repeatCount="indefinite">
          <mpath href="#merge-gate-branch" />
        </animateMotion>
      </circle>
      {/* labels */}
      <text x="40" y="60" className="label">the branch — pr #491</text>
      <text x="40" y="248" className="label">main</text>
      <text x="292" y="196" className="label" style={{ fill: "#2244ee" }}>the gate — holds the merge</text>
    </svg>
  );
}

/* ------------------------------------------------------------------ orbit --
   The agents: the signal mark at center, tool agents orbiting on a wire. */
export function OrbitScene({ className = "" }: { className?: string }) {
  const tools = ["recon", "crawler", "fuzzer", "verifier"];
  const R = 92;
  return (
    <svg viewBox="0 0 480 300" className={`atlas-svg ${className}`} role="img" aria-label="Agents illustration: specialist agents orbiting the Harch signal" fill="none">
      <circle cx="240" cy="150" r={R} className="wire" strokeDasharray="2 7" />
      {/* the signal mark, mini */}
      <g>
        <circle cx="240" cy="150" r="3" fill="#2244ee" />
        <circle cx="226" cy="150" r="2.4" fill="#2244ee" fillOpacity=".4" />
        <circle cx="254" cy="150" r="2.4" fill="#2244ee" fillOpacity=".4" />
      </g>
      {tools.map((t, i) => {
        const a = (i / tools.length) * Math.PI * 2 - Math.PI / 2;
        const x = 240 + R * Math.cos(a);
        const y = 150 + R * Math.sin(a);
        return (
          <g key={t}>
            <circle cx={x} cy={y} r="14" className="node-soft" />
            <circle cx={x} cy={y} r="3.6" className="node-active" />
            <text x={x} y={y + 30} textAnchor="middle" className="label">{t}</text>
          </g>
        );
      })}
      {/* a slow comet on the orbit */}
      <circle r="3" className="packet">
        <animateMotion dur="7s" repeatCount="indefinite" path={`M ${240 + R} 150 A ${R} ${R} 0 1 1 ${240 - R} 150 A ${R} ${R} 0 1 1 ${240 + R} 150 Z`} />
      </circle>
    </svg>
  );
}
