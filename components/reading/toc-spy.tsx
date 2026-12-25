"use client";

import { useEffect, useState } from "react";
import type { Heading } from "@/lib/reading";

/* The numbered, scroll-spying table of contents. The active item tracks
   the section under the reading probe (28% down the viewport). Works on
   paper and inside night sections. */
export function TocSpy({ items }: { items: Heading[] }) {
  const [active, setActive] = useState<string>("");

  useEffect(() => {
    const els = items
      .map((i) => document.getElementById(i.id))
      .filter((e): e is HTMLElement => Boolean(e));
    if (!els.length) return;
    let raf = 0;
    const update = () => {
      const probe = window.innerHeight * 0.28;
      let cur = "";
      for (const e of els) {
        if (e.getBoundingClientRect().top <= probe) cur = e.id;
      }
      setActive(cur);
    };
    const onScroll = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(update);
    };
    update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      cancelAnimationFrame(raf);
    };
  }, [items]);

  return (
    <ol className="!list-none !my-0 !p-0">
      {items.map((it) => (
        <li key={it.id}>
          <a href={`#${it.id}`} className="toc-link group" data-active={active === it.id}>
            <span className="toc-dot" aria-hidden="true" />
            <span className="font-mono text-[0.625rem] tracking-[0.08em] text-ink-3 pt-[2px] shrink-0">
              {it.n}
            </span>
            <span className="toc-label font-mono text-[0.6875rem] tracking-[0.1em] uppercase leading-[1.55]">
              {it.label}
            </span>
          </a>
        </li>
      ))}
    </ol>
  );
}
