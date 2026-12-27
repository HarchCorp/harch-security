"use client";

/* ============================================================================
   palette.tsx (chantier 149) — the command palette. Hand-built, no library:
   grouped results (modules · findings · runs · evidence · agents · actions),
   subsequence fuzzy filter, full keyboard walk, ⌘K/Esc grammar. It is the
   console's answer to "sophisticated navigation": every object in the
   workspace is two keystrokes away, with its context in the hint column.
   ========================================================================== */

import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { FINDINGS_SUMMARY, RUN_INDEX, EVIDENCE_INDEX, AGENTS, MODULES } from "@/components/canon-console";

type Cmd = {
  id: string;
  group: string;
  label: string;
  hint: string;
  href: string;
  glyph: GlyphName;
};

const CMDS: Cmd[] = [
  ...MODULES.map((m) => ({
    id: `m-${m.id}`,
    group: "modules",
    label: m.label,
    hint: m.note,
    href: m.href,
    glyph: m.glyph as GlyphName,
  })),
  ...FINDINGS_SUMMARY.map((f) => ({
    id: `f-${f.id}`,
    group: "findings",
    label: `${f.id} — ${f.title}`,
    hint: `${f.severity} ${f.cvss} · ${f.status}`,
    href: `/console/findings/${f.id.toLowerCase()}`,
    glyph: "hex" as GlyphName,
  })),
  ...RUN_INDEX.map((r) => ({
    id: `r-${r.id.replace(" ", "-")}`,
    group: "runs",
    label: r.id,
    hint: r.role,
    href: r.href,
    glyph: "route" as GlyphName,
  })),
  ...EVIDENCE_INDEX.map((e) => ({
    id: `e-${e.key}`,
    group: "evidence",
    label: `${e.finding} · ${e.label}`,
    hint: e.note.slice(0, 46) + (e.note.length > 46 ? "…" : ""),
    href: `/console/evidence?pair=${encodeURIComponent(e.key)}`,
    glyph: "vault" as GlyphName,
  })),
  ...AGENTS.map((a) => ({
    id: `a-${a.id}`,
    group: "agents",
    label: a.name,
    hint: a.kind === "operator" ? "operator" : "harness role",
    href: `/console/agents?agent=${a.id}`,
    glyph: "users" as GlyphName,
  })),
  {
    id: "x-nightly",
    group: "actions",
    label: "replay the nightly — run 061",
    hint: "the journal player",
    href: "/console/runs/run-061",
    glyph: "terminal",
  },
  {
    id: "x-verify",
    group: "actions",
    label: "verify the evidence chain",
    hint: "12 pairs, hash-linked",
    href: "/console/evidence?verify=1",
    glyph: "vault",
  },
  {
    id: "x-desk",
    group: "actions",
    label: "open the engagement desk",
    hint: "the customer's side of HR-041",
    href: "/desk",
    glyph: "lock",
  },
  {
    id: "x-record",
    group: "actions",
    label: "read the run record — the long form",
    hint: "the reading register",
    href: "/runs/run-041",
    glyph: "window",
  },
  {
    id: "x-lab",
    group: "actions",
    label: "the proof standard",
    hint: "the lab, public on purpose",
    href: "/lab",
    glyph: "git",
  },
  {
    id: "x-status",
    group: "actions",
    label: "platform status — what is real today",
    hint: "honest, dated",
    href: "/status",
    glyph: "endpoint",
  },
];

/* subsequence scoring — matches must appear in order; tighter runs score
   higher; a full substring (the honest match) outranks everything. Weak
   scattered subsequence matches are culled by the threshold so a query like
   "retest" doesn't return half the workspace (r2 — the panel's catch). */
function score(q: string, text: string): number | null {
  if (!q) return 0;
  const t = text.toLowerCase();
  const s = q.toLowerCase();
  const at = t.indexOf(s);
  if (at !== -1) return 100 - at * 0.5; /* substring — the strong match */
  let ti = 0;
  let sc = 0;
  let streak = 0;
  let hit = 0;
  for (const ch of s) {
    const ix = t.indexOf(ch, ti);
    if (ix === -1) return null;
    streak = ix === ti ? streak + 1 : 0;
    sc += 1 + streak * 0.5 - (ix - ti) * 0.05;
    ti = ix + 1;
    hit += 1;
  }
  /* density gate — a 6-char query scattered across 40 characters is not a
     match; require the characters to carry real weight */
  if (sc / s.length < 1.1) return null;
  return sc;
}

