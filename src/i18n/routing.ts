import { defineRouting } from "next-intl/routing";

/**
 * Harch Security bilingual URL architecture — CANONICAL implementation.
 *
 * Binding decisions (harch-security/docs/design/03_sitemap-v1.md §4, §7;
 * 05_localization-architecture.md §1; repository README canonical decision #1):
 *
 * 1. Explicit locale prefixes for BOTH languages — EN at `/en/…`, FR at `/fr/…`.
 *    The bare root `/` is a language-negotiation entry (302), never a content
 *    page, never a canonical, never in sitemaps.
 * 2. FR slugs are TRANSLATED French terms (§3.1/§3.2 derivation table), with
 *    documented cognate exceptions (locale roots, /contact, /legal/cookies…).
 * 3. Keys below are the canonical EN slugs and double as the pathname keys for
 *    next-intl navigation — Link hrefs use these keys in every locale.
 *
 * Supersedes the earlier `as-needed` (EN-at-root) scheme, which followed the
 * retired research docs instead of the binding design docs.
 */
export const routing = defineRouting({
  locales: ["en", "fr"],
  defaultLocale: "en",
  localePrefix: "always",
  localeCookie: {
    // Functional cookie, §2.3 of the localization architecture: written on
    // explicit switcher use / root negotiation; HTTP-only, 1 year, Lax.
    name: "harch_locale",
    maxAge: 60 * 60 * 24 * 365,
    sameSite: "lax",
    path: "/",
  },
  pathnames: {
    "/": { en: "/", fr: "/" },

    // A — Brand & home / about (A-03)
    "/about": { en: "/about", fr: "/a-propos" },

    // B — Capabilities (B-01…B-03)
    "/capabilities": { en: "/capabilities", fr: "/capacites" },
    "/capabilities/security-assessments": {
      en: "/capabilities/security-assessments",
      fr: "/capacites/evaluations-de-securite",
    },
    "/capabilities/vulnerability-management": {
      en: "/capabilities/vulnerability-management",
      fr: "/capacites/gestion-des-vulnerabilites",
    },

    // C — Platform (C-01…C-09)
    "/platform": { en: "/platform", fr: "/plateforme" },
    "/platform/architecture": {
      en: "/platform/architecture",
      fr: "/plateforme/architecture",
    },
    "/platform/ai-workforce": {
      en: "/platform/ai-workforce",
      fr: "/plateforme/effectif-ia",
    },
    "/platform/task-lifecycle": {
      en: "/platform/task-lifecycle",
      fr: "/plateforme/cycle-de-vie-taches",
    },
    "/platform/model-gateway": {
      en: "/platform/model-gateway",
      fr: "/plateforme/passerelle-modeles",
    },
    "/platform/evidence-engine": {
      en: "/platform/evidence-engine",
      fr: "/plateforme/moteur-de-preuves",
    },
    "/platform/validation": {
      en: "/platform/validation",
      fr: "/plateforme/validation",
    },
    "/platform/reporting": {
      en: "/platform/reporting",
      fr: "/plateforme/rapports",
    },
    "/platform/security-architecture": {
      en: "/platform/security-architecture",
      fr: "/plateforme/architecture-securite",
    },

    // D — Industries & audiences (D-01, D-12)
    "/industries": { en: "/industries", fr: "/secteurs" },
    "/audiences": { en: "/audiences", fr: "/profils" },

    // E — Trust (E-01, E-02, E-04, E-05 + early wave-2 E-06/E-07)
    "/trust": { en: "/trust", fr: "/confiance" },
    "/trust/methodology": {
      en: "/trust/methodology",
      fr: "/confiance/methodologie",
    },
    "/trust/authorization": {
      en: "/trust/authorization",
      fr: "/confiance/autorisation",
    },
    "/trust/human-oversight": {
      en: "/trust/human-oversight",
      fr: "/confiance/supervision-humaine",
    },
    "/trust/governance": {
      en: "/trust/governance",
      fr: "/confiance/gouvernance",
    },
    "/trust/data-protection": {
      en: "/trust/data-protection",
      fr: "/confiance/protection-donnees",
    },

    // F — Insights (F-01, F-09)
    "/insights": { en: "/insights", fr: "/connaissances" },
    "/insights/concepts": {
      en: "/insights/concepts",
      fr: "/connaissances/concepts",
    },

    // I — Contact (I-01; cognate exception — identical slug in FR)
    "/contact": { en: "/contact", fr: "/contact" },

    // J — Legal (J-02…J-04; /legal/cookies is a cognate exception)
    "/legal/privacy": { en: "/legal/privacy", fr: "/legal/confidentialite" },
    "/legal/terms": {
      en: "/legal/terms",
      fr: "/legal/conditions-utilisation",
    },
    "/legal/cookies": { en: "/legal/cookies", fr: "/legal/cookies" },

    // Locale-independent operator entry (not part of the public site tree).
    "/login": { en: "/login", fr: "/login" },
  },
});

export type Locale = (typeof routing.locales)[number];
