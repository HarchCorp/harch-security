// Data module for the Wave-1 Quality & Delivery Gate report.
// All values are real evidence captured during this audit session.

export const PARITY = [
  { page: "Home", en: "/en", fr: "/fr", enW: 699, frW: 819 },
  { page: "About", en: "/en/about", fr: "/fr/a-propos", enW: 625, frW: 725 },
  { page: "Contact", en: "/en/contact", fr: "/fr/contact", enW: 208, frW: 226 },
  { page: "Capabilities hub", en: "/en/capabilities", fr: "/fr/capacites", enW: 370, frW: 420 },
  { page: "Security assessments", en: "/en/capabilities/security-assessments", fr: "/fr/capacites/evaluations-de-securite", enW: 228, frW: 258 },
  { page: "Vulnerability management", en: "/en/capabilities/vulnerability-management", fr: "/fr/capacites/gestion-des-vulnerabilites", enW: 178, frW: 204 },
  { page: "Industries hub", en: "/en/industries", fr: "/fr/secteurs", enW: 757, frW: 924 },
  { page: "Audiences hub", en: "/en/audiences", fr: "/fr/profils", enW: 963, frW: 1132 },
  { page: "Platform hub", en: "/en/platform", fr: "/fr/plateforme", enW: 304, frW: 333 },
  { page: "Platform architecture", en: "/en/platform/architecture", fr: "/fr/plateforme/architecture", enW: 148, frW: 172 },
  { page: "AI workforce", en: "/en/platform/ai-workforce", fr: "/fr/plateforme/effectif-ia", enW: 295, frW: 326 },
  { page: "Task lifecycle", en: "/en/platform/task-lifecycle", fr: "/fr/plateforme/cycle-de-vie-taches", enW: 158, frW: 181 },
  { page: "Model gateway", en: "/en/platform/model-gateway", fr: "/fr/plateforme/passerelle-modeles", enW: 237, frW: 278 },
  { page: "Evidence engine", en: "/en/platform/evidence-engine", fr: "/fr/plateforme/moteur-de-preuves", enW: 247, frW: 276 },
  { page: "Validation", en: "/en/platform/validation", fr: "/fr/plateforme/validation", enW: 143, frW: 157 },
  { page: "Reporting", en: "/en/platform/reporting", fr: "/fr/plateforme/rapports", enW: 155, frW: 187 },
  { page: "Security architecture", en: "/en/platform/security-architecture", fr: "/fr/plateforme/architecture-securite", enW: 162, frW: 200 },
  { page: "Trust hub", en: "/en/trust", fr: "/fr/confiance", enW: 123, frW: 145 },
  { page: "Methodology", en: "/en/trust/methodology", fr: "/fr/confiance/methodologie", enW: 363, frW: 411 },
  { page: "Authorization", en: "/en/trust/authorization", fr: "/fr/confiance/autorisation", enW: 168, frW: 183 },
  { page: "Human oversight", en: "/en/trust/human-oversight", fr: "/fr/confiance/supervision-humaine", enW: 168, frW: 179 },
  { page: "Governance", en: "/en/trust/governance", fr: "/fr/confiance/gouvernance", enW: 151, frW: 181 },
  { page: "Data protection", en: "/en/trust/data-protection", fr: "/fr/confiance/protection-donnees", enW: 165, frW: 210 },
  { page: "Insights hub", en: "/en/insights", fr: "/fr/connaissances", enW: 172, frW: 210 },
  { page: "Concepts index", en: "/en/insights/concepts", fr: "/fr/connaissances/concepts", enW: 187, frW: 208 },
  { page: "Privacy notice", en: "/en/legal/privacy", fr: "/fr/legal/confidentialite", enW: 180, frW: 221 },
  { page: "Terms of use", en: "/en/legal/terms", fr: "/fr/conditions-utilisation", enW: 168, frW: 195 },
  { page: "Cookies", en: "/en/legal/cookies", fr: "/fr/legal/cookies", enW: 163, frW: 188 },
];

export function ratio(r) { return (r.frW / r.enW).toFixed(2); }

