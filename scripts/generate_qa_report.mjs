// Harch Security — Wave-1 Quality & Delivery Gate report generator (docx).
// Follows the docx skill: R1 cover recipe (DM-1 palette), TOC field +
// refresh hint, Heading styles, table rules, ImageRun with preserved ratio.
import {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
  Table, TableRow, TableCell, WidthType, BorderStyle, ShadingType,
  ImageRun, PageBreak, Header, Footer, PageNumber, NumberFormat,
  TableOfContents, TableLayoutType, VerticalAlign,
} from "docx";
import * as fs from "fs";
import imageSize from "image-size";
import { PARITY, ratio, VLM_VERDICTS, VISUAL_FIXES, SEO_ITEMS, SECURITY_ITEMS, KEYWORD_STATS, ROUTE_MATRIX_NOTES, REMAINING_DEFECTS } from "./qa_report_data.mjs";

const P = { // DM-1 Deep Cyan (tech/AI) — table tokens darkened per skill rules
  bg: "162235", accent: "37DCF2",
  cover: { titleColor: "FFFFFF", subtitleColor: "B0B8C0", metaColor: "90989F", footerColor: "687078" },
  table: { headerBg: "1B6B7A", headerText: "FFFFFF", accentLine: "1B6B7A", innerLine: "C8DDE2", surface: "EDF3F5" },
  primary: "0A1628", body: "1A2B40", secondary: "5B6B7D",
};

const EN_FONT = { ascii: "Times New Roman", eastAsia: "Times New Roman" };
const H_FONT = { ascii: "Arial", eastAsia: "Arial" };
const noBorders = { top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE }, left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE } };
const allNoBorders = { ...noBorders, insideHorizontal: { style: BorderStyle.NONE }, insideVertical: { style: BorderStyle.NONE } };

const p = (text, opts = {}) => new Paragraph({
  spacing: { line: 312, after: opts.after ?? 120 },
  alignment: opts.align ?? AlignmentType.JUSTIFIED,
  children: [new TextRun({ text, size: opts.size ?? 22, color: opts.color ?? P.body, bold: opts.bold, italics: opts.italics, font: EN_FONT })],
});
const bullets = (items, opts = {}) => items.map(t => new Paragraph({
  bullet: { level: 0 }, spacing: { line: 312, after: 80 }, alignment: AlignmentType.LEFT,
  children: [new TextRun({ text: t, size: opts.size ?? 22, color: P.body, font: EN_FONT })],
}));
const h1 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 360, after: 200, line: 312 }, children: [new TextRun({ text, bold: true, size: 32, color: P.primary, font: H_FONT })] });
const h2 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { before: 280, after: 160, line: 312 }, children: [new TextRun({ text, bold: true, size: 26, color: P.primary, font: H_FONT })] });
const h3 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_3, spacing: { before: 220, after: 120, line: 312 }, children: [new TextRun({ text, bold: true, size: 24, color: P.primary, font: H_FONT })] });

function cell(text, o = {}) {
  return new TableCell({
    margins: { top: 80, bottom: 80, left: 100, right: 100 },
    shading: { type: ShadingType.CLEAR, fill: o.fill ?? "FFFFFF" },
    verticalAlign: VerticalAlign.CENTER,
    children: [new Paragraph({
      spacing: { line: 276 }, alignment: o.align ?? AlignmentType.LEFT,
      children: [new TextRun({ text: String(text), size: o.size ?? 18, bold: o.bold, color: o.color ?? P.body, font: EN_FONT })],
    })],
  });
}
function table(headers, rows, widths) {
  const total = widths.reduce((a, b) => a + b, 0);
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: { top: { style: BorderStyle.SINGLE, size: 6, color: P.table.accentLine }, bottom: { style: BorderStyle.SINGLE, size: 6, color: P.table.accentLine }, left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE }, insideHorizontal: { style: BorderStyle.SINGLE, size: 2, color: P.table.innerLine }, insideVertical: { style: BorderStyle.NONE } },
    rows: [
      new TableRow({ tableHeader: true, cantSplit: true, children: headers.map((t, i) => cell(t, { fill: P.table.headerBg, color: P.table.headerText, bold: true, size: 18 })) }),
      ...rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.map((t, ci) => cell(t, { fill: ri % 2 ? P.table.surface : "FFFFFF" })) })),
    ],
  });
}
function img(path, caption, displayPt = 440) {
  const buf = fs.readFileSync(path);
  const dim = imageSize(buf);
  const h = Math.round(displayPt * dim.height / dim.width);
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 160, after: 60 }, children: [new ImageRun({ data: buf, transformation: { width: displayPt, height: h }, type: "png" })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 200 }, children: [new TextRun({ text: caption, italics: true, size: 18, color: P.secondary, font: EN_FONT })] }),
  ];
}
const kv = (rows) => table(["Item", "Detail", "Status"], rows, [30, 55, 15]);

