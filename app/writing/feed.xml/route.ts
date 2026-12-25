import { WRITING, GUIDES } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

export const dynamic = "force-static";

function esc(s: string) {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function entry(kind: "writing" | "guide", slug: string, title: string, dek: string, date: string, category: string) {
  const base = kind === "writing" ? "/writing" : "/guides";
  return `    <item>
      <title>${esc(title)}</title>
      <link>${SITE.url}${base}/${slug}</link>
      <guid isPermaLink="true">${SITE.url}${base}/${slug}</guid>
      <pubDate>${new Date(date + "T00:00:00Z").toUTCString()}</pubDate>
      <category>${esc(category)}</category>
      <description>${esc(dek)}</description>
    </item>`;
}

export function GET() {
  const items = [...WRITING, ...GUIDES]
    .sort((a, b) => (a.date < b.date ? 1 : -1))
    .map((a) => entry(a.kind, a.slug, a.title, a.dek, a.date, a.category))
    .join("\n");

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>${esc(SITE.name)} — Writing &amp; field guides</title>
    <link>${SITE.url}/writing</link>
    <description>Essays and field guides from the team building Harch — autonomous offensive security agents.</description>
    <language>en</language>
    <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>
${items}
  </channel>
</rss>`;

  return new Response(xml, {
    headers: { "Content-Type": "application/rss+xml; charset=utf-8" },
  });
}
