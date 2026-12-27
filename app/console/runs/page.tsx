import { RunsRoster } from "@/components/console/runs";

export const metadata = {
  title: "Runs — the console — Harch Security",
  description: "The engagement's runs — the first sweep, the candidate sweeps, the cloud walk, the nightly — as a working roster with the journal player.",
};

export default function ConsoleRunsPage() {
  return <RunsRoster />;
}
