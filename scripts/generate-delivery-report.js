// Harch Security — Foundation R1 Delivery Report (DOCX generator)
// Follows the docx skill: R1 cover recipe (design-system.md), 3-section
// numbering (toc.md), Profile A fonts, common-rules layout.

const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  HeadingLevel, AlignmentType, WidthType, BorderStyle, TableLayoutType,
  ShadingType, TableOfContents, PageBreak, SectionType, NumberFormat,
  Footer, Header, PageNumber, TabStopType, TabStopPosition,
} = require("docx")
const fs = require("node:fs")

// --- Palette (Harch brand-derived: neutral-950 primary, emerald accent) ----
const P = {
  primary: "0A0A0A",    // neutral-950
  body: "1A1A1A",
  secondary: "525252",  // neutral-500
  accent: "10B981",     // Harch brand emerald-500
  accentDark: "047857", // emerald-700 for small text on light
  surface: "F5F5F5",    // neutral-100
  coverBg: "0A0A0A",
  coverTitle: "FFFFFF",
  coverSubtitle: "A3A3A3",
  coverMeta: "D4D4D4",
  coverFooter: "737373",
}

const NB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" }
const noBorders = { top: NB, bottom: NB, left: NB, right: NB }
const allNoBorders = { top: NB, bottom: NB, left: NB, right: NB, insideHorizontal: NB, insideVertical: NB }

// --- Cover helpers (from design-system.md, English width variant) -----------
function splitTitleLines(title, charsPerLine) {
  if (title.length <= charsPerLine) return [title]
  const breakAfter = new Set([..."，。、；：！？", ..."的与和及之在于为", ..."-_—–·/", ..." \t"])
  const lines = []
  let remaining = title
  while (remaining.length > charsPerLine) {
    let breakAt = -1
    for (let i = charsPerLine; i >= Math.floor(charsPerLine * 0.6); i--) {
      if (i < remaining.length && breakAfter.has(remaining[i - 1])) { breakAt = i; break }
    }
    if (breakAt === -1) {
      const limit = Math.min(remaining.length, Math.ceil(charsPerLine * 1.3))
      for (let i = charsPerLine + 1; i < limit; i++) {
        if (breakAfter.has(remaining[i - 1])) { breakAt = i; break }
      }
    }
    if (breakAt === -1) breakAt = charsPerLine
    lines.push(remaining.slice(0, breakAt).trim())
    remaining = remaining.slice(breakAt).trim()
  }
  if (remaining) lines.push(remaining)
  if (lines.length > 1 && lines[lines.length - 1].length <= 2) {
    const last = lines.pop()
    lines[lines.length - 1] += " " + last
  }
  return lines
}

function calcTitleLayout(title, maxWidthTwips, preferredPt = 40, minPt = 24) {
  // English characters are ~half CJK width (common-rules.md): pt*10 twips.
  const charWidth = (pt) => pt * 10
  const charsPerLine = (pt) => Math.floor(maxWidthTwips / charWidth(pt))
  let titlePt = preferredPt
  let lines
  while (titlePt >= minPt) {
    const cpl = charsPerLine(titlePt)
    if (cpl < 2) { titlePt -= 2; continue }
    lines = splitTitleLines(title, cpl)
    if (lines.length <= 3) break
    titlePt -= 2
  }
  if (!lines || lines.length > 3) {
    lines = splitTitleLines(title, charsPerLine(minPt))
    titlePt = minPt
  }
  return { titlePt, titleLines: lines }
}