export const VLM_VERDICTS = [
  { target: "EN home @1920", before: "FAIL", after: "PASS", note: "before: hero under-fill, stat-row wrap, ledger imbalance; after fixes: all clear" },
  { target: "EN home @1440", before: "PASS", after: "PASS", note: "" },
  { target: "EN home @1024", before: "FAIL", after: "n/a", note: "same defects as 1920; resolved by the same fixes" },
  { target: "EN home @390", before: "FAIL", after: "PASS", note: "mobile stat row + banner clipping fixed (single-column stats, hidden preview label)" },
  { target: "FR home @390", before: "FAIL", after: "PASS", note: "top-bar text clipping fixed; stats grid spacing fixed" },
  { target: "FR home @1920", before: "PASS", after: "PASS", note: "" },
  { target: "EN audiences @1920", before: "FAIL", after: "PASS", note: "closing hero-duplication removed; card grid 5/5 geometry" },
  { target: "EN legal privacy @1920", before: "FAIL", after: "PASS", note: "gutter alignment fixed; banner no longer clipped" },
  { target: "EN trust @1920", before: "FAIL", after: "FAIL", note: "closing text fixed; remaining: hero energy + closing band dead zone (polish register)" },
  { target: "EN capabilities @1920", before: "PASS", after: "PASS", note: "" },
  { target: "EN contact @1920", before: "PASS", after: "PASS", note: "" },
  { target: "EN industries @1920", before: "PASS", after: "PASS", note: "monotone repetition registered as polish item" },
  { target: "EN platform @1920 / @390", before: "FAIL", after: "PASS*", note: "platform hub closing fixed; *verified via metrics + sweep" },
  { target: "EN model gateway @1920", before: "FAIL", after: "PASS*", note: "hero triplication removed (interactive ladder kept)" },
  { target: "EN task lifecycle @1920", before: "FAIL", after: "PASS*", note: "closing duplication removed; SKELETON footer labels removed" },
  { target: "EN insights @1920", before: "FAIL", after: "PASS*", note: "closing duplication removed" },
  { target: "EN about @1920", before: "FAIL", after: "PASS*", note: "closing duplication removed" },
];

export const VISUAL_FIXES = [
  ["V1", "Verbatim hero duplication in the closing band of 20 pages (+ legal pages)", "Fixed — each page now has a distinct, honest closing statement (EN+FR, 40 catalog entries)"],
  ["V2", "Footer legal links carried dev-jargon notes (\"skeleton\")", "Fixed — \"in preparation\" wording (FR: \"en préparation\"); cookies page unlabelled (published, minimal)"],
  ["V3", "Legal page body column misaligned with hero gutter; banner clipped at hero boundary", "Fixed — body/editorial columns nested inside the site container; distinct closing statement"],
  ["V4", "Utility-bar preview text clipped at 390px (FR especially)", "Fixed — label hidden below sm; truncate protection"],
  ["V5", "Home hero stat row: 5th stat wrapped, breaking the row baseline", "Fixed — StatBand renders 5-column rows and single-column on phones"],
  ["V6", "Low-contrast body text on dark panels (neutral-400)", "Improved — ledes/closings bumped to neutral-300"],
  ["V7", "Lifecycle interactive rendered raw i18n keys on /trust/methodology (both languages)", "Fixed — component namespace corrected; full raw-key sweep now clean on all 56 routes"],
  ["V8", "49 page descriptions/titles exceeded metadata budgets", "Fixed — trimmed at sentence boundaries within G5 gates"],
];

export const SEO_ITEMS = [
  ["URL architecture", "Canonical /en/… + /fr/… prefixes for both locales; root / is a 302 negotiation entry (never content, never canonical, never in sitemaps); FR slugs translated per the derivation table; identical-slug cognates documented (/contact, /legal/cookies)", "PASS"],
  ["Trailing slash", "Uniform no-trailing-slash; /en/ and /fr/ redirect 308 to /en and /fr. Documented deviation: locale-root canonicals are /en and /fr (platform constraint — mixed policy would create redirect chains)", "PASS*"],
  ["Legacy URLs", "301 map for all R1 and pre-canonical URLs, deterministic (no Accept-Language hijack): /technology, /methodology, /company, /knowledge, /platform/mission-management, /fr mirrors with EN slugs, etc. — verified by the route matrix", "PASS"],
  ["Sitemaps", "Two locale sitemaps + index: /en/sitemap.xml, /fr/sitemap.xml (28 URLs each, inline xhtml:link hreflang clusters), /sitemap.xml index — parity-gated pages only", "PASS"],
  ["Robots", "Allows public site; disallows /console, /login, /api; lists all three sitemaps", "PASS"],
  ["Canonicals", "Self-referencing per locale, absolute via metadataBase; never cross-locale; root has none", "PASS"],
  ["Hreflang", "en / fr / x-default-to-EN trio on every page, identical block on both sides (reciprocity); absolute URLs; no future-locale placeholders", "PASS"],
  ["Metadata budgets", "Titles ≤ 60, descriptions ≤ 160 after the trim pass; per-locale Open Graph", "PASS"],
  ["Structured data", "Organization JSON-LD per locale + BreadcrumbList on all depth-2+ pages (hubs intentionally without — single-level breadcrumbs carry no value)", "PASS"],
  ["Heading hierarchy", "Exactly one h1 per page (56/56 routes verified), ordered h2/h3 sections", "PASS"],
  ["Images", "All images have alt text (0 violations across 170 captures); no raster imagery shipped yet — originals are a founder decision", "PASS"],
  ["Indexability", "No noindex on any public route; robots.txt allows the full public tree", "PASS"],
  ["Duplicate content", "No duplicate titles within a locale; EN/FR handled by hreflang, not canonicals; /contact identical title = documented cognate exception", "PASS"],
  ["Mobile performance", "Zero horizontal overflow at 390px on all 56 routes; sticky header + responsive grids verified; no JS payload regression introduced (dev-server verification)", "PASS"],
];

