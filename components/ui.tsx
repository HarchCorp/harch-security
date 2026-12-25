/* Shared UI atoms: signal mark, buttons, chips, kickers, arrows. */

import Link from "next/link";
import type { ReactNode } from "react";

/* -------------------------------------------------------- signal mark -- */

export function Signal({
  size = 22,
  tone = "ink",
  className = "",
  pulse = false,
}: {
  size?: number;
  tone?: "ink" | "cream" | "acid" | "ink-3";
  className?: string;
  pulse?: boolean;
}) {
  const fill =
    tone === "cream" ? "#f1f1f3" : tone === "acid" ? "#101014" : tone === "ink-3" ? "#52525b" : "#101014";
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 32 32"
      fill="none"
      aria-hidden="true"
      className={className}
    >
      <g fill={fill} fillOpacity=".3">
        <circle cx="16" cy="7" r="1.7" />
        <circle cx="16" cy="25" r="1.7" />
      </g>
      <g fill={fill}>
        <circle cx="7" cy="7" r="2.8" />
        <circle cx="25" cy="7" r="2.8" />
        <circle cx="7" cy="16" r="2.8" />
        <circle cx="16" cy="16" r="2.8" />
        <circle cx="25" cy="16" r="2.8" />
        <circle cx="7" cy="25" r="2.8" />
        <circle cx="25" cy="25" r="2.8" />
      </g>
    </svg>
  );
}

/* Full lockup — mark + wordmark drawn from the brand SVG.
   `live`: the 9 cells sweep once on mount (nav only — not ambient). */