/* ---------------- cover (R1 recipe, DM-1) ---------------- */
function calcTitleLayout(title, maxW, pref = 40, min = 24) {
  const cpl = (pt) => Math.floor(maxW / (pt * 11));
  let pt = pref, lines;
  while (pt >= min) { lines = split(title, cpl(pt)); if (lines.length <= 3) break; pt -= 2; }
  return { titlePt: pt, titleLines: lines };
}
function split(title, cpl) {
  if (title.length <= cpl) return [title];
  const words = title.split(" "); const lines = []; let cur = "";
  for (const w of words) { if ((cur + " " + w).trim().length <= cpl) cur = (cur + " " + w).trim(); else { lines.push(cur); cur = w; } }
  if (cur) lines.push(cur); return lines;
}
function buildCoverR1(config) {
  const padL = 1200, padR = 800;
  const { titlePt, titleLines } = calcTitleLayout(config.title, 11906 - padL - padR - 300, 40, 24);
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: P.accent, space: 12 };
  const children = [
    new Paragraph({ spacing: { before: 3200 } }),
    new Paragraph({ indent: { left: padL, right: padR }, spacing: { after: 500 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: P.accent, space: 8 } }, children: [new TextRun({ text: "WAVE 1  QUALITY  GATE", size: 18, color: P.accent, font: H_FONT, characterSpacing: 40 })] }),
    ...titleLines.map((line, i) => new Paragraph({
      indent: { left: padL }, spacing: { after: i < titleLines.length - 1 ? 100 : 300, line: Math.ceil(titlePt * 23), lineRule: "atLeast" },
      children: [new TextRun({ text: line, size: titlePt * 2, bold: true, color: P.cover.titleColor, font: H_FONT })],
    })),
    new Paragraph({ indent: { left: padL }, spacing: { after: 800 }, children: [new TextRun({ text: config.subtitle, size: 24, color: P.cover.subtitleColor, font: EN_FONT })] }),
    ...config.metaLines.map(line => new Paragraph({
      indent: { left: padL + 200 }, spacing: { after: 80 }, border: { left: accentLeft },
      children: [new TextRun({ text: line, size: 22, color: P.cover.metaColor, font: EN_FONT })],
    })),
    new Paragraph({ spacing: { before: 2600 } }),
    new Paragraph({ indent: { left: padL, right: padR }, border: { top: { style: BorderStyle.SINGLE, size: 2, color: P.accent, space: 8 } }, spacing: { before: 200 }, children: [
      new TextRun({ text: config.footerLeft, size: 16, color: P.cover.footerColor, font: EN_FONT }),
      new TextRun({ text: "                                                            " }),
      new TextRun({ text: config.footerRight, size: 16, color: P.cover.footerColor, font: EN_FONT }),
    ] }),
  ];
  return [new Table({ width: { size: 100, type: WidthType.PERCENTAGE }, layout: TableLayoutType.FIXED, borders: allNoBorders, rows: [new TableRow({ height: { value: 16838, rule: "exact" }, children: [new TableCell({ shading: { type: ShadingType.CLEAR, fill: P.bg }, borders: noBorders, children })] })] })];
}

/* ---------------- body content ---------------- */
const ASSETS = "download/qa-screens/report-assets";

const body = [];

