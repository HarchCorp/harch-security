"use client";

/* Station 03 — the follow. The customer's view of an operation while it runs:
   run 061, the nightly, today 06:00. The feed lands in sequence when the
   station opens (the run log's grammar; static under reduced motion). Around
   it, the working rules of a live follow: watch, not steer; findings land as
   they are proven; every line was scope-checked before it fired. */

import { useEffect, useState } from "react";
import { FOLLOW } from "@/components/canon";
import { useMotionOK } from "@/components/fx/typewriter";
import { Pane, PaneHead, DeskNote } from "@/components/desk/blocks";

export function FollowStation() {
  const motionOK = useMotionOK();
  const [lit, setLit] = useState<number>(FOLLOW.lines.length);

  /* the feed lands line by line when the station first mounts */
  useEffect(() => {
    if (!motionOK) {
      setLit(FOLLOW.lines.length);
      return;
    }
    setLit(1);
    let i = 0;
    const id = window.setInterval(() => {
      i += 1;
      setLit(Math.min(i + 1, FOLLOW.lines.length));
      if (i + 1 >= FOLLOW.lines.length) window.clearInterval(id);
    }, 400);
    return () => window.clearInterval(id);
  }, [motionOK]);

  return (
    <div className="space-y-5">
      {/* the live pane — the nightly's own feed */}
      <Pane
        head={
          <div className="flex flex-wrap items-center justify-between gap-3">
            <PaneHead>
              {FOLLOW.run} · {FOLLOW.role} · {FOLLOW.stamp}
            </PaneHead>
            <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-warn-n">
              {FOLLOW.state}
            </span>
          </div>
        }
      >
        <ol className="divide-y divide-white/[0.06]">
          {FOLLOW.lines.map((l, i) => {
            const on = i < lit;
            return (
              <li
                key={i}
                className="flex gap-3.5 items-baseline px-4 sm:px-5 py-[7px] font-mono text-[0.75rem] leading-[1.55] transition-opacity duration-500"
                style={{ opacity: on ? 1 : 0.25 }}
              >
                <span className="w-[4.4rem] shrink-0 text-cream-3 tabular-nums tracking-[0.02em]">06:0{i + 1}</span>
                <span className="min-w-0 text-cream-2">{l}</span>
              </li>
            );
          })}
        </ol>
        <div className="px-4 sm:px-5 py-3 border-t border-white/10">
          <p className="font-mono text-[0.625rem] text-cream-3 leading-[1.6]">
            the nightly&apos;s own lines, as the Day-68 console kept them — replayed here as the desk will
            show them. In the pilot, this pane is live, and it is your application&apos;s nightly.
          </p>
        </div>
      </Pane>

      {/* the working rules of a live follow */}
      <div className="grid md:grid-cols-3 gap-5">
        {[
          {
            k: "watch, not steer",
            t: "The operation is the machine's; the controls that matter are yours.",
            d: "You watch the record as it writes itself. The kill switch is yours — one action, recorded in the engagement record. The escalation is a human, reachable; incidents stop the run first.",
          },
          {
            k: "as they're proven",
            t: "Findings land during the run, not after it.",
            d: "Nothing is held back for a final document. F-002 — critical, the exports bucket — landed on day 34, mid-engagement, routed to its owners the day after the proof. The queue fills as the proof arrives.",
          },
          {
            k: "the proof is the boundary",
            t: "Every line of the feed was scope-checked.",
            d: "The feed you are reading is a list of requests that were each authorized before they fired. Zero scope drift is not a promise made afterwards — it is the machine's own count, on the record.",
          },
        ].map((c) => (
          <Pane key={c.k} head={<PaneHead>{c.k}</PaneHead>}>
            <div className="px-4 sm:px-5 py-4">
              <p className="text-[0.875rem] text-cream leading-[1.4] mb-2.5">{c.t}</p>
              <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">{c.d}</p>
            </div>
          </Pane>
        ))}
      </div>

      <DeskNote>
        the follow is the reference implementation of the customer&apos;s live view — the feed shown is
        the demonstration corpus, and nothing on this page is a live stream.
      </DeskNote>
    </div>
  );
}
