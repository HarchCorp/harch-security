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

    // A — Brand & home / about (A-03) + corporate wave 2
    "/about": { en: "/about", fr: "/a-propos" },
    "/about/vision": { en: "/about/vision", fr: "/a-propos/vision" },
    "/about/mission": { en: "/about/mission", fr: "/a-propos/mission" },
    "/about/principles": { en: "/about/principles", fr: "/a-propos/principes" },
    "/about/technology-philosophy": {
      en: "/about/technology-philosophy",
      fr: "/a-propos/philosophie-technologique",
    },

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
    "/capabilities/application-security": {
      en: "/capabilities/application-security",
      fr: "/capacites/securite-applicative",
    },
    "/capabilities/infrastructure-cloud-security": {
      en: "/capabilities/infrastructure-cloud-security",
      fr: "/capacites/securite-infrastructures-cloud",
    },
    "/capabilities/ai-security-posture": {
      en: "/capabilities/ai-security-posture",
      fr: "/capacites/posture-de-securite-ia",
    },
    "/capabilities/engagement-lifecycle": {
      en: "/capabilities/engagement-lifecycle",
      fr: "/capacites/cycle-de-vie-des-engagements",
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

    // D — Industries & audiences (D-01, D-12) + wave-2 detail pages
    "/industries": { en: "/industries", fr: "/secteurs" },
    "/industries/financial-services": {
      en: "/industries/financial-services",
      fr: "/secteurs/services-financiers",
    },
    "/industries/insurance": {
      en: "/industries/insurance",
      fr: "/secteurs/assurance",
    },
    "/industries/industrial-ot": {
      en: "/industries/industrial-ot",
      fr: "/secteurs/industrie-et-ot",
    },
    "/industries/saas-technology": {
      en: "/industries/saas-technology",
      fr: "/secteurs/saas-et-technologie",
    },
    "/industries/healthcare": {
      en: "/industries/healthcare",
      fr: "/secteurs/sante",
    },
    "/audiences": { en: "/audiences", fr: "/profils" },
    "/audiences/business-leaders": {
      en: "/audiences/business-leaders",
      fr: "/profils/dirigeants",
    },
    "/audiences/security-professionals": {
      en: "/audiences/security-professionals",
      fr: "/profils/professionnels-de-la-securite",
    },
    "/audiences/developers-engineering": {
      en: "/audiences/developers-engineering",
      fr: "/profils/developpeurs-et-ingenierie",
    },
    "/audiences/it-directors": {
      en: "/audiences/it-directors",
      fr: "/profils/dsi-et-infrastructures",
    },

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
    "/trust/privacy": { en: "/trust/privacy", fr: "/confiance/confidentialite" },
    "/trust/evidence": { en: "/trust/evidence", fr: "/confiance/preuves" },
    "/trust/quality": { en: "/trust/quality", fr: "/confiance/qualite" },

    // F — Insights (F-01, F-09) + knowledge wave 2: concepts, glossary, guides
    "/insights": { en: "/insights", fr: "/connaissances" },
    "/insights/concepts": {
      en: "/insights/concepts",
      fr: "/connaissances/concepts",
    },
    "/insights/concepts/penetration-testing": {
      en: "/insights/concepts/penetration-testing",
      fr: "/connaissances/concepts/test-d-intrusion",
    },
    "/insights/concepts/red-team": {
      en: "/insights/concepts/red-team",
      fr: "/connaissances/concepts/red-team",
    },
    "/insights/concepts/vulnerability-management": {
      en: "/insights/concepts/vulnerability-management",
      fr: "/connaissances/concepts/gestion-des-vulnerabilites",
    },
    "/insights/concepts/threat-modeling": {
      en: "/insights/concepts/threat-modeling",
      fr: "/connaissances/concepts/modelisation-des-menaces",
    },
    "/insights/concepts/security-assessment": {
      en: "/insights/concepts/security-assessment",
      fr: "/connaissances/concepts/evaluation-de-securite",
    },
    "/insights/concepts/attack-surface": {
      en: "/insights/concepts/attack-surface",
      fr: "/connaissances/concepts/surface-d-attaque",
    },
    "/insights/concepts/zero-trust": {
      en: "/insights/concepts/zero-trust",
      fr: "/connaissances/concepts/zero-trust",
    },
    "/insights/glossary": { en: "/insights/glossary", fr: "/connaissances/glossaire" },
    "/insights/glossary/mission": {
      en: "/insights/glossary/mission",
      fr: "/connaissances/glossaire/mission",
    },
    "/insights/glossary/finding": {
      en: "/insights/glossary/finding",
      fr: "/connaissances/glossaire/constat",
    },
    "/insights/glossary/hash-verification": {
      en: "/insights/glossary/hash-verification",
      fr: "/connaissances/glossaire/verification-par-hash",
    },
    "/insights/glossary/validation": {
      en: "/insights/glossary/validation",
      fr: "/connaissances/glossaire/validation",
    },
    "/insights/glossary/human-in-the-loop": {
      en: "/insights/glossary/human-in-the-loop",
      fr: "/connaissances/glossaire/humain-dans-la-boucle",
    },
    "/insights/glossary/severity": {
      en: "/insights/glossary/severity",
      fr: "/connaissances/glossaire/criticite",
    },
    "/insights/glossary/cvss": {
      en: "/insights/glossary/cvss",
      fr: "/connaissances/glossaire/cvss",
    },
    "/insights/glossary/false-positive": {
      en: "/insights/glossary/false-positive",
      fr: "/connaissances/glossaire/faux-positif",
    },
    "/insights/glossary/remediation": {
      en: "/insights/glossary/remediation",
      fr: "/connaissances/glossaire/remediation",
    },
    "/insights/glossary/authorization": {
      en: "/insights/glossary/authorization",
      fr: "/connaissances/glossaire/autorisation",
    },
    "/insights/glossary/scope": {
      en: "/insights/glossary/scope",
      fr: "/connaissances/glossaire/perimetre",
    },
    "/insights/glossary/engagement": {
      en: "/insights/glossary/engagement",
      fr: "/connaissances/glossaire/engagement",
    },
    "/insights/glossary/tenant-isolation": {
      en: "/insights/glossary/tenant-isolation",
      fr: "/connaissances/glossaire/isolation-des-tenants",
    },
    "/insights/glossary/role-based-access-control": {
      en: "/insights/glossary/role-based-access-control",
      fr: "/connaissances/glossaire/controle-d-acces-par-roles",
    },
    "/insights/glossary/audit-trail": {
      en: "/insights/glossary/audit-trail",
      fr: "/connaissances/glossaire/piste-d-audit",
    },
    "/insights/glossary/model-gateway": {
      en: "/insights/glossary/model-gateway",
      fr: "/connaissances/glossaire/passerelle-de-modeles",
    },
    "/insights/glossary/provider-registry": {
      en: "/insights/glossary/provider-registry",
      fr: "/connaissances/glossaire/registre-de-fournisseurs",
    },
    "/insights/glossary/budget-enforcement": {
      en: "/insights/glossary/budget-enforcement",
      fr: "/connaissances/glossaire/application-des-budgets",
    },
    "/insights/glossary/synthetic-data": {
      en: "/insights/glossary/synthetic-data",
      fr: "/connaissances/glossaire/donnees-synthetiques",
    },
    "/insights/guides": { en: "/insights/guides", fr: "/connaissances/guides" },

    // K — Resources (developer-facing wave 2: index + documentation)
    "/resources": { en: "/resources", fr: "/ressources" },
    "/resources/documentation": {
      en: "/resources/documentation",
      fr: "/ressources/documentation",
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
