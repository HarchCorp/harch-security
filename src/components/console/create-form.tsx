"use client"

import { useRouter } from "next/navigation"
import { useState } from "react"

interface Field {
  name: string
  label: string
  placeholder?: string
  type?: "text" | "textarea" | "select"
  options?: Array<{ value: string; label: string }>
  required?: boolean
  defaultValue?: string
}

export function CreateForm({
  endpoint,
  fields,
  submitLabel,
  title,
}: {
  endpoint: string
  fields: Field[]
  submitLabel: string
  title: string
}) {
  const router = useRouter()
  const [values, setValues] = useState<Record<string, string>>(
    Object.fromEntries(fields.map((f) => [f.name, f.defaultValue ?? ""])),
  )
  const [error, setError] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)
  const [ok, setOk] = useState(false)

  async function submit(e: React.FormEvent) {
    e.preventDefault()
    setError(null)
    setBusy(true)
    setOk(false)
    try {
      const payload: Record<string, unknown> = {}
      for (const f of fields) {
        payload[f.name] = values[f.name]
      }
      const res = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      })
      const data = await res.json().catch(() => ({}))
      if (!res.ok) {
        setError(data.error ?? "Request failed")
        return
      }
      setOk(true)
      setValues(Object.fromEntries(fields.map((f) => [f.name, f.defaultValue ?? ""])))
      router.refresh()
      setTimeout(() => setOk(false), 2500)
    } catch {
      setError("Network error")
    } finally {
      setBusy(false)
    }
  }

  return (
    <form onSubmit={submit} className="rounded-xl border border-neutral-200 bg-white p-6">
      <h3 className="text-sm font-bold text-neutral-950">{title}</h3>
      <div className="mt-4 grid gap-4 sm:grid-cols-2">
        {fields.map((f) => (
          <div key={f.name} className={f.type === "textarea" ? "sm:col-span-2" : ""}>
            <label htmlFor={`${endpoint}-${f.name}`} className="mb-1 block font-mono text-[10px] uppercase tracking-widest text-neutral-500">
              {f.label}
            </label>
            {f.type === "textarea" ? (
              <textarea
                id={`${endpoint}-${f.name}`}
                required={f.required}
                rows={3}
                value={values[f.name]}
                onChange={(e) => setValues((v) => ({ ...v, [f.name]: e.target.value }))}
                placeholder={f.placeholder}
                className="w-full rounded-md border border-neutral-300 px-3 py-2 text-sm outline-none focus:border-sky-500"
              />
            ) : f.type === "select" ? (
              <select
                id={`${endpoint}-${f.name}`}
                required={f.required}
                value={values[f.name]}
                onChange={(e) => setValues((v) => ({ ...v, [f.name]: e.target.value }))}
                className="w-full rounded-md border border-neutral-300 bg-white px-3 py-2 text-sm outline-none focus:border-sky-500"
              >
                <option value="">— select —</option>
                {f.options?.map((o) => (
                  <option key={o.value} value={o.value}>
                    {o.label}
                  </option>
                ))}
              </select>
            ) : (
              <input
                id={`${endpoint}-${f.name}`}
                type={f.type === "text" ? "text" : "text"}
                required={f.required}
                value={values[f.name]}
                onChange={(e) => setValues((v) => ({ ...v, [f.name]: e.target.value }))}
                placeholder={f.placeholder}
                className="w-full rounded-md border border-neutral-300 px-3 py-2 text-sm outline-none focus:border-sky-500"
              />
            )}
          </div>
        ))}
      </div>
      {error && (
        <p role="alert" className="mt-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-xs text-red-700">
          {error}
        </p>
      )}
      {ok && (
        <p className="mt-4 rounded-md border border-emerald-200 bg-emerald-50 px-3 py-2 text-xs text-emerald-700">
          Created successfully.
        </p>
      )}
      <button
        type="submit"
        disabled={busy}
        className="mt-5 bg-neutral-950 px-6 py-3 text-xs font-semibold uppercase tracking-wider text-white transition-colors hover:bg-neutral-800 disabled:opacity-50"
      >
        {busy ? "Creating…" : submitLabel}
      </button>
    </form>
  )
}