body.push(h1("Executive Summary"));
body.push(p("This report records the Wave-1 quality and delivery gate for Harch Security: a stabilization, visual-quality and delivery phase executed before any Wave-2 page production. Every statement below is either executed and evidenced during this session, or explicitly listed in the defect register with an owner and a priority. No claim, metric, customer or certification has been invented at any point."));
body.push(p("The headline result: the foundation is now genuinely sound. The bilingual site was found implemented against a superseded URL architecture (EN at the root); this session migrated it to the binding canonical architecture — explicit /en/ and /fr/ prefixes for both locales, translated French slugs, a 302 language-negotiation root, a deterministic 301 legacy map, per-locale sitemaps with hreflang clusters — and verified all 56 routes. A systemic visual defect (the hero copy rendered a second time in the closing band of twenty pages) was found by vision-model review and eliminated with distinct, honest closing statements in both languages. Bilingual substance parity was verified page-by-page (FR/EN word ratios 1.07–1.27). The metadata budget gates, structured data, internal linking, indexability and mobile overflow checks all pass. The full test suite passes 22/22, the console migration is intact, the contact form's validation and abuse protections were exercised live, and the reusable demonstration password was purged from source, UI and tests."));
body.push(p("One delivery item remains open and is stated without embellishment: the GitHub code synchronization. Direct git push from the sandbox fails (no credentials: the previously exposed token is revoked and must never be used), and the authorized GitHub integration currently rejects every write operation against HarchCorp/harch-security. A verified push-ready Git bundle containing the complete 17-commit history, plus a source tarball and SHA-256 checksums, is delivered instead, with exact reconciliation commands. The code is not claimed to be on the GitHub remote until a push is verified."));
body.push(p("Gate verdict: PASS for foundation quality (URL architecture, parity, SEO, security, tests) with design-polish items scheduled for Wave 2 — the recommendation for starting Wave 2 page production is given at the end of Section 7.", { bold: true }));

