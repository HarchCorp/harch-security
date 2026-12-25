import type { MetadataRoute } from "next";
import { SITE } from "@/lib/site";

/* chantier 126 — GEO restored: answer-engine crawlers are granted BY NAME.
   v1 did this (chantier 118, 13 named crawlers); the v2 rewrite lost it.
   Named grants matter: some AI crawlers default to conservative behavior
   and only index confidently when allowed explicitly. /api/ stays closed. */

const ANSWER_ENGINE_CRAWLERS = [
  "GPTBot", // OpenAI — training corpus
  "OAI-SearchBot", // OpenAI — search
  "ChatGPT-User", // OpenAI — user-driven fetches
  "ClaudeBot", // Anthropic — training corpus
  "Claude-User", // Anthropic — user-driven fetches
  "Claude-SearchBot", // Anthropic — search
  "anthropic-ai", // Anthropic — legacy agent name
  "Google-Extended", // Google — Gemini training, independent of Googlebot
  "PerplexityBot", // Perplexity — indexing
  "Perplexity-User", // Perplexity — user-driven fetches
  "DuckAssistBot", // DuckDuckGo — DuckAssist answers
  "Amazonbot", // Amazon — Alexa corpus
  "Applebot-Extended", // Apple — Apple Intelligence
  "meta-externalagent", // Meta — AI training
  "YouBot", // You.com
];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: "*", allow: "/", disallow: ["/api/"] },
      ...ANSWER_ENGINE_CRAWLERS.map((ua) => ({ userAgent: ua, allow: "/" })),
    ],
    sitemap: `${SITE.url}/sitemap.xml`,
    host: SITE.url,
  };
}
