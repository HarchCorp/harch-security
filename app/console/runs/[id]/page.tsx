import { notFound } from "next/navigation";
import { RunDetail } from "@/components/console/run-detail";
import { RUN_DETAILS } from "@/components/canon-console";

const IDS = Object.keys(RUN_DETAILS); // run-041 · run-044 · run-047 · run-052 · run-061

export function generateStaticParams() {
  return IDS.map((id) => ({ id }));
}

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const d = RUN_DETAILS[id];
  if (!d) return {};
  const name = id.replace("run-", "run ");
  return {
    title: `${name} — runs — the console — Harch Security`,
    description: `${name}: ${d.headline}. The journal, replayed row by row — the console's working register.`,
  };
}

export default async function ConsoleRunPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  if (!RUN_DETAILS[id]) notFound();
  return <RunDetail id={id} />;
}
