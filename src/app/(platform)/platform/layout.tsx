import { redirect } from "next/navigation"
import { getAuthContext } from "@/lib/auth"
import { logoutAction } from "./logout-action"

const NAV = [
  { href: "/platform", label: "Overview", exact: true },
  { href: "/platform/clients", label: "Clients" },
  { href: "/platform/engagements", label: "Engagements" },
  { href: "/platform/missions", label: "Missions" },
  { href: "/platform/gateway", label: "Model Gateway" },
  { href: "/platform/agents", label: "Agents" },
  { href: "/platform/audit", label: "Audit" },
]

export default async function PlatformLayout({ children }: { children: React.ReactNode }) {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  return (
    <div className="flex min-h-screen bg-neutral-50">
      <aside className="sticky top-0 hidden h-screen w-60 shrink-0 flex-col border-r border-neutral-200 bg-white lg:flex">
        <div className="flex h-16 items-center gap-3 border-b border-neutral-200 px-5">
          <span className="flex h-8 w-8 items-center justify-center rounded-sm bg-neutral-950 font-mono text-xs font-bold text-emerald-500">
            H
          </span>
          <span className="text-xs font-semibold uppercase tracking-[0.15em] text-neutral-950">
            Harch Platform
          </span>
        </div>
        <nav className="flex-1 space-y-1 px-3 py-4" aria-label="Platform">
          {NAV.map((item) => (
            <a
              key={item.href}
              href={item.href}
              className="block rounded-md px-3 py-2 text-sm font-medium text-neutral-600 transition-colors hover:bg-neutral-100 hover:text-neutral-950"
            >
              {item.label}
            </a>
          ))}
        </nav>
        <div className="border-t border-neutral-200 p-4">
          <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-400">
            signed in
          </p>
          <p className="mt-1 truncate text-sm font-medium text-neutral-950">{ctx.name}</p>
          <p className="font-mono text-[10px] text-neutral-500">
            {ctx.email} · {ctx.role}
          </p>
          <form action={logoutAction}>
            <button
              type="submit"
              className="mt-3 w-full border border-neutral-300 px-3 py-2 text-xs font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100"
            >
              Sign out
            </button>
          </form>
          <a href="/" className="mt-2 block text-center text-[10px] text-neutral-400 hover:text-neutral-700">
            ← Corporate site
          </a>
        </div>
      </aside>
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="flex h-16 items-center justify-between border-b border-neutral-200 bg-white px-6 lg:px-10">
          <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-500">
            synthetic mode · no production data
          </p>
          <nav className="flex gap-4 overflow-x-auto lg:hidden" aria-label="Platform mobile">
            {NAV.map((item) => (
              <a key={item.href} href={item.href} className="whitespace-nowrap text-xs font-medium text-neutral-600">
                {item.label}
              </a>
            ))}
          </nav>
        </header>
        <main className="flex-1 px-6 py-8 lg:px-10">{children}</main>
      </div>
    </div>
  )
}
