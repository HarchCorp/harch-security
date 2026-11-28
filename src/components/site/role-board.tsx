"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Role Board — the four logical agent roles of the AI workforce with their
 * permission keys, plus the separation-of-duties check: the task executor
 * can never be the validating human (enforced in code, tested).
 */
interface Role {
  id: string;
  name: string;
  scope: string;
  permissions: string[];
  description: string;
}

export function RoleBoard() {
  const t = useTranslations("platform");
  const roles = t.raw("workforce.roles") as Role[];
  const [sodResult, setSodResult] = useState<null | boolean>(null);

  return (
    <div className="mt-12 xl:mt-16">
      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">
        {roles.map((role, i) => (
          <div
            key={role.id}
            className="rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-300"
          >
            <p className="font-mono text-label tracking-widest text-neutral-400">
              {String(i + 1).padStart(2, "0")} · {role.id}
            </p>
            <h3 className="mt-4 text-body-lg font-bold text-neutral-950">{role.name}</h3>
            <p className="mt-2 text-label font-medium uppercase tracking-wider text-sky-700">
              {role.scope}
            </p>
            <ul className="mt-6 space-y-2">
              {role.permissions.map((perm) => (
                <li
                  key={perm}
                  className="rounded-sm border border-neutral-200 bg-neutral-50 px-2 py-1 font-mono text-label tracking-wide text-neutral-600"
                >
                  {perm}
                </li>
              ))}
            </ul>
            <p className="mt-6 text-caption leading-relaxed text-neutral-600">
              {role.description}
            </p>
          </div>
        ))}
      </div>

      {/* Separation-of-duties demo */}
      <div className="mt-8 overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950 p-6 md:p-8 lg:p-12">
        <p className="font-mono text-label uppercase tracking-widest text-neutral-500">
          {t("workforce.sod.tag")}
        </p>
        <h3 className="mt-4 max-w-[760px] text-h3 font-bold tracking-tight text-white">
          {t("workforce.sod.title")}
        </h3>
        <p className="mt-4 max-w-[760px] text-body leading-relaxed text-neutral-400">
          {t("workforce.sod.body")}
        </p>
        <div className="mt-8 flex flex-wrap items-center gap-4">
          <button
            onClick={() => setSodResult(false)}
            className="min-h-12 border border-sky-500 bg-sky-500/10 px-6 text-caption font-semibold uppercase tracking-wider text-sky-400 transition-colors hover:bg-sky-500/20"
          >
            {t("workforce.sod.attempt")}
          </button>
          {sodResult === false && (
            <p className="font-mono text-caption uppercase tracking-wider text-neutral-300" aria-live="polite">
              ✕ {t("workforce.sod.rejected")}
            </p>
          )}
        </div>
      </div>
      <p className="mt-6 text-caption text-neutral-500">{t("workforce.footer")}</p>
    </div>
  );
}
