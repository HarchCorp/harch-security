import createMiddleware from "next-intl/middleware";
import { routing } from "@/i18n/routing";

// The intl middleware owns every public route. The authenticated console
// (/console), the operator login (/login), API routes and static assets are
// locale-independent and excluded from matching.
export default createMiddleware(routing);

export const config = {
  matcher: ["/((?!api|_next|_vercel|console|login|.*\\..*).*)"],
};
