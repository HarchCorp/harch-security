import type { MetadataRoute } from "next";

/**
 * robots: the public site is fully crawlable; the authenticated operator
 * console, the login and the API surface are not. Sitemap registered for
 * discovery.
 */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: "*",
        allow: "/",
        disallow: ["/console", "/login", "/api"],
      },
    ],
    sitemap: "https://harchsecurity.com/sitemap.xml",
  };
}
