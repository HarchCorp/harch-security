import { localePath } from "@/lib/seo";

// Structured data — only honest, verifiable schema. No fake offers, ratings,
// addresses or products (docs/research/02-seo-strategy.md §7).

export function OrgJsonLd({ locale }: { locale: string }) {
  const data = {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: "Harch Security",
    url: `https://harchsecurity.tech${localePath(locale as "en" | "fr", "/")}`,
    description:
      locale === "fr"
        ? "Entreprise de cybersécurité native IA, en phase de développement, construite par HarchCorp : orchestration de mission, effectif IA contrôlé, preuves vérifiées et validation humaine indépendante."
        : "Development-stage AI-native cybersecurity company built by HarchCorp: mission orchestration, a controlled AI workforce, hash-verified evidence and independent human validation.",
    parentOrganization: {
      "@type": "Organization",
      name: "HarchCorp",
    },
    foundingLocation: { "@type": "Place", name: "Morocco" },
    knowsLanguage: ["en", "fr"],
    slogan:
      locale === "fr" ? "Des preuves, pas des promesses." : "Evidence over claims.",
    sameAs: ["https://github.com/HarchCorp"],
  };
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }}
    />
  );
}

export function BreadcrumbJsonLd({
  items,
  locale,
}: {
  items: Array<{ name: string; path: string }>;
  locale: string;
}) {
  const base = "https://harchsecurity.tech";
  const data = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      {
        "@type": "ListItem",
        position: 1,
        name: locale === "fr" ? "Accueil" : "Home",
        item: `${base}${localePath(locale as "en" | "fr", "/")}`,
      },
      ...items.map((item, i) => ({
        "@type": "ListItem",
        position: i + 2,
        name: item.name,
        item: `${base}${localePath(locale as "en" | "fr", item.path)}`,
      })),
    ],
  };
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }}
    />
  );
}
