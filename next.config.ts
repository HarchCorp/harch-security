import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  poweredByHeader: false,
  devIndicators: false,
  allowedDevOrigins: [
    "127.0.0.1",
    "localhost",
    "*.space-z.ai",
    "*.z.ai",
    "harchsecurity.tech",
    "www.harchsecurity.tech",
  ],
};

export default nextConfig;
