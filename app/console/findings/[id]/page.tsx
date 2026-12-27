import { notFound } from "next/navigation";
import Link from "next/link";
import { FindingCase } from "@/components/console/finding-case";
import { FINDINGS } from "@/components/canon";

export function generateStaticParams() {
  return FINDINGS.map((f) => ({ id: f.id.toLowerCase() }));
}

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const f = FINDINGS.find((x) => x.id.toLowerCase() === id);
  if (!f) return {};
  return {
    title: `${f.id} — findings — the console — Harch Security`,
    description: `${f.id}: ${f.title} — the case in the console's working register: the proof, the path, the fix, the custody.`,
  };
}

export default async function ConsoleFindingPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const f = FINDINGS.find((x) => x.id.toLowerCase() === id);
  if (!f) notFound();
  return (
    <div className="min-h-0">
      {/* the mobile back rail — the master column is desktop-only */}
      <div className="lg:hidden px-4 pt-4">
        <Link href="/console/findings" className="font-mono text-[0.625rem] tracking-[0.08em] uppercase text-cream-3 hover:text-cream">
          ← the queue
        </Link>
      </div>
      <FindingCase id={id} />
    </div>
  );
}
