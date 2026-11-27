"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"

export default function LoginPage() {
  const router = useRouter()
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault()
    setError(null)
    setLoading(true)
    try {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(data.error ?? "Login failed")
        return
      }
      router.push("/platform")
      router.refresh()
    } catch {
      setError("Network error — try again")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-neutral-950 px-6">
      <div className="w-full max-w-sm">
        <div className="mb-8 flex items-center gap-3">
          <span className="flex h-9 w-9 items-center justify-center rounded-sm bg-white font-mono text-sm font-bold text-emerald-500">
            H
          </span>
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.15em] text-white">
              Harch Security
            </p>
            <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-500">
              operator access
            </p>
          </div>
        </div>
        <form onSubmit={onSubmit} className="rounded-2xl border border-neutral-800 bg-neutral-900 p-8">
          <h1 className="text-lg font-bold text-white">Sign in to the platform</h1>
          <p className="mt-2 text-sm text-neutral-500">
            Development environment — synthetic accounts only.
          </p>
          <div className="mt-6 space-y-4">
            <div>
              <label htmlFor="email" className="mb-1 block font-mono text-[10px] uppercase tracking-widest text-neutral-400">
                Email
              </label>
              <input
                id="email"
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="w-full rounded-md border border-neutral-700 bg-neutral-950 px-3 py-2 text-sm text-white outline-none focus:border-sky-500"
                placeholder="owner@harch.dev"
                autoComplete="username"
              />
            </div>
            <div>
              <label htmlFor="password" className="mb-1 block font-mono text-[10px] uppercase tracking-widest text-neutral-400">
                Password
              </label>
              <input
                id="password"
                type="password"
                required
                minLength={8}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full rounded-md border border-neutral-700 bg-neutral-950 px-3 py-2 text-sm text-white outline-none focus:border-sky-500"
                placeholder="••••••••••"
                autoComplete="current-password"
              />
            </div>
          </div>
          {error && (
            <p role="alert" className="mt-4 rounded-md border border-red-500/30 bg-red-500/10 px-3 py-2 text-xs text-red-400">
              {error}
            </p>
          )}
          <button
            type="submit"
            disabled={loading}
            className="mt-6 w-full bg-emerald-500 px-4 py-3 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 disabled:opacity-60"
          >
            {loading ? "Signing in…" : "Sign in"}
          </button>
          <p className="mt-4 font-mono text-[10px] leading-relaxed text-neutral-600">
            Demo accounts (password: HarchDev2026!): owner@harch.dev,
            admin@harch.dev, analyst@harch.dev, validator@harch.dev,
            viewer@harch.dev
          </p>
        </form>
      </div>
    </div>
  )
}
