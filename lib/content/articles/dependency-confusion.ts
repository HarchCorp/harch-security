import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "dependency-confusion",
  kind: "writing",
  category: "NOTES FROM THE LAB / SUPPLY CHAIN",
  title: "Dependency confusion: when your package manager trusts a stranger.",
  dek: "Your build tool resolves names, not intent — and anyone can register the name your private package forgot to claim.",
  date: "2026-12-19",
  readingMinutes: 9,
  keyPoints: [
    "Package managers resolve by name and version, with version priority over provenance. When the same name exists privately and publicly, a stranger's `9.9.9` beats your private `2.3.0`.",
    "Alex Birsan's 2021 research — public, cited below — named the class: register an internal-only name publicly, publish an inflated version, wait for CI to install it. Disclosed responsibly through bug bounty programs.",
    "A private registry is a location, not an identity. An unscoped internal name is an unclaimed seat in a public room, and public registration is free.",
    "Coding agents that suggest and run installs widen the surface: from developer typos to model hallucinations. Typosquats like `pdfkitt` versus `pdfkit` — and names that only exist because an LLM invented them.",
    "The defense stack: internal namespacing, defensive public registration, one-index proxies (no `--extra-index-url`), committed lockfiles, provenance and signature verification at install time.",
  ],
  sections: [
    { type: "h2", text: "The resolution is the vulnerability" },
    {
      type: "p",
      text: "Your package manager does not know what you meant. It knows a name, a version constraint, and a list of sources — and it resolves against all of them, mechanically. The entire class of dependency confusion lives inside that gap between **intent** and **resolution**.",
    },
    {
      type: "p",
      text: "Here is the setup that manufactures the bug. A company publishes `checkout-utils` to a private registry — Artifactory, an internal npm service, a private PyPI mirror. The name is never registered publicly, because why would you register a package nobody should be able to see? Meanwhile the build configuration lists both the private feed and the public registry as sources. Resolution now spans two worlds, and it prefers **version priority, not provenance**: a public package with the same name and a higher version number wins the install.",
    },
    {
      type: "code",
      lang: "jsonc",
      code: `// package.json (illustrative)
{
  "name": "checkout-service",
  "dependencies": {
    "checkout-utils": "^2.3.0"
  }
}

// resolution, as the package manager sees it:
//   private registry -> checkout-utils@2.3.0  (yours)
//   public registry  -> checkout-utils@9.9.9  (a stranger's)
//   winner           -> the higher version, regardless of origin`,
      caption: "Illustrative only. An unscoped name that exists only in your private registry is an unclaimed seat in a public room.",
    },
    {
      type: "p",
      text: "The attacker's move is boring, which is what makes it dangerous: register the name publicly, publish version `9.9.9`, and wait. Installation is free, automated, and requires only an email address on most public registries. The next build that resolves the name picks the stranger's code — and runs it as the build, with the build's credentials.",
    },
    { type: "h2", text: "What Birsan demonstrated" },
    {
      type: "p",
      text: "The class was named in February 2021, when Alex Birsan published [Dependency Confusion: How I Hacked Apple, Microsoft and Dozens of Other Companies](https://medium.com/@alex.birsan/dependency-confusion-4ce570706b0b) — real, public research, and the reference everyone means when they say **dependency confusion**. Working through responsible disclosure and bug bounty programs, he registered public packages whose names matched internal-only private packages at dozens of companies, published them with inflated version numbers, and let CI pipelines do the rest.",
    },
    {
      type: "p",
      text: "The payloads were deliberately restrained, and that restraint is worth copying as a methodology: a post-install script that ran during CI and reported back the least evidence needed to prove execution — a hostname, a directory path — and nothing more. The goal was proof of code execution, not data theft, and the affected companies paid bounties for the demonstration.",
    },
    {
      type: "p",
      text: "The lasting lesson is not the payloads. It is that **a package's identity is a string pair — name and version — and anyone can claim an unclaimed string.** The package manager had no mechanism for asking `is this the checkout-utils we meant?` because identity in the resolution protocol is not tied to origin at all.",
    },
    { type: "h2", text: "The resolution rules, stated plainly" },
    {
      type: "p",
      text: "Every registry ecosystem expresses the confusion window slightly differently, but the rules reduce to the same few lines:",
    },
    {
      type: "ul",
      items: [
        "**Unscoped names are global names.** In npm, anything not under a `@scope` competes in exactly one namespace: the public one. Your private `checkout-utils` lives there in spirit whether or not you ever registered it.",
        "**Version wins over origin.** Pip, given multiple indexes, considers what all of them offer and installs the best version it finds; npm feeds with upstream sources behave the same way for a higher public version. Your private `2.3.0` loses to a public `9.9.9` on version comparison alone.",
        "**`--extra-index-url` is not a fence.** For Python, adding your private index as `extra` invites exactly this comparison instead of preventing it. The safe pattern is a single internal proxy that serves public packages selectively and refuses to shadow internal names.",
        "**Post-install code runs as the build.** The moment resolution picks the wrong package, arbitrary code executes inside your CI — with your registry credentials, your cloud credentials, your source checkout.",
      ],
    },
    {
      type: "callout",
      tone: "warn",
      title: "Private registry is not private name",
      text: "A package's location is not its identity. Until the name is either scoped internally or claimed publicly, it is a gap in your perimeter — one that anyone can walk through for free, from a laptop, with no interaction from you. The vulnerability is not in your code; it is in the absence of a registration.",
    },
    { type: "h2", text: "The modern twist: agents that install" },
    {
      type: "p",
      text: "The 2021 version of this attack needed the victim to have an unclaimed internal name. The 2026 version needs only a plausible suggestion. Coding agents — Cursor, Claude Code, Copilot — propose package names all day, and in many workflows they run the install themselves. An attacker no longer needs your internal names; they need the model to dream one up.",
    },
    {
      type: "p",
      text: "Typosquatting has an LLM-native cousin. Register `pdfkitt` and wait for a model that means `pdfkit` to suggest it; register the plausible-sounding wrapper name a model invents when asked to do something adjacent to a real library. Security researchers have begun calling the pattern **slopsquatting** — registering names that LLMs hallucinate, betting an agent (or a hurried developer) will resolve them. The typo used to be the developer's; now it can be manufactured at the suggestion layer.",
    },
    {
      type: "p",
      text: "Notice the asymmetry. **Classic supply chain attacks targeted developers who make mistakes; agent-assisted installs industrialize the mistake** — the same wrong suggestion recurs thousands of times a day, and an agent that resolves a name successfully has no built-in reason to question it. Resolution success is not safety; it is just a successful DNS-and-registry lookup.",
    },
    {
      type: "p",
      text: "On our own roadmap — pre-launch, so this is direction, not a shipped feature — is a dependency guard: a check that runs before any install an agent proposes, comparing the candidate name against the project's known-good manifests, edit distance from popular packages, publication age, and provenance signals. The goal is not to block installs; it is to make the agent **ask the human** at exactly the moment the risk profile changes. An agent that proposes an install should carry the burden of checking the name, the way a careful engineer would.",
    },
    { type: "h2", text: "Defenses, in order of leverage" },
    {
      type: "ul",
      items: [
        "**Namespace everything internally.** `@meridian/checkout-utils` cannot be confused with a public name, because the scope belongs to your organization. This is the single highest-leverage fix in npm; the equivalents elsewhere are prefixed internal names for Python and module paths on your own domain for Go.",
        "**Defensively register your names.** Claim the unscoped variants of your internal package names on the public registries and publish inert stubs. It costs minutes and closes the exact door Birsan walked through.",
        "**One index, proxied.** Route all resolution through a single internal registry that pulls public packages selectively and is configured to refuse shadowing internal names. Kill `--extra-index-url` in Python; use scope mappings in npm.",
        "**Commit lockfiles, and treat additions as reviewable events.** Lockfiles pin resolution for existing dependencies — they do nothing the first time a new name enters the manifest. That first install is the moment to check provenance.",
        "**Verify provenance, not popularity.** [npm provenance statements](https://docs.npmjs.com/generating-provenance-statements) and [Sigstore](https://sigstore.dev/) signatures tie a package to the CI that built it. Download counts and age prove nothing about intent — a freshly registered name with a signature is at least accountable; one without is not.",
      ],
    },
    {
      type: "code",
      lang: "ini",
      code: `# .npmrc — scope mapping keeps internal names internal (illustrative)
@meridian:registry=https://npm.internal.meridian/

# pip.conf — ONE index, the internal proxy (illustrative)
[global]
index-url = https://pypi.internal.meridian/simple
# note: no extra-index-url. One front door, one resolver.`,
      caption: "Illustrative configuration. The pattern in both ecosystems is the same: one resolution path, and internal names that cannot exist publicly.",
    },
    {
      type: "p",
      text: "If you audit one thing this week, make it resolution configuration: check whether a public package could shadow an internal name in your setup, and check what an agent-driven install can add without a human in the loop. [CWE-829](https://cwe.mitre.org/data/definitions/829.html) — inclusion of functionality from an untrusted control sphere — is the umbrella here, and [OpenSSF](https://openssf.org/) coordinates most of the current best practice.",
    },
    { type: "h2", text: "Trust is a name-resolution problem now" },
    {
      type: "p",
      text: "Dependency confusion is the supply-chain expression of a theme that runs through this whole series: **systems that resolve identifiers without verifying intent.** IDOR is an object identifier resolved without an ownership check. SSRF is a URL resolved without a destination check. Dependency confusion is a package name resolved without an origin check. The fix, every time, is to bind resolution to a claim someone verified — an owner, a network boundary, a provenance statement.",
    },
    {
      type: "p",
      text: "We write these notes because the reasoning is what we are encoding into Harch's agents: an agent that proposes or installs a dependency should be able to say **why this name, from this source, is the one you meant** — or escalate before the install happens. Nothing in this note is novel research; the class is public, the citations are real, and the fictional Meridian exists so the examples can be concrete without claiming a single real-world target was ever touched.",
    },
  ],
  sources: [
    {
      label: "Alex Birsan — Dependency Confusion: How I Hacked Apple, Microsoft and Dozens of Other Companies (2021)",
      href: "https://medium.com/@alex.birsan/dependency-confusion-4ce570706b0b",
    },
    {
      label: "CWE-829: Inclusion of Functionality from Untrusted Control Sphere",
      href: "https://cwe.mitre.org/data/definitions/829.html",
    },
    { label: "OpenSSF — Open Source Security Foundation", href: "https://openssf.org/" },
    { label: "npm — Generating provenance statements", href: "https://docs.npmjs.com/generating-provenance-statements" },
    { label: "Sigstore — signing and verification for dependencies", href: "https://sigstore.dev/" },
  ],
  faq: [
    {
      q: "We use a private registry — are we protected?",
      a: "Only if the name is protected, not just the artifact. If your private registry serves an unscoped name that you never claimed publicly, and your resolver can also see a public registry — directly or through upstream sources — then a public stranger with a higher version number can win the install. The test is simple: try to resolve one of your internal-only names as if it were public, and see which source answers.",
    },
    {
      q: "What is slopsquatting?",
      a: "Registering package names that large language models commonly hallucinate. Attackers collect the plausible-but-nonexistent package names that coding assistants suggest, register them on public registries, and wait for an agent or a developer to resolve one. It is typosquatting aimed at model output instead of human typos — and it works precisely because a successful resolution looks identical to a correct one.",
    },
    {
      q: "Does a lockfile prevent dependency confusion?",
      a: "For what is already pinned, yes — a committed lockfile freezes resolution to exact versions and integrity hashes. It does nothing for a new name entering the manifest, which is exactly the path an agent-driven install takes. Pair lockfiles with a resolution-time check: internal scope mapping, a single proxied index, and provenance verification for anything new.",
    },
  ],
  related: [
    {
      href: "/writing/ssrf-the-door-to-your-cloud",
      label: "SSRF: the door that opens onto your cloud",
      note: "Trust resolved by destination, this time in your runtime",
    },
    {
      href: "/writing/anatomy-of-an-idor",
      label: "Anatomy of an IDOR",
      note: "Trust resolved by identifier, without an owner",
    },
    {
      href: "/platform/code-review",
      label: "Harch code review",
      note: "Where dependency changes should get a second look",
    },
  ],
};

export default article;
