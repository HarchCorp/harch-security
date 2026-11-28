import { notFound } from "next/navigation";

/**
 * Catch-all for unmatched site routes: renders the localized 404 inside the
 * [locale] layout (bilingual, honest). Locale routing itself is owned by the
 * intl middleware.
 */
export default function CatchAllPage() {
  notFound();
}
