import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  CrossLinker,
  ClosingCta,
  FaqBlock,
} from "@/components/page";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";

/* ============================================================================
   /platform/black-box — the live application, attacked from the outside.
   Every mock below is illustrative; Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Black-box pentest",
  description:
    "Harch's black-box agents attack your live application from the outside — sign in like your users, walk real flows, and prove every finding with replayable evidence.",
  alternates: { canonical: "/platform/black-box" },
};

/* --------------------------------------------------------------- data -- */

const HOW = [
  {
    n: "01",
    title: "Signs in like your users",
    text: "Registers, logs in, resets passwords, uploads files — the agent exercises the real application, not a synthetic mirror.",
  },
  {
    n: "02",
    title: "Replays every candidate",
    text: "Each candidate finding is replayed end to end before it can count. Flaky behavior is investigated or dropped — no maybes in your queue.",
  },
  {
    n: "03",
    title: "Proof, or it isn't reported",
    text: "The finding ships with the exact requests, the impact and the retest plan. If you can't replay it, we didn't do our job.",
  },
];

const SETUP = [
  {
    n: "01",
    title: "Target",
    text: "List the hosts in scope — production, staging or both.",
  },
  {
    n: "02",
    title: "Access",
    text: "Staging credentials stay vaulted; production runs are credential-free by default.",
  },
  {
    n: "03",
    title: "Rules",
    text: "Rate ceilings, forbidden actions and stop conditions — enforced by the run harness, not a policy PDF.",
  },
  {
    n: "04",
    title: "Check",
    text: "Authorization is confirmed in writing before the first probe fires.",
  },
];

const RUN_CONFIG = `new run · target: checkout.meridian.shop
auth          staging (vaulted)
rate ceiling  60 req/min
forbidden     destructive actions
stop          on scope breach`;

const EXPLOIT_CLASSES = [
  {
    n: "01",
    title: "IDOR & broken object-level authz",
    line: "GET /api/v1/orders/:id — any session",
  },
  {
    n: "02",
    title: "Tenant isolation",
    line: "GET /api/v1/invoices/:id — orgId never checked",
  },
  {
    n: "03",
    title: "Privilege escalation",
    line: "PATCH /api/v1/users/12 — role field accepted",
  },
  {
    n: "04",
    title: "Authentication bypass",
    line: "POST /auth/reset — token works twice",
  },
  {
    n: "05",
    title: "Business-logic flaws",
    line: "checkout total trusted from the client",
  },
  {
    n: "06",
    title: "REST & GraphQL surfaces",
    line: "introspection returns hidden mutations",
  },
];

const CURL_PROOF = `# two sessions, one order — the object-level check is missing
$ curl -H "Authorization: Bearer $TENANT_A" \\
    https://checkout.meridian.shop/api/v1/orders/1043
HTTP/1.1 200 OK

$ curl -H "Authorization: Bearer $TENANT_B" \\
    https://checkout.meridian.shop/api/v1/orders/1043
HTTP/1.1 200 OK        # tenant B reads tenant A's order`;

const ORIGIN: [string, string][] = [
  ["Written in", "src/api/orders.ts:41"],
  ["Merged in", "PR #482"],
  ["Served by", "ECS task checkout-7f3b"],
  ["Closed by", "the retest, not a human's word"],
];

const GUIDES = [
  {
    href: "/guides/ai-penetration-testing",
    kicker: "Field guide · methodology",
    title: "AI penetration testing, without the magic tricks.",
    note: "What the term should mean — what a machine can do to your web app today, and where a human has to start.",
  },
  {
    href: "/guides/continuous-pentesting",
    kicker: "Field guide · operating model",
    title: "Continuous security, proven by retesting.",
    note: "The annual pentest assumed change once a year. This is the operating model that replaces a snapshot with a state.",
  },
  {
    href: "/guides/cloud-attack-paths",
    kicker: "Field guide · cloud",
    title: "Cloud attack paths: map the route, not the alert count.",
    note: "Alert counts change no decisions. Routes an attacker can actually walk tell you what to fix first.",
  },
];

const FAQ = [
  {
    q: "Is this a vulnerability scanner?",
    a: "No. A scanner matches signatures and hands you a ranked list of maybes. Harch's agents exploit intent: they walk the application like an attacker, chain what they find, and replay every candidate before it can count. What doesn't reproduce is dropped, not reported.",
  },
  {
    q: "Can it break things?",
    a: "Every run is boxed. Rate ceilings, forbidden actions and stop conditions are enforced by the run harness — not by a policy PDF — and a kill switch sits on every run. Destructive actions are off by default; the goal is proof of reach, not damage.",
  },
  {
    q: "What about authenticated areas?",
    a: "Staging credentials can be vaulted so the agent exercises logged-in flows exactly like a real user — signup, reset, upload, checkout. Production runs are credential-free by default, and your users' accounts are never touched.",
  },
  {
    q: "When can we run it?",
    a: "The attack engine for live web apps is in the lab today — it's the first capability being built. The pilot cohort opens early 2027; pilot terms are scoped directly with the founder, and the status page tracks the build as it moves.",
  },
];

/* --------------------------------------------------------------- page -- */

