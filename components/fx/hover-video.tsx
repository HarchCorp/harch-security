"use client";

/* Chantier 186 — HoverVideo: a poster plate that wakes into a real video
   loop when the pointer arrives (and sleeps on leave — never a background
   tab burning frames). On touch, the first tap plays it inline for 6s then
   hands back the poster. The chrome is the house plate frame: hairline,
   corner ticks optional, mono caption bar. */

import { useEffect, useRef, useState } from "react";

export function HoverVideo({
  src,
  poster,
  caption,
  className = "",
  rounded = true,
}: {
  src: string;
  poster: string;
  caption?: string;
  className?: string;
  rounded?: boolean;
}) {
  const ref = useRef<HTMLVideoElement | null>(null);
  const [live, setLive] = useState(false);

  useEffect(() => {
    const v = ref.current;
    if (!v) return;
    if (live) {
      v.currentTime = 0;
      v.play().catch(() => {});
    } else {
      v.pause();
    }
  }, [live]);

  return (
    <figure
      data-hovervideo=""
      className={`hv-plate ${rounded ? "hv-round" : ""} ${className}`}
      onPointerEnter={(e) => {
        if (e.pointerType === "mouse") setLive(true);
      }}
      onPointerLeave={(e) => {
        if (e.pointerType === "mouse") setLive(false);
      }}
    >
      <video
        ref={ref}
        className="hv-video"
        src={src}
        poster={poster}
        muted
        loop
        playsInline
        preload="none"
        aria-hidden="true"
        onClick={() => {
          setLive(true);
          if (live) {
            const v = ref.current;
            if (v) {
              v.play().catch(() => {});
              window.setTimeout(() => setLive(false), 6000);
            }
          }
        }}
      />
      <span className="hv-dot" aria-hidden="true" data-on={live ? "" : undefined} />
      {caption && <figcaption className="hv-caption">{caption}</figcaption>}
    </figure>
  );
}
