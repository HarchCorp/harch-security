"use client";

/* VideoLoop — a real background video plate (mp4 loop + poster fallback).
   Plays muted/looped/inline only when visible, never autoplays off-screen,
   and honors prefers-reduced-motion (poster stays, motion stops). */

import { useEffect, useRef, useState } from "react";

export function VideoLoop({
  src,
  poster,
  className = "",
  style,
}: {
  src: string;
  poster?: string;
  className?: string;
  style?: React.CSSProperties;
}) {
  const ref = useRef<HTMLVideoElement>(null);
  const [on, setOn] = useState(false);

  useEffect(() => {
    const v = ref.current;
    if (!v) return;
    const motionOK = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!motionOK) return; // poster stays; no motion
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (e.isIntersecting) {
            v.play().catch(() => {});
            setOn(true);
          } else {
            v.pause();
          }
        }
      },
      { threshold: 0.15 }
    );
    io.observe(v);
    return () => io.disconnect();
  }, []);

  return (
    <video
      ref={ref}
      className={`video-loop ${className}`}
      style={style}
      src={src}
      poster={poster}
      muted
      loop
      playsInline
      preload="metadata"
      aria-hidden="true"
      data-on={on ? "1" : "0"}
    />
  );
}
