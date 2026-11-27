import { pageMetadata } from "@/lib/seo";
import { LegalPage } from "@/components/site/legal-page";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "legal.cookies.meta", "/legal/cookies");
}

export default async function CookiesPage() {
  return LegalPage({ page: "cookies" });
}
