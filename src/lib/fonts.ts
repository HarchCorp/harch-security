import { Inter, Space_Mono } from "next/font/google";

// Harch brand fonts (fixed by the HarchCorp brand system):
// Inter for display + body, Space Mono for data/numbers/code.
// Shared by all root layouts (site, console, auth).
const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  display: "swap",
});

const spaceMono = Space_Mono({
  variable: "--font-space-mono",
  subsets: ["latin"],
  weight: ["400", "700"],
  display: "swap",
});

export const fontVariables = `${inter.variable} ${spaceMono.variable}`;
export { inter, spaceMono };
