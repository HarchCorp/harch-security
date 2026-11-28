import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

const withNextIntl = createNextIntlPlugin();

const nextConfig: NextConfig = {
  output: "standalone",
  typescript: {
    ignoreBuildErrors: true,
  },
  reactStrictMode: false,
  // Legacy-route reconciliation:
  // - /technology and /methodology legacy 301s are handled in the locale
  //   middleware (src/middleware.ts LEGACY_MAP) against the canonical
  //   /en/… tree, so they are deliberately NOT duplicated here.
  // - The authenticated application moved from /platform/* to /console/*;
  //   bookmarks are redirected (temporary, so future adjustments stay cheap).
  //   /platform itself is a PUBLIC page, so it must not appear here.
  async redirects() {
    return [
      {
        source: "/platform/missions",
        destination: "/console/missions",
        permanent: false,
      },
      {
        source: "/platform/missions/:path*",
        destination: "/console/missions/:path*",
        permanent: false,
      },
      {
        source: "/platform/agents",
        destination: "/console/agents",
        permanent: false,
      },
      {
        source: "/platform/engagements",
        destination: "/console/engagements",
        permanent: false,
      },
      {
        source: "/platform/clients",
        destination: "/console/clients",
        permanent: false,
      },
      {
        source: "/platform/audit",
        destination: "/console/audit",
        permanent: false,
      },
      {
        source: "/platform/gateway",
        destination: "/console/gateway",
        permanent: false,
      },
    ];
  },
};

export default withNextIntl(nextConfig);
