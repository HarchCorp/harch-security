import type { ArticleData } from "@/lib/types";
import aiPenetrationTesting from "./ai-penetration-testing";
import continuousPentesting from "./continuous-pentesting";
import cloudAttackPaths from "./cloud-attack-paths";
import choosingAnAiPentestVendor from "./choosing-an-ai-pentest-vendor";
import theOffensiveTurn from "./the-offensive-turn";
import anatomyOfAnIdor from "./anatomy-of-an-idor";
import ssrfTheDoorToYourCloud from "./ssrf-the-door-to-your-cloud";
import dependencyConfusion from "./dependency-confusion";

export const GUIDES: ArticleData[] = [
  aiPenetrationTesting,
  continuousPentesting,
  cloudAttackPaths,
  choosingAnAiPentestVendor,
];

export const WRITING: ArticleData[] = [
  theOffensiveTurn,
  anatomyOfAnIdor,
  ssrfTheDoorToYourCloud,
  dependencyConfusion,
];

export const ALL_ARTICLES: ArticleData[] = [...GUIDES, ...WRITING];

export function getArticle(kind: "guide" | "writing", slug: string): ArticleData | undefined {
  const pool = kind === "guide" ? GUIDES : WRITING;
  return pool.find((a) => a.slug === slug);
}
