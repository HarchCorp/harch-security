/* ============================================================================
   chain.ts (chantier 151) — the evidence chain, for real.

   The store's page said it for two chantiers: "each block is sha256 of its
   canonical JSON, hash-linked, verify() walks the whole chain from the
   bytes." The page's walk was a timed animation. This module is the
   sentence made true: canonical serialization, SHA-256 digests through
   WebCrypto, each block sealing its predecessor's digest, and a verifier
   that recomputes everything from bytes and names the first divergence.

   No server, no storage: the chain is built from the public corpus in
   the browser, and tampering with any pair's bytes breaks exactly where
   the operator broke them — the demonstration the covenant deserves.
   ========================================================================== */

/* ------------------------------------------------------- the pair's bytes -- */

/* the canonical form of one evidence pair: fixed key order, fixed shape.
   The digest is taken over this exact string — a space moved is a
   different block. */
export type ChainPair = {
  finding: string; /* F-001 */
  evidence: string; /* ev-2 */
  label: string;
  tone: string; /* "err" | "ok" */
  request: string[];
  response: string[];
  note: string;
};

export function canonicalPair(p: ChainPair): string {
  const lines = [
    `finding:${p.finding}`,
    `evidence:${p.evidence}`,
    `label:${p.label}`,
    `tone:${p.tone}`,
    ...p.request.map((l) => `req|${l}`),
    ...p.response.map((l) => `res|${l}`),
    `note:${p.note}`,
  ];
  return lines.join("\n");
}

/* ----------------------------------------------------------- the digest ---- */

export async function sha256Hex(input: string): Promise<string> {
  const buf = new TextEncoder().encode(input);
  const digest = await crypto.subtle.digest("SHA-256", buf);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export function webcryptoOK(): boolean {
  return typeof crypto !== "undefined" && !!crypto.subtle && typeof crypto.subtle.digest === "function";
}

/* ----------------------------------------------------------- the chain ----- */

export type ChainBlock = {
  index: number; /* 0-based filing order */
  pairKey: string; /* display: F-001 · ev-2 */
  finding: string;
  label: string;
  tone: string;
  canonical: string; /* the bytes this block seals */
  digest: string; /* this block's digest (includes the previous) */
};

/* builds the chain: block i seals sha256(prev_digest + canonical_i).
   The genesis seals the engagement id as its predecessor — the chain
   belongs to HR-041, not to the void. */
export async function buildChain(
  pairs: ChainPair[],
  engagementId: string
): Promise<ChainBlock[]> {
  let prev = engagementId;
  const blocks: ChainBlock[] = [];
  for (let i = 0; i < pairs.length; i++) {
    const p = pairs[i];
    const canonical = canonicalPair(p);
    const digest = await sha256Hex(prev + "\n" + canonical);
    blocks.push({
      index: i,
      pairKey: `${p.finding} · ${p.evidence}`,
      finding: p.finding,
      label: p.label,
      tone: p.tone,
      canonical,
      digest,
    });
    prev = digest;
  }
  return blocks;
}

export type VerifyResult = {
  firstDivergence: number | null; /* 0-based index, null when intact */
  perBlock: boolean[]; /* true where recomputed digest matches the sealed one */
  verifiedCount: number;
};

/* the walk: recompute every digest from the working bytes (which may have
   been tampered with) against the digests sealed at filing. Divergence
   cascades — a changed block breaks itself and everything sealed after. */
export async function verifyChain(
  sealed: ChainBlock[], /* the digests as filed */
  working: ChainPair[], /* the bytes as they stand now */
  engagementId: string
): Promise<VerifyResult> {
  let prev = engagementId;
  const perBlock: boolean[] = [];
  let first: number | null = null;
  const n = Math.min(sealed.length, working.length);
  for (let i = 0; i < n; i++) {
    const digest = await sha256Hex(prev + "\n" + canonicalPair(working[i]));
    const ok = digest === sealed[i].digest;
    perBlock.push(ok);
    if (!ok && first === null) first = i;
    /* the cascade is the point: block i+1 seals the digest recomputed
       above — not the filed one — so a forged block breaks itself and
       everything sealed after it. That is what "append-only" means. */
    prev = digest;
  }
  return {
    firstDivergence: first,
    perBlock,
    verifiedCount: perBlock.filter(Boolean).length,
  };
}