export function Palette({ open, onClose }: { open: boolean; onClose: () => void }) {
  const router = useRouter();
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const inputRef = useRef<HTMLInputElement | null>(null);
  const bodyRef = useRef<HTMLDivElement | null>(null);

  const results = useMemo(() => {
    if (!q.trim()) return CMDS;
    return CMDS.map((c) => ({ c, s: score(q.trim(), `${c.label} ${c.group} ${c.hint}`) }))
      .filter((r): r is { c: Cmd; s: number } => r.s !== null)
      .sort((a, b) => b.s - a.s)
      .map((r) => r.c);
  }, [q]);

  /* group the flat results (order preserved within groups) */
  const grouped = useMemo(() => {
    const gs: { name: string; items: Cmd[] }[] = [];
    for (const c of results) {
      const g = gs.find((x) => x.name === c.group);
      if (g) g.items.push(c);
      else gs.push({ name: c.group, items: [c] });
    }
    /* keep the canonical group order when untouched */
    if (!q.trim()) {
      const order = ["modules", "findings", "runs", "evidence", "agents", "actions"];
      gs.sort((a, b) => order.indexOf(a.name) - order.indexOf(b.name));
    }
    return gs;
  }, [results]);

  const flat = useMemo(() => grouped.flatMap((g) => g.items), [grouped]);

  useEffect(() => {
    if (open) {
      setQ("");
      setSel(0);
      window.setTimeout(() => inputRef.current?.focus(), 10);
    }
  }, [open]);

  useEffect(() => setSel(0), [q]);

  /* keyboard walk — ↑↓ move, Enter navigates, Esc closes (the shell also listens) */
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        setSel((s) => (e.key === "ArrowDown" ? Math.min(s + 1, flat.length - 1) : Math.max(s - 1, 0)));
      } else if (e.key === "Enter") {
        e.preventDefault();
        const c = flat[sel];
        if (c) {
          onClose();
          router.push(c.href);
        }
      }
    };
    window.addEventListener("keydown", onKey, true);
    return () => window.removeEventListener("keydown", onKey, true);
  }, [open, flat, sel, router, onClose]);

  useEffect(() => {
    bodyRef.current?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: "nearest" });
  }, [sel, q]);

  if (!open) return null;

  const go = (c: Cmd) => {
    onClose();
    router.push(c.href);
  };

  let idx = -1;

  return (
    <div className="cs-palette-root" role="dialog" aria-modal="true" aria-label="The console's command palette">
      <button type="button" aria-label="Close the palette" onClick={onClose} className="veil cursor-default" />
      <div className="cs-palette">
        <div className="cs-p-input">
          <Glyph name="key" size={14} className="text-cream-3" />
          <input
            ref={inputRef}
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="jump to a module, a finding, a run, an evidence pair, an agent…"
            aria-label="Search the console"
            spellCheck={false}
            autoComplete="off"
          />
          {!q && <span className="cs-kbd hidden sm:inline">/</span>}
        </div>
        <div className="cs-p-body" ref={bodyRef} role="listbox" aria-label="Results">
          {grouped.length === 0 && (
            <p className="px-3 py-6 text-center font-mono text-[0.7188rem] text-cream-3">
              nothing in the workspace matches &ldquo;{q}&rdquo; — the corpus is five findings deep, not the world.
            </p>
          )}
          {grouped.map((g) => (
            <div key={g.name}>
              <p className="cs-p-group">{g.name}</p>
              {g.items.map((c) => {
                idx += 1;
                const on = idx === sel;
                return (
                  <button
                    key={c.id}
                    type="button"
                    role="option"
                    aria-selected={on}
                    onMouseMove={() => setSel(idx)}
                    onClick={() => go(c)}
                    className="cs-p-item"
                    style={{ ["--pi" as string]: String(Math.min(idx, 24)) }}
                  >
                    <Glyph name={c.glyph} size={14} className={on ? "text-cream" : "text-cream-3"} />
                    <span className="font-mono text-[0.75rem] tracking-[0.02em] truncate" title={c.label}>{c.label}</span>
                    <span className="hint" title={c.hint}>{c.hint}</span>
                  </button>
                );
              })}
            </div>
          ))}
        </div>
        <div className="cs-p-foot">
          <span><span className="cs-kbd">↑↓</span> walk</span>
          <span><span className="cs-kbd">↵</span> open</span>
          <span><span className="cs-kbd">esc</span> close</span>
          <span className="ml-auto hidden sm:inline">
            {q.trim() ? `${flat.length} of ${CMDS.length} objects match` : `${CMDS.length} objects in the workspace`}
          </span>
        </div>
      </div>
    </div>
  );
}
