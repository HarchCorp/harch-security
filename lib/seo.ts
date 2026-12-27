import { SITE } from "@/lib/site";
import type { InlineText } from "@/lib/types";

/* Structured-data builders — one source of truth for the JSON-LD the
   pages emit beyond the site-wide Organization/WebSite pair in the root
   layout. Answers and breadcrumbs must be PLAIN strings: the inline
   markdown (**bold**, `code`, [label](href)) is stripped, never pasted. */

/** Strip inline markdown to plain text (labels keep their text, links
    lose their href — structured data answers are plain strings). */
export function inlineToPlain(s: InlineText): string {
  return s
    .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/`([^`]+)`/g, "$1")
    .trim();
}

const absolute = (href: string) => (href.startsWith("http") ? href : `${SITE.url}${href}`);

/** FAQPage — the Q/A pairs pages already render visibly (details/summary);
    the schema makes them machine-readable for crawlers and answer engines. */
export function faqJsonLd(pagePath: string, items: { q: string; a: InlineText | string }[]) {
  if (!items.length) return null;
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    url: absolute(pagePath),
    mainEntity: items.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: inlineToPlain(f.a) },
    })),
  };
}

/** BreadcrumbList — the trail from the root to the page, for SERP display
    and answer-engine grounding. The last crumb is the page itself. */
export function breadcrumbJsonLd(trail: { name: string; href: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: trail.map((t, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: t.name,
      item: absolute(t.href),
    })),
  };
}

/** SoftwareApplication — the platform as a machine-readable product
    (no offers: pricing is not public; the schema stays valid without). */
export function softwareAppJsonLd(opts: {
  name: string;
  description: string;
  pagePath: string;
  featureList: string[];
}) {
  return {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    name: opts.name,
    description: opts.description,
    url: absolute(opts.pagePath),
    applicationCategory: "SecurityApplication",
    operatingSystem: "Web",
    featureList: opts.featureList,
    publisher: { "@type": "Organization", name: SITE.name, url: SITE.url },
  };
}