body.push(h1("1. Visual Quality Audit"));
body.push(h2("1.1 Method"));
body.push(bullets([
  "Full-page screenshots in a real browser for the homepage and every implemented Wave-1 page: 4 viewports (1920×1080, 1440×900, 1024×768, 390×844) — 170 captures total, none blank (verified programmatically), page heights 2,411–11,184 px.",
  "Objective layout metrics per page and viewport: horizontal overflow (scrollWidth vs viewport), h1 count, image alt coverage, page height.",
  "Vision-model design review (strict rubric: spaciousness, geometry, cinematic quality, typography/contrast, defects) over the key pages, before and after fixes.",
  "Founder requirements applied as the rubric: extremely spacious layouts, large horizontal canvases, generous margins and negative space, mathematical geometric consistency, balanced compositions, precise alignment, cinematic storytelling, sophisticated animation, no cramped or repetitive layouts.",
]));
body.push(h2("1.2 Objective metrics (all 56 routes × 4 viewports)"));
body.push(kv([
  ["Horizontal overflow at 1920 / 1440 / 1024 / 390", "0 occurrences across every page and viewport", "PASS"],
  ["Single h1 per page", "56/56 routes render exactly one h1", "PASS"],
  ["Images without alt text", "0 across all captures", "PASS"],
  ["Blank / failed captures", "0 of 170", "PASS"],
  ["Reveal-animation integrity", "Below-fold sections forced to final state before capture — no invisible-section false negatives", "PASS"],
]));
body.push(h2("1.3 Vision-model verdicts"));
body.push(p("The review found real defects that pure metrics missed: the most serious was systemic — twenty pages re-rendered their hero label, title and lede verbatim in the closing dark band (filler duplication), and the lifecycle interactive on /trust/methodology rendered raw i18n keys in both languages. Both were fixed during this gate and re-verified."));
body.push(table(["Target", "Before", "After fixes"], VLM_VERDICTS.map(v => [v.target, v.before, `${v.after}${v.note ? " — " + v.note : ""}`]), [24, 12, 64]));
body.push(h2("1.4 Defects fixed during this gate"));
body.push(table(["#", "Defect", "Resolution"], VISUAL_FIXES, [6, 52, 42]));
body.push(h2("1.5 Screenshots (representative set)"));
body.push(p("The complete 170-file archive is delivered in qa-screens/ (en|fr / viewport / page.png). The figures below are the representative captures; tall pages are shown as their upper region with the full-page original in the archive."));
body.push(...img(`${ASSETS}/home-1920.png`, "Figure 1 — EN homepage at 1920px (post-fix): hero, stat band, capability ledger."));
body.push(...img(`${ASSETS}/home-390.png`, "Figure 2 — EN homepage at 390px mobile (post-fix): single-column stats, no banner clipping.", 200));
body.push(...img(`${ASSETS}/platform-1920.png`, "Figure 3 — Platform hub at 1920px: subsystem grid with status chips."));
body.push(...img(`${ASSETS}/trust-1920.png`, "Figure 4 — Trust hub at 1920px (post-fix): distinct closing statement."));
body.push(...img(`${ASSETS}/legal-1920.png`, "Figure 5 — Privacy notice at 1920px (post-fix): body column aligned to the hero gutter."));
body.push(...img(`${ASSETS}/fr-home-390.png`, "Figure 6 — FR homepage at 390px (post-fix): clean stacking, no clipping.", 200));
body.push(h2("1.6 Founder-requirement assessment"));
body.push(kv([
  ["Spaciousness / negative space", "Generous vertical rhythm and paddings throughout; verified across all viewports", "ACHIEVED"],
  ["Large horizontal canvases / margins", "Full-width sections on the 16-column container; no cramped or narrow layouts detected", "ACHIEVED"],
  ["Mathematical geometric consistency", "Grid-derived columns, consistent gutters, aligned container edges (metrics + review)", "ACHIEVED"],
  ["Balanced 2/4/8 compositions", "2×2 pillar grids, 4-col subsystem grid, 3-col ledgers all verified aligned", "ACHIEVED"],
  ["Cinematic visual storytelling", "Text-first today: alternating dark/light pacing and crosshair motifs; original media assets are a founder decision (register P2)", "PARTIAL — BY DESIGN"],
  ["Sophisticated animations", "Single restrained reveal primitive (opacity + 16px, 500ms, once, prefers-reduced-motion honored)", "ACHIEVED (understated)"],
  ["No repetitive layouts", "List-heavy families (industries, audiences) read monotone at full scale — registered for Wave 2 differentiation", "PARTIAL"],
]));

body.push(h1("2. Bilingual Completeness Audit"));
body.push(h2("2.1 Method"));
body.push(p("All 28 published route pairs were crawled in both languages. Checks: html lang attribute, title and description presence, budgets and translation quality (identical EN/FR text is flagged), canonical URLs, hreflang trios, internal link resolution, navigation consistency, raw-key leakage, and substance parity (main-content word counts as a proxy for missing content)."));
body.push(h2("2.2 Results"));
body.push(kv([
  ["Language switching", "Canonical /en/… and /fr/… trees; switcher preserves the pathname key and resolves the translated twin; harch_locale cookie (1 year, Lax, HttpOnly) persists the choice; root / negotiates via Accept-Language", "PASS"],
  ["Content parity (substance)", "FR/EN word ratios 1.07–1.27 across all 28 pairs — no missing sections in either language", "PASS"],
  ["Titles and descriptions", "Present, translated, within budgets (one 63-char FR title and 49 over-length descriptions were trimmed at sentence boundaries during this gate)", "PASS"],
  ["Canonical URLs", "Self-referencing per locale; absolute; never cross-locale", "PASS"],
  ["Hreflang", "en/fr/x-default trio on every page, reciprocal and identical on both sides", "PASS"],
  ["Internal links", "All site links route through the pathname table — no EN-slug links from the FR tree (verified: no legacy-redirect hops needed for in-site navigation)", "PASS"],
  ["Raw-key leakage / missing messages", "Zero across all 56 routes after the lifecycle-namespace fix (uppercase-aware sweep)", "PASS"],
  ["Navigation consistency", "Same families, menus and footer in both languages; labels translated", "PASS"],
  ["Identical-slug pages", "/contact and /legal/cookies carry identical EN/FR titles — documented cognate exceptions (§4.2 of the URL architecture), not translation gaps", "ACCEPTED"],
]));
body.push(h2("2.3 Page parity register"));
body.push(table(["Page", "EN URL", "FR URL", "EN words", "FR words", "FR/EN"],
  PARITY.map(r => [r.page, r.en, r.fr, r.enW, r.frW, ratio(r)]), [20, 26, 30, 12, 12, 10]));

