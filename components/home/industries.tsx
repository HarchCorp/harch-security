import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";

/* Industries (chantier 181) — the surfaces that get attacked, carried by
   the real credited photography of the v1 media library (Wikimedia /
   Unsplash, credits ledger in /media). Each tile links to the sector's
   honest entry point; sectors without a dedicated page land on the
   solutions hub. */

const INDUSTRIES: { img: string; label: string; href: string }[] = [
  { img: "/media/img/ind-financial-services.jpg", label: "Financial services", href: "/solutions/fintech" },
  { img: "/media/img/ind-healthcare.jpg", label: "Healthcare", href: "/solutions/healthcare" },
  { img: "/media/img/ind-public-sector.jpg", label: "Public sector", href: "/government" },
  { img: "/media/img/ind-retail-ecommerce.jpg", label: "Retail & e-commerce", href: "/solutions/web-app" },
  { img: "/media/img/ind-small-medium-business.jpg", label: "Startups & SMB", href: "/solutions/startups" },
  { img: "/media/img/ind-transportation-logistics.jpg", label: "Transport & logistics", href: "/solutions" },
  { img: "/media/img/ind-energy-utilities.jpg", label: "Energy & utilities", href: "/solutions" },
  { img: "/media/img/ind-manufacturing.jpg", label: "Manufacturing", href: "/solutions" },
  { img: "/media/img/ind-education.jpg", label: "Education", href: "/solutions" },
];

export function Industries() {
  return (
    <section className="bg-paper relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="flex flex-wrap items-end justify-between gap-4 min-w-0">
            <div className="min-w-0">
              <p className="pill-tag">Industries</p>
              <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
                Built for the surfaces
                <br />
                that get attacked.
              </h2>
            </div>
            <Link
              href="/solutions"
              className="inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-[#2244ee] hover:text-[#1a35c7] transition-colors"
            >
              All solutions <ArrowRight className="h-3.5 w-3.5" />
            </Link>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-5 min-w-0">
          {INDUSTRIES.map((ind, i) => (
            <Reveal key={ind.label} delay={(i % 3) * 90} className="min-w-0">
              <Link href={ind.href} className="group block min-w-0">
                <div className="media-frame aspect-[4/3]">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img src={ind.img} alt={`${ind.label} photograph`} loading="lazy" className="duo-img" />
                  <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                  <div aria-hidden="true" className="photo-scrim" />
                  <div className="absolute left-4 bottom-3.5 z-[3] flex items-center gap-2 min-w-0">
                    <p className="font-display font-medium text-[0.9375rem] md:text-[1.0625rem] text-white leading-tight">
                      {ind.label}
                    </p>
                    <ArrowRight className="h-3.5 w-3.5 text-white/80 transition-transform duration-200 group-hover:translate-x-1" />
                  </div>
                </div>
              </Link>
            </Reveal>
          ))}
        </div>

        <Reveal delay={120}>
          <p className="mt-6 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
            Photography — Wikimedia Commons / Unsplash, credited in the media ledger
          </p>
        </Reveal>
      </div>
    </section>
  );
}
