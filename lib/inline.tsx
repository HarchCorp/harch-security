import type { ReactNode } from "react";

/* Minimal inline formatter: **bold**, *italic*, `code`, [label](href)
   Content is authored in-repo; no untrusted input. The italic branch is
   ordered after bold so ** ** never half-matches; lone asterisks never
   match and render literally (intentional). */

export function inline(text: string): ReactNode {
  const nodes: ReactNode[] = [];
  // split on links first
  const linkRe = /\[([^\]]+)\]\(([^)\s]+)\)/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let key = 0;
  while ((m = linkRe.exec(text)) !== null) {
    if (m.index > last) nodes.push(...format(text.slice(last, m.index), `t${key++}`));
    const isExternal = m[2].startsWith("http");
    nodes.push(
      <a
        key={`l${key++}`}
        href={m[2]}
        className="link-h"
        {...(isExternal ? { target: "_blank", rel: "noopener noreferrer" } : {})}
      >
        {format(m[1], `lt${key++}`)}
      </a>
    );
    last = m.index + m[0].length;
  }
  if (last < text.length) nodes.push(...format(text.slice(last), `t${key++}`));
  return nodes;
}

function format(text: string, baseKey: string): ReactNode[] {
  const out: ReactNode[] = [];
  const re = /\*\*([^*]+)\*\*|\*([^*\s][^*]*?)\*|`([^`]+)`/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let i = 0;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(text.slice(last, m.index));
    if (m[1] !== undefined) out.push(<strong key={`${baseKey}-b${i++}`}>{m[1]}</strong>);
    else if (m[2] !== undefined) out.push(<em key={`${baseKey}-i${i++}`}>{m[2]}</em>);
    else out.push(<code key={`${baseKey}-c${i++}`} className="code-inline">{m[3]}</code>);
    last = m.index + m[0].length;
  }
  if (last < text.length) out.push(text.slice(last));
  return out;
}
