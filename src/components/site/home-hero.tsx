/**
 * HomeHero — the bespoke establishing shot of the homepage.
 *
 * Unlike PageHero (the shared hero used across the site), this composition
 * stages the Operations Canvas full-bleed behind a wide text column: the
 * scan choreography plays underneath the positioning statement, with a
 * gradient scrim keeping the text zone calm and legible. Content comes
 * from the home catalog exactly as the shared hero consumed it.
 */
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import {
  SectionLabel,
  PrimaryCta,
  SecondaryCta,
  StatBand,
} from "./brand-v3";
import { OperationsCanvas } from "./operations-canvas";

export function HomeHero({
  label,
  title,
  lede,
  honestyLine,
  stats,
  primary,
  secondary,
  canvasCaption,
}: {
  label: string;
  title: string;
  lede: string;
  honestyLine?: string;
  stats?: Array<{ key: string; value: string; accent?: boolean }>;
  primary?: { label: string; href: AppHref };
  secondary?: { label: string; href: AppHref };
  canvasCaption?: string;
}) {
  return (
    <section className="relative overflow-hidden bg-neutral-950">
      {/* the field, playing beneath the statement */}
      <div className="absolute inset-0" aria-hidden="true">
        <OperationsCanvas className="h-full w-full opacity-90" />
      </div>
      {/* legibility scrims — keep the text column calm */}
      <div
        aria-hidden="true"
        className="absolute inset-0 bg-gradient-to-r from-neutral-950 via-neutral-950/85 to-neutral-950/20"
      />
      <div
        aria-hidden="true"
        className="absolute inset-0 bg-gradient-to-t from-neutral-950 via-transparent to-neutral-950/30"
      />

      <div className="relative mx-auto max-w-wide px-6 py-28 md:px-12 md:py-36 xl:px-24 dk:py-44">
        <SectionLabel dark>{label}</SectionLabel>
        <h1 className="mt-8 max-w-[1080px] text-h2 font-bold tracking-tight text-white md:text-h1 xl:text-display dk:text-display-lg">
          {title}
        </h1>
        <p className="mt-8 max-w-lede text-body-lg leading-relaxed text-neutral-300 md:text-lede">
          {lede}
        </p>
        {(primary || secondary) && (
          <div className="mt-10 flex flex-col gap-4 sm:flex-row">
            {primary && <PrimaryCta href={primary.href}>{primary.label}</PrimaryCta>}
            {secondary && <SecondaryCta href={secondary.href} dark>
              {secondary.label}
            </SecondaryCta>}
          </div>
        )}
        {honestyLine && (
          <p className="mt-8 text-label uppercase tracking-widest text-neutral-500">
            {honestyLine}
          </p>
        )}

        {stats && stats.length > 0 && (
          <div className="mt-16 border-t border-white/10 pt-10">
            <StatBand items={stats} dark />
          </div>
        )}

        {canvasCaption && (
          <p className="mt-10 text-label uppercase tracking-widest text-neutral-600">
            {canvasCaption}
          </p>
        )}
      </div>
    </section>
  );
}
