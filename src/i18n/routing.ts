import { defineRouting } from "next-intl/routing";

/**
 * Harch Security bilingual architecture.
 * EN lives at the root (`/capabilities`); FR is a full mirror (`/fr/capabilities`).
 * Identical slugs keep hreflang 1:1 and prevent duplicate-content drift
 * (docs/research/03-information-architecture.md §4).
 */
export const routing = defineRouting({
  locales: ["en", "fr"],
  defaultLocale: "en",
  localePrefix: "as-needed",
});

export type Locale = (typeof routing.locales)[number];
