import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

/**
 * RelatedRail — cross-link cards closing a page family section.
 * The connective tissue of the internal-linking architecture: every
 * Wave-2 page ends by routing the visitor onward along real paths.
 */
export function RelatedRail({
  items,
  dark = false,
}: {
  items: Array<{ title: string; line: string; href: AppHref }>;
  dark?: boolean;
}) {
  return (
    <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
      {items.map((item) => (
        <Link
          key={item.title}
          href={item.href}
          className={`group rounded-2xl border p-8 transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 ${
            dark
              ? "border-neutral-800 bg-neutral-900 hover:bg-neutral-800/70 focus-visible:outline-white"
              : "border-neutral-200 bg-white hover:border-neutral-400 focus-visible:outline-neutral-950"
          }`}
        >
          <h3
            className={`text-body-lg font-bold group-hover:text-sky-700 ${
              dark ? "text-white" : "text-neutral-950"
            }`}
          >
            {item.title}
          </h3>
          <p
            className={`mt-3 text-caption leading-relaxed ${
              dark ? "text-neutral-400" : "text-neutral-600"
            }`}
          >
            {item.line}
          </p>
        </Link>
      ))}
    </div>
  );
}