function calcCoverSpacing(params) {
  const {
    titleLineCount = 1, titlePt = 36, hasSubtitle = false,
    hasEnglishLabel = false, metaLineCount = 0,
    fixedHeight = 800, pageHeight = 16838,
    marginTop = 0, marginBottom = 0,
  } = params
  const SAFETY = 1200
  const usableHeight = pageHeight - marginTop - marginBottom - SAFETY
  const titleHeight = titleLineCount * (titlePt * 23 + 200)
  const subtitleHeight = hasSubtitle ? (12 * 23 + 600) : 0
  const englishLabelHeight = hasEnglishLabel ? (9 * 23 + 600) : 0
  const metaHeight = metaLineCount * (10 * 23 + 100)
  const implicitParaHeight = 3 * 300
  const contentHeight = titleHeight + subtitleHeight + englishLabelHeight + metaHeight + fixedHeight + implicitParaHeight
  const remainingSpace = usableHeight - contentHeight
  const safeRemaining = Math.max(remainingSpace, 400)
  const FOOTER_MIN = 800
  const rawTop = Math.floor(safeRemaining * 0.45)
  const rawBottom = Math.floor(safeRemaining * 0.45)
  const bottomSpacing = Math.max(rawBottom, FOOTER_MIN)
  const topSpacing = Math.max(rawTop - Math.max(0, FOOTER_MIN - rawBottom), 400)
  const midSpacing = Math.max(safeRemaining - topSpacing - bottomSpacing, 0)
  return { topSpacing, midSpacing, bottomSpacing }
}

// --- R1 cover recipe (design-system.md) -------------------------------------
function buildCoverR1(config) {
  const PAL = config.palette
  const padL = 1200, padR = 800
  const availableWidth = 11906 - padL - padR - 300
  const { titlePt, titleLines } = calcTitleLayout(config.title, availableWidth, 40, 24)
  const titleSize = titlePt * 2
  const spacing = calcCoverSpacing({
    titleLineCount: titleLines.length, titlePt,
    hasSubtitle: !!config.subtitle, hasEnglishLabel: !!config.englishLabel,
    metaLineCount: (config.metaLines || []).length,
    fixedHeight: 400,
  })
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: PAL.accent, space: 12 }
  const children = []

  children.push(new Paragraph({ spacing: { before: spacing.topSpacing } }))

  if (config.englishLabel) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 500 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: PAL.accent, space: 8 } },
      children: [new TextRun({
        text: config.englishLabel.split("").join(" "),
        size: 18, color: PAL.accent, font: { ascii: "Calibri", eastAsia: "SimHei" }, characterSpacing: 40,
      })],
    }))
  }

  for (let i = 0; i < titleLines.length; i++) {
    children.push(new Paragraph({
      indent: { left: padL },
      spacing: { after: i < titleLines.length - 1 ? 100 : 300, line: Math.ceil(titlePt * 23), lineRule: "atLeast" },
      children: [new TextRun({
        text: titleLines[i], size: titleSize, bold: true,
        color: PAL.titleColor, font: { eastAsia: "SimHei", ascii: "Arial" },
      })],
    }))
  }

  if (config.subtitle) {
    children.push(new Paragraph({
      indent: { left: padL }, spacing: { after: 800 },
      children: [new TextRun({ text: config.subtitle, size: 24, color: PAL.subtitleColor, font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }))
  }

  for (const line of (config.metaLines || [])) {
    children.push(new Paragraph({
      indent: { left: padL + 200 }, spacing: { after: 80 },
      border: { left: accentLeft },
      children: [new TextRun({ text: line, size: 24, color: PAL.metaColor, font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }))
  }

  children.push(new Paragraph({ spacing: { before: spacing.bottomSpacing } }))

  children.push(new Paragraph({
    indent: { left: padL, right: padR },
    border: { top: { style: BorderStyle.SINGLE, size: 2, color: PAL.accent, space: 8 } },
    spacing: { before: 200 },
    children: [
      new TextRun({ text: config.footerLeft || "", size: 16, color: PAL.footerColor, font: { ascii: "Arial" } }),
      new TextRun({ text: "                                        " }),
      new TextRun({ text: config.footerRight || "", size: 16, color: PAL.footerColor, font: { ascii: "Arial" } }),
    ],
  }))

  return [new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: allNoBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [new TableCell({
        shading: { type: ShadingType.CLEAR, fill: PAL.bg }, borders: noBorders,
        children,
      })],
    })],
  })]
}

