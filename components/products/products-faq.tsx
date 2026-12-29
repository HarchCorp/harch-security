/* Chantier 186 — the products FAQ, alive. Same section, same copy and the
   same FAQPage JSON-LD the shared FaqBlock emits; the static <details> rows
   become the Accordion (one open at a time, measured height, keyboard
   support). Server component — the Accordion carries its own client logic. */

import { Reveal } from "@/components/reveal";
import { Accordion } from "@/components/fx/accordion";

export function ProductsFaq({
  items,
  kicker = "Questions, answered",
  heading = "The honest answers.",
  note,
  id,
  railLabel,
}: {
  items: { q: string; a: string }[];
  kicker?: string;
  heading?: string;
  note?: string;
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
    <section
      id={id}
      data-rail-section={railLabel}
      className="bg-paper hairline-b"
    >
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(faqJsonLd) }}
      />
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">{kicker}</p>
            <h2 className="display-3">{heading}</h2>
            {note && <p className="mt-5 text-body muted-2 max-w-sm">{note}</p>}
          </Reveal>
          <Reveal delay={100}>
            <Accordion items={items} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}
