// docx_lib.js — shared generation library for Harch Security Phase-1 deliverables
// Implements docx skill rules: R1 cover recipe (design-system.md), DM-1 palette,
// Profile A formal fonts, 3-section page numbering, table cross-page control.

const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Header, Footer, PageNumber, NumberFormat, AlignmentType, HeadingLevel,
  WidthType, BorderStyle, ShadingType, SectionType, TableOfContents,
  PageBreak, TableLayoutType, VerticalAlign,
} = require("docx");
const fs = require("fs");

// ─── Palette: DM-1 Deep Cyan (tech) — from design-system.md ───
const PALETTE = {
  name: "DM-1",
  bg: "162235",
  accent: "37DCF2",
  cover: {
    titleColor: "FFFFFF", subtitleColor: "B0B8C0",
    metaColor: "90989F", footerColor: "687078",
  },
  table: {
    headerBg: "1B6B7A", headerText: "FFFFFF",
    accentLine: "1B6B7A", innerLine: "C8DDE2", surface: "EDF3F5",
  },
};
const HEADING_COLOR = "12333D"; // dark cyan-navy for body headings on white pages
const BODY_COLOR = "000000";    // Profile A: pure black body text

// ─── Border constants ───
const noBorders = {
  top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE },
  left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE },
};
const allNoBorders = {
  ...noBorders,
  insideHorizontal: { style: BorderStyle.NONE },
  insideVertical: { style: BorderStyle.NONE },
};

// ─── safeText guard (common-rules.md) ───
function safeText(value, placeholder) {
  if (value === undefined || value === null || value === "" ||
      String(value) === "NaN" || String(value) === "undefined") {
    return placeholder || "\u3010\u5f85\u8865\u5145\u3011";
  }
  return String(value);
}