// --- Body helpers -------------------------------------------------------------
function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    alignment: AlignmentType.CENTER,
    spacing: { before: 400, after: 240, line: 312 },
    keepNext: true,
    children: [new TextRun({ text, bold: true, size: 32, color: P.primary, font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  })
}
function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    spacing: { before: 320, after: 200, line: 312 },
    keepNext: true,
    children: [new TextRun({ text, bold: true, size: 30, color: P.primary, font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  })
}
function para(text, opts = {}) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    spacing: { after: 160, line: 312 },
    ...opts,
    children: [new TextRun({ text, size: 24, color: P.body, font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
  })
}
function bullet(text, bold = false) {
  return new Paragraph({
    bullet: { level: 0 },
    spacing: { after: 100, line: 312 },
    children: [new TextRun({ text, size: 24, bold, color: P.body, font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
  })
}
function mono(text) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { after: 100, line: 312 },
    shading: { type: ShadingType.CLEAR, fill: P.surface },
    children: [new TextRun({ text, size: 20, color: P.secondary, font: { ascii: "Consolas", eastAsia: "SimSun" } })],
  })
}

const cellMargins = { top: 80, bottom: 80, left: 140, right: 140 }
function thCell(text) {
  return new TableCell({
    shading: { type: ShadingType.CLEAR, fill: P.primary },
    margins: cellMargins,
    children: [new Paragraph({
      spacing: { line: 312 },
      children: [new TextRun({ text, bold: true, size: 21, color: "FFFFFF", font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
    })],
  })
}
function tdCell(text, opts = {}) {
  return new TableCell({
    margins: cellMargins,
    shading: opts.fill ? { type: ShadingType.CLEAR, fill: opts.fill } : undefined,
    children: [new Paragraph({
      spacing: { line: 312 },
      children: [new TextRun({ text, size: 21, bold: !!opts.bold, color: opts.color || P.body, font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
    })],
  })
}
function makeTable(header, rows) {
  const border = { style: BorderStyle.SINGLE, size: 4, color: "D4D4D4" }
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: { top: border, bottom: border, left: border, right: border, insideHorizontal: border, insideVertical: border },
    rows: [
      new TableRow({ tableHeader: true, cantSplit: true, children: header.map((h) => thCell(h)) }),
      ...rows.map((r, i) => new TableRow({
        cantSplit: true,
        children: r.map((c) => tdCell(c, { fill: i % 2 === 1 ? P.surface : undefined })),
      })),
    ],
  })
}
function tableTitle(text) {
  return new Paragraph({
    keepNext: true,
    spacing: { before: 200, after: 100, line: 312 },
    children: [new TextRun({ text, bold: true, size: 21, color: P.secondary, font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  })
}

// --- Footers / headers ---------------------------------------------------------
function pageNumFooter() {
  return new Footer({
    children: [new Paragraph({
      alignment: AlignmentType.CENTER,
      tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
      children: [
        new TextRun({ text: "Harch Security — Foundation R1", size: 16, color: P.secondary, font: { ascii: "Times New Roman" } }),
        new TextRun({ text: "\t" }),
        new TextRun({ children: [PageNumber.CURRENT], size: 18, color: P.secondary, font: { ascii: "Times New Roman" } }),
      ],
    })],
  })
}
function docHeader() {
  return new Header({
    children: [new Paragraph({
      alignment: AlignmentType.RIGHT,
      border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: P.accent, space: 4 } },
      children: [new TextRun({
        text: "HARCH SECURITY — FOUNDATION ENGINEERING MISSION", size: 15, color: P.secondary, font: { ascii: "Times New Roman" }, characterSpacing: 20,
      })],
    })],
  })
}

// --- Content --------------------------------------------------------------------
const body = []

body.push(h1("1. Executive Summary"))
body.push(para(
  "This report records the factual delivery of the first foundation release (Foundation R1) of the Harch Security engineering mission: audit, architecture, corporate website, proprietary platform foundation, Harch Model Gateway, AI workforce foundation, automated tests and documentation. The work was executed autonomously on 2026-11-28 against the connected GitHub, Vercel, Figma and Gmail integrations, using synthetic data only."
))
body.push(para(
  "The headline result: the complete vertical slice of the Harch Platform is implemented, tested and browser-verified end to end — Client, Engagement, Authorization, Mission, gateway-planned tasks, evidence-backed findings, independent human validation, finalized report, cost accounting and a full audit trail. The Model Gateway enforces policies, budgets and data classification outside the agents; the GLM connector is implemented but disabled by default pending Z.ai contractual clearance; the no-failover guarantee is covered by an automated test."
))
body.push(para(
  "One delivery blocker remains: the GitHub plugin's authorization does not include repository-creation scope, so the HarchCorp/harch-security repository, its feature branch and pull request do not exist yet. The complete source tree (219 files) is packaged and ready to push the moment the repository exists; the exact required user action is stated in Section 9."
))

body.push(h1("2. Phase 0 — Environment Audit"))
body.push(para(
  "The audit was performed before any code was written, against all four connected integrations. Findings are recorded with evidence in the repository documentation (docs/01_AUDIT_BASELINE.md)."
))
body.push(tableTitle("Table 1 — Audit results by integration"))
body.push(makeTable(
  ["Integration", "Verified findings", "Consequence"],
  [
    ["GitHub", "Identity Vitalcheffe confirmed; HarchCorp org holds 10 repositories; no existing harch-security repository anywhere (org, personal, global search); brand system documents found in harch-corp.", "New repository destination chosen; brand reused; stack aligned."],
    ["Vercel", "No teams and no linked Git projects exist; integration is read-only.", "No deployment created; preview handled locally; no production domains touched."],
    ["Figma", "Connected as Amine; files cannot be enumerated without a team ID; no Harch Security asset reference provided.", "Design tokens documented in-repo (docs/08) and implemented in code."],
    ["Gmail", "Scoped read-only search; ~15 Z.ai-related threads exist; no consolidated inquiry draft identified in reviewed drafts.", "No mailbox mutations performed; Z.ai dependency register written (docs/06)."],
  ],
))
body.push(para(
  "Security observation from the audit: a .env file is committed at the root of the unrelated harch-corp repository. That repository was not modified; the observation is recorded for the founder to remediate."
))

body.push(h1("3. Scope and Environment"))
body.push(bullet("Repository destination: HarchCorp/harch-security (private, verified non-duplicate)."))
body.push(bullet("Stack: Next.js 16 (App Router) + TypeScript + Prisma + Tailwind CSS 4 + shadcn/ui + Zod + Vitest."))
body.push(bullet("Data: synthetic fixtures only; no real customer data, no production AI calls, no purchases."))
body.push(bullet("Verification environment: dev server + 22 automated tests + browser verification (agent-browser)."))
body.push(tableTitle("Table 2 — Documentation set delivered in the repository"))
body.push(makeTable(
  ["Document", "Content"],
  [
    ["00_FOUNDER_CONTEXT.md", "Vision, confirmed decisions, open decisions, mandatory constraints"],
    ["01_AUDIT_BASELINE.md", "Phase 0 audit evidence"],
    ["02_ARCHITECTURE.md + ADR-001..006", "Architecture, data model, six architecture decision records"],
    ["03_SECURITY_DESIGN.md", "Data classification, tenant isolation, RBAC, separation of duties"],
    ["04_MODEL_GATEWAY.md", "Gateway specification and enforcement order"],
    ["05_COST_MODEL.md", "Measured vs estimated costs; explicit assumptions"],
    ["06_ZAI_DEPENDENCY_REGISTER.md", "Contractual dependency register (blocking)"],
    ["07_TEST_REPORT.md", "Executed test and verification results"],
    ["08_DESIGN_SYSTEM.md", "Brand tokens for the Security subsidiary"],
    ["09_BACKLOG.md, 10_DELIVERY_REPORT.md", "Prioritized backlog and this delivery record"],
  ],
))

body.push(h1("4. Delivered — Corporate Website"))
body.push(para(
  "Six public pages (Home, Company, Capabilities, Technology, Methodology, Contact) implement the Harch brand system v2: neutral palette, Inter + Space Mono typography, emerald primary CTAs, sky-500 Security accent (ADR-006), crosshair-grid signature detail, and a Tesla-style interactive pipeline section (three stage buttons switching a large screen)."
))
body.push(para(
  "Content integrity rules were enforced: capabilities are labeled PLANNED versus BUILT; the site states plainly that no commercial service, certification, PASSI qualification, customer reference or operational history exists; contact channels are not invented — the page points to the HarchCorp GitHub organization and states that real channels will be published when the company is formally established."
))

body.push(h1("5. Delivered — Harch Platform Foundation"))
body.push(para(
  "The operator platform (login + guarded /platform routes) implements the mission's first functional vertical slice with persistent records, explicit states, permissions, input validation, error handling and traceability:"
))
body.push(bullet("Catalog: synthetic clients, engagements and authorization records; engagements activate only with an ACTIVE authorization."))
body.push(bullet("Missions: state machine PLANNING, EXECUTING, VALIDATION, REPORTING, COMPLETED, PAUSED; illegal transitions rejected; completion requires a FINAL report."))
body.push(bullet("Tasks: generated by the coordinator role through the gateway; executed per purpose (analysis, validation support, report draft); each records its executor."))
body.push(bullet("Findings and evidence: drafts proposed by the platform, hash-verified evidence records, PROPOSED to VALIDATED/REJECTED by humans only."))
body.push(bullet("Reports: markdown drafts assembled from validated findings; finalization blocked while any finding remains unvalidated."))
body.push(bullet("Costs and audit: per-mission cost records (MODEL_USAGE, HUMAN_VALIDATION) and an append-only audit log."))
body.push(tableTitle("Table 3 — Golden path executed in the browser during delivery"))
body.push(makeTable(
  ["Step", "Result"],
  [
    ["Mission created on the seeded ACTIVE engagement", "M-ATLAS-001 in PLANNING"],
    ["Plan generated through the Model Gateway", "5 tasks; mission moved to EXECUTING"],
    ["All five tasks executed via the gateway", "7 findings proposed with hashed evidence"],
    ["Owner attempts self-validation", "REFUSED (structural separation of duties)"],
    ["Independent validator validates all findings", "7/7 VALIDATED"],
    ["Finalization with 2 findings unvalidated", "REFUSED with reason"],
    ["Report finalized; mission completed", "Report FINAL; mission COMPLETED"],
    ["Audit trail inspected", "All actions recorded (Section 7)"],
  ],
))

body.push(h1("6. Model Gateway and AI Workforce"))
body.push(para(
  "Every model call passes one facade (src/server/gateway): provider registry, policy evaluation, data-classification checks, token and cost budgets, an org-level hourly rate limit, usage accounting for all outcomes (completed, denied, paused, failed), structured-output validation and audit events. Agents never hold credentials; permissions are enforced in Harch-owned code."
))
body.push(bullet("Mock provider: enabled, deterministic, obviously-synthetic outputs (planning steps, finding drafts, validation checklists, report drafts)."))
body.push(bullet("GLM connector: interface implemented, disabled by default, no credentials anywhere; enabling requires OWNER permission plus the HARCH_GLM_CONTRACTUAL_CLEARANCE environment flag — a double gate pending Z.ai contractual clearance (docs/06)."))
body.push(bullet("No failover: requesting GLM while only the mock provider is enabled yields status PAUSED recorded against glm — never rerouted; covered by an automated test."))
body.push(para(
  "The AI workforce is a registry of four logical roles (Mission Coordinator, Security Analyst, Independent Validator, Reporting Specialist) — roles inside the platform, not privileged independent actors. Model outputs remain drafts until human validation."
))

body.push(h1("7. Quality Evidence"))
body.push(tableTitle("Table 4 — Executed verification results"))
body.push(makeTable(
  ["Check", "Result"],
  [
    ["ESLint (bun run lint)", "PASS — 0 errors, 0 warnings"],
    ["TypeScript (tsc --noEmit)", "PASS — 0 errors"],
    ["Unit tests (vitest)", "14/14 passed — state machine, RBAC, separation of duties, fixtures, password utilities"],
    ["Integration tests (vitest)", "8/8 passed — full workflow, tenant isolation, gateway enforcement, no-failover, budget denial"],
    ["Browser verification", "All routes 200; login flow; full mission lifecycle in the UI; guards fire with reasons; audit trail complete; mobile 390x844 verified"],
  ],
))
body.push(para(
  "During the integration-test run, a genuine state-machine defect was found and fixed: a remediation-analysis task ordered after validation support could leave the mission stuck in EXECUTING. The fix walks the ladder through legal intermediate states one step at a time, and the fixture generator now orders remediation before validation. This is recorded as engineering evidence that the tests exercise real behavior, not decoration."
))

body.push(h1("8. Security and Tenant Isolation"))
body.push(bullet("Tenant isolation: organization-scoped queries; cross-tenant reads raise NotFound — covered by an automated test and confirmed in the browser."))
body.push(bullet("RBAC: five operator roles with a code-level permission matrix; VIEWER is read-only; gateway configuration is OWNER-only."))
body.push(bullet("Separation of duties: the task executor cannot validate their own findings — enforced structurally and verified twice in the browser."))
body.push(bullet("Session auth: scrypt password hashing, opaque DB-backed session tokens, HttpOnly cookies, server-side revocation."))
body.push(bullet("Input validation: Zod schemas on every mutation; service errors map to 400/403/404 without stack traces."))
body.push(bullet("Data classification: SYNTHETIC only, enforced at authorization creation and at the gateway."))
body.push(bullet("Audit: append-only log with actor, action, entity and metadata; refusal events are first-class records."))

body.push(h1("9. Blockers, Unfinished Work and Required Actions"))
body.push(h2("9.1 Blocking: GitHub repository creation"))
body.push(para(
  "The GitHub plugin's authorization does not include the repository-creation scope; the call POST /orgs/HarchCorp/repos returned 403 (Resource not accessible by integration). As a result, no repository, branch, commit hash or pull request exists yet. The complete source tree — 219 files — is packaged at download/harch-security-foundation-r1.tar.gz, ready to push unchanged."
))
body.push(para("Required user action (one of):", { spacing: { after: 100, line: 312 } }))
body.push(bullet("Create HarchCorp/harch-security manually on github.com (Private, no template needed) and confirm; or", false))
body.push(bullet("Reconnect the GitHub plugin with repository-creation scope included.", false))
body.push(para(
  "Once the repository exists, the delivery step is a single operation: create the feature branch feature/foundation-r1, push the packaged source as coherent commits, open a draft pull request to main and record the exact commit hashes. No merge will be performed without explicit approval."
))
body.push(h2("9.2 Not completed in this phase (honest list)"))
body.push(bullet("Vercel preview deployment — read-only integration, no deployment tool available in this session."))
body.push(bullet("Figma deliverables — no enumerable files without a team/project ID."))
body.push(bullet("Production build executed in a deployment pipeline — dev-server verification only."))
body.push(bullet("Automated browser e2e suite, 2FA, evidence object storage, report PDF export — on the backlog (docs/09)."))
body.push(bullet("Open founder decisions remain open (service, pricing, legal structure, hosting, PASSI, launch date)."))

body.push(h1("10. Cost Model Status"))
body.push(para(
  "The platform now measures what it can: model calls per mission, token estimates (chars/4 — flagged as an estimate), latency, zero-cost bookkeeping units for the mock provider, and one human-validation effort record per validated finding. Zero real spend occurred: no provider accounts, purchases or subscriptions exist. No GLM price table is recorded because no verified schedule has been reviewed — inventing one is forbidden (docs/05_COST_MODEL.md)."
))

body.push(h1("11. Conclusion"))
body.push(para(
  "Foundation R1 delivers what the mission asked for: a real software engineering foundation rather than a presentation — an audited environment, a documented and tested architecture, a working corporate website that states only the truth, a functioning end-to-end platform, a policy-enforcing Model Gateway with a disabled GLM connector, an AI workforce of logical roles under infrastructure-enforced permissions, tenant isolation, and a complete audit trail. The single remaining delivery step — pushing the repository — is blocked only by the plugin's repository-creation scope and completes immediately once the repository exists."
))

// --- Assemble document -------------------------------------------------------------
const pgSize = { width: 11906, height: 16838 }
const pgMargin = { top: 1440, bottom: 1440, left: 1701, right: 1417 }

const doc = new Document({
  creator: "Harch Security Engineering",
  title: "Harch Security — Foundation R1 Delivery Report",
  description: "Factual delivery record of the first foundation release of the Harch Security platform.",
  styles: {
    default: {
      document: { run: { font: "Times New Roman", size: 24, color: P.body } },
    },
  },
  sections: [
    { // Section 1: Cover — margin 0, no footer
      properties: {
        page: { size: pgSize, margin: { top: 0, bottom: 0, left: 0, right: 0 } },
      },
      children: buildCoverR1({
        englishLabel: "HARCHCORP · HARCH SECURITY",
        title: "Foundation Engineering Delivery Report",
        subtitle: "Autonomous Repository Audit, Corporate Website, Platform Architecture and Initial Implementation",
        metaLines: [
          "Organization: HarchCorp",
          "Project: Harch Security",
          "Release: Foundation R1",
          "Date: 2026-11-28",
          "Data mode: Synthetic development fixtures only",
        ],
        footerLeft: "HarchCorp — Confidential",
        footerRight: "harch-security · foundation-r1",
        palette: {
          bg: P.coverBg, titleColor: P.coverTitle, subtitleColor: P.coverSubtitle,
          metaColor: P.coverMeta, accent: P.accent, footerColor: P.coverFooter,
        },
      }),
    },
    { // Section 2: Front matter (TOC) — Roman numerals
      properties: {
        type: SectionType.NEXT_PAGE,
        page: { size: pgSize, margin: pgMargin, pageNumbers: { start: 1, formatType: NumberFormat.UPPER_ROMAN } },
      },
      footers: { default: pageNumFooter() },
      children: [
        new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 480, after: 360 },
          children: [new TextRun({ text: "Table of Contents", bold: true, size: 32, color: P.primary, font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
        }),
        new TableOfContents("Table of Contents", { hyperlink: true, headingStyleRange: "1-2" }),
        new Paragraph({
          spacing: { before: 200 },
          children: [new TextRun({
            text: "Note: This Table of Contents is generated via field codes. To ensure page number accuracy after editing, please right-click the TOC and select \"Update Field.\"",
            italics: true, size: 18, color: "888888",
          })],
        }),
        // No trailing PageBreak: Section 3 uses SectionType.NEXT_PAGE, and a
        // double break would produce a blank page (postcheck rule).
      ],
    },
    { // Section 3: Body — Arabic numerals from 1
      properties: {
        type: SectionType.NEXT_PAGE,
        page: { size: pgSize, margin: pgMargin, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } },
      },
      headers: { default: docHeader() },
      footers: { default: pageNumFooter() },
      children: body,
    },
  ],
})

Packer.toBuffer(doc).then((buffer) => {
  fs.writeFileSync("/home/z/my-project/download/Harch_Security_Foundation_R1_Delivery_Report.docx", buffer)
  console.log("DOCX written:", buffer.length, "bytes")
})
