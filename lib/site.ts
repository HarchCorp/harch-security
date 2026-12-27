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

export const NAV: NavGroup[] = [
  {
    label: "Platform",
    href: "/platform",
    items: [
      { label: "The console", href: "/console", note: "The operator's workspace — runs, findings, evidence, live" },
      { label: "Overview", href: "/platform", note: "One platform, four ways in" },
      { label: "The walkthrough", href: "/demo", note: "Watch one run, end to end" },
      { label: "The run record", href: "/runs/run-041", note: "One run — the map, the log, the record" },
      { label: "The engagement desk", href: "/desk", note: "The customer's side — scope, review, export, retest" },
      { label: "Black-box pentest", href: "/platform/black-box", note: "Your live app, attacked from the outside" },
      { label: "White-box analysis", href: "/platform/white-box", note: "Your code, read like an attacker" },
      { label: "Continuous code review", href: "/platform/code-review", note: "Every merge, checked before it ships" },
      { label: "Cloud attack paths", href: "/platform/cloud", note: "The routes that reach your data" },
      { label: "Agents & integrations", href: "/platform/agents", note: "Findings land where you fix code" },
    ],
  },
  {
    label: "Solutions",
    href: "/solutions",
    items: [
      { label: "All solutions", href: "/solutions", note: "Where Harch fits" },
      { label: "Compare the ways", href: "/compare", note: "Four ways to test, one standard of proof" },
      { label: "For startups", href: "/solutions/startups", note: "Your first enterprise deal wants a pentest" },
      { label: "For security teams", href: "/solutions/security-teams", note: "An always-on red team, not a queue" },
      { label: "For engineering teams", href: "/solutions/engineering-teams", note: "Findings that arrive as code" },
      { label: "Enterprise", href: "/solutions/enterprise", note: "Nobody can draw the estate anymore" },
    ],
  },
  {
    /* Research is a page of its own — the reference's own grammar: no
       dropdown, the link IS the destination (chantier 155) */
    label: "Research",
    href: "/lab",
  },
];

/* --------------------------------------------------------------- footer -- */

export const FOOTER_TREE: { dir: string; leaves: NavLeaf[] }[] = [
  {
    dir: "PLATFORM/",
    leaves: [
      { label: "The console", href: "/console" },
      { label: "Overview", href: "/platform" },
      { label: "The engagement desk", href: "/desk" },
      { label: "The run record", href: "/runs/run-041" },
      { label: "Sample report", href: "/report" },
      { label: "Black-box pentest", href: "/platform/black-box" },
      { label: "White-box analysis", href: "/platform/white-box" },
      { label: "Continuous code review", href: "/platform/code-review" },
      { label: "Cloud attack paths", href: "/platform/cloud" },
    ],
  },
  {
    dir: "SOLUTIONS/",
    leaves: [
      { label: "All solutions", href: "/solutions" },
      { label: "Compare the ways", href: "/compare" },
      { label: "For startups", href: "/solutions/startups" },
      { label: "For security teams", href: "/solutions/security-teams" },
      { label: "For engineering teams", href: "/solutions/engineering-teams" },
      { label: "Enterprise", href: "/solutions/enterprise" },
    ],
  },
  {
    dir: "LEARN/",
    leaves: [
      { label: "The lab", href: "/lab" },
      { label: "Field guides", href: "/guides" },
      { label: "Writing", href: "/writing" },
      { label: "How it works", href: "/how-it-works" },
    ],
  },
  {
    dir: "COMPANY/",
    leaves: [
      { label: "About", href: "/about" },
      { label: "Platform status", href: "/status" },
      { label: "Security & trust", href: "/security" },
      { label: "Contact", href: "/contact" },
    ],
  },
  {
    dir: "GET STARTED/",
    leaves: [
      { label: "Request access", href: "/contact" },
      { label: "Book a walkthrough", href: "/demo" },
      { label: "Email the founder", href: `mailto:${SITE.email}` },
      { label: "GitHub", href: SITE.repo, note: "external" },
    ],
  },
];