export function Lockup({ tone = "ink", height = 30, className = "", live = false }: { tone?: "ink" | "cream"; height?: number; className?: string; live?: boolean }) {
  const cells: [number, number][] = [
    [7, 7], [16, 7], [25, 7],
    [7, 16], [16, 16], [25, 16],
    [7, 25], [16, 25], [25, 25],
  ];
  return (
    <svg
      viewBox="0 0 156.3 32"
      height={height}
      fill="none"
      aria-label="Harch Security"
      role="img"
      className={className}
    >
      <g fill={tone === "cream" ? "#f1f1f3" : "#101014"} fillOpacity=".3">
        <circle cx="16" cy="7" r="1.7" />
        <circle cx="16" cy="25" r="1.7" />
      </g>
      <g fill={tone === "cream" ? "#f1f1f3" : "#101014"} className={live ? "live-mark" : undefined}>
        {cells.map(([cx, cy], i) => (
          <circle
            key={`${cx}-${cy}`}
            className={cx === 16 && (cy === 7 || cy === 25) ? undefined : "lm-cell"}
            cx={cx}
            cy={cy}
            r={cx === 16 && (cy === 7 || cy === 25) ? 1.7 : 2.8}
            fillOpacity={cx === 16 && (cy === 7 || cy === 25) ? 0.3 : 1}
            style={live ? ({ "--sd": `${(Math.floor(i / 3) + (i % 3)) * 150}ms` } as React.CSSProperties) : undefined}
          />
        ))}
      </g>
      <g transform="translate(43.00,22.20) scale(0.017714,-0.017714)">
        <g fill={tone === "cream" ? "#f1f1f3" : "#101014"}>
          <path transform="translate(0,0)" d="M100 0V700H164V390H588V700H652V0H588V332H164V0Z" />
          <path transform="translate(752,0)" d="M232 -12Q144 -12 94.5 28.5Q45 69 45 141Q45 215 94.5 256.0Q144 297 232 297H380Q376 377 343.0 417.0Q310 457 242 457Q197 457 166.5 439.0Q136 421 116 383L62 407Q83 443 109.5 466.0Q136 489 169.0 500.5Q202 512 242 512Q309 512 353.0 485.0Q397 458 419.0 404.0Q441 350 441 268V0H386L381 70Q358 31 320.0 9.5Q282 -12 232 -12ZM228 43Q276 43 310.5 62.5Q345 82 363.0 120.0Q381 158 381 214V242H240Q168 242 136.5 215.5Q105 189 105 141Q105 95 137.5 69.0Q170 43 228 43Z" />
          <path transform="translate(1253,0)" d="M75 0V500H135V412Q164 459 212.0 480.5Q260 502 312 502V447Q268 447 227.5 431.5Q187 416 161.0 379.5Q135 343 135 280V0Z" />
          <path transform="translate(1575,0)" d="M291 -12Q219 -12 163.5 21.5Q108 55 76.5 114.0Q45 173 45 250Q45 327 76.0 386.0Q107 445 162.5 478.5Q218 512 289 512Q360 512 415.0 480.5Q470 449 500 393L448 365Q425 408 383.5 432.5Q342 457 289 457Q235 457 193.5 430.5Q152 404 128.5 357.5Q105 311 105 250Q105 189 129.0 142.5Q153 96 195.0 69.5Q237 43 291 43Q345 43 387.0 70.5Q429 98 451 147L504 119Q474 58 418.5 23.0Q363 -12 291 -12Z" />
          <path transform="translate(2114,0)" d="M75 0V700H135V423Q160 466 201.0 489.0Q242 512 297 512Q355 512 399.5 488.5Q444 465 469.5 414.0Q495 363 494 279V0H434V256Q434 339 414.5 382.0Q395 425 361.5 440.5Q328 456 286 456Q215 456 175.0 403.5Q135 351 135 257V0Z" />
        </g>
        <g transform="translate(2671.20,0)" fill={tone === "cream" ? "#f1f1f3" : "#101014"} fillOpacity=".82">
          <path transform="translate(0,0)" d="M319 -12Q260 -12 215.5 0.5Q171 13 139.0 35.0Q107 57 86.5 84.0Q66 111 55 141L115 164Q132 117 182.0 81.5Q232 46 304 46Q396 46 447.0 81.5Q498 117 498 175Q498 231 451.0 264.5Q404 298 329 317L258 335Q212 347 172.5 369.5Q133 392 109.0 427.0Q85 462 85 513Q85 607 145.0 659.5Q205 712 320 712Q389 712 439.0 688.5Q489 665 519.5 630.5Q550 596 560 561L501 538Q479 593 429.5 623.5Q380 654 310 654Q236 654 192.5 618.0Q149 582 149 521Q149 466 183.0 438.5Q217 411 272 397L343 380Q449 355 505.5 300.5Q562 246 562 184Q562 131 535.0 86.5Q508 42 454.0 15.0Q400 -12 319 -12Z" />
          <path transform="translate(617,0)" d="M291 -12Q219 -12 163.5 21.5Q108 55 76.5 114.0Q45 173 45 250Q45 327 76.0 386.0Q107 445 161.5 478.5Q216 512 286 512Q357 512 406.5 477.5Q456 443 482.0 382.5Q508 322 508 243H104Q109 148 159.5 95.5Q210 43 291 43Q349 43 389.5 71.5Q430 100 453 145L503 114Q484 77 453.5 48.5Q423 20 382.0 4.0Q341 -12 291 -12ZM110 298H443Q440 346 420.0 381.5Q400 417 366.0 437.0Q332 457 286 457Q241 457 202.0 437.0Q163 417 138.5 381.0Q114 345 110 298Z" />
          <path transform="translate(1160,0)" d="M291 -12Q219 -12 163.5 21.5Q108 55 76.5 114.0Q45 173 45 250Q45 327 76.0 386.0Q107 445 162.5 478.5Q218 512 289 512Q360 512 415.0 480.5Q470 449 500 393L448 365Q425 408 383.5 432.5Q342 457 289 457Q235 457 193.5 430.5Q152 404 128.5 357.5Q105 311 105 250Q105 189 129.0 142.5Q153 96 195.0 69.5Q237 43 291 43Q345 43 387.0 70.5Q429 98 451 147L504 119Q474 58 418.5 23.0Q363 -12 291 -12Z" />
          <path transform="translate(1699,0)" d="M257 -12Q200 -12 155.5 11.5Q111 35 85.5 86.5Q60 138 60 221V500H120V244Q120 161 139.5 118.0Q159 75 193.0 59.5Q227 44 268 44Q339 44 379.0 96.5Q419 149 419 243V500H479V0H423L420 78Q395 35 354.0 11.5Q313 -12 257 -12Z" />
          <path transform="translate(2253,0)" d="M75 0V500H135V412Q164 459 212.0 480.5Q260 502 312 502V447Q268 447 227.5 431.5Q187 416 161.0 379.5Q135 343 135 280V0Z" />
          <path transform="translate(2575,0)" d="M79 0V500H139V0ZM110 630Q94 630 82.0 642.0Q70 654 70 670Q70 687 82.0 698.5Q94 710 110 710Q127 710 138.5 698.5Q150 687 150 670Q150 654 138.5 642.0Q127 630 110 630Z" />
          <path transform="translate(2795,0)" d="M256 -12Q187 -12 148.0 24.5Q109 61 109 128V445H20V500H109V656H169V500H328V445H169V128Q169 88 192.0 65.5Q215 43 256 43Q268 43 279.5 46.5Q291 50 313 65L338 13Q311 -3 293.0 -7.5Q275 -12 256 -12Z" />
          <path transform="translate(3163,0)" d="M99 -212Q83 -212 61.0 -206.0Q39 -200 10 -188L32 -137Q58 -147 76.0 -152.0Q94 -157 104 -157Q133 -157 151.5 -141.0Q170 -125 182 -97L222 0L11 500H73L253 72L434 500H497L252 -80Q234 -122 214.5 -151.5Q195 -181 167.5 -196.5Q140 -212 99 -212Z" />
        </g>
      </g>
    </svg>
  );
}

