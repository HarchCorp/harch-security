import { createNavigation } from "next-intl/navigation";
import { routing } from "./routing";

// Locale-aware navigation exports. Use these instead of next/link and
// next/navigation inside the public site so the FR mirror path is derived
// automatically.
export const { Link, redirect, usePathname, useRouter, permanentRedirect } =
  createNavigation(routing);
