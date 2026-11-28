import createMiddleware from "next-intl/middleware";
import { NextRequest, NextResponse } from "next/server";
import { routing } from "@/i18n/routing";

/**
 * Locale middleware for the public site, with a deterministic legacy-redirect
 * layer in front of next-intl.
 *
 * - Old EN-at-root URLs (/capabilities, /company, /knowledge, …) receive a
 *   permanent 301 to the canonical /en/ tree — never an Accept-Language
 *   hijack (anti-hijack rule: only `/` negotiates, §2.2 of the localization
 *   architecture).
 * - Old FR mirrors built on EN slugs (/fr/company, /fr/capabilities, …)
 *   receive a permanent 301 to the translated FR slugs (§4.5 migration table).
 * - The bare root `/` is delegated to next-intl negotiation and answered with
 *   302 (temporary — §2.1), so crawlers never consolidate the root onto one
 *   locale.
 * - R1-era /technology and /methodology are mapped per §4.5.
 */

const intlMiddleware = createMiddleware(routing);

const LEGACY_MAP: Record<string, string> = {
  // §4.5 migration table (R1-era routes)
  "/technology": "/en/platform",
  "/methodology": "/en/trust/methodology",

  // Wave-1 pre-canonical renames (EN tree)
  "/company": "/en/about",
  "/knowledge": "/en/insights",
  "/knowledge/concepts": "/en/insights/concepts",
  "/capabilities/methodology": "/en/trust/methodology",
  "/platform/mission-management": "/en/platform/task-lifecycle",
  "/platform/evidence": "/en/platform/evidence-engine",
  "/platform/operational-infrastructure": "/en/platform/security-architecture",

  // Wave-1 pre-canonical renames (FR tree — EN slugs → translated slugs)
  "/fr/company": "/fr/a-propos",
  "/fr/knowledge": "/fr/connaissances",
  "/fr/knowledge/concepts": "/fr/connaissances/concepts",
  "/fr/capabilities/methodology": "/fr/confiance/methodologie",
  "/fr/platform/mission-management": "/fr/plateforme/cycle-de-vie-taches",
  "/fr/platform/evidence": "/fr/plateforme/moteur-de-preuves",
  "/fr/platform/operational-infrastructure": "/fr/plateforme/architecture-securite",
};

// Unprefixed EN keys 301 to the /en/ tree deterministically (never via
// Accept-Language, which would hijack EN-link clicks for FR browsers).
for (const [key, value] of Object.entries(routing.pathnames)) {
  if (key === "/" || key === "/login") continue;
  if (!LEGACY_MAP[key]) LEGACY_MAP[key] = `/en${key}`;

  // Old FR mirrors that used the EN slug get 301 to the translated slug —
  // only when the FR slug actually differs (identical slugs are already
  // canonical and must not loop).
  const frValue = typeof value === "string" ? value : value.fr;
  if (frValue !== key) {
    LEGACY_MAP[`/fr${key}`] = `/fr${frValue}`;
  }
}

export default function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;

  const legacyTarget = LEGACY_MAP[pathname];
  if (legacyTarget) {
    const target = new URL(legacyTarget, req.url);
    target.search = req.nextUrl.search;
    target.hash = req.nextUrl.hash;
    return NextResponse.redirect(target, 301);
  }

  const res = intlMiddleware(req);

  // Root negotiation is temporary (302), never permanent (§2.1: negotiation
  // may evolve; 301 would consolidate the root onto one locale).
  if (pathname === "/" && res.status >= 300 && res.status < 400) {
    const redirect = new NextResponse(null, { status: 302 });
    const location = res.headers.get("location");
    if (location) redirect.headers.set("location", location);
    for (const cookie of res.headers.getSetCookie?.() ?? []) {
      redirect.headers.append("set-cookie", cookie);
    }
    return redirect;
  }

  return res;
}

export const config = {
  matcher: ["/((?!api|_next|_vercel|console|login|.*\\..*).*)"],
};
