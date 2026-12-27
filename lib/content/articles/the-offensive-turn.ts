import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "the-offensive-turn",
  kind: "writing",
  category: "ESSAY / THE PIVOT",
  title: "The offensive turn.",
  dek: "Why Harch is becoming an autonomous offensive security company — and why we would rather prove things than promise them.",
  date: "2026-12-22",
  readingMinutes: 6,
  keyPoints: [
    "Harch started as a cryptography-first security company; we are turning to autonomous offensive security.",
    "The lesson that forced the turn: teams do not lack dashboards — they lack evidence that survives contact with an attacker.",
    "Our standard: a finding counts only when it is reproduced end to end. No proof, no finding.",
    "We are pre-launch on purpose: a small first cohort, honest status pages, and zero invented numbers.",
    "The world is the market. Offense speaks every language.",
  ],
  sections: [
    { type: "h2", text: "Where we started" },
    {
      type: "p",
      text: "Harch began as a cryptography-first company. We scanned TLS estates, inventoried cryptographic assets, and wrote post-quantum readiness reports. It was honest work, and it taught us the industry's least flattering secret.",
    },
    {
      type: "p",
      text: "Security teams are not drowning because they lack tools. They are drowning **because the tools answer the wrong question**. Inventories, maturity scores, and counters describe your intentions. None of them answer the only question that matters when it is 2 a.m. and someone is in your systems: **how would an attacker actually get in — and what would they reach?**",
    },
    { type: "h2", text: "What we kept hearing" },
    {
      type: "p",
      text: "The same conversation, again and again, with engineering leaders and security teams: the company passes its audits, the dashboard is green, the annual pentest is filed — and nobody, including the people who signed the reports, can say what a real adversary would find next week.",
    },
    {
      type: "p",
      text: "The gap is not effort. It is **cadence and proof**. A human pentest is deep but rare. A scanner is frequent but shallow — it flags maybes that no one can reproduce. Shipping teams deploy daily; their security testing happens yearly. That asymmetry is not a process problem. It is an automation problem, and it is exactly the kind of problem autonomous agents are built for.",
    },
    { type: "h2", text: "The turn" },
    {
      type: "p",
      text: "So Harch is turning. We are building **autonomous offensive security agents**: software that attacks your applications, APIs, code and cloud environments the way a real attacker does — walking live flows, chaining what it finds into attack paths, proving every finding with replayable evidence, and pointing at the exact line that opened the door.",
    },
    {
      type: "p",
      text: "The ambition is simple to state and brutal to execute: the best defense is a real attack, run on your side, on your schedule, with the evidence attached. Offense is not a service we sell alongside defense. Offense is the product, because offense is the only test that cannot be fooled.",
    },
    {
      type: "callout",
      tone: "acid",
      title: "Where we honestly stand",
      text: "The attack engine and the proof format are in active development. The first pilot cohort opens in early 2027. We describe the platform we are building — and the standard it will be held to — on the [platform status page](/security). We will not claim a capability exists before it does.",
    },
    { type: "h2", text: "Why honesty is the strategy" },
    {
      type: "p",
      text: "The security market has a credibility problem: benchmarks nobody can audit, logos that never used the product, and the word 'autonomous' doing work that a cron job could do. We are a young company entering the most trust-sensitive market there is, and our only asset is our credibility.",
    },
    {
      type: "p",
      text: "So we set the standard we intend to be judged by, in public: **a finding counts only when it is reproduced end to end** — the requests, the impact, the origin, the fix, and the retest that closes it. What does not reproduce is dropped, not reported. We wrote a [guide for evaluating AI pentesting vendors](/resources/choosing-an-ai-pentesting-platform) whose explicit purpose is to be used against us.",
    },
    { type: "h2", text: "The world, not one market" },
    {
      type: "p",
      text: "Harch is built by [HarchCorp](https://github.com/HarchCorp). We did not start this company to be a regional option. An attacker in any market exploits the same IDOR, the same SSRF, the same over-permissive role — offense is universal, and so is the standard of proof. From day one, Harch is a global company: English-first, remote-native, and built to compete with the best teams in the world, wherever they are.",
    },
    { type: "h2", text: "What happens next" },
    {
      type: "p",
      text: "The pilot cohort — small on purpose, so that every deployment gets founder-level attention — opens in early 2027. Until then, we will publish what we are building and what we are learning: [field guides](/resources) on the methods we are encoding, and [notes from the lab](/blog) on the vulnerability classes our agents are taught to reason about.",
    },
    {
      type: "p",
      text: "If you are building something worth protecting and want an adversary's opinion before an adversary offers it, [write to me](/demo). I read everything.",
    },
    {
      type: "p",
      text: "— Amine Harchelkorane, founder",
    },
  ],
  faq: [],
  related: [
    { href: "/about", label: "About Harch", note: "The company behind the turn" },
    { href: "/security", label: "Platform status", note: "What exists, what's next — honestly" },
    {
      href: "/resources/choosing-an-ai-pentesting-platform",
      label: "How to evaluate an AI pentesting vendor",
      note: "Written to be used against us",
    },
  ],
};

export default article;