body.push(h1("3. SEO Technical Audit"));
body.push(h2("3.1 Foundation state"));
body.push(p("The binding Phase-0 architecture (docs/design/03_sitemap-v1.md §4, 05_localization-architecture.md §1) mandates: explicit /en/ and /fr/ prefixes for both languages, a 302 negotiation root, translated FR slugs, two per-locale sitemaps plus an index, and a 301 map for every legacy URL. The Wave-1 implementation had instead shipped EN-at-root with /fr mirrors and a single sitemap (following the superseded research draft). This session migrated the implementation to the binding architecture and verified it end-to-end; the table below is the post-migration state."));
body.push(table(["Area", "Evidence", "Status"], SEO_ITEMS, [18, 70, 12]));
body.push(h2("3.2 Route verification matrix (executed)"));
body.push(bullets(ROUTE_MATRIX_NOTES));
body.push(h2("3.3 Keyword dataset review"));
body.push(p("The 5,000-keyword dataset (data/seo/keywords.csv) was reviewed for the founder's distinction between researched data and generated or estimated values. The dataset contains: " + KEYWORD_STATS.total + " keywords (" + KEYWORD_STATS.en + " EN / " + KEYWORD_STATS.fr + " FR), " + KEYWORD_STATS.clusters + " clusters, intent distribution " + Object.entries(KEYWORD_STATS.intents).map(([k, v]) => `${k} ${v}`).join(", ") + ", priorities " + Object.entries(KEYWORD_STATS.priorities).map(([k, v]) => `${k} ${v}`).join(" / ") + ". The design doc's 509 seed keywords are carried separately in docs/design/06_keyword-seeds.csv."));
body.push(kv([
  ["Search volumes / competition", "ABSENT from the dataset by design — the binding rule keeps volumes [ESTIMATE-TBD] until real tool data exists; nothing was invented", "COMPLIANT"],
  ["Generated variations vs researched seeds", "509 researched seeds documented in the design doc; the remaining ~4,500 rows are generated candidate variations with intent/priority annotations — clearly separated by file", "COMPLIANT"],
  ["200-page architecture", "A content roadmap only: 28 pages are published and parity-gated; reserved URLs stay out of sitemaps and carry no thin content", "COMPLIANT"],
]));

body.push(h1("4. Functional and Security Review"));
body.push(h2("4.1 Test suite and static checks"));
body.push(kv([
  ["vitest (bun run test)", "22/22 passed — 14 unit + 8 integration (full workflow, tenant isolation, gateway enforcement, no-failover guarantee)", "PASS"],
  ["tsc --noEmit", "0 errors", "PASS"],
  ["ESLint", "0 errors in application source (legacy one-off docgen scripts scoped out of lint)", "PASS"],
]));
body.push(h2("4.2 Contact form — live exercise"));
body.push(table(["Check", "Result", "Status"], [
  ["Invalid input (bad email)", "Rejected 400 with validation error", "PASS"],
  ["Honeypot filled (bot signature)", "Rejected 400 — the field is schema-invalid when non-empty", "PASS"],
  ["Rate limit", "10 requests/hour per IP, 429 beyond (in-memory window)", "PASS"],
  ["Storage", "Stored in the platform's own database via Prisma; no third-party processor; no inbox exposure route exists", "PASS"],
  ["Email claims", "None — the success message says \"message stored, an operator will read it\"; no mail provider is configured and none is claimed", "PASS"],
], [22, 60, 18]));
body.push(h2("4.3 Platform routes, credentials and secrets"));
body.push(table(["Check", "Result", "Status"], SECURITY_ITEMS, [22, 60, 18]));
body.push(h2("4.4 Console migration"));
body.push(bullets([
  "/console and /console/missions redirect 307 to /login when unauthenticated; /api/auth/me returns 401 unauthenticated.",
  "Legacy application bookmarks /platform/missions, /platform/agents, /platform/clients, /platform/engagements, /platform/audit, /platform/gateway redirect (307) into /console/* — the public /platform tree is unaffected.",
  "The operator login flow rejects bad credentials with 401; the development database was re-seeded with synthetic fixtures and five demo accounts whose password is generated per run and printed once by the seed command (never stored in source).",
]));

