import { getTranslations } from "next-intl/server";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection } from "@/components/site/page-kit";
import { ContactForm } from "@/components/site/contact-form";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "contact.meta", "/contact");
}

export default async function ContactPage() {
  const t = await getTranslations("contact");
  const channels = t.raw("channels.items") as Array<{
    title: string;
    body: string;
    href?: string;
  }>;

  return (
    <>
      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      <LightSection label={t("channels.label")} title={t("channels.title")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {channels.map((channel) => (
            <div key={channel.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {channel.title}
              </h3>
              <p className="mt-3 text-caption xl:text-body leading-relaxed text-neutral-600">
                {channel.body}
              </p>
              {channel.href && (
                <a
                  href={channel.href}
                  target="_blank"
                  rel="noreferrer"
                  className="mt-6 inline-flex items-center gap-2 font-mono text-label uppercase tracking-widest text-sky-700 hover:text-neutral-950"
                >
                  github.com/HarchCorp →
                </a>
              )}
            </div>
          ))}
        </div>
      </LightSection>

      <LightSection bg="neutral-50" label={t("form.label")}>
        <ContactForm />
      </LightSection>
    </>
  );
}
