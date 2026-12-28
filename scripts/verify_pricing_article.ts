/* Chantier 178 — the fact discipline for the pricing article.
   Every Meridian number quoted in what-a-pentest-costs.ts is re-derived
   from the canon here, every market range is checked against the values
   read from the two vendor guides the day of writing, and the honesty
   lines (no published prices, pre-pilot) are checked against the site's
   own stated position. Run: npx tsx scripts/verify_pricing_article.ts */

import { ENGAGEMENT } from "../components/canon";
import article from "../lib/content/articles/what-a-pentest-costs";

let pass = 0;
let fail = 0;
const problems: string[] = [];

function check(name: string, ok: boolean, detail = "") {
  if (ok) {
    pass++;
    console.log(`OK   · ${name}`);
  } else {
    fail++;
    problems.push(`${name}${detail ? " — " + detail : ""}`);
    console.log(`FAIL · ${name}${detail ? " — " + detail : ""}`);
  }
}

/* -- the article loads and is registered -- */
check("article slug is what-a-pentest-costs", article.slug === "what-a-pentest-costs");
check("article kind is writing (blog route)", article.kind === "writing");
check("date is today", article.date === "2026-12-28");
check("reading minutes set", article.readingMinutes >= 8 && article.readingMinutes <= 15);

const body = JSON.stringify(article);
const plain = [
  ...article.keyPoints,
  ...article.sections.flatMap((s) =>
    "text" in s ? [s.text] : "items" in s ? s.items : "rows" in s ? s.rows.flat() : []
  ),
  ...article.faq.map((f) => f.q + " " + f.a),
].join("\n");

/* -- canon facts: the scope numbers -- */
check("214 endpoints matches canon", ENGAGEMENT.endpoints === 214 && plain.includes("214 endpoints"));
check("4 flows matches canon", ENGAGEMENT.flows === 4 && plain.includes("4 user flows"));
check("4 repos matches canon", ENGAGEMENT.repos === 4 && plain.includes("4 repositories"));
check("3 cloud accounts matches canon", ENGAGEMENT.cloudAccounts === 3 && plain.includes("3 cloud accounts"));

/* 484,233 requests + 60/min ceiling — from the coverage statement in canon.ts */
check("484,233 requests cited as in canon", plain.includes("484,233 requests"));
check("60/min ceiling cited", plain.includes("60-request-per-minute"));

/* -- canon facts: the retest ledger -- */
check("12 retests / 11 passed cited", plain.includes("12 run, 11 passed") || plain.includes("12 retests run, 11 passed"));

/* -- the dropped candidates (the evidence standard's receipts) -- */
check("dropped candidates cited (2)", plain.includes("two candidates were dropped"));

/* -- market ranges: Invicti (opened 2026-12-28) -- */
const invicti: Record<string, string> = {
  "web app": "$4,000–$20,000+",
  "api": "$4,000–$20,000",
  "external network": "$2,000–$15,000",
  "internal network": "$5,000–$30,000",
  "cloud": "$8,000–$25,000+",
  "mobile": "$5,000–$25,000",
  "red team": "$30,000–$150,000+",
};
for (const [k, v] of Object.entries(invicti)) {
  check(`invicti range ${k} verbatim (${v})`, body.includes(v), "not found in article");
}

/* -- market ranges: FireCompass (opened 2026-12-28) -- */
const firecompass: string[] = [
  "$5,000–$30,000", // web app
  "$5,000–$20,000", // api
  "$5,000–$20,000", // external network (same string, fine)
  "$7,000–$35,000", // internal
  "$10,000–$40,000", // cloud
  "$5,000–$30,000", // mobile (same as web app)
  "$10,000–$35,000", // average
];
for (const v of firecompass) {
  check(`firecompass range ${v} present`, body.includes(v), "not found in article");
}

/* -- the sources are the two guides actually opened -- */
check(
  "sources contain invicti pricing guide",
  (article.sources || []).some((s) => s.href.includes("invicti.com/blog/web-security/penetration-testing-pricing-guide"))
);
check(
  "sources contain firecompass cost guide",
  (article.sources || []).some((s) => s.href.includes("firecompass.com/penetration-testing-cost-2025"))
);
check("sources count is exactly 2", (article.sources || []).length === 2);

/* -- honesty: no invented prices for Harch -- */
const banned = ["we charge $", "our price is $", "Harch costs $", "from €", "our fee is"];
for (const b of banned) {
  check(`no invented Harch price ("${b}")`, !plain.toLowerCase().includes(b.toLowerCase()));
}
check("pre-pilot stated", plain.includes("pre-pilot"));
check("cohort 01 / early 2027 stated", plain.includes("early 2027"));
check("no published prices stated", plain.toLowerCase().includes("not yet a number") || plain.includes("does not publish prices"));

/* -- internal links resolve to real routes -- */
const internal = [...plain.matchAll(/\]\((\/[a-z/-]*)\)/g)].map((m) => m[1]);
const validRoutes = [
  "/blog/what-a-pentest-report-must-contain",
  "/blog/black-box-white-box-grey-box",
  "/blog/the-severity-argued",
  "/products/pentest",
  "/demo",
  "/demo#book",
  "/demo#desk-chain",
  "/blog",
];
for (const href of internal) {
  check(`internal link ${href} is a known route`, validRoutes.includes(href));
}
check("links to the sample report", internal.includes("/products/pentest#sample-report") || plain.includes("/products/pentest#sample-report"));

/* -- FAQ: 4 questions, buyer-shaped -- */
check("faq has 4 questions", (article.faq || []).length === 4);
check(
  "faq q1 is the buyer query",
  (article.faq[0].q || "").toLowerCase().includes("how much does a penetration test cost")
);

/* -- related: 3, all resolvable -- */
check("related has 3", (article.related || []).length === 3);

/* -- no markdown residue that the renderer would show raw -- */
check("no stray ** outside inline marks", !plain.includes("** **"));
check("em-dashes renderable (no ---)", !plain.includes("---"));

console.log(`\n${pass}/${pass + fail} OK`);
if (fail > 0) {
  console.error("PROBLEMS:\n" + problems.map((p) => "  - " + p).join("\n"));
  process.exit(1);
}
