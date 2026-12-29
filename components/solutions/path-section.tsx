import { Reveal } from "@/components/reveal";
import { SituationPath, type PathStep } from "@/components/fx/situation-path";
import { pad2 } from "@/lib/reading";

/* The path section — every solutions audience page carries one animated
   strip: the sequence this page's situation actually runs in, labels drawn
   from the page's own copy. The exhibit framing keeps it a designed
   moment, not a diagram floating in whitespace. */
export function PathSection({
  eyebrow,
  title,
  accent,
  steps,
  foot,
  id,
  railLabel,
}: {
  eyebrow: string;
  title: string;
  accent?: string;
  steps: PathStep[];
  foot: string;
  /** section rail hooks (chantier 186 — the right-edge dots) */
  id?: string;
  railLabel?: string;
}) {
  return (
    <section id={id} data-rail-section={railLabel} className="bg-paper hairline-b">
      <div className="container-h py-10 lg:py-12">
        <Reveal className="max-w-2xl mb-9">
          <p className="kicker kicker-acid mb-5 flex items-center gap-3">
            <span aria-hidden="true" className="inline-block w-[7px] h-[7px] bg-acid shrink-0" />
            {eyebrow}
          </p>
          <h2 className="display-3">
            {title}
            {accent && (
              <>
                <br />
                <span className="muted">{accent}</span>
              </>
            )}
          </h2>
        </Reveal>
        <Reveal delay={110}>
          <figure className="exhibit m-0 not-prose">
            <div className="exhibit-cap">
              <span>
                <span className="ex-n">The situation path</span>
              </span>
              <span>sequence · {pad2(steps.length)} steps</span>
            </div>
            <div className="px-4 lg:px-10 py-7 lg:py-9 bg-paper overflow-x-auto">
              {/* meta kept in the exhibit-cap only — the in-SVG duplicate read as
                  a stray debug label on every route (chantier 141 D-03) */}
              <SituationPath steps={steps} />
            </div>
            <figcaption className="exhibit-foot">{foot}</figcaption>
          </figure>
        </Reveal>
      </div>
    </section>
  );
}
