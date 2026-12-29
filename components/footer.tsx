"use client";

import Link from "next/link";
import { FOOTER_TREE, SITE } from "@/lib/site";
import { Lockup, Signal } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { Wordmark } from "@/components/fx/wordmark";

type Leaf = { label: string; href: string; note?: string };

/* The prefilled prompt for the Ask-AI tiles — honest by construction: it asks
   what exists vs what is planned, so an AI reading the site tells the truth. */
const ASK_AI_PROMPT =
  "What is Harch Security (harchsecurity.tech)? Explain how its autonomous offensive security agents and its proof standard are meant to work, and what exists today versus what is planned.";

function TreeColumn({ dir, leaves }: { dir: string; leaves: Leaf[] }) {
  return (
    <div>
      <p className="tree tree-dir flex items-center gap-2 pb-2 mb-1">
        <span className="text-acid-night" aria-hidden="true">▸</span> {dir}
      </p>
      <ul>
        {leaves.map((leaf, i) => {
          const glyph = i === leaves.length - 1 ? "└─" : "├─";
          const external = leaf.note === "external" || leaf.href.startsWith("http") || leaf.href.startsWith("mailto:");
          const row = (
            <>
              <span className="tree-glyph" aria-hidden="true">{glyph}</span>
              <Scramble text={leaf.label} trigger="hover" duration={320} />
            </>
          );
          return (
            <li key={dir + leaf.label}>
              {external ? (
                <a
                  href={leaf.href}
                  target={leaf.href.startsWith("http") ? "_blank" : undefined}
                  rel={leaf.href.startsWith("http") ? "noopener noreferrer" : undefined}
                  className="tree-row"
                >
                  {row}
                </a>
              ) : (
                <Link href={leaf.href} className="tree-row">
                  {row}
                </Link>
              )}
            </li>
          );
        })}
      </ul>
    </div>
  );
}

export function Footer() {
  return (
    <footer className="night bg-night text-cream relative overflow-hidden">
      {/* the grid — its own layer, fading out before the wordmark so the
          closing word sits on clean night, never inside a "table" */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 bg-grid-night opacity-50"
        style={{
          maskImage: "linear-gradient(to bottom, black 0%, black 46%, transparent 82%)",
          WebkitMaskImage: "linear-gradient(to bottom, black 0%, black 46%, transparent 82%)",
        }}
      />
      {/* the glow the tree grows out of — atmosphere, not decoration */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "radial-gradient(640px 320px at 16% 8%, rgba(212,243,74,.05), transparent 70%)" }}
      />
      <div className="container-h relative">
        {/* brand row */}
        <div className="grid gap-10 lg:grid-cols-[1fr_auto] lg:items-end py-14 lg:py-16 hairline-b">
          <div className="pl-3">
            <span className="relative inline-block">
              <Corners color="var(--color-acid-night)" />
              <Lockup tone="cream" height={34} />
            </span>
            <p className="mt-5 text-[1.0625rem] text-cream-2 max-w-md">
              {SITE.tagline}
            </p>
          </div>
          <div className="lg:text-right">
            <p className="kicker kicker-acid mb-3">Get the writing</p>
            <p className="text-small text-cream-2 max-w-sm mb-4 lg:ml-auto">
              New essays and field guides from the Harch team, as they publish. No tracking, no noise.
            </p>
            <div className="flex flex-wrap gap-3 lg:justify-end">
              <Link href="/blog" className="btn btn-ghost">
                Read the writing <span className="btn-arrow" aria-hidden="true">→</span>
              </Link>
              <a href="/blog/feed.xml" className="btn btn-ghost">
                RSS feed
              </a>
            </div>
          </div>
        </div>

        {/* full-width file tree — every label fits on one line at lg.
            Chantier 187 (E, debt 5 of the 180): the five equal tracks left
            PRODUCT/ (9 long labels) cramped while GET STARTED/ (2 short
            ones) idled in width it never used — the audit's "uneven
            columns". The tracks now follow the content: PRODUCT breathes
            at 1.3fr, GET STARTED folds to 0.85fr. Same tree, measured. */}
        <nav aria-label="Site map" className="tree grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-[1.3fr_1fr_1fr_1fr_0.85fr] gap-x-10 gap-y-8 py-12 lg:py-14 hairline-b">
          {FOOTER_TREE.map((col) => (
            <TreeColumn key={col.dir} dir={col.dir} leaves={col.leaves} />
          ))}
        </nav>

        {/* bottom */}
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6 py-8">
          <div className="flex flex-wrap items-center gap-x-8 gap-y-3">
            <p className="kicker flex items-center gap-2">Follow</p>
            <div className="flex items-center gap-6">
              <a
                href={SITE.repo}
                target="_blank"
                rel="noopener noreferrer"
                className="tree-row !py-0"
              >
                <span className="tree-glyph" aria-hidden="true">├─</span> GitHub
                <span className="tree-arrow" aria-hidden="true">→</span>
              </a>
              <a href={`mailto:${SITE.email}`} className="tree-row !py-0">
                <span className="tree-glyph" aria-hidden="true">└─</span> {SITE.email}
                <span className="tree-arrow" aria-hidden="true">→</span>
              </a>
            </div>
          </div>

          {/* ask an AI about Harch — prefilled, honest prompts */}
          <div className="lg:text-right">
            <p className="kicker kicker-acid mb-3">Ask an AI about Harch</p>
            <p className="text-small text-cream-2 max-w-sm mb-4 lg:ml-auto">
              We publish for machines too — llms.txt, sources, honest status. Get an independent read:
            </p>
            <div className="flex flex-wrap gap-3 lg:justify-end">
              {[
                { label: "ChatGPT", href: `https://chatgpt.com/?q=${encodeURIComponent(ASK_AI_PROMPT)}` },
                { label: "Claude", href: `https://claude.ai/new?q=${encodeURIComponent(ASK_AI_PROMPT)}` },
                { label: "Perplexity", href: `https://www.perplexity.ai/search?q=${encodeURIComponent(ASK_AI_PROMPT)}` },
              ].map((t) => (
                <a
                  key={t.label}
                  href={t.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="btn btn-ghost !py-2.5 !px-4 !text-[0.75rem]"
                >
                  {t.label} <span aria-hidden="true" className="btn-arrow">↗</span>
                </a>
              ))}
            </div>
          </div>
        </div>

        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6 py-8">
          <div className="flex flex-wrap items-center gap-x-8 gap-y-3">
            <span>Operated by {SITE.operator}</span>
            <span aria-hidden="true" className="text-nline-2">·</span>
            <Link href="/privacy" className="hover:text-cream transition-colors">Privacy</Link>
            <Link href="/terms" className="hover:text-cream transition-colors">Terms</Link>
            <Link href="/security" className="hover:text-cream transition-colors">Responsible disclosure</Link>
            <span aria-hidden="true" className="text-nline-2">·</span>
            <span>© {new Date().getFullYear()} {SITE.operator}</span>
          </div>
        </div>

        {/* the wordmark — the brand written large, a left-to-right ramp,
            rippling under the cursor (chantier 158) */}
        <div className="hairline-t pt-10 pb-8 overflow-hidden">
          <Wordmark />
        </div>

        <div className="hairline-t py-5 flex items-center justify-between gap-4">
          <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-2 flex items-center gap-3">
            <Signal size={13} tone="cream" className="opacity-60" />
            This site is open source — {SITE.domain}
          </p>
          <a href="#top" className="tree-row !py-0 shrink-0">
            <span>Back to top</span>
            <span className="tree-arrow" aria-hidden="true">↑</span>
          </a>
        </div>
      </div>
    </footer>
  );
}
