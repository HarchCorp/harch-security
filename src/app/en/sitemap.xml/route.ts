import { SITEMAP_PAGES, hreflangLinks, pageUrl } from "@/lib/sitemap-data";

/**
 * /en/sitemap.xml — every published EN URL with its inline hreflang cluster.
 * Generated only from parity-gated pages; the root redirect and console
 * routes never appear (docs/design/05_localization-architecture.md §1.4).
 */
export function GET() {
  const lastModified = new Date().toISOString();
  const urls = SITEMAP_PAGES.map(
    (page) =>
      `<url><loc>${pageUrl("en", page.key)}</loc>${hreflangLinks(
        page.key,
      )}<lastmod>${lastModified}</lastmod><changefreq>${page.changefreq}</changefreq><priority>${page.priority.toFixed(1)}</priority></url>`,
  ).join("");

  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${urls}</urlset>`;

  return new Response(body, {
    headers: { "content-type": "application/xml; charset=utf-8" },
  });
}
