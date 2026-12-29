import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureRow, HonestyNote, FaqBlock } from "@/components/page";
import { HeroPair, Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PathScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { PathSection } from "@/components/solutions/path-section";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /solutions/cloud — toxic combinations & IAM attack paths.
   This page frames the need: every cloud finding is boring alone and fatal
   in combination. The product page (/products/cloud-security) carries the
   design itself; the cloud graph is planned and labeled as such throughout.
   Chantier 183: the fold carries a real photographic plate, the proof band
   the drawn PathScene — no graph mock, no mini-screens.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Toxic Combinations & IAM Attack Paths in the Cloud | Harch",
  description:
    "One graph across AWS, Azure, GCP and Kubernetes — the toxic combinations and IAM attack paths that actually reach your crown jewels, ranked by what they reach.",
  alternates: { canonical: "/solutions/cloud" },
};

/* A — paths, not counters */
const WHY_PATHS = [
  {
    n: "01",
    title: "Toxic-combination paths",
    text: "An over-privileged role is a low finding. A public endpoint that can reach it is a low finding. Joined, they are a route to customer data — and that route is the only finding that matters.",
  },
  {
    n: "02",
    title: "A live asset & identity graph",
    text: "Exposure, identities, permissions and trust relationships drawn from live policy — not from the architecture diagram nobody has updated since the last acquisition.",
  },
  {
    n: "03",
    title: "Compliance mapped to risk",
    text: "The same graph answers the framework questions: which systems a path crosses, which controls it threads, and what the evidence for each claim is. Mapped, not asserted.",
  },
  {
    n: "04",
    title: "Choke-point remediation",
    text: "Fifty alerts or one cut. Paths are ranked so the cheapest hop that kills the most routes is the fix you are handed — as a diff your engineers merge.",
  },
];

/* B — the sequence, from attach to merged fix */
const SEQUENCE = [
  {
    n: "01",
    title: "Connect read-only",
    text: "One scoped role per cloud account — the kind your provider issues for auditors. No agents to deploy, no daemons, and no write action of any kind, ever.",
  },
  {
    n: "02",
    title: "Build the graph",
    text: "Exposure, identities, permissions and trusts, joined into one estate-wide graph. Drawn from live policy, because interviews are where accuracy goes to die.",
  },
  {
    n: "03",
    title: "Correlate the paths",
    text: "Toxic combinations become multi-hop routes ranked by what they reach — and a path that passes through a proven finding from a live run moves to the top of the queue.",
  },
  {
    n: "04",
    title: "Hand off the fix",
    text: "The choke point as an IAM or terraform diff, tied to the file that declared it. After merge, the retest replays the path — the finding closes when the route dies.",
  },
];

/* D — the surfaces per cloud (planned scope, honestly labeled) */
const SURFACES = [
  {
    cloud: "AWS",
    note: "roles and trust edges carry the story",
    rows: [
      "IAM roles, users and trust policies",
      "S3 exposure and bucket policies",
      "EC2, ECS, EKS and Lambda workloads",
      "VPC endpoints and public listeners",
    ],
  },
  {
    cloud: "Azure",
    note: "identity is the perimeter",
    rows: [
      "Entra ID identities and app registrations",
      "RBAC assignments and managed identities",
      "Storage, Key Vault and SQL exposure",
      "AKS clusters and ingress paths",
    ],
  },
  {
    cloud: "Google Cloud",
    note: "service accounts, all the way down",
    rows: [
      "IAM bindings and service-account impersonation",
      "GCS, BigQuery and Secret Manager exposure",
      "GKE and Workload Identity federation",
      "Cross-project trust edges",
    ],
  },
];

const FAQ = [
  {
    q: "How much access does Harch need to map an estate?",
    a: "One read-only role per cloud account — the kind your provider issues for auditors. No agents, no daemons, and no write action of any kind, ever. The graph is built from what the policy surfaces to a reader; every fix comes back as a diff your engineers merge. Harch proposes; you dispose.",
  },
  {
    q: "We already run a CSPM. What does this add?",
    a: "Counters, mostly. A CSPM can tell you misconfigurations exist; it cannot tell you which ones combine into a route to customer data. Harch is being built to correlate those findings into ranked attack paths, so the first fix you make is the one that cuts a route — not the one with the loudest severity label.",
  },
  {
    q: "When does cloud mapping actually work?",
    a: "It is planned, not live. The cloud graph ships after the core attack loop proves out with the pilot cohort — web, API and code first, then the estate. We would rather show you a labeled design target than sell a roadmap slide dressed as a product.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "Cloud toxic combinations", href: "/solutions/cloud" },
]);

/* Closing — the money band, with the walkthrough as the door: the primary
   CTA is "Book a call" → /demo (the session page), per this page's brief. */
function CloseBand({
  title,
  accent,
  sub,
  secondary,
}: {
  title: string;
  accent?: string;
  sub: string;
  secondary: { label: string; href: string };
}) {
  return (
    <>
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
      <section className="night bg-night relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            {title}
            {accent && (
              <>
                <br />
                <span className="text-cream-3">{accent}</span>
              </>
            )}
          </h2>
          <p className="mt-5 text-body muted-2 max-w-xl mx-auto">{sub}</p>
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Btn href="/demo" dots>Book a call</Btn>
            <Btn href={secondary.href} variant="ghost">{secondary.label}</Btn>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
        </div>
      </section>
    </>
  );
}

