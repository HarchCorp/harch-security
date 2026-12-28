/* The Atlas aurora — two soft signal-family washes breathing over paper.
   Pure atmosphere, zero information. Server component, CSS-driven only. */

export function Aurora({
  className = "",
  mid = false,
  style,
}: {
  className?: string;
  mid?: boolean;
  style?: React.CSSProperties;
}) {
  return (
    <div
      aria-hidden="true"
      className={`aurora-planes ${mid ? "aurora-mid" : ""} ${className}`}
      style={style}
    />
  );
}
