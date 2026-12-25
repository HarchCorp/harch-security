import type { Metadata } from "next";
import { ContactForm } from "@/components/contact-form";
import { Reveal } from "@/components/reveal";
import { Signal } from "@/components/ui";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Contact",
  description:
    "Request pilot access, book a walkthrough, or ask the hard questions. The founder reads everything.",
  alternates: { canonical: "/contact" },
};

export default function Contact() {
  return (
    <>
      <section className="bg-dots-paper hairline-b">
        <div className="container-h pt-16 lg:pt-24 pb-14 max-w-4xl">
          <Reveal>
            <p className="kicker flex items-center gap-3 mb-6">
              <Signal size={14} tone="ink-3" />
              Contact — pilot cohort 01 opens early 2027
            </p>
            <h1 className="display-1">
              Tell us what you&apos;re defending.
              <br />
              <span className="text-[#3f3f46]">We&apos;ll tell you how we&apos;d attack it.</span>
            </h1>
            <p className="mt-7 text-[1.125rem] leading-[1.65] text-ink-2 max-w-2xl">
              Pilot requests, walkthroughs, incidents, hard questions — one form, one inbox, and
              a founder who reads all of it. Expect a real answer, not a sequence.
            </p>
          </Reveal>
        </div>
      </section>

      <section className="bg-paper hairline-b">
        <div className="container-h pt-10 lg:pt-14 pb-section grid lg:grid-cols-[1.5fr_1fr] gap-12 items-start">
          <Reveal>
            <ContactForm />
          </Reveal>

          <Reveal delay={120} className="flex flex-col gap-6">
            <div className="panel-raised p-6">
              <p className="kicker mb-3">Direct lines</p>
              <p className="text-[0.9375rem] text-ink-2 leading-relaxed">
                Email —{" "}
                <a href={`mailto:${SITE.email}`} className="link-h">
                  {SITE.email}
                </a>
                <br />
                For incidents, put <span className="code-inline">INCIDENT</span> in the subject —
                it jumps the queue.
              </p>
            </div>
            <div className="panel-raised p-6">
              <p className="kicker mb-3">What happens next</p>
              <ol className="!my-0 !list-none !pl-0">
                {[
                  "You send this form (or an email — both work).",
                  "You get a reference, and a human reply — usually within two business days.",
                  "If it's a fit: a call about your application, scope, and the pilot terms. If it isn't: we say so honestly.",
                ].map((t, i) => (
                  <li key={i} className="relative pl-8 mb-3 last:mb-0 text-[0.875rem] text-ink-2 leading-relaxed">
                    <span className="absolute left-0 top-0.5 font-mono text-[0.6875rem] text-ink-3">
                      {String(i + 1).padStart(2, "0")}
                    </span>
                    {t}
                  </li>
                ))}
              </ol>
            </div>
            <div className="panel-raised p-6">
              <p className="kicker mb-3">Before you write</p>
              <p className="text-[0.875rem] text-ink-2 leading-relaxed">
                Two pages that answer most questions first:{" "}
                <a href="/status" className="link-h">what actually exists today</a>, and{" "}
                <a href="/guides/choosing-an-ai-pentest-vendor" className="link-h">
                  how to evaluate any vendor — us included
                </a>
                . If a claim of ours doesn&apos;t survive that guide, tell us that.
              </p>
            </div>
          </Reveal>
        </div>
      </section>
    </>
  );
}
