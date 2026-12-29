import Link from "next/link";
import { Signal } from "@/components/ui";

export default function NotFound() {
  return (
    <section className="bg-dots-paper">
      <div className="container-h py-section max-w-2xl">
        <Signal size={40} tone="ink-3" className="mb-8" />
        <p className="kicker mb-5">404 — nothing here</p>
        <h1 className="display-2">
          Not even a vulnerability.
          <br />
          <span className="text-[#3f3f46]">Just a missing page.</span>
        </h1>
        <p className="mt-6 text-body muted-2 max-w-lg">
          The address you asked for doesn&apos;t exist — which, on a security site, is at least
          an honest error. The routes that do exist are one click away.
        </p>
        <div className="mt-9 flex flex-wrap gap-4">
          <Link href="/" className="btn btn-primary">Back to the front door →</Link>
          <Link href="/products" className="btn btn-ghost">The platform</Link>
          <Link href="/security" className="btn btn-ghost">Platform status</Link>
        </div>
      </div>
    </section>
  );
}
