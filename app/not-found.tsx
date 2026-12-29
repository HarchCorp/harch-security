import Link from "next/link";
import { Signal } from "@/components/ui";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { Scramble } from "@/components/fx/scramble";

/* The 404 — small delight, kept minimal (chantier 186). The headline rises
   word by word, the kicker resolves from glyphs under the pointer, the
   front door pulls to the cursor, and the routes that do exist tick by.
   Every word is the page's own; reduced motion reads it exactly as
   before. */

export default function NotFound() {
  return (
    <section className="bg-dots-paper">
      <div className="container-h py-section max-w-2xl">
        <Signal size={40} tone="ink-3" className="mb-8" />
        <p data-fx-host className="kicker mb-5 cursor-default">
          <Scramble text="404 — nothing here" trigger="hover" duration={420} />
        </p>
        <h1 className="display-2">
          <TextSplit text="Not even a vulnerability." step={70} as="span" className="block" />
          <span className="text-[#3f3f46] block">
            <TextSplit text="Just a missing page." step={55} delay={240} as="span" />
          </span>
        </h1>
        <p className="mt-6 text-body muted-2 max-w-lg">
          The address you asked for doesn&apos;t exist — which, on a security site, is at least
          an honest error. The routes that do exist are one click away.
        </p>
        <div className="mt-9 flex flex-wrap gap-4">
          <Magnetic strength={5} scale>
            <Link href="/" className="btn btn-primary">Back to the front door →</Link>
          </Magnetic>
          <Magnetic strength={3}>
            <Link href="/products" className="btn btn-ghost">The platform</Link>
          </Magnetic>
          <Magnetic strength={3}>
            <Link href="/security" className="btn btn-ghost">Platform status</Link>
          </Magnetic>
        </div>
        {/* the routes that do exist, ticking — the link labels' own words */}
        <p className="mt-7 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
          one click away —{" "}
          <span className="text-ink-2">
            <Ticker items={["the front door", "the platform", "platform status"]} interval={2200} />
          </span>
        </p>
      </div>
    </section>
  );
}
