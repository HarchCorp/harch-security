import { Suspense } from "react";
import { AgentsRoster } from "@/components/console/agents";

export const metadata = {
  title: "Agents — the console — Harch Security",
  description: "The roster — two named operators and four harness roles, their lifecycles, their states tonight, the findings that carry their names.",
};

export default function ConsoleAgentsPage() {
  return (
    <Suspense>
      <AgentsRoster />
    </Suspense>
  );
}
