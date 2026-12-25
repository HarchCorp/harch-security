import Link from "next/link";
import { FOOTER_TREE, SITE } from "@/lib/site";
import { Lockup, Signal } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";

type Leaf = { label: string; href: string; note?: string };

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
      {/* giant watermark — sits behind the link tree, ends above the bottom bar
          (chantier 126: it previously crossed the legal-links row) */}
      <div
        aria-hidden="true"
        className="pointer-events-none select-none absolute bottom-[240px] left-1/2 -translate-x-1/2 font-display font-medium leading-none text-cream text-[18vw] opacity-[0.03] tracking-[-0.03em]"
      >
        HARCH
      </div>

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
            <p className="text-small text-cream-3 max-w-sm mb-4 lg:ml-auto">
              New essays and field guides from the Harch team, as they publish. No tracking, no noise.
            </p>
            <div className="flex flex-wrap gap-3 lg:justify-end">
              <Link href="/writing" className="btn btn-ghost">
                Read the writing <span className="btn-arrow" aria-hidden="true">→</span>
              </Link>
              <a href="/writing/feed.xml" className="btn btn-ghost">
                RSS feed
              </a>
            </div>
          </div>
        </div>

        {/* full-width file tree — every label fits on one line at lg */}
        <nav aria-label="Site map" className="tree grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-x-10 gap-y-8 py-12 lg:py-14 hairline-b">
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

          <div className="flex flex-wrap items-center gap-x-6 gap-y-2 text-[0.8125rem] text-cream-3">
            <span>Operated by {SITE.operator}</span>
            <span aria-hidden="true" className="text-nline-2">·</span>
            <Link href="/legal/privacy" className="hover:text-cream transition-colors">Privacy</Link>
            <Link href="/legal/terms" className="hover:text-cream transition-colors">Terms</Link>
            <Link href="/legal/responsible-disclosure" className="hover:text-cream transition-colors">Responsible disclosure</Link>
            <span aria-hidden="true" className="text-nline-2">·</span>
            <span>© {new Date().getFullYear()} {SITE.operator}</span>
          </div>
        </div>

        <div className="hairline-t py-5 flex items-center justify-between gap-4">
          <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-3 flex items-center gap-3">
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
