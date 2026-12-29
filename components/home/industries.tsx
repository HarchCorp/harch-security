"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { Carousel } from "@/components/fx/carousel";
import { Magnetic } from "@/components/fx/magnetic";

/* Industries (chantier 181 → 186: the rail). The nine surfaces leave the
   static grid for a draggable carousel — scroll-snap on touch, mouse-drag
   and arrows on desktop, a progress hairline under the rail. The tiles keep
   the credited photography and gain the hover arrow-slide. */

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
            <Magnetic strength={4}>
              <Link
                href="/solutions"
                className="inline-flex items-center gap-2 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink hover:text-ink-3 transition-colors"
              >
                All solutions <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </Magnetic>
          </div>
        </Reveal>

        <Reveal delay={120} className="mt-10 md:mt-14 min-w-0">
          <Carousel label="09 surfaces — drag or use the arrows" className="min-w-0" itemClass="!w-[min(78vw,300px)] md:!w-[300px]">
            {INDUSTRIES.map((ind) => (
              <Link key={ind.label} href={ind.href} className="group block min-w-0">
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
            ))}
          </Carousel>
        </Reveal>

        <Reveal delay={200}>
          <p className="mt-6 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
            Photography — Wikimedia Commons / Unsplash, credited in the media ledger
          </p>
        </Reveal>
      </div>
    </section>
  );
}
