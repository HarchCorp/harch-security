import { ImageResponse } from "next/og";

export const size = { width: 1200, height: 630 };
export const contentType = "image/png";
export const alt = "Harch Security — autonomous offensive security agents";

function Dots({ color, dim }: { color: string; dim: string }) {
  const row = (cells: { w: number; c: string }[]) => (
    <div style={{ display: "flex", gap: "7px" }}>
      {cells.map((cell, i) => (
        <div key={i} style={{ width: cell.w, height: cell.w, borderRadius: 999, background: cell.c }} />
      ))}
    </div>
  );
  const D = { w: 16, c: color };
  const S = { w: 10, c: dim };
  const F = { w: 16, c: dim };
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "7px" }}>
      {row([F, S, F])}
      {row([D, D, D])}
      {row([F, S, F])}
      {row([D, D, D])}
      {row([F, S, F])}
      {row([D, D, D])}
    </div>
  );
}

export default function OpengraphImage() {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          background: "#fafafa",
          padding: "64px 72px",
          position: "relative",
        }}
      >
        {/* dot grid texture */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
            opacity: 0.5,
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between" }}>
            {Array.from({ length: 30 }).map((_, i) => (
              <div key={i} style={{ width: 3, height: 3, borderRadius: 999, background: "rgba(26,24,21,0.14)" }} />
            ))}
          </div>
        </div>

        <div style={{ display: "flex", alignItems: "flex-start", justifyContent: "space-between" }}>
          <Dots color="#101014" dim="rgba(26,24,21,0.3)" />
          <div
            style={{
              fontFamily: "monospace",
              fontSize: 22,
              letterSpacing: "0.14em",
              color: "#52525b",
              textTransform: "uppercase",
            }}
          >
            harchsecurity.tech
          </div>
        </div>

        <div style={{ display: "flex", flexDirection: "column" }}>
          <div
            style={{
              fontFamily: "monospace",
              fontSize: 24,
              letterSpacing: "0.16em",
              color: "#52525b",
              textTransform: "uppercase",
              marginBottom: 22,
            }}
          >
            Autonomous offensive security
          </div>
          <div
            style={{
              fontFamily: "sans-serif",
              fontSize: 86,
              fontWeight: 700,
              color: "#ffffff",
              letterSpacing: "-0.025em",
              lineHeight: 1.02,
              display: "flex",
              flexDirection: "column",
            }}
          >
            <span>Prove your security</span>
            <span style={{ color: "#3f3f46" }}>the way an attacker would.</span>
          </div>
        </div>

        <div style={{ display: "flex", alignItems: "flex-end", justifyContent: "space-between" }}>
          <div
            style={{
              fontFamily: "sans-serif",
              fontSize: 40,
              fontWeight: 700,
              color: "#101014",
              letterSpacing: "-0.02em",
            }}
          >
            Harch Security
          </div>
          <div
            style={{
              background: "#101014",
              color: "#101014",
              fontFamily: "monospace",
              fontSize: 20,
              letterSpacing: "0.1em",
              textTransform: "uppercase",
              padding: "12px 22px",
              borderRadius: 3,
            }}
          >
            Proof, not promises
          </div>
        </div>
      </div>
    ),
    { ...size }
  );
}
