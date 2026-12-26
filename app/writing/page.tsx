import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { MiniTermCover } from "@/components/mocks/mini-term";
import { WRITING } from "@/lib/content/articles";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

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

/* each article's own technical mark (chantier 143) — the same per-article
   glyph grammar the homepage's lab notes carry, on the index: the mark
   names the vulnerability class (or the field) the piece dissects */
const KICK_GLYPH: Record<string, GlyphName> = {
  "anatomy-of-an-idor": "users",
  "ssrf-the-door-to-your-cloud": "key",
  "dependency-confusion": "git",
  "the-offensive-turn": "route",
  "cloud-attack-paths": "cloud",
  "continuous-pentesting": "retest",
  "ai-penetration-testing": "probe",
  "choosing-an-ai-pentest-vendor": "scope",
};

export default function WritingIndex() {
  const featured = WRITING[0];
  const rest = WRITING.slice(1);

  return (
    <>
      <section className="bg-paper hairline-b">
        <div className="container-h pt-12 lg:pt-14 pb-10">
          <Reveal>
            <h1 className="display-1 !text-[clamp(2.5rem,5.2vw,4.75rem)] !font-normal">
              Writing
            </h1>
            <p className="mt-4 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-xl">
              Essays and notes from the team building Harch — written to be read
              critically, with sources.
            </p>
          </Reveal>
          {/* the stats ledger — rules top and bottom, three label/value pairs */}
          <Reveal delay={80}>
            <div className="mt-8 border-t border-hairline pt-3 pb-3 border-b flex flex-wrap gap-x-10 gap-y-2">
              {[
                ["Essays", String(WRITING.length).padStart(2, "0")],
                ["Series", "the offensive turn"],
                ["Latest", dateFmt(WRITING[0].date)],
                ["Feed", <a key="f" href="/writing/feed.xml" className="link-h">RSS</a>],
              ].map(([k, v]) => (
                <span key={k as string} className="flex items-baseline gap-2.5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase">
                  <span className="text-ink-3">{k}</span>
                  <span className="text-ink">{v}</span>
                </span>
              ))}
            </div>
          </Reveal>
        </div>
      </section>

      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          {/* featured — the reference's split plate: left text block on the
              paper, right a large dithered halftone panel bleeding right */}
          <Reveal>
            <Link
              href={`/writing/${featured.slug}`}
              className="group relative grid lg:grid-cols-[1.1fr_1.15fr] gap-10 items-center not-prose"
            >
              <div className="min-w-0">
                <p className="flex items-center gap-2.5 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink-3 mb-4">
                  <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-ink" />
                  {featured.category} · {dateFmt(featured.date)}
                </p>
                <p className="font-display font-medium text-[2.25rem] lg:text-[2.75rem] leading-[1.08] tracking-[-0.02em] text-ink">
                  <span className="h-underline">{featured.title}</span>
                </p>
                <p className="mt-4 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-xl">{featured.dek}</p>
                <p className="mt-7 kicker text-ink-2 group-hover:text-ink transition-colors flex items-center gap-2">
                  Read the letter <ArrowRight className="transition-transform group-hover:translate-x-1" />
                </p>
                <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  {featured.readingMinutes} min read
                </p>
              </div>
              {/* the dither plate — the paper-world halftone, bleeding right.
                  chantier 141: below lg the grid is single-column, so the plate
                  gets full width — mask re-centered + shorter so it doesn't read
                  as a blank panel (A3 tablet finding) */}
              <div className="plate-wrap relative min-w-0 h-[180px] sm:h-[260px] lg:h-[420px] lg:-mr-14 overflow-hidden" aria-hidden="true">
                <div
                  className="plate-mask absolute inset-0 bg-dots-paper-dense"
                  style={{
                    maskImage:
                      "radial-gradient(120% 140% at 78% 30%, black 12%, rgba(0,0,0,.72) 46%, transparent 78%)",
                    WebkitMaskImage:
                      "radial-gradient(120% 140% at 78% 30%, black 12%, rgba(0,0,0,.72) 46%, transparent 78%)",
                  }}
                />
                <div
                  className="absolute inset-0"
                  style={{
                    background:
                      "radial-gradient(60% 70% at 70% 34%, rgba(16,16,20,0.05), transparent 70%), radial-gradient(45% 55% at 82% 62%, rgba(16,16,20,0.09), transparent 72%), linear-gradient(160deg, transparent 30%, rgba(16,16,20,0.03) 90%)",
                  }}
                />
                {/* the plate's tag — the reference's small overlay chip */}
                <div className="absolute bottom-4 left-4 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2 bg-paper/85 border border-hairline px-2.5 py-1.5">
                  <span aria-hidden="true" className="inline-block w-[5px] h-[5px] bg-ink" />
                  Harch — writing · plate 01
                </div>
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
                    <p className="kicker mb-3 mt-4 flex items-center gap-2">
                      <Glyph name={KICK_GLYPH[a.slug] ?? "probe"} size={13} className="text-acid-2 shrink-0" />
                      {a.category}
                    </p>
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
