import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { GuideReader } from "@/components/reading/guide";
import { GUIDES, getArticle } from "@/lib/content/articles";
import { SITE } from "@/lib/site";
import { faqJsonLd, breadcrumbJsonLd } from "@/lib/seo";

export function generateStaticParams() {
  return GUIDES.map((a) => ({ slug: a.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const article = getArticle("guide", slug);
  if (!article) return {};
  return {
    title: article.title,
    description: article.dek,
    alternates: { canonical: `/resources/${article.slug}` },
    openGraph: {
      type: "article",
      title: article.title,
      description: article.dek,
      publishedTime: article.date,
      url: `${SITE.url}/resources/${article.slug}`,
    },
  };
}

export default async function GuidePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = getArticle("guide", slug);
  if (!article) notFound();
  const index = GUIDES.findIndex((a) => a.slug === slug);

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: article.title,
    description: article.dek,
    datePublished: article.date,
    inLanguage: "en",
    author: { "@type": "Organization", name: SITE.name, url: SITE.url },
    publisher: {
      "@type": "Organization",
      name: SITE.name,
      logo: { "@type": "ImageObject", url: `${SITE.url}/brand/mark-light.svg` },
    },
    mainEntityOfPage: `${SITE.url}/resources/${article.slug}`,
  };
  /* the FAQ pairs the reader renders (details/summary) become
     machine-readable too — only when the article carries them */
  const faqLd = article.faq?.length ? faqJsonLd(`/resources/${article.slug}`, article.faq) : null;
  const crumbLd = breadcrumbJsonLd([
    { name: "Field guides", href: "/resources" },
    { name: article.title, href: `/resources/${article.slug}` },
  ]);

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      {faqLd && <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqLd) }} />}
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <GuideReader data={article} index={index} total={GUIDES.length} />
    </>
  );
}
