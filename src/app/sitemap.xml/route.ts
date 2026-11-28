import { ORIGIN } from "@/lib/sitemap-data";

/**
 * /sitemap.xml — sitemap index pointing at the two locale sitemaps
 * (docs/design/05_localization-architecture.md §1.4).
 */
export function GET() {
  const lastModified = new Date().toISOString();
  const body = `<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<sitemap><loc>${ORIGIN}/en/sitemap.xml</loc><lastmod>${lastModified}</lastmod></sitemap>
<sitemap><loc>${ORIGIN}/fr/sitemap.xml</loc><lastmod>${lastModified}</lastmod></sitemap>
</sitemapindex>`;
  return new Response(body, {
    headers: { "content-type": "application/xml; charset=utf-8" },
  });
}