// ─── Cover title layout (design-system.md, verbatim logic) ───
function splitTitleLines(title, charsPerLine) {
  if (title.length <= charsPerLine) return [title];
  const breakAfter = new Set([
    ..."\uff0c\u3002\u3001\uff1b\uff1a\uff01\uff1f",
    ..."\u7684\u4e0e\u548c\u53ca\u4e4b\u5728\u4e8e\u4e3a",
    ..."-_\u2014\u2013\u00b7/",
    ..." \t",
  ]);
  const lines = [];
  let remaining = title;
  while (remaining.length > charsPerLine) {
    let breakAt = -1;
    for (let i = charsPerLine; i >= Math.floor(charsPerLine * 0.6); i--) {
      if (i < remaining.length && breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
    }
    if (breakAt === -1) {
      const limit = Math.min(remaining.length, Math.ceil(charsPerLine * 1.3));
      for (let i = charsPerLine + 1; i < limit; i++) {
        if (breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
      }
    }
    if (breakAt === -1) {
      breakAt = charsPerLine;
      const prevChar = remaining[breakAt - 1], nextChar = remaining[breakAt];
      if (prevChar && nextChar && !breakAfter.has(prevChar) && !breakAfter.has(nextChar) &&
          /[\u4e00-\u9fff]/.test(prevChar) && /[\u4e00-\u9fff]/.test(nextChar)) {
        breakAt = breakAt - 1;
      }
    }
    lines.push(remaining.slice(0, breakAt).trim());
    remaining = remaining.slice(breakAt).trim();
  }
  if (remaining) lines.push(remaining);
  if (lines.length > 1 && lines[lines.length - 1].length <= 2) {
    const last = lines.pop();
    lines[lines.length - 1] += last;
  }
  return lines;
}

function calcTitleLayout(title, maxWidthTwips, preferredPt = 40, minPt = 24) {
  const charWidth = (pt) => pt * 20;
  const charsPerLine = (pt) => Math.floor(maxWidthTwips / charWidth(pt));
  let titlePt = preferredPt, lines;
  while (titlePt >= minPt) {
    const cpl = charsPerLine(titlePt);
    if (cpl < 2) { titlePt -= 2; continue; }
    lines = splitTitleLines(title, cpl);
    if (lines.length <= 3) break;
    titlePt -= 2;
  }
  if (!lines || lines.length > 3) {
    const cpl = charsPerLine(minPt);
    lines = splitTitleLines(title, cpl);
    titlePt = minPt;
  }
  return { titlePt, titleLines: lines };
}

function calcCoverSpacing(params) {
  const {
    titleLineCount = 1, titlePt = 36, hasSubtitle = false,
    hasEnglishLabel = false, metaLineCount = 0,
    fixedHeight = 800, pageHeight = 16838,
    marginTop = 0, marginBottom = 0,
  } = params;
  const SAFETY = 1200;
  const usableHeight = pageHeight - marginTop - marginBottom - SAFETY;
  const titleHeight = titleLineCount * (titlePt * 23 + 200);
  const subtitleHeight = hasSubtitle ? (12 * 23 + 600) : 0;
  const englishLabelHeight = hasEnglishLabel ? (9 * 23 + 600) : 0;
  const metaHeight = metaLineCount * (10 * 23 + 100);
  const implicitParaHeight = 3 * 300;
  const contentHeight = titleHeight + subtitleHeight + englishLabelHeight +
                        metaHeight + fixedHeight + implicitParaHeight;
  const remainingSpace = usableHeight - contentHeight;
  const safeRemaining = Math.max(remainingSpace, 400);
  const FOOTER_MIN = 800;
  const rawTop = Math.floor(safeRemaining * 0.45);
  const rawBottom = Math.floor(safeRemaining * 0.45);
  const bottomSpacing = Math.max(rawBottom, FOOTER_MIN);
  const topSpacing = Math.max(rawTop - Math.max(0, FOOTER_MIN - rawBottom), 400);
  const midSpacing = Math.max(safeRemaining - topSpacing - bottomSpacing, 0);
  return { topSpacing, midSpacing, bottomSpacing };
}

// ─── Recipe R1: Pure Paragraph Cover (design-system.md, verbatim structure) ───
function buildCoverR1(config) {
  const P = config.palette;
  const padL = 1200, padR = 800;
  const availableWidth = 11906 - padL - padR - 300;
  const { titlePt, titleLines } = calcTitleLayout(config.title, availableWidth, 40, 24);
  const titleSize = titlePt * 2;
  const spacing = calcCoverSpacing({
    titleLineCount: titleLines.length, titlePt,
    hasSubtitle: !!config.subtitle, hasEnglishLabel: !!config.englishLabel,
    metaLineCount: (config.metaLines || []).length,
    fixedHeight: 400,
  });
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: P.accent, space: 12 };
  const children = [];
  children.push(new Paragraph({ spacing: { before: spacing.topSpacing } }));
  if (config.englishLabel) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 500 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: P.accent, space: 8 } },
      children: [new TextRun({ text: config.englishLabel.split("").join("  "),
        size: 18, color: P.accent,
        font: { ascii: "Calibri", eastAsia: "SimHei" }, characterSpacing: 40 })],
    }));
  }
  for (let i = 0; i < titleLines.length; i++) {
    children.push(new Paragraph({
      indent: { left: padL },
      spacing: { after: i < titleLines.length - 1 ? 100 : 300,
                 line: Math.ceil(titlePt * 23), lineRule: "atLeast" },
      children: [new TextRun({ text: titleLines[i], size: titleSize, bold: true,
        color: P.cover.titleColor, font: { eastAsia: "SimHei", ascii: "Arial" } })],
    }));
  }
  if (config.subtitle) {
    children.push(new Paragraph({
      indent: { left: padL }, spacing: { after: 800 },
      children: [new TextRun({ text: config.subtitle, size: 24,
        color: P.cover.subtitleColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  for (const line of (config.metaLines || [])) {
    children.push(new Paragraph({
      indent: { left: padL + 200 }, spacing: { after: 80 },
      border: { left: accentLeft },
      children: [new TextRun({ text: line, size: 24, color: P.cover.metaColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial" } })],
    }));
  }
  children.push(new Paragraph({ spacing: { before: spacing.bottomSpacing } }));
  children.push(new Paragraph({
    indent: { left: padL, right: padR },
    border: { top: { style: BorderStyle.SINGLE, size: 2, color: P.accent, space: 8 } },
    spacing: { before: 200 },
    children: [
      new TextRun({ text: config.footerLeft || "", size: 16, color: P.cover.footerColor, font: { ascii: "Arial" } }),
      new TextRun({ text: "                                        " }),
      new TextRun({ text: config.footerRight || "", size: 16, color: P.cover.footerColor, font: { ascii: "Arial" } }),
    ],
  }));
  return [new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: allNoBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [new TableCell({
        shading: { type: ShadingType.CLEAR, fill: P.bg },
        borders: noBorders,
        verticalAlign: VerticalAlign.TOP,
        children,
      })],
    })],
  })];
}

// ─── Body builders (Profile A formal) ───
function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    spacing: { before: 360, after: 160, line: 312 },
    children: [new TextRun({ text, bold: true, size: 32, color: HEADING_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  });
}
function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    spacing: { before: 240, after: 120, line: 312 },
    children: [new TextRun({ text, bold: true, size: 30, color: HEADING_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  });
}
function h3(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_3,
    spacing: { before: 200, after: 100, line: 312 },
    children: [new TextRun({ text, bold: true, size: 28, color: HEADING_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  });
}
function body(text, opts = {}) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    indent: { firstLine: 480 },
    spacing: { line: 312, after: opts.after !== undefined ? opts.after : 80 },
    children: [new TextRun({ text: safeText(text), size: 24, color: BODY_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
  });
}
// paragraph with mixed bold segments: [["a", false], ["b", true], ...]
function bodyRuns(segments, opts = {}) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    indent: { firstLine: 480 },
    spacing: { line: 312, after: opts.after !== undefined ? opts.after : 80 },
    children: segments.map(([t, b]) => new TextRun({ text: safeText(t), bold: !!b,
      size: 24, color: BODY_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimSun" } })),
  });
}
function bullet(text, level = 0) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    bullet: { level },
    spacing: { line: 312, after: 60 },
    children: [new TextRun({ text: safeText(text), size: 24, color: BODY_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
  });
}
function caption(text) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { line: 312, before: 60, after: 200 },
    children: [new TextRun({ text: safeText(text), size: 21, color: "595959",
      font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
  });
}

// ─── Table builder (cross-page safe, DM-1 table tokens) ───
function dataTable({ headers, rows, widths, headerSize = 21, cellSize = 21 }) {
  const T = PALETTE.table;
  const total = widths || headers.map(() => Math.floor(100 / headers.length));
  const headerRow = new TableRow({
    tableHeader: true, cantSplit: true,
    children: headers.map((text, i) => new TableCell({
      children: [new Paragraph({
        alignment: AlignmentType.LEFT,
        spacing: { line: 276 },
        children: [new TextRun({ text: safeText(text), bold: true, size: headerSize,
          color: T.headerText,
          font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
      })],
      shading: { type: ShadingType.CLEAR, fill: T.headerBg },
      margins: { top: 60, bottom: 60, left: 120, right: 120 },
      width: { size: total[i], type: WidthType.PERCENTAGE },
    })),
  });
  const dataRows = rows.map((row, r) => new TableRow({
    cantSplit: true,
    children: row.map((cell, i) => {
      const text = cell === null || cell === undefined ? "" : String(cell);
      return new TableCell({
        children: [new Paragraph({
          alignment: AlignmentType.LEFT,
          spacing: { line: 276 },
          children: [new TextRun({ text: safeText(cell, ""), size: cellSize,
            color: BODY_COLOR,
            font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
        })],
        shading: { type: ShadingType.CLEAR, fill: r % 2 === 0 ? "FFFFFF" : T.surface },
        margins: { top: 50, bottom: 50, left: 120, right: 120 },
        width: { size: total[i], type: WidthType.PERCENTAGE },
      });
    }),
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    borders: {
      top: { style: BorderStyle.SINGLE, size: 4, color: T.accentLine },
      bottom: { style: BorderStyle.SINGLE, size: 4, color: T.accentLine },
      left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE },
      insideHorizontal: { style: BorderStyle.SINGLE, size: 1, color: T.innerLine },
      insideVertical: { style: BorderStyle.NONE },
    },
    rows: [headerRow, ...dataRows],
  });
}
function tableTitle(text) {
  return new Paragraph({
    keepNext: true,
    spacing: { before: 160, after: 80, line: 312 },
    children: [new TextRun({ text: safeText(text), bold: true, size: 21,
      color: HEADING_COLOR,
      font: { ascii: "Times New Roman", eastAsia: "SimHei" } })],
  });
}

// ─── TOC block ───
function tocBlock() {
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { before: 200, after: 80 },
      children: [new TextRun({ text: "\u76ee  \u5f55", bold: true, size: 32,
        font: { eastAsia: "SimHei", ascii: "Times New Roman" } })],
    }),
    // Refresh hint placed between title and TOC field: always stays on the first
    // TOC page (after the field it could orphan onto a near-empty page alone).
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { after: 60 },
      children: [new TextRun({
        text: "Note: This Table of Contents is generated via field codes. To ensure page number accuracy after editing, please right-click the TOC and select \u201cUpdate Field\u201d.",
        italics: true, size: 18, color: "888888",
        font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
    }),
    new TableOfContents("Table of Contents", {
      hyperlink: true,
      headingStyleRange: "1-3",
    }),
    // NOTE: no trailing PageBreak here — body starts in its own NEXT_PAGE section;
    // PageBreak + section break together would create a blank page (postcheck rule).
  ];
}

// ─── Footers ───
function pageFooter() {
  return new Footer({
    children: [new Paragraph({
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080",
        font: { ascii: "Times New Roman" } })],
    })],
  });
}
function docHeader(shortTitle) {
  return new Header({
    children: [new Paragraph({
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: shortTitle, size: 18, color: "808080",
        font: { ascii: "Times New Roman", eastAsia: "SimSun" } })],
    })],
  });
}

// ─── 3-section assembly ───
function buildDoc({ coverConfig, frontChildren, bodyChildren, shortTitle }) {
  const pgSize = { width: 11906, height: 16838 };
  const pgMargin = { top: 1440, bottom: 1440, left: 1701, right: 1417 };
  return new Document({
    creator: "Harch Security",
    styles: {
      default: {
        document: {
          run: { font: { ascii: "Times New Roman", eastAsia: "SimSun" },
                 size: 24, color: BODY_COLOR },
          paragraph: { spacing: { line: 312 } },
        },
      },
    },
    sections: [
      { // Section 1: Cover — no footer, no page numbers
        properties: { page: { size: pgSize, margin: { top: 0, bottom: 0, left: 0, right: 0 } } },
        children: buildCoverR1(coverConfig),
      },
      { // Section 2: Front matter (TOC) — Roman numerals
        properties: {
          type: SectionType.NEXT_PAGE,
          page: { size: pgSize,
                  margin: { top: 1134, bottom: 1134, left: 1701, right: 1417 },
                  pageNumbers: { start: 1, formatType: NumberFormat.UPPER_ROMAN } },
        },
        headers: { default: docHeader(shortTitle) },
        footers: { default: pageFooter() },
        children: frontChildren,
      },
      { // Section 3: Body — Arabic, restart at 1
        properties: {
          type: SectionType.NEXT_PAGE,
          page: { size: pgSize, margin: pgMargin,
                  pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } },
        },
        headers: { default: docHeader(shortTitle) },
        footers: { default: pageFooter() },
        children: bodyChildren,
      },
    ],
  });
}

async function writeDoc(doc, outPath) {
  const buf = await Packer.toBuffer(doc);
  fs.writeFileSync(outPath, buf);
  return outPath;
}

function readJson(path) {
  return JSON.parse(fs.readFileSync(path, "utf-8"));
}

module.exports = {
  PALETTE, HEADING_COLOR, BODY_COLOR, allNoBorders, noBorders,
  safeText, calcTitleLayout, splitTitleLines, calcCoverSpacing,
  buildCoverR1, h1, h2, h3, body, bodyRuns, bullet, caption,
  dataTable, tableTitle, tocBlock, pageFooter, docHeader,
  buildDoc, writeDoc, readJson,
};
