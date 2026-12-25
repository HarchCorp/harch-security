import type { Metadata } from "next";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight, Btn } from "@/components/ui";
import { GUIDES } from "@/lib/content/articles";

export const metadata: Metadata = {
  title: "Field guides",
  description:
    "Pentesting, continuous security and cloud attack paths — explained with sources. Vendor-neutral field guides from the team building Harch.",
  alternates: { canonical: "/guides" },
};

function dateFmt(iso: string) {
  return new Date(iso + "T00:00:00Z").toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
    timeZone: "UTC",
  });
}

export default function GuidesIndex() {
  return (
    <>
      <section className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-24 pb-14 max-w-4xl">
          <Reveal>
            <p className="kicker mb-6">Field guides — explained with sources</p>
            <h1 className="display-1">
              The methods, without
              <br />
              <span className="text-[#44403a]">the magic tricks.</span>
            </h1>
            <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">
              Long-form, vendor-neutral guides to the security testing methods we are encoding
              into Harch. Read them critically — half of them were written to be used against us.
            </p>
          </Reveal>
        </div>
      </section>

      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <div className="grid md:grid-cols-2 gap-5">
            {GUIDES.map((g, i) => (
              <Reveal key={g.slug} delay={i * 80}>
                <Link
                  href={`/guides/${g.slug}`}
                  className="group panel p-7 h-full flex flex-col hover:border-hairline-2 hover:-translate-y-1 transition-all duration-300"
                >
                  <p className="kicker kicker-acid mb-4">{g.category}</p>
                  <p className="font-display text-[1.25rem] text-ink leading-tight">{g.title}</p>
                  <p className="mt-3 text-small muted-2 leading-relaxed">{g.dek}</p>
                  <p className="mt-auto pt-6 flex items-center justify-between gap-4">
                    <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                      {dateFmt(g.date)} · {g.readingMinutes} min
                    </span>
                    <ArrowRight className="text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1 shrink-0" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>

          <Reveal delay={200} className="mt-14 hairline-t pt-10">
            <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
              <div className="max-w-xl">
                <p className="kicker mb-3">Where Harch fits</p>
                <p className="text-body muted-2">
                  The guides describe the methods. The platform pages describe how we are building
                  them into autonomous agents — and the status page states what exists today.
                </p>
              </div>
              <div className="flex gap-3 shrink-0">
                <Btn href="/platform" variant="ghost">The platform</Btn>
                <Btn href="/status" variant="ghost">Status</Btn>
              </div>
            </div>
          </Reveal>
        </div>
      </section>
    </>
  );
}
