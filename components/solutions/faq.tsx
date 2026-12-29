import { Reveal } from "@/components/reveal";
import { Accordion } from "@/components/fx/accordion";

/* Chantier 186-B — the honest answers, alive. FaqBlock's exact grammar
   (visible questions + the matching FAQPage JSON-LD, chantier 126) with
   the Accordion primitive in place of the <details> rows: one row open at
   a time, a measured height transition, full keyboard support. The q/a
   text is passed from the page, unchanged. */

export function SolutionsFaq({
  items,
  id,
  railLabel,
}: {
  items: { q: string; a: string }[];
  /** section rail hooks (chantier 186 — the right-edge dots) */
  id?: string;
  railLabel?: string;
}) {
  const faqJsonLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
  return (
    <section id={id} data-rail-section={railLabel} className="bg-paper hairline-b">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(faqJsonLd) }}
      />
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions, answered</p>
            <h2 className="display-3">
              The honest answers.
            </h2>
          </Reveal>
          <Reveal delay={100}>
            <Accordion items={items} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}
