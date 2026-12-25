"use client";

import { useEffect, useRef, type ReactNode } from "react";

/* Scroll-reveal wrapper: adds .is-in when the element enters the viewport.
   chantier 126 — the reveal is checked on every scroll frame (rAF-throttled),
   not only via IntersectionObserver: fast jumps and anchor links can skip an
   IO transition entirely, which left sections permanently invisible. The CSS
   hides content only under html.js, and the money sections don't use Reveal.
   Respects prefers-reduced-motion via the CSS in globals.css. */
export function Reveal({
  children,
  delay = 0,
  className = "",
  as: Tag = "div",
}: {
  children: ReactNode;
  delay?: number;
  className?: string;
  as?: "div" | "section" | "li" | "span" | "tr" | "h2" | "p";
}) {
  const ref = useRef<HTMLElement | null>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    const show = () => {
      el.classList.add("is-in");
    };

    const check = () => {
      const rect = el.getBoundingClientRect();
      // reveal once the element's top passes ~92% of the viewport height
      if (rect.top < window.innerHeight * 0.92) {
        show();
        cleanup();
      }
    };

    let ticking = false;
    let done = false;
    const onScroll = () => {
      if (ticking || done) return;
      ticking = true;
      requestAnimationFrame(() => {
        ticking = false;
        check();
      });
    };

    const io = typeof IntersectionObserver !== "undefined"
      ? new IntersectionObserver(
          (entries) => {
            for (const e of entries) {
              if (e.isIntersecting) {
                show();
                cleanup();
              }
            }
          },
          { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
        )
      : null;

    function cleanup() {
      done = true;
      io?.disconnect();
      window.removeEventListener("scroll", onScroll, { passive: true } as EventListenerOptions);
      window.removeEventListener("resize", onScroll);
    }

    io?.observe(el);
    window.addEventListener("scroll", onScroll, { passive: true } as EventListenerOptions);
    window.addEventListener("resize", onScroll);
    // elements already in view on load (top of page, anchor landings)
    check();

    return cleanup;
  }, []);

  return (
    <Tag
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      ref={ref as any}
      data-reveal=""
      style={delay ? ({ "--reveal-delay": `${delay}ms` } as React.CSSProperties) : undefined}
      className={className}
    >
      {children}
    </Tag>
  );
}
