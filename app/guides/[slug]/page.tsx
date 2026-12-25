import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { GuideReader } from "@/components/reading/guide";
import { GUIDES, getArticle } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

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
    alternates: { canonical: `/guides/${article.slug}` },
    openGraph: {
      type: "article",
      title: article.title,
      description: article.dek,
      publishedTime: article.date,
      url: `${SITE.url}/guides/${article.slug}`,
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
    mainEntityOfPage: `${SITE.url}/guides/${article.slug}`,
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <GuideReader data={article} index={index} total={GUIDES.length} />
    </>
  );
}
