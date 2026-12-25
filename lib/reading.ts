import type { ArticleData, ArticleSection } from "@/lib/types";

/* Chantier 133 — shared helpers for the reading room (essays) and the
   field manual (guides). All numbers are computed from the real content:
   word counts, exhibit counts and section indexes are honest. */

export function dateLong(iso: string): string {
  return new Date(iso + "T00:00:00Z").toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
    timeZone: "UTC",
  });
}

export function pad2(n: number): string {
  return String(n).padStart(2, "0");
}

function sectionText(s: ArticleSection): string {
  switch (s.type) {
    case "h2":
    case "h3":
      return s.text;
    case "p":
      return s.text;
    case "ul":
    case "ol":
      return s.items.join(" ");
    case "table":
      return [...s.head, ...s.rows.flat()].join(" ");
    case "code":
      return s.code;
    case "callout":
      return `${s.title} ${s.text}`;
    case "steps":
      return `${s.title ?? ""} ${s.steps.map((st) => `${st.title} ${st.text}`).join(" ")}`;
    default:
      return "";
  }
}

function stripInline(t: string): string {
  return t.replace(/\*\*(.+?)\*\*/g, "$1").replace(/`(.+?)`/g, "$1").replace(/\[(.+?)\]\((.+?)\)/g, "$1");
}

/* Honest word count over the whole piece (dek, key points, body). */
export function wordCount(a: ArticleData): number {
  const body = a.sections.map(sectionText).join(" ");
  const all = `${a.title} ${a.dek} ${a.keyPoints.join(" ")} ${body}`;
  return stripInline(all).split(/\s+/).filter(Boolean).length;
}

/* The h2 sections, with stable ids matching the legacy s{i} anchors. */
export type Heading = { id: string; n: string; label: string };

export function headings(a: ArticleData): Heading[] {
  const out: Heading[] = [];
  let n = 0;
  a.sections.forEach((s, i) => {
    if (s.type === "h2") {
      n += 1;
      out.push({ id: `s${i}`, n: pad2(n), label: s.text.toUpperCase() });
    }
  });
  return out;
}

/* How many code/table plates the piece carries. */
export function exhibitCount(a: ArticleData): number {
  return a.sections.filter((s) => s.type === "code" || s.type === "table").length;
}

export function exhibitTotal(a: ArticleData): number {
  return a.sections.reduce((acc, s) => {
    if (s.type === "code" || s.type === "table") return acc + 1;
    return acc;
  }, 0);
}

/* "ESSAY / THE PIVOT" -> "THE PIVOT"; "FIELD GUIDE / METHODOLOGY" -> "METHODOLOGY". */
export function categoryTail(category: string): string {
  const parts = category.split("/");
  return (parts[1] ?? parts[0]).trim();
}