export default function CloudSolutionPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — cloud toxic combinations"
        title="See the attack paths"
        titleAccent="that actually reach your data."
        sub="One graph across AWS, Azure, GCP and Kubernetes — the paths that end at your crown jewels."
        status={{
          tone: "neutral",
          label: "Planned — after the core loop",
          note: "read-only roles in, diffs out; no agents, no write access",
        }}
        ctas={<HeroPair primary="Book a call" primaryHref="/demo" />}
        visual={
          /* the fold plate — the estate under test as real photography
             (the cloud hall, credited), the duotone treatment, the read-only
             promise riding as the caption (chantier 183) */
          <PhotoFrame
            src="/media/img/cat-data.jpg"
            alt="Cloud infrastructure photograph"
            tint="soft"
            scrim
            priority
            className="aspect-[16/10]"
          >
            <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
              read-only roles in · diffs out
            </p>
          </PhotoFrame>
        }
      />

      {/* THE PATH — from a read-only role to a merged fix */}
      <PathSection
        eyebrow="The path — from a read-only role to a merged fix"
        title="The estate answers in one sequence,"
        accent="and it starts with no write access at all."
        steps={[
          { label: "Connect", sub: "read-only role" },
          { label: "The graph", sub: "assets & identities" },
          { label: "The paths", sub: "ranked by reach" },
          { label: "The fix", sub: "handed off as a diff" },
        ]}
        foot="Illustrative — the cloud sequence. The graph is planned; the grammar is fixed: read-only in, diff out."
      />

      {/* A — paths, not counters */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Why paths"
            title="Paths, not counters."
            accent="Ranked by what they reach."
            sub="Cloud tools count misconfigurations; attackers walk combinations. Harch is being built to close that gap with one asset and identity graph — four things change when the finding is a path:"
          />
          <div className="grid md:grid-cols-2 gap-5">
            {WHY_PATHS.map((f, i) => (
              <Reveal key={f.n} delay={i * 80}>
                <div className="panel p-6 h-full">
                  <p className="font-mono text-[0.75rem] text-ink-3">{f.n}</p>
                  <p className="mt-3 font-display text-[1.0625rem] text-ink">{f.title}</p>
                  <p className="mt-2 text-small muted-2 leading-relaxed">{f.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* B — from a read-only role to a merged fix */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How a mapping runs"
            title="From a read-only role"
            accent="to a merged fix."
            sub="Four steps, the same for a three-account startup and a hundred-account estate — the sequence does not change for scale, the graph just gets wider."
          />
          <div className="max-w-3xl hairline-t">
            {SEQUENCE.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* C — from alert volume to proven attack paths */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Volume vs. reach"
            title="From alert volume"
            accent="to proven attack paths."
            sub="A queue of standalone alerts cannot tell you what to fix first. A verified path can — the internet-facing app, the over-privileged role, the exports bucket, and the cheapest cut that kills the route."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper max-w-5xl mx-auto">
              <PathScene className="absolute inset-0 w-full h-full" />
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the route, drawn: a packet rides it end to end, and only the hops that reproduce count
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      {/* D — the surfaces per cloud */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Planned coverage"
            title="What Harch maps across"
            accent="AWS, Azure, and Google Cloud."
            sub="Three clouds and one orchestrator, designed as one graph — so a path that crosses providers stops at your border, not at a vendor&rsquo;s."
          />
          <div className="grid md:grid-cols-3 gap-5">
            {SURFACES.map((c, i) => (
              <Reveal key={c.cloud} delay={i * 80}>
                <div className="panel p-6 h-full">
                  <p className="font-mono text-[0.75rem] tracking-[0.12em] uppercase text-ink">{c.cloud}</p>
                  <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">{c.note}</p>
                  <ul className="mt-4 flex flex-col gap-2.5">
                    {c.rows.map((r) => (
                      <li key={r} className="flex gap-2.5 text-small muted-2 leading-relaxed">
                        <span className="mt-[0.45rem] w-[5px] h-[5px] bg-ink-2 shrink-0" aria-hidden="true" />
                        {r}
                      </li>
                    ))}
                  </ul>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220}>
            <div className="mt-5 panel p-6">
              <p className="font-display text-[1.0625rem] text-ink">
                Kubernetes, across all three — the same graph.
              </p>
              <p className="mt-2 max-w-3xl text-small muted-2 leading-relaxed">
                RBAC, service accounts, network policies and ingress joined into the graph, so a path
                that hops from a pod to a bucket stays one path — not three separate alert queues.
              </p>
            </div>
          </Reveal>
          <Reveal delay={260}>
            <p className="mt-8 flex flex-wrap items-center gap-x-3 gap-y-2 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              This page frames the need — the design lives on the product page:
              <Link
                href="/products/cloud-security"
                className="group inline-flex items-center gap-2 text-ink hover:underline underline-offset-4"
              >
                Cloud attack paths
                <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="The cloud graph is planned — it ships after the core attack loop proves out with cohort 01. Nothing on this page is sold as live today." />

      <FaqBlock items={FAQ} />

      <CloseBand
        title="Know the path."
        accent="Close the risk."
        sub="Tell us how many accounts, clouds and acquisitions deep you are. The walkthrough runs read-only on the estate you pick — scope in writing."
        secondary={{ label: "The cloud product", href: "/products/cloud-security" }}
      />
    </>
  );
}