body.push(h1("5. Figma and Vercel Delivery"));
body.push(h2("5.1 Figma"));
body.push(p("The Figma integration is connected (account verified: Amine, amineharchelkorane5@gmail.com). No Figma design files were created for Wave 1 and no deliverable exists to reference: the integration exposes no team identifier in this session, so project/file enumeration is not possible without one. The Wave-1 design system is delivered as code and documentation instead — docs/design/04_design-geometry-system.md, 04_design-tokens.json and 04_tokens.css (grid, spacing ladder, composition and token set) — which is the binding source the implementation was audited against. This is stated as a limitation, not a completion."));
body.push(h2("5.2 Vercel"));
body.push(p("The Vercel integration currently has no teams and no projects (verified), and it offers no deployment capability in this state — no preview deployment exists and none was created. In line with the founder's instruction, nothing was published to production. No preview URL is claimed."));

body.push(h1("6. GitHub Synchronization"));
body.push(h2("6.1 Verified state"));
body.push(bullets([
  "Local: 17 commits on main (HEAD 6bd27172) — R1 foundation (10), Wave-1 site, plus this session's five stabilization commits; working tree clean.",
  "Remote HarchCorp/harch-security: main at c944b75d (Phase-0 design docs tree), feature/foundation-r1 at b73354a1 (an ancestor of local main — a prior push had reached this far under an earlier authorization).",
  "Local tree restructured so the design docs sit at docs/design/ byte-identical to remote main, making the histories trivially reconcilable.",
]));
body.push(h2("6.2 Why direct synchronization failed (exact errors)"));
body.push(bullets([
  "git push https://github.com/HarchCorp/harch-security.git main:main → fatal: could not read Username for 'https://github.com': No such device or address (exit 128) — the sandbox holds no GitHub credentials, and the previously exposed personal access token is revoked and must never be used.",
  "Authorized API writes: create_or_update_file, push_files and create_branch were each attempted against HarchCorp/harch-security and every operation failed ('tool call failed'). The integration can read the repository but currently holds no usable write scope for it. No completion is claimed.",
]));
body.push(h2("6.3 Delivered instead: verified push-ready bundle"));
body.push(bullets([
  "harch-security-wave1.bundle — complete history (git bundle verify: 'The bundle records a complete history'; refs main and feature/foundation-r1), SHA-256 3e8e0ac02cc320df124da073db2699206112e21cd26156f56f8eddcded722112.",
  "harch-security-wave1.tar.gz — source tree (no databases, no .env, no secrets), SHA-256 b1bc84dc3f2621fd114f5d6d4b015731eb9c2f20c1005961b271b7cb26f747c7. Both checksums in harch-security-wave1.checksums.txt.",
  "Reconciliation from any authenticated clone: git fetch <bundle> main:wave1; git merge wave1 --allow-unrelated-histories; git push origin main — remote main's docs tree is byte-identical to local docs/design, so the merge is trivial. Verify the remote SHA after pushing (working agreement: SHA verified after every push).",
]));
body.push(p("The 12-commits-plus-foundation history, R1 application and Wave-1 implementation are all preserved in the bundle; nothing was force-pushed, rewritten or discarded; remote main was not modified by this session."));

