import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "the-severity-argued",
  kind: "writing",
  category: "NOTES FROM THE LAB / SEVERITY & RANKING",
  title: "CVSS 3.1, leg by leg: how to read a severity vector — and how to argue with it.",
  dek: "A severity score is an argument, not a verdict. The vector is that argument written in eight symbols — here is how to read it, how the arithmetic actually works, and how to contest a score you disagree with in numbers instead of adjectives.",
  date: "2026-12-28",
  readingMinutes: 11,
  keyPoints: [
    "A CVSS base score is not a measurement of danger — it is the deterministic output of eight judgment calls. The vector is those judgments, written down; disagree with any of them and the arithmetic tells you exactly what the score should have been.",
    "The formula is public arithmetic, not a black box: impact (6.42 × ISS, or the changed-scope curve), exploitability (8.22 × AV × AC × PR × UI), added and rounded up. You can compute it by hand — we do, below, and our demo desk computes it live in your browser.",
    "Challenges cut both ways. Flipping one leg of a filed vector can cut a score (8.2 → 7.1 when a 'no privilege' claim is contested) or raise it (7.4 → 9.1 when 'high complexity' reads generous). A severity nobody can contest is a severity nobody checked.",
    "The legs teams misread most: PR has two weight tables (one per scope), scope-changed impact is a different equation entirely, and the final roundup rounds toward the analyst — 8.10 becomes 8.2, never 8.1.",
    "The base score prices the vulnerability in isolation. It does not price your context: asset value, exposure, chains (a 3.1 that unlocks an 8.2), or compensating controls. The vector is the start of the prioritization conversation, not the end of it.",
  ],
  sections: [
    { type: "h2", text: "The score is a summary of an argument" },
    {
      type: "p",
      text: "Every serious pentest report carries a line like `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N — 8.2 (high)`. The 8.2 reads like a measurement. It is not. It is the output of [CVSS v3.1](https://www.first.org/cvss/v3.1/specification-document/), the Common Vulnerability Scoring System maintained by FIRST — and the system is honest about what it is: eight judgments, one formula, deterministic arithmetic from start to finish. The vector is the eight judgments written down where you can see them.",
    },
    {
      type: "p",
      text: "That is the entire point of the format, and the part most teams skip. A bare number — \"this is a 8.2\" — is an authority claim. A vector is an argument you can audit: it says *this flaw is exploitable from the network, reliably, without privileges or user interaction, without crossing scope, reading confidential data and modifying a little*. Every one of those clauses can be wrong. When one is, you don't wave your hands at the score — you flip the leg and let the arithmetic produce the number the finding deserved.",
    },
    {
      type: "p",
      text: "This piece is the reading guide we wish every recipient of our reports had: the eight legs in plain words, the formula in the open, and the contest method — with every example computed from the specification's own equations, the same ones [our severity desk](/demo#desk-argue) runs live in your browser. The findings used as examples are from Meridian, our published demonstration engagement — a fictional target, stated as such; the arithmetic is real.",
    },
    { type: "h2", text: "The eight legs, in plain words" },
    {
      type: "p",
      text: "The vector reads in a fixed order — Attack Vector, Attack Complexity, Privileges Required, User Interaction, Scope, then the CIA triad (Confidentiality, Integrity, Availability). Each leg takes the values below; each value carries a fixed weight in the formula.",
    },
    {
      type: "table",
      head: ["Leg", "Asks", "Values"],
      rows: [
        ["**AV** — attack vector", "Where must the attacker stand?", "N network · A adjacent · L local · P physical"],
        ["**AC** — attack complexity", "Does the exploit need conditions to hold?", "L low · H high"],
        ["**PR** — privileges required", "What must the attacker already hold?", "N none · L low · H high"],
        ["**UI** — user interaction", "Must a human be tricked into acting?", "N none · R required"],
        ["**S** — scope", "Does impact cross the vulnerable component's boundary?", "U unchanged · C changed"],
        ["**C** — confidentiality", "How much data is exposed?", "H high · L low · N none"],
        ["**I** — integrity", "How much data can be modified?", "H high · L low · N none"],
        ["**A** — availability", "Can the service be denied?", "H high · L low · N none"],
      ],
      caption: "The eight metrics of a CVSS v3.1 base vector, in the order they appear.",
    },
    {
      type: "p",
      text: "Two of these legs carry most of the judgment, and most of the disputes. **PR** asks what a *credential* is worth: is any registered session \"no privilege\" (PR:N), or is a session a real prerequisite that should read PR:L? Reasonable analysts differ — which is exactly why the leg is written down. **S** asks whether the impact stays inside the component or spills into another security authority — a cross-tenant read in a multi-tenant app is the classic changed-scope case, and the formula treats it with a different equation, not just a different weight.",
    },
    { type: "h2", text: "The arithmetic, in the open" },
    {
      type: "p",
      text: "The base score is computed in three moves, all published in [the specification](https://www.first.org/cvss/v3.1/specification-document/#7-1-Base-Metrics). No vendor secret, no ML — just multiplication and one careful rounding step.",
    },
    {
      type: "ol",
      items: [
        "**The impact sub-score (ISS)** — how badly the CIA legs stack: `ISS = 1 − (1 − C) × (1 − I) × (1 − A)`, each letter its weight from the table above. Three lows are worse than one low; the product makes them compound.",
        "**Impact** — if scope is unchanged: `6.42 × ISS`. If scope is changed, a different curve takes over: `7.52 × (ISS − 0.029) − 3.25 × (ISS − 0.02)^15` — the odd-looking exponent is the spec's own, bending high-ISS changed-scope findings upward.",
        "**Exploitability** — the four attacker-facing legs: `8.22 × AV × AC × PR × UI`, each again its table weight. (PR has two weight columns — one for each scope; more on that below.)",
      ],
    },
    {
      type: "p",
      text: "Then `score = roundup(impact + exploitability)` — and the roundup rounds *toward the analyst*: the smallest number with one decimal place that is ≥ the raw sum.",
    },
    {
      type: "p",
      text: "Here is the whole thing computed for a real filing — F-001 of our demonstration engagement, the tenant-scoping flaw, filed high 8.2 with the vector shown above. We walk it because every intermediate is checkable by hand:",
    },
    {
      type: "code",
      lang: "text",
      code: `F-001 · AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N

ISS          = 1 − (1−0.56)(1−0.22)(1−0)   = 0.657
impact       = 6.42 × 0.657                = 4.22
exploitability = 8.22 × 0.85 × 0.77 × 0.85 × 0.85 = 3.89
raw score    = 4.22 + 3.89                 = 8.10
base score   = roundup(8.10)               = 8.2  ✓ the filed number`,
      caption: "Every number above is the specification's own arithmetic — the same computation our severity desk runs live, and the reason the filed 8.2 is reproducible from the vector.",
    },
    {
      type: "p",
      text: "That reproducibility is a policy, not a coincidence: on our engagements, every filed severity must be recomputable from its vector by the formula. A score that cannot be reproduced from its own eight legs is an opinion wearing a decimal point.",
    },
    { type: "h2", text: "How to argue: flip one leg" },
    {
      type: "p",
      text: "The contest method is one move: find the leg whose reading you dispute, flip it, recompute. The delta between the filed score and your reading **is** the disagreement, quantified — no adjectives required. Four worked examples from the demonstration corpus:",
    },
    {
      type: "ul",
      items: [
        "**F-001, high 8.2 → 7.1.** The filing reads PR:N — \"any registered session of any tenant\" as no privilege at all. A session is still a credential; flip PR to L and 8.2 falls to 7.1. Flip the strictest reading of both contested legs (PR:L, I:N) and the floor is 6.5. The gap between 8.2 and 6.5 is the argument, now in arithmetic.",
        "**F-003, high 7.4 → 9.1.** The filing reads AC:H — the invoice identifier must be guessed. But the ids are sequential: guesswork is not complex. Flip AC to L and the score *rises* to 9.1. This is the point teams find counterintuitive and auditors find clarifying: **challenges cut both ways**, and a scoring process that can only move down is not a scoring process, it is a negotiation.",
        "**F-002, critical 9.1 → 7.5.** A public-read bucket policy exposing every tenant's exports. The judgment sits in I:H; a reviewer who reads the exposure as read-only-egress argues I:N — and 9.1 becomes 7.5. The reviewer may still be wrong! But now the disagreement is about one named leg, not about a vibe.",
        "**F-005, low 3.1 → 5.3.** The lowest-severity filing in the queue is the one whose vector reads furthest from its own reproduction steps — the repro says \"a malformed payload any visitor can craft\" while the vector says AC:H, PR:L. Flip both to the repro's own words and 3.1 becomes 5.3. The lesson generalizes: **when the prose and the vector disagree, one of them is wrong**, and the repro usually wins.",
      ],
    },
    {
      type: "callout",
      tone: "acid",
      title: "Try it in arithmetic, not in the meeting",
      text: "Our demo desk exposes every lever of every filed vector — flip a leg and the score recomputes from the spec's formula in your browser, with the delta against the filing quantified. [Argue F-001 yourself →](/demo#desk-argue)",
    },
    { type: "h2", text: "The legs people get wrong" },
    {
      type: "p",
      text: "Three traps account for most of the wrong-by-hand scores we see:",
    },
    {
      type: "ol",
      items: [
        "**PR has two weight tables.** For unchanged scope, PR:N/L/H weighs 0.85/0.62/0.27; for changed scope, 0.85/0.68/0.50. The changed-scope column is flatter because crossing a boundary already says something about privilege. If your by-hand score won't match a calculator, this is the first place to look.",
        "**Scope changes the equation, not just a weight.** Changed scope swaps the impact line entirely (the 7.52 curve with the 15th-power term) and caps the total at 10. Two findings that differ only in S can differ by more than intuition expects.",
        "**The roundup rounds up.** 8.10 is 8.2, not 8.1 — the smallest one-decimal number ≥ the raw sum. The spec defines it that way, and implementations that use a naive ceiling can misround on floating-point representations (0.31 computing as 0.31000000000000005); a correct implementation guards the epsilon.",
      ],
    },
    {
      type: "p",
      text: "And the bands, for completeness, as the spec draws them: 0.0 none · 0.1–3.9 low · 4.0–6.9 medium · 7.0–8.9 high · 9.0–10.0 critical. F-002 at 9.1 and F-001 at 8.2 sit one band apart — which is precisely why the PR leg of F-001 is worth arguing: at stake is whether it belongs in the same conversation as the critical.",
    },
    { type: "h2", text: "What the base score does not measure" },
    {
      type: "p",
      text: "The honest close. A CVSS base score prices the vulnerability in isolation — nothing about *your* environment enters the formula. It does not know that the 3.1 lives on the box that unlocks the 8.2 (chains change everything), that the exposed endpoint is your crown-jewel flow, or that a compensating control already blunts it. The spec itself splits severity into base, temporal and environmental layers for exactly this reason — and the environmental layer, where your context enters, is the one almost nobody computes.",
    },
    {
      type: "p",
      text: "So read the vector as what it is: the analyst's argument about the flaw's intrinsic shape, stated precisely enough to contest. Prioritization then has something to chew on — your asset values, your exposure, your chains. A number you can argue with is worth ten you cannot.",
    },
  ],
  sources: [
    { label: "CVSS v3.1 Specification Document — FIRST (the formula, weights, roundup)", href: "https://www.first.org/cvss/v3.1/specification-document/" },
    { label: "CVSS v3.1 User Guide — FIRST", href: "https://www.first.org/cvss/v3.1/user-guide/" },
    { label: "NVD — CVSS explained and search by vector", href: "https://nvd.nist.gov/vuln-metrics/cvss" },
  ],
};

export default article;
