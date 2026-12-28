/* Photo plates — the Atlas photographic frame with its duotone treatments.
   Server components; all imagery lives in /media/img (credited, see
   /media/VIDEO-CREDITS + the repo's media credits ledger). */

import type { CSSProperties } from "react";

/* The media credits line — every plate carries its license trail. */
export function PhotoCredit({ children }: { children: React.ReactNode }) {
  return (
    <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70 mt-2">
      {children}
    </p>
  );
}

export function PhotoFrame({
  src,
  alt,
  className = "",
  imgClass = "",
  tint = "soft", // "none" | "soft" | "full"
  scrim = false,
  style,
  children,
  priority = false,
}: {
  src: string;
  alt: string;
  className?: string;
  imgClass?: string;
  tint?: "none" | "soft" | "full";
  scrim?: boolean;
  style?: CSSProperties;
  children?: React.ReactNode;
  priority?: boolean;
}) {
  return (
    <div className={`media-frame ${className}`} style={style}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src={src}
        alt={alt}
        loading={priority ? undefined : "lazy"}
        className={`${tint === "full" ? "duo-img-full" : tint === "soft" ? "duo-img" : ""} ${imgClass}`}
      />
      {tint !== "none" && (
        <div aria-hidden="true" className={`duo-tint ${tint === "soft" ? "duo-tint-soft" : ""}`} />
      )}
      {scrim && <div aria-hidden="true" className="photo-scrim" />}
      {children}
    </div>
  );
}
