/* Verify every CVSS number the article will cite — the site's own engine. */
import { computeBase, parseVector, formatVector, METRIC_ORDER } from "../lib/cvss";
import { FINDINGS } from "../components/canon";

function score(v: Record<string, string>): number {
  return computeBase(parseVector(formatVector(v as never))!).score;
}

const vec = (s: string) => parseVector(s)!;

console.log("== the filed vectors reproduce their scores ==");
for (const f of FINDINGS) {
  const c = computeBase(vec(f.cvssVector));
  const ok = c.score.toFixed(1) === Number(f.cvss).toFixed(1);
  console.log(`${f.id}: filed ${f.cvss} · computed ${c.score.toFixed(1)} · ${ok ? "OK" : "MISMATCH"} · ${f.cvssVector}`);
}

console.log("\n== the contestations (case notes) ==");
const cases: [string, string, Partial<Record<string, string>>][] = [
  ["F-001 PR:N→L", "AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N", {}],
  ["F-001 PR:L + I:N (strictest)", "AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N", {}],
  ["F-002 I:H→N", "AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N", {}],
  ["F-003 AC:H→L", "AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N", {}],
  ["F-005 AC:H→L PR:L→N", "AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N", {}],
];
for (const [label, v] of cases) {
  console.log(`${label}: ${score(vec(v)).toFixed(1)}`);
}

console.log("\n== the intermediates for F-001 (for the article's walkthrough) ==");
const f001 = vec("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N");
const c1 = computeBase(f001);
console.log(`ISS = ${c1.iss.toFixed(3)}`);
console.log(`impact = 6.42 × ${c1.iss.toFixed(3)} = ${c1.impact.toFixed(2)}`);
console.log(`exploitability = 8.22 × 0.85 × 0.77 × 0.85 × 0.85 = ${c1.exploitability.toFixed(2)}`);
console.log(`sum = ${(c1.impact + c1.exploitability).toFixed(4)} → roundup → ${c1.score.toFixed(1)}`);

console.log("\n== glossary sanity: PR weights both scope columns ==");
console.log("PR unchanged-scope N/L/H: 0.85/0.62/0.27 ; changed: 0.85/0.68/0.5");
