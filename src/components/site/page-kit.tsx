// Shared page kit for Wave-1 pages: hero variants, editorial rows,
// section shells. Server-safe building blocks for the 28 pages.

import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import {
  SectionLabel,
  SectionTitle,
  PrimaryCta,
  SecondaryCta,
  StatBand,
  CrosshairGrid,
  StatusChip,
  type ChipState,
} from "./brand-v3";

/* ------------------------------------------------------------- page hero */

export function PageHero({
  label,
  title,
  lede,
  honestyLine,
  status,
  statusPayload,
  substrate,
  substratePayload,
  stats,
  primary,
  secondary,
  id,
}: {
  label: string;
  title: string;
  lede: string;
  honestyLine?: string;
  status?: ChipState;
  statusPayload?: string;
  substrate?: string;
  substratePayload?: string;
  stats?: Array<{ key: string; value: string; accent?: boolean }>;
  primary?: { label: string; href: AppHref };
  secondary?: { label: string; href: AppHref };
  id?: string;
}) {
  return (
    <section
      id={id}
      className="relative overflow-hidden bg-neutral-950 py-24 md:py-32 dk:py-40"
    >
      <CrosshairGrid className="pointer-events-none absolute right-0 top-0 h-full w-1/2" opacity={60} />
      <div className="relative mx-auto max-w-wide px-6 md:px-12 xl:px-24">
        <SectionLabel dark>{label}</SectionLabel>
        <h1 className="mt-8 max-w-[1200px] text-h2 font-bold tracking-tight text-white md:text-h1 xl:text-display dk:text-display-lg">
          {title}
        </h1>
        <p className="mt-8 max-w-lede text-body-lg leading-relaxed text-neutral-400 md:text-lede">
          {lede}
        </p>
        {(status || substrate) && (
          <div className="mt-8 flex flex-wrap items-center gap-4">
            {status && (
              <StatusChip state={status} label={statusPayload ?? ""} dark />
            )}
            {substrate && (
              <StatusChip state="implemented" label={substrate} dark />
            )}
            {substratePayload && (
              <span className="text-label text-neutral-500">{substratePayload}</span>
            )}
          </div>
        )}
        {(primary || secondary) && (
          <div className="mt-10 flex flex-col gap-4 sm:flex-row">
            {primary && <PrimaryCta href={primary.href}>{primary.label}</PrimaryCta>}
            {secondary && <SecondaryCta href={secondary.href} dark>{secondary.label}</SecondaryCta>}
          </div>
        )}
        {honestyLine && (
          <p className="mt-8 text-label uppercase tracking-widest text-neutral-500">
            {honestyLine}
          </p>
        )}
        {stats && stats.length > 0 && (
          <div className="mt-16">
            <StatBand items={stats} dark />
          </div>
        )}
      </div>
    </section>
  );
}

/* -------------------------------------------------------- editorial rows */

export function EditorialRows({
  rows,
  dark = false,
}: {
  rows: Array<{ num: string; title: string; body: string }>;
  dark?: boolean;
}) {
  return (
    <div className={`border-t ${dark ? "border-neutral-800" : "border-neutral-200"}`}>
      {rows.map((row) => (
        <div
          key={row.num}
          className={`grid gap-4 border-b py-8 md:grid-cols-[80px_280px_1fr] md:gap-8 ${
            dark ? "border-neutral-800" : "border-neutral-200"
          }`}
        >
          <p className="font-mono text-label tracking-widest text-sky-700">{row.num}</p>
          <h3
            className={`text-body-lg xl:text-subtitle font-bold ${
              dark ? "text-white" : "text-neutral-950"
            }`}
          >
            {row.title}
          </h3>
          <p
            className={`text-caption xl:text-body leading-relaxed ${
              dark ? "text-neutral-400" : "text-neutral-600"
            }`}
          >
            {row.body}
          </p>
        </div>
      ))}
    </div>
  );
}

/* ------------------------------------------------------- section shells */

export function LightSection({
  label,
  title,
  lede,
  children,
  bg = "white",
  id,
  index,
}: {
  label: string;
  title?: string;
  lede?: string;
  children: React.ReactNode;
  bg?: "white" | "neutral-50";
  id?: string;
  index?: string;
}) {
  return (
    <section id={id} className={`${bg === "white" ? "bg-white" : "bg-neutral-50"} py-16 md:py-24 xl:py-32`}>
      <div className="mx-auto max-w-wide px-6 md:px-12 xl:px-24">
        <SectionHeaderBlock label={label} title={title} lede={lede} index={index} />
        <div className="mt-12 xl:mt-16">{children}</div>
      </div>
    </section>
  );
}

