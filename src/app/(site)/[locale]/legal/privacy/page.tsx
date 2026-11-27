import { pageMetadata } from "@/lib/seo";
import { LegalPage } from "@/components/site/legal-page";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "legal.privacy.meta", "/legal/privacy");
}

export default async function PrivacyPage() {
  return LegalPage({ page: "privacy" });
}