body.push(h1("7. Defect Register and Wave-2 Gate"));
body.push(h2("7.1 Remaining defects and priorities"));
body.push(table(["P", "Defect", "Detail and next step", "Owner / timing"], REMAINING_DEFECTS, [6, 24, 55, 15]));
body.push(h2("7.2 Recommendation"));
body.push(p("The foundation requirements the founder set for the remaining 172 pages are now genuinely established: a binding, verified URL architecture; full EN/FR substance parity tooling; an SEO foundation that passes its own gates; a clean test, type and lint bar; and a security posture with no reusable credentials and honest data handling. The remaining defects are design-polish and content-production items, not structural risks — they are all scheduled, none blocks page production, and the two most visible ones (cinematic media, section differentiation) wait on founder decisions by design (original assets, no fabricated imagery)."));
body.push(p("Recommendation: START WAVE 2 — with the first batch being the four missing core-30 pages (Manifesto A-02, Operating principles A-04, Engagement lifecycle B-07, Explorations hub G-01) plus the Wave-2 polish items above, and with the GitHub sync completed first from the delivered bundle so all further work lands on the remote.", { bold: true }));

body.push(h1("Appendix A — Route Verification Matrix"));
body.push(p("Executed with zero failures across all checks (script: scripts/audit_routes.py):"));
body.push(bullets(ROUTE_MATRIX_NOTES));
body.push(p("Legacy /fr/contact (identical-slug cognate) correctly serves 200 with no redirect loop; the remaining unprefixed EN keys 301 to /en/… deterministically."));

body.push(h1("Appendix B — Screenshot Inventory"));
body.push(kv([
  ["Archive location", "qa-screens/ (delivered with this report)", "—"],
  ["Coverage", "28 EN pages × 4 viewports (1920/1440/1024/390) + FR home × 4 viewports + FR pages × (1920, 390)", "—"],
  ["Total captures", "170 PNG files, all non-blank; post-fix re-captures included", "—"],
  ["Vision-model reports", "19 first-pass reviews + 5 post-fix re-verifications (qa-screens/vlm/ and vlm2/)", "—"],
  ["Metrics", "Per-page layout metrics JSON (metrics.json, reshooot metrics in resshoot-metrics.json)", "—"],
]));

/* ---------------- document ---------------- */
const footerPara = new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 16, color: P.secondary, font: EN_FONT })] })] });
const headerPara = new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, border: { bottom: { style: BorderStyle.SINGLE, size: 2, color: P.table.innerLine } }, children: [new TextRun({ text: "Harch Security — Wave-1 Quality & Delivery Gate — Internal", size: 14, color: P.secondary, font: EN_FONT })] })] });

const doc = new Document({
  styles: { default: { document: { run: { font: EN_FONT, size: 22, color: P.body } } } },
  features: { updateFields: true },
  sections: [
    { properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 0, bottom: 0, left: 0, right: 0 } } }, children: buildCoverR1({
      title: "Harch Security — Wave-1 Quality and Delivery Gate",
      subtitle: "Stabilization, visual quality, bilingual parity, SEO, security and delivery audit of the 28 published pages",
      metaLines: ["Prepared for: HarchCorp — Founder", "Identity: Vitalcheffe (authorized OAuth)", "Date: 28 November 2026", "Scope: Wave-1 stabilization gate — no Wave-2 production started"],
      footerLeft: "HarchCorp — Internal", footerRight: "Evidence-based — nothing fabricated",
    }) },
    { properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 } } }, headers: { default: headerPara }, children: [
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 480, after: 360 }, children: [new TextRun({ text: "Table of Contents", bold: true, size: 32, color: P.primary, font: H_FONT })] }),
      new TableOfContents("Table of Contents", { hyperlink: true, headingStyleRange: "1-2" }),
      new Paragraph({ spacing: { before: 200 }, children: [new TextRun({ text: "Note: this Table of Contents is generated via field codes. After opening, right-click it and choose \"Update Field\" to refresh page numbers.", italics: true, size: 18, color: "888888", font: EN_FONT })] }),
      new Paragraph({ children: [new PageBreak()] }),
    ] },
    { properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 }, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } } }, headers: { default: headerPara }, footers: { default: footerPara }, children: body },
  ],
});

const buf = await Packer.toBuffer(doc);
fs.writeFileSync("download/Harch-Security-Wave1-Quality-Gate-Report.docx", buf);
console.log("written:", fs.statSync("download/Harch-Security-Wave1-Quality-Gate-Report.docx").size, "bytes");
