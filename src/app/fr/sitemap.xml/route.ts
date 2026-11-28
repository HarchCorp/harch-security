import { SITEMAP_PAGES, hreflangLinks, pageUrl } from "@/lib/sitemap-data";

/**
 * /fr/sitemap.xml — every published FR URL with its inline hreflang cluster
 * (identical cluster on both sides of a pair, per §1.2 reciprocity).
 */
export function GET() {
  const lastModified = new Date().toISOString();
  const urls = SITEMAP_PAGES.map(
    (page) =>
      `<url><loc>${pageUrl("fr", page.key)}</loc>${hreflangLinks(
        page.key,
      )}<lastmod>${lastModified}</lastmod><changefreq>${page.changefreq}</changefreq><priority>${page.priority.toFixed(1)}</priority></url>`,
  ).join("");

  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${urls}</urlset>`;

  return new Response(body, {
    headers: { "content-type": "application/xml; charset=utf-8" },
  });
}
