import type { Metadata } from "next"
import { SectionLabel, SectionTitle, PrimaryCta, SecondaryCta } from "@/components/site/brand"

export const metadata: Metadata = {
  title: "Contact",
  description:
    "Contact Harch Security. Direct contact channels are being established during the engineering phase — reach the project through HarchCorp on GitHub.",
}

export default function ContactPage() {
  return (
    <>
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">Contact</p>
          <h1 className="max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            Channels are being established.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            Harch Security is in its engineering phase. We have deliberately
            not published phone numbers, addresses or a commercial email —
            inventing them would be dishonest. What exists today is the
            engineering program and the organization around it.
          </p>
        </div>
      </section>

      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Reach the project</SectionLabel>
          <SectionTitle>Two honest channels</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2">
            <div className="rounded-2xl border border-neutral-200 bg-white p-8">
              <h3 className="text-lg font-bold text-neutral-950">HarchCorp on GitHub</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                The engineering program is public-adjacent: the organization
                page and this project&apos;s repository host the current state
                of the work.
              </p>
              <a
                href="https://github.com/HarchCorp"
                target="_blank"
                rel="noreferrer"
                className="mt-6 inline-flex items-center gap-2 border border-neutral-300 px-8 py-4 text-sm font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100"
              >
                github.com/HarchCorp
              </a>
            </div>
            <div className="rounded-2xl border border-neutral-200 bg-neutral-50 p-8">
              <h3 className="text-lg font-bold text-neutral-950">Direct channels — planned</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                Professional contact channels (email, phone, registered
                address) will be published when the company is formally
                established. We will not publish placeholder contact
                information before it is real.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6 text-center">
          <SectionLabel>For whom</SectionLabel>
          <h2 className="mx-auto max-w-2xl text-2xl font-bold tracking-tight text-white md:text-4xl">
            Technology organizations that need security outcomes they can
            verify.
          </h2>
          <div className="mt-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
            <PrimaryCta href="/capabilities">Review capabilities</PrimaryCta>
            <SecondaryCta href="/technology" dark>
              Inspect the platform
            </SecondaryCta>
          </div>
        </div>
      </section>
    </>
  )
}
