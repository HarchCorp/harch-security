/* Harch Security — site constants, navigation and shared metadata. */

export const SITE = {
  name: "Harch Security",
  domain: "harchsecurity.tech",
  url: "https://harchsecurity.tech",
  operator: "HarchCorp",
  email: "amine@harchcorp.com",
  github: "https://github.com/HarchCorp",
  repo: "https://github.com/HarchCorp/harch-security",
  tagline: "Autonomous offensive security for teams that ship.",
  description:
    "Harch Security is an AI-native offensive security company, built international from day one: autonomous agents attack your applications, APIs, code and cloud like a real adversary, chain real vulnerabilities into attack paths, and prove every finding with evidence you can replay.",
  founded: "2025",
} as const;

/* ------------------------------------------------------------------ nav -- */

export type NavLeaf = { label: string; href: string; note?: string };
export type NavGroup = { label: string; href: string; items?: NavLeaf[] };

/* The header's own grammar, carried from the reference: two triggers
   (Platform, Solutions) that open the SAME mega-menu panel, and Research —
   a page of its own, no dropdown. The panel's groups live in
   components/nav.tsx (MEGA_COLS) because they carry art + context cards
   that belong to the chrome, not to the data. */

export const NAV: NavGroup[] = [
  { label: "Platform", href: "/products" },
  { label: "Solutions", href: "/solutions" },
  { label: "Research", href: "/blog" },
];

/* --------------------------------------------------------------- footer -- */

/* The five tree columns, the reference's own set and order:
   PRODUCT/ · SOLUTIONS/ · GUIDES/ · COMPANY/ · GET STARTED/ */

export const FOOTER_TREE: { dir: string; leaves: NavLeaf[] }[] = [
  {
    dir: "PRODUCT/",
    leaves: [
      { label: "Overview", href: "/products" },
      { label: "Black-box pentest", href: "/products/black-box-pentest" },
      { label: "White-box pentest", href: "/products/white-box-pentest" },
      { label: "PR review", href: "/products/pr-review" },
      { label: "Cloud security", href: "/products/cloud-security" },
      { label: "Web app & API pentest", href: "/products/web-app-pentesting" },
      { label: "@Harch for Slack", href: "/products/agents#agents-slack" },
      { label: "MCP for agents", href: "/products/agents#agents-yours" },
      { label: "One-time pentest", href: "/products/pentest" },
    ],
  },
  {
    dir: "SOLUTIONS/",
    leaves: [
      { label: "All solutions", href: "/solutions" },
      { label: "Cloud toxic combinations", href: "/solutions/cloud" },
      { label: "Web & API pentesting", href: "/solutions/web-app" },
      { label: "SOC 2 evidence", href: "/solutions/soc-2" },
      { label: "Pentesting for startups", href: "/solutions/startups" },
    ],
  },
  {
    dir: "GUIDES/",
    leaves: [
      { label: "All field guides", href: "/resources" },
      { label: "AI penetration testing", href: "/resources/ai-penetration-testing" },
      { label: "Continuous pentesting", href: "/resources/continuous-penetration-testing" },
      { label: "Code-assisted pentest", href: "/resources/source-code-assisted-pentest" },
      { label: "Cloud attack paths", href: "/resources/cloud-attack-path-analysis" },
      { label: "Choosing an AI pentest tool", href: "/resources/choosing-an-ai-pentesting-platform" },
    ],
  },
  {
    dir: "COMPANY/",
    leaves: [
      { label: "About", href: "/about" },
      { label: "Enterprise", href: "/enterprise" },
      { label: "Partners", href: "/partner" },
      { label: "Research", href: "/blog" },
      { label: "Trust Center", href: "/security" },
    ],
  },
  {
    dir: "GET STARTED/",
    leaves: [
      { label: "Start free trial", href: "/demo", note: "pilot" },
      { label: "Book a demo", href: "/demo" },
      { label: "Sign in", href: "/demo", note: "console in pilot build" },
    ],
  },
];
