"use client"

import { useRouter } from "next/navigation"
import { useState } from "react"

export function ApiButton({
  endpoint,
  body,
  label,
  successLabel,
  className,
  confirmText,
  disabled,
}: {
  endpoint: string
  body?: Record<string, unknown>
  label: string
  successLabel?: string
  className?: string
  confirmText?: string
  disabled?: boolean
}) {
  const router = useRouter()
  const [state, setState] = useState<"idle" | "busy" | "done" | "error">("idle")
  const [message, setMessage] = useState<string | null>(null)

  async function run() {
    if (confirmText && !window.confirm(confirmText)) return
    setState("busy")
    setMessage(null)
    try {
      const res = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body ?? {}),
      })
      const data = await res.json().catch(() => ({}))
      if (!res.ok) {
        setState("error")
        setMessage(data.error ?? `Request failed (${res.status})`)
      } else {
        setState("done")
        setMessage(successLabel ?? "Done")
        router.refresh()
        setTimeout(() => setState("idle"), 2500)
      }
    } catch {
      setState("error")
      setMessage("Network error")
    }
  }

  return (
    <span className="inline-flex flex-col items-start gap-1">
      <button
        onClick={run}
        disabled={state === "busy" || disabled}
        className={
          className ??
          "bg-neutral-950 px-4 py-2 text-xs font-semibold uppercase tracking-wider text-white transition-colors hover:bg-neutral-800 disabled:opacity-50"
        }
      >
        {state === "busy" ? "Working…" : state === "done" ? successLabel ?? "Done" : label}
      </button>
      {message && state === "error" && (
        <span role="alert" className="max-w-xs text-[11px] leading-snug text-red-600">
          {message}
        </span>
      )}
    </span>
  )
}