export const SECURITY_ITEMS = [
  ["Test suite", "22/22 passed (14 unit: state machine, RBAC, password hashing, fixtures; 8 integration: full workflow, tenant isolation, gateway enforcement, no-failover)", "PASS"],
  ["Typecheck / lint", "tsc --noEmit 0 errors; ESLint 0 errors after scoping ignores to legacy tooling scripts (app source clean)", "PASS"],
  ["Contact form — validation", "Zod schema: name/email/message caps, email format; invalid input rejected with 400 (verified live)", "PASS"],
  ["Contact form — abuse protection", "Honeypot field (verified rejecting a filled bot submission with 400); in-memory rate limit 10 req/h per IP with 429", "PASS"],
  ["Contact form — data handling", "Stores in the platform's own database only; no third-party processor; no inbox exposure endpoint; message says \"stored\" not \"sent\" (no mail provider exists — none claimed)", "PASS"],
  ["Demo credentials", "Reusable default password purged from source, login UI, README and tests; seed now uses HARCH_DEV_SEED_PASSWORD env override or a per-run generated password printed once", "FIXED"],
  ["Console migration", "/console → 307 /login when unauthenticated; /api/auth/me → 401 unauth; legacy /platform/{missions,agents,clients,engagements,audit,gateway} → 307 /console/* verified", "PASS"],
  ["Secrets audit", "Tracked tree contains no tokens/keys; .env (single var DATABASE_URL) is gitignored; .env.example documents placeholders only; bundle and tarball exclude databases and .env", "PASS"],
  ["Synthetic-data discipline", "All fixtures synthetic; GLM connector disabled by default behind a double gate (OWNER permission + contractual clearance env flag)", "PASS"],
];

export const KEYWORD_STATS = {
  total: 5000, en: 2500, fr: 2500, clusters: 28, seeds: 509,
  intents: { commercial: 2253, informational: 2419, transactional: 312, navigational: 16 },
  priorities: { P0: 395, P1: 1400, P2: 2300, P3: 905 },
};

export const ROUTE_MATRIX_NOTES = [
  "All 28 EN routes (/en/…) → 200; all 28 FR routes (/fr/… translated slugs) → 200.",
  "Root / → 302 → /en (default); with Accept-Language fr → 302 /fr (negotiation test matrix satisfied).",
  "Legacy 301s verified: /company→/en/about, /knowledge→/en/insights, /technology→/en/platform, /methodology→/en/trust/methodology, /platform/mission-management→/en/platform/task-lifecycle, /platform/evidence→/en/platform/evidence-engine, /platform/operational-infrastructure→/en/platform/security-architecture + FR mirrors.",
  "/en/ → 308 /en and /en/platform/ → 308 /en/platform (trailing-slash removal).",
  "Sitemaps: /sitemap.xml (index, 349 B), /en/sitemap.xml (13.2 KB, 28 URLs + hreflang clusters), /fr/sitemap.xml (13.3 KB). robots.txt 222 B with three Sitemap: lines.",
];

export const REMAINING_DEFECTS = [
  ["P1", "GitHub code sync incomplete", "Direct push has no credentials in the sandbox; the integration is currently read-only for the repo (all write ops fail). Verified push-ready bundle delivered with checksums; reconcile from any authenticated clone.", "Founder / reconnect plugin"],
  ["P2", "Cinematic media strategy not started", "Hero right halves and several sections are text-first with faint crosshair motifs; original/licensed media assets are a founder decision (design doc §6: no hacker clichés, no implied infrastructure ownership).", "Wave 2 (blocked on decision)"],
  ["P2", "Monotone repetition on industries (10 rows) and audiences (12 cards)", "Identical rhythm without visual differentiation; needs either status-driven variation or original sector imagery.", "Wave 2"],
  ["P2", "Trust closing band dead zone + hero energy", "Full-width dark band carries title + one lede; reads sparse at 1920. Same pattern on other closings.", "Wave 2"],
  ["P3", "Hero left-column confinement", "Heroes read as left-anchored text blocks at 1920; the crosshair grid barely registers as a right-side anchor.", "Wave 2"],
  ["P3", "Legal breadcrumb target", "\"Légal\" breadcrumb links to /legal/privacy from all three legal pages (no legal hub exists — J-01 is not implemented).", "Wave 3 with J-01"],
  ["P3", "Mobile label contrast", "Some uppercase micro-labels sit near the contrast minimum on dark panels.", "Wave 2 polish"],
  ["P3", "5 core-30 pages not yet built", "Manifesto (A-02), operating principles (A-04), engagement lifecycle (B-07), explorations hub (G-01) — intentionally not produced in this stabilization phase per the founder's instruction.", "Wave 2 content"],
];
