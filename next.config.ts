import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

const withNextIntl = createNextIntlPlugin();

const nextConfig: NextConfig = {
  output: "standalone",
  typescript: {
    ignoreBuildErrors: true,
  },
  reactStrictMode: false,
  // Legacy-route reconciliation (docs/research/03 §4.4):
  // - /technology and /methodology are superseded by the new IA (301).
  // - The authenticated application moved from /platform/* to /console/*;
  //   bookmarks are redirected (temporary, so future adjustments stay cheap).
  //   /platform itself is now a PUBLIC page, so it must not appear here.
  async redirects() {
    return [
      { source: "/technology", destination: "/platform", permanent: true },
      {
        source: "/methodology",
        destination: "/capabilities/methodology",
        permanent: true,
      },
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
