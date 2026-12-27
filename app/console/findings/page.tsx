import { FindingsQueue } from "@/components/console/findings";

export const metadata = {
  title: "Findings — the console — Harch Security",
  description: "The operator's queue — five filed findings, filterable by severity, status and component, each opening into its full case.",
};

export default function ConsoleFindingsPage() {
  return <FindingsQueue />;
}
