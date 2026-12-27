import { Workbench } from "@/components/console/workbench";

export const metadata = {
  title: "The workbench — the console — Harch Security",
  description:
    "Four real instruments in the browser: a query language over the corpus, the engagement's relationship graph, the evidence chain verified from the bytes, and the CVSS 3.1 severity arithmetic argued leg by leg.",
};

export default function ConsoleWorkbenchPage() {
  return <Workbench />;
}