/* ------------------------------------------------------------- buttons -- */

function BtnDots() {
  return (
    <span className="btn-dots" aria-hidden="true">
      <i /><i /><i /><i /><i /><i /><i /><i /><i />
    </span>
  );
}

type BtnProps = {
  href?: string;
  children: ReactNode;
  variant?: "primary" | "ghost" | "inverse";
  arrow?: boolean;
  dots?: boolean;
  className?: string;
  onClick?: () => void;
  external?: boolean;
  type?: "button" | "submit";
};

export function Btn({
  href,
  children,
  variant = "primary",
  arrow = true,
  dots = false,
  className = "",
  onClick,
  external,
  type = "button",
}: BtnProps) {
  const cls = `btn btn-${variant} ${className}`;
  const inner = (
    <>
      {dots && <BtnDots />}
      {children}
      {arrow && <span className="btn-arrow" aria-hidden="true">→</span>}
    </>
  );
  if (href) {
    if (external || href.startsWith("http") || href.startsWith("mailto:")) {
      return (
        <a href={href} className={cls} onClick={onClick} rel={href.startsWith("http") ? "noopener noreferrer" : undefined}>
          {inner}
        </a>
      );
    }
    return (
      <Link href={href} className={cls} onClick={onClick}>
        {inner}
      </Link>
    );
  }
  return (
    <button type={type} className={cls} onClick={onClick}>
      {inner}
    </button>
  );
}

/* --------------------------------------------------------------- chips -- */

export function Chip({
  tone = "neutral",
  children,
  dot = true,
  className = "",
}: {
  tone?: "proof" | "critical" | "high" | "neutral" | "ok" | "dropped";
  children: ReactNode;
  dot?: boolean;
  className?: string;
}) {
  return (
    <span className={`chip chip-${tone} ${className}`}>
      {dot && <span className="chip-dot" aria-hidden="true" />}
      {children}
    </span>
  );
}

/* -------------------------------------------------------------- arrows -- */

export function ArrowRight({ className = "" }: { className?: string }) {
  return (
    <svg width="1em" height="1em" viewBox="0 0 16 16" fill="none" aria-hidden="true" className={className}>
      <path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" strokeWidth="1.4" strokeLinecap="square" />
    </svg>
  );
}

/* ------------------------------------------------------------- numbers -- */

export function StepNum({ n, tone = "paper" }: { n: string; tone?: "paper" | "night" }) {
  return (
    <span
      className={`font-mono text-[0.8125rem] tracking-[0.12em] ${tone === "night" ? "text-cream-3" : "text-ink-3"}`}
      aria-hidden="true"
    >
      {n}
    </span>
  );
}

/* ------------------------------------------------------ hero cta pair -- */

/* Chantier 137 — the reference's hero CTA pair, measured live: 16px
   sentence-case sans pills (radius 20px, 56px tall) — the filled primary
   plus the bordered transparent secondary. The mono notched button
   remains the chrome CTA (nav, final strips); this is the product-hero
   pair. Default copy is Harch-honest: access is by request, the how is
   one click away. */
export function HeroPair({
  primary = "Request access",
  primaryHref = "/contact",
  secondary = "See how it works",
  secondaryHref = "/how-it-works",
}: {
  primary?: string;
  primaryHref?: string;
  secondary?: string;
  secondaryHref?: string;
} = {}) {
  return (
    <>
      <Link href={primaryHref} className="btn-hero btn-hero-fill">
        {primary}
      </Link>
      <Link href={secondaryHref} className="btn-hero btn-hero-line">
        {secondary}
      </Link>
    </>
  );
}
