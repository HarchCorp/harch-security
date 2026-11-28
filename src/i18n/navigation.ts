import { createNavigation } from "next-intl/navigation";
import { routing } from "./routing";

// Locale-aware navigation exports. Use these instead of next/link and
// next/navigation inside the public site so the FR mirror path is derived
// automatically from the canonical pathname table (routing.pathnames).
export const { Link, redirect, usePathname, useRouter, permanentRedirect } =
  createNavigation(routing);

/**
 * Locale-aware href value for <Link>: a canonical pathname key (EN slug)
 * optionally extended with a hash/query, e.g. `/capabilities#application-security`.
 * Catalog JSON `href` fields are typed with this where they feed <Link>.
 */
export type AppHref = React.ComponentProps<typeof Link>["href"];