export default function BlackBoxPage() {
  return (
    <>
      <PageHero
        kicker="Platform — black-box"
        title="Your live application, under real attack."
        titleAccent="From the outside, like a real adversary."
        sub="Point Harch at a URL. The agent is being built to walk your app like an attacker — sign in, follow flows, chain what it finds — and land every finding with the requests that prove it."
        status={{
          tone: "ok",
          label: "In the lab — first capability",
          note: "The attack engine for live web apps is in active development.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/status" variant="ghost">Platform status</Btn>
          </>
        }
      />

      {/* A — how it attacks */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How it attacks"
            title="Signs in, replays, proves it."
            sub="No credentials to start. No signatures to match. The agent exercises the real application and keeps only what replays."
          />
          <FeatureGrid items={HOW} />
        </div>
      </section>

      {/* B — setup */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Setup"
            title="Point it at a URL."
            accent="Authorized in minutes, in writing."
            sub="Scope, access, rules, check — four steps, all of them enforced by the harness, none of them a PDF."
          />
          <div className="grid lg:grid-cols-[1.15fr_1fr] gap-10 items-start">
            <div className="hairline-t">
              {SETUP.map((s) => (
                <div key={s.n} className="hairline-b">
                  <FeatureRow n={s.n} title={s.title} text={s.text} />
                </div>
              ))}
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24">
              <div className="panel-raised p-6">
                <p className="kicker mb-4">Run config — enforced by the harness</p>
                <pre className="code-block text-[0.75rem]">{RUN_CONFIG}</pre>
                <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  Illustrative — Meridian is a fictional target
                </p>
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* C — the classes scanners can't reach */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The classes scanners can't reach"
            title="Real exploits,"
            accent="not a wall of maybes."
            sub="Scanners match signatures. Attackers — and Harch's agents — exploit intent. The difference is the classes below."
          />
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {EXPLOIT_CLASSES.map((c, i) => (
              <Reveal key={c.n} delay={i * 60}>
                <div className="panel p-5 h-full">
                  <p className="font-mono text-[0.6875rem] text-cream-3 mb-3">{c.n}</p>
                  <p className="font-display text-[1.0625rem] text-cream mb-3">{c.title}</p>
                  <p className="font-mono text-[0.6875rem] text-cream-3 leading-relaxed">{c.line}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Flavor lines are illustrative — Meridian is a fictional target
            </p>
            <p className="mt-4 text-body muted-2 max-w-2xl">
              Signatures find these after someone writes them down. Intent finds them the day they ship.
            </p>
          </Reveal>
        </div>
      </section>

      {/* D — inside one finding */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Inside one finding"
            title="What a finding holds."
            sub="The same anatomy from any way in: the requests that prove it, the trail back to where it was written, and the retest that closes it."
          />
          <Reveal delay={100} className="max-w-5xl">
            <div className="night">
              <div className="rounded-t-[4px] border border-nline bg-night-2 px-5 sm:px-7 py-5 flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3 mb-1.5">
                    Finding 001 — checkout-web
                  </p>
                  <p className="font-display text-[1.1875rem] text-cream">IDOR on /api/v1/orders/:id</p>
                </div>
                <div className="flex flex-wrap gap-2">
                  <Chip tone="critical">cvss 8.2</Chip>
                  <Chip tone="proof">reproduced with proof</Chip>
                </div>
              </div>
              <div className="grid md:grid-cols-2 gap-5 rounded-b-[4px] border border-t-0 border-nline bg-night-2 p-5 sm:p-7">
                <div>
                  <p className="kicker kicker-acid mb-3">The proof — replayable</p>
                  <pre className="code-block text-[0.75rem]">{CURL_PROOF}</pre>
                </div>
                <div>
                  <p className="kicker kicker-acid mb-3">The origin — full lineage</p>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden">
                    {ORIGIN.map(([k, v]) => (
                      <div key={k} className="bg-night px-4 py-3.5">
                        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">{k}</p>
                        <p className="font-mono text-[0.75rem] text-cream mt-1.5 break-words">{v}</p>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      <CrossLinker current="/platform/black-box" />

      {/* guides teaser */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-2xl">
            <p className="kicker mb-4">Field guides</p>
            <h2 className="display-3">
              Read the field guides. <span className="muted">Written for skeptics, not believers.</span>
            </h2>
          </Reveal>
          <div className="grid md:grid-cols-3 gap-4">
            {GUIDES.map((g, i) => (
              <Reveal key={g.href} delay={i * 80}>
                <Link
                  href={g.href}
                  className="group panel p-6 h-full flex flex-col hover:border-hairline-2 transition-colors"
                >
                  <p className="kicker mb-3">{g.kicker}</p>
                  <p className="font-display text-[1.0625rem] text-ink leading-snug">{g.title}</p>
                  <p className="text-small muted-2 mt-2.5 leading-relaxed">{g.note}</p>
                  <p className="mt-auto pt-5 kicker kicker-acid flex items-center gap-2">
                    Read the guide
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <FaqBlock items={FAQ} />
      <ClosingCta
        title="Find it before they do."
        accent="Point Harch at a URL you own."
        sub="The attack engine is in the lab today; the first pilot cohort opens early 2027."
      />
    </>
  );
}
