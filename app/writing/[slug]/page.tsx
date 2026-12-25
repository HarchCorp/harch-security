import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { EssayReader } from "@/components/reading/essay";
import { WRITING, getArticle } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

export function generateStaticParams() {
  return WRITING.map((a) => ({ slug: a.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const article = getArticle("writing", slug);
  if (!article) return {};
  return {
    title: article.title,
    description: article.dek,
    alternates: { canonical: `/writing/${article.slug}` },
    openGraph: {
      type: "article",
      title: article.title,
      description: article.dek,
      publishedTime: article.date,
      url: `${SITE.url}/writing/${article.slug}`,
    },
  };
}

export default async function WritingPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = getArticle("writing", slug);
  if (!article) notFound();
  const index = WRITING.findIndex((a) => a.slug === slug);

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
    mainEntityOfPage: `${SITE.url}/writing/${article.slug}`,
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <EssayReader data={article} index={index} total={WRITING.length} />
    </>
  );
}
