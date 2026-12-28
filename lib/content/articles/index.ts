import type { ArticleData } from "@/lib/types";
import aiPenetrationTesting from "./ai-penetration-testing";
import continuousPentesting from "./continuous-penetration-testing";
import cloudAttackPaths from "./cloud-attack-path-analysis";
import choosingAnAiPentestVendor from "./choosing-an-ai-pentesting-platform";
import sourceCodeAssistedPentest from "./source-code-assisted-pentest";
import theOffensiveTurn from "./the-offensive-turn";
import anatomyOfAnIdor from "./anatomy-of-an-idor";
import ssrfTheDoorToYourCloud from "./ssrf-the-door-to-your-cloud";
import dependencyConfusion from "./dependency-confusion";
import theSeverityArgued from "./the-severity-argued";
import blackBoxWhiteBoxGreyBox from "./black-box-white-box-grey-box";
import whatAPentestReportMustContain from "./what-a-pentest-report-must-contain";
import whatAPentestCosts from "./what-a-pentest-costs";

/* The five field guides — the reference's own set:
   AI pentesting · continuous · code-assisted · cloud paths · choosing a tool */
export const GUIDES: ArticleData[] = [
  aiPenetrationTesting,
  continuousPentesting,
  cloudAttackPaths,
  sourceCodeAssistedPentest,
  choosingAnAiPentestVendor,
];

export const WRITING: ArticleData[] = [
  theOffensiveTurn,
  anatomyOfAnIdor,
  ssrfTheDoorToYourCloud,
  dependencyConfusion,
  theSeverityArgued,
  blackBoxWhiteBoxGreyBox,
  whatAPentestReportMustContain,
  whatAPentestCosts,
];

export const ALL_ARTICLES: ArticleData[] = [...GUIDES, ...WRITING];

export function getArticle(kind: "guide" | "writing", slug: string): ArticleData | undefined {
  const pool = kind === "guide" ? GUIDES : WRITING;
  return pool.find((a) => a.slug === slug);
}
