"use server"

import { redirect } from "next/navigation"
import { destroySession } from "@/lib/auth"

export async function logoutAction() {
  "use server"
  await destroySession()
  redirect("/login")
}