export function DarkSection({
  label,
  title,
  lede,
  children,
  id,
  index,
}: {
  label: string;
  title?: string;
  lede?: string;
  children: React.ReactNode;
  id?: string;
  index?: string;
}) {
  return (
    <section id={id} className="bg-neutral-950 py-16 md:py-24 xl:py-32">
      <div className="mx-auto max-w-wide px-6 md:px-12 xl:px-24">
        <SectionHeaderBlock label={label} title={title} lede={lede} index={index} dark />
        <div className="mt-12 xl:mt-16">{children}</div>
      </div>
    </section>
  );
}

function SectionHeaderBlock({
  label,
  title,
  lede,
  dark = false,
  index,
}: {
  label: string;
  title?: string;
  lede?: string;
  dark?: boolean;
  index?: string;
}) {
  return (
    <div>
      {index && (
        <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
          {index}
        </p>
      )}
      <SectionLabel dark={dark}>{label}</SectionLabel>
      {title ? (
        <div className="mt-4">
          <SectionTitle dark={dark}>{title}</SectionTitle>
        </div>
      ) : null}
      {lede && (
        <p
          className={`mt-6 max-w-[760px] text-body-lg leading-relaxed ${
            dark ? "text-neutral-400" : "text-neutral-600"
          }`}
        >
          {lede}
        </p>
      )}
    </div>
  );
}

/* ------------------------------------------------------------- card grid */

export function CardGrid({
  items,
  dark = false,
  columns = 4,
  hrefs,
}: {
  items: Array<{ title: string; body: string; href?: AppHref }>;
  dark?: boolean;
  columns?: 2 | 3 | 4;
  hrefs?: Array<AppHref | undefined>;
}) {
  const colClass =
    columns === 4
      ? "md:grid-cols-2 xl:grid-cols-4"
      : columns === 3
        ? "md:grid-cols-2 xl:grid-cols-3"
        : "md:grid-cols-2";
  return (
    <div className={`grid gap-6 xl:gap-8 ${colClass}`}>
      {items.map((item, i) => (
        <CardCell key={item.title} item={item} dark={dark} href={hrefs?.[i]} />
      ))}
    </div>
  );
}

function CardCell({
  item,
  dark,
  href,
}: {
  item: { title: string; body: string };
  dark: boolean;
  href?: AppHref;
}) {
  const className = `rounded-2xl border p-8 transition-colors ${
    dark
      ? "border-neutral-800 bg-neutral-900 hover:bg-neutral-800/70"
      : "border-neutral-200 bg-white hover:border-neutral-300"
  }`;
  const content = (
    <>
      <h3
        className={`text-body-lg xl:text-subtitle font-bold ${
          dark ? "text-white" : "text-neutral-950"
        }`}
      >
        {item.title}
      </h3>
      <p
        className={`mt-3 text-caption xl:text-body leading-relaxed ${
          dark ? "text-neutral-400" : "text-neutral-600"
        }`}
      >
        {item.body}
      </p>
    </>
  );
  if (href) {
    return (
      <Link href={href} className={`group block ${className}`}>
        {content}
      </Link>
    );
  }
  return <div className={className}>{content}</div>;
}

/* --------------------------------------------------------- honest split */

export function HonestSplit({
  built,
  notYet,
}: {
  built: { title: string; items: string[] };
  notYet: { title: string; items: string[] };
}) {
  return (
    <div className="grid gap-6 xl:grid-cols-2 xl:gap-8">
      <div className="rounded-2xl border border-neutral-800 bg-neutral-900 p-8">
        <h3 className="text-body-lg xl:text-subtitle font-bold text-white">{built.title}</h3>
        <ul className="mt-6 space-y-3 text-caption xl:text-body leading-relaxed text-neutral-400">
          {built.items.map((item) => (
            <li key={item} className="flex gap-3">
              <span aria-hidden="true" className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-emerald-400" />
              {item}
            </li>
          ))}
        </ul>
      </div>
      <div className="rounded-2xl border border-neutral-200 bg-white p-8">
        <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">{notYet.title}</h3>
        <ul className="mt-6 space-y-3 text-caption xl:text-body leading-relaxed text-neutral-600">
          {notYet.items.map((item) => (
            <li key={item} className="flex gap-3">
              <span aria-hidden="true" className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-neutral-300" />
              {item}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
