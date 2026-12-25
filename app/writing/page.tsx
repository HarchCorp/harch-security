import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { MiniTermCover } from "@/components/mocks/mini-term";
import { WRITING } from "@/lib/content/articles";

export const metadata: Metadata = {
  title: "Writing",
  description:
    "Essays and notes from the lab: the vulnerability classes, methods and honesty standards behind Harch's autonomous offensive security agents.",
  alternates: { canonical: "/writing" },
};

function dateFmt(iso: string) {
  return new Date(iso + "T00:00:00Z").toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
    timeZone: "UTC",
  });
}

/* cover terminals per article — typed when the card scrolls into view */
const COVERS: Record<string, { lines: string[]; label: string }> = {
  "anatomy-of-an-idor": {
    lines: ["same object, two sessions", "the check that should have been there"],
    label: "idor",
  },
  "ssrf-the-door-to-your-cloud": {
    lines: ["the metadata endpoint answered", "from your public app, not your cloud"],
    label: "ssrf",
  },
  "dependency-confusion": {
    lines: ["pkg install looks almost right", "one letter off — the script still runs"],
    label: "supply chain",
  },
};

export default function WritingIndex() {
  const featured = WRITING[0];
  const rest = WRITING.slice(1);

  return (
    <>
      <section className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-24 pb-14">
          <Reveal>
            <p className="kicker mb-6">Writing — essays from the team building Harch</p>
            <h1 className="display-1">
              Notes from the lab.
              <br />
              <span className="text-[#3f3f46]">The offense we are encoding.</span>
            </h1>
            <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">
              The vulnerability classes our agents are taught to reason about, the methods we
              hold ourselves to, and the occasional strong opinion — written to be read
              critically, with sources.
            </p>
            <p className="mt-6 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3">
              Essays {String(WRITING.length).padStart(2, "0")} · Latest {dateFmt(WRITING[0].date)} ·{" "}
              <a href="/writing/feed.xml" className="link-h">RSS feed</a>
            </p>
          </Reveal>
        </div>
      </section>

      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          {/* featured — the letter, with its terminal cover */}
          <Reveal>
            <Link
              href={`/writing/${featured.slug}`}
              className="group night panel !bg-night-2 !border-nline relative p-7 lg:p-10 grid lg:grid-cols-[1.4fr_1fr] gap-8 hover:!border-nline-2 transition-colors"
            >
              <Corners color="var(--color-acid-night)" />
              <div>
                <p className="kicker kicker-acid mb-4">
                  {featured.category} · {dateFmt(featured.date)}
                </p>
                <p className="font-display text-[1.75rem] lg:text-[2.25rem] text-cream leading-tight">
                  <span className="h-underline">{featured.title}</span>
                </p>
                <p className="mt-4 text-body muted-2 max-w-xl">{featured.dek}</p>
                <p className="mt-8 kicker text-cream-2 group-hover:text-acid-night transition-colors flex items-center gap-2">
                  Read the letter <ArrowRight className="transition-transform group-hover:translate-x-1" />
                </p>
              </div>
              <div className="flex flex-col gap-4 justify-center min-w-0">
                <MiniTermCover
                  wide
                  label="the letter"
                  lines={[
                    "teams do not lack dashboards",
                    "they lack evidence that survives",
                    "contact with a real attacker",
                  ]}
                />
                <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                  {featured.readingMinutes} min read · the standard, stated plainly
                </p>
              </div>
            </Link>
          </Reveal>

          <div className="mt-6 grid md:grid-cols-3 gap-5">
            {rest.map((a, i) => {
              const cover = COVERS[a.slug] ?? { lines: [a.category, a.title], label: a.category };
              return (
                <Reveal key={a.slug} delay={i * 80}>
                  <Link
                    href={`/writing/${a.slug}`}
                    className="group panel p-5 h-full flex flex-col hover:border-hairline-2 hover:-translate-y-1 transition-all duration-300"
                  >
                    <MiniTermCover lines={cover.lines} label={cover.label} />
                    <p className="kicker mb-3 mt-4">{a.category}</p>
                    <p className="font-display text-[1.0625rem] text-ink leading-snug">{a.title}</p>
                    <p className="mt-2.5 text-[0.8125rem] muted-2 leading-relaxed">{a.dek}</p>
                    <p className="mt-auto pt-5 flex items-center justify-between gap-3">
                      <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                        {dateFmt(a.date)} · {a.readingMinutes} min
                      </span>
                      <ArrowRight className="text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1 shrink-0" />
                    </p>
                  </Link>
                </Reveal>
              );
            })}
          </div>

          <Reveal delay={200} className="mt-14 hairline-t pt-10">
            <div className="grid sm:grid-cols-3 gap-8">
              <div>
                <p className="kicker kicker-acid mb-3">How we stay honest</p>
                <p className="text-small muted-2 leading-relaxed">
                  A finding counts only when reproduced end to end. We publish standards, not
                  invented numbers. The pilot is small on purpose.
                </p>
              </div>
              <div>
                <p className="kicker kicker-acid mb-3">Why essays, not research claims</p>
                <p className="text-small muted-2 leading-relaxed">
                  We write about well-known vulnerability classes — public knowledge, cited
                  properly. Novel research claims will come with proofs, when we have them.
                </p>
              </div>
              <div>
                <p className="kicker kicker-acid mb-3">Follow along</p>
                <p className="text-small muted-2 leading-relaxed">
                  New essays land in the RSS feed as they publish. No newsletter, no tracking,
                  no noise.
                </p>
              </div>
            </div>
          </Reveal>
        </div>
      </section>
    </>
  );
}
