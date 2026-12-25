"use client";

/* useAutoAdvance — the engine behind the step-through sections (kill-chain,
   runs, four-ways). Advances an index every `interval` ms while its host
   element is on screen and the tab is visible; a user click pins the step and
   pauses the machine. Reduced motion: no auto-advance at all, manual only. */

import { useCallback, useEffect, useRef, useState } from "react";

export function useAutoAdvance(
  count: number,
  interval = 7000,
  hostRef: React.RefObject<HTMLElement | null>
) {
  const [index, setIndex] = useState(0);
  const [pinned, setPinned] = useState(false);
  const [inView, setInView] = useState(false);
  const reduceRef = useRef(false);

  useEffect(() => {
    reduceRef.current = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    const fn = (e: MediaQueryListEvent) => (reduceRef.current = e.matches);
    mq.addEventListener("change", fn);
    return () => mq.removeEventListener("change", fn);
  }, []);

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") {
      setInView(true);
      return;
    }
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => setInView(e.isIntersecting && e.intersectionRatio > 0.15)),
      { threshold: [0, 0.15, 0.4] }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [hostRef]);

  useEffect(() => {
    if (pinned || !inView || reduceRef.current) return;
    /* pause while the tab is hidden; resume cleanly on return */
    const schedule = () => {
      if (document.hidden) return;
      return setTimeout(() => setIndex((i) => (i + 1) % count), interval);
    };
    let id: ReturnType<typeof setTimeout> | undefined = schedule();
    const onVis = () => {
      if (id) clearTimeout(id);
      id = schedule();
    };
    document.addEventListener("visibilitychange", onVis);
    return () => {
      if (id) clearTimeout(id);
      document.removeEventListener("visibilitychange", onVis);
    };
  }, [index, pinned, inView, count, interval]);

  const select = useCallback((i: number) => {
    setIndex(i);
    setPinned(true);
  }, []);

  return { index, select, setIndex, pinned, setPinned, inView };
}

/* The advancing progress bar shown on the active step. Remount per step via
   `key` so the animation restarts; hidden when pinned or off-screen. */
export function AdvanceBar({
  active,
  pinned,
  inView,
  interval,
  className = "",
  color,
}: {
  active: boolean;
  pinned: boolean;
  inView: boolean;
  interval: number;
  className?: string;
  color?: string;
}) {
  const animate = active && !pinned && inView;
  if (!active) return null;
  return (
    <span
      aria-hidden="true"
      className={`absolute left-0 bottom-0 h-[2px] w-full overflow-hidden ${className}`}
    >
      <span
        key={animate ? "run" : "idle"}
        className={`block h-full ${animate ? "h-advance" : ""}`}
        style={
          {
            "--adur": `${interval}ms`,
            background: color ?? "var(--color-acid-2)",
            transform: animate ? undefined : "scaleX(1)",
            transition: "transform .3s var(--ease-harch)",
          } as React.CSSProperties
        }
      />
    </span>
  );
}
