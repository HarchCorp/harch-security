/* Shared content types for guides and writing posts. */

export type InlineText = string; // supports **bold**, `code`, [label](href)

export type ArticleSection =
  | { type: "h2"; text: string }
  | { type: "h3"; text: string }
  | { type: "p"; text: InlineText }
  | { type: "ul"; items: InlineText[] }
  | { type: "ol"; items: InlineText[] }
  | { type: "table"; head: string[]; rows: InlineText[][]; caption?: string }
  | { type: "code"; lang?: string; code: string; caption?: string }
  | { type: "callout"; tone?: "acid" | "warn" | "ok"; title: string; text: InlineText }
  | {
      type: "steps";
      title?: string;
      steps: { title: string; text: InlineText }[];
    };

export type ArticleData = {
  slug: string;
  kind: "guide" | "writing";
  category: string; // mono kicker, e.g. "FIELD GUIDE / METHODOLOGY"
  title: string;
  dek: string; // one-sentence thesis under the title
  date: string; // ISO YYYY-MM-DD
  readingMinutes: number;
  keyPoints: string[]; // 3-6 "key points" bullets at the top
  sections: ArticleSection[];
  sources?: { label: string; href: string }[];
  faq?: { q: string; a: InlineText }[];
  related?: { href: string; label: string; note?: string }[];
};

/* Fictional demo target used consistently across all product mocks.
   Always labeled as fictional in the UI. */
export const DEMO = {
  company: "Meridian",
  host: "checkout.meridian.shop",
  api: "/api/v1/orders",
  finding: "IDOR on /api/v1/orders/:id",
  file: "src/api/orders.ts:41",
  pr: "PR #482",
  infra: "ECS task checkout-7f3b",
  infraDecl: "terraform/checkout.tf",
} as const;
