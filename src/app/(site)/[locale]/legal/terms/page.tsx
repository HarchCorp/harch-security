import { pageMetadata } from "@/lib/seo";
import { LegalPage } from "@/components/site/legal-page";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "legal.terms.meta", "/legal/terms");
}

export default async function TermsPage() {
  return LegalPage({ page: "terms" });
}
