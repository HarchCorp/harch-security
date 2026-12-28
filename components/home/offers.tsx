import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";

/* The offers band (chantier 181 — the business, built). Three ways to buy
   the same proof discipline: a one-shot engagement, the continuous loop, or
   the retained estate. Prices are indicative starting points, honestly
   labeled — every engagement is scoped to the named surface. */

const OFFERS = [
  {
    name: "One-time pentest",
    price: "$4,900",
    unit: "from · per engagement",
    body: "Your web app or API, attacked end to end by the agents — findings, evidence, drafted fixes and the retest, in one sealed report.",
    features: [
      "Web app or API, scoped in writing",
      "Every finding reproduced with evidence",
      "Draft fixes and origin lines",
      "Retest included — closure proven",
    ],
    cta: "Scope a pentest",
    href: "/products/pentest",
    featured: false,
  },
  {
    name: "Continuous",
    price: "$2,900",
    unit: "from · per month",
    body: "Runs on every deploy and merge, not on a calendar — the estate watched the way an attacker watches it: always.",
    features: [
      "Runs triggered by deploys & merges",
      "PR review that holds the merge",
      "Findings queue with full history",
      "Retests and regression guards",
    ],
    cta: "Request the platform",
    href: "/demo",
    featured: true,
  },
  {
    name: "Enterprise",
    price: "Custom",
    unit: "retainer · annual",
    body: "The whole estate — apps, APIs, cloud IAM and pull requests — under one engagement, one scope, one evidence ledger.",
    features: [
      "Estate-wide attack-path mapping",
      "Evidence your auditors can trace",
      "Named operator, named agents",
      "Priority queue and retest windows",
    ],
    cta: "Talk to us",
    href: "/enterprise",
    featured: false,
  },
];

const INCLUDED = [
  "Written scope, enforced in code",
  "Kill switch on every run",
  "Evidence sealed by hash",
  "Replayable findings",
  "A report a buyer can read",
];

export function Offers() {
  return (
    <section className="bg-paper-2 relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="max-w-[46rem]">
            <p className="pill-tag">Engagements</p>
            <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
              Buy the proof, not the paperwork.
            </h2>
            <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2">
              Three ways in, one discipline underneath: every finding arrives with
              the evidence that reproduces it — whatever the size of the surface.
            </p>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid md:grid-cols-3 gap-5 lg:gap-6 min-w-0 items-stretch">
          {OFFERS.map((o, i) => (
            <Reveal key={o.name} delay={i * 110} className="min-w-0 h-full">
              <div data-featured={o.featured} className="offer-card h-full flex flex-col p-6 md:p-7 min-w-0">
                {o.featured && (
                  <span className="absolute -top-3 left-6 pill-tag !bg-white">
                    Most chosen
                  </span>
                )}
                <h3 className="font-display font-medium text-[1.25rem] text-ink">{o.name}</h3>
                <div className="mt-4 flex items-baseline gap-2 min-w-0">
                  <p className="offer-price">{o.price}</p>
                  <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">{o.unit}</p>
                </div>
                <p className="mt-3 text-small text-ink-2 leading-relaxed">{o.body}</p>
                <ul className="mt-5 space-y-2.5 flex-1">
                  {o.features.map((f) => (
                    <li key={f} className="flex items-start gap-2.5 text-small text-ink-2 min-w-0">
                      <svg width="14" height="14" viewBox="0 0 16 16" fill="none" className="offer-check mt-1 flex-none" aria-hidden="true">
                        <path d="M3 8.4 6.2 11.6 13 4.8" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
                      </svg>
                      <span className="min-w-0">{f}</span>
                    </li>
                  ))}
                </ul>
                <div className="mt-6">
                  {o.featured ? (
                    <Btn href={o.href} variant="primary" arrow>
                      {o.cta}
                    </Btn>
                  ) : (
                    <Link href={o.href} className="btn btn-ghost">
                      {o.cta}
                    </Link>
                  )}
                </div>
              </div>
            </Reveal>
          ))}
        </div>

        <Reveal delay={150}>
          <div className="mt-8 flex flex-wrap items-center gap-x-6 gap-y-2.5 min-w-0">
            <p className="kicker !text-[0.625rem]">Every engagement includes</p>
            {INCLUDED.map((f) => (
              <span key={f} className="font-mono text-[0.6875rem] text-ink-2">
                {f}
              </span>
            ))}
          </div>
          <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3/70">
            Prices are indicative starting points — every engagement is scoped to your named surface, in writing.
          </p>
        </Reveal>
      </div>
    </section>
  );
}
