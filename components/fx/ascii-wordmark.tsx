/* The ASCII wordmark — HARCH rendered as a density-ramped character field
   (# @), the terminal-native answer to a giant logo watermark.
   Pure markup: screen readers get "Harch", eyes get the field. */

const ART = [
  "##      ##      ##      ########      ########  ##      ##  ",
  "##      ##      ##      ########      ########  ##      ##  ",
  "##      ##    ######    ##      ##  ##          ##      ##  ",
  "##      ##    ######    ##      ##  ##          ##      ##  ",
  "##      ##  ##      ##  ##      ##  ##          ##      ##  ",
  "##      ##  ##      ##  ##      ##  ##          ##      ##  ",
  "##########  ##      ##  ########    ##          ##########  ",
  "##########  ##      ##  ########    ##          ##########  ",
  "##      ##  ##########  ##  ##      ##          ##      ##  ",
  "##      ##  ##########  ##  ##      ##          ##      ##  ",
  "##      ##  ##      ##  ##    ##    ##          ##      ##  ",
  "##      ##  ##      ##  ##    ##    ##          ##      ##  ",
  "##      ##  ##      ##  ##      ##    ########  ##      ##  ",
  "@@      @@  @@      @@  @@      @@    @@@@@@@@  @@      @@   ",
].join("\n");

export function AsciiWordmark({ className = "" }: { className?: string }) {
  return (
    <pre
      aria-hidden="true"
      className={`pointer-events-none select-none font-mono text-[6.4px] leading-[1.12] tracking-[0.02em] text-cream opacity-[0.13] sm:text-[9px] lg:text-[11px] ${className}`}
    >
      {ART}
      <span className="sr-only">Harch</span>
    </pre>
  );
}
