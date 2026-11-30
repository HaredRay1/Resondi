import React, { useEffect, useRef, useState } from "react";

/**
 * The design system's "Cards · Exercise Recommendation" card, rebuilt 1:1
 * (see .aus-ex in index.css — the hover lift and the action button's hover
 * state are ported there). The DS card is the summary; anything the app adds
 * below the action (guideline, reviews, session player) arrives as children and
 * keeps its own branded styling.
 */
// 30 Nov 2026: `visual` (an ExerciseFigure) replaces the empty circle with a
// demonstration of the exercise; it moves only while the card is on screen.
export default function ExerciseCard({ eyebrow, name, description, badge, meta = [], actionLabel, onAction, visual, children }) {
  const medRef = useRef(null);
  const [inView, setInView] = useState(false);
  useEffect(() => {
    const el = medRef.current;
    if (!visual || !el || typeof IntersectionObserver === "undefined") return undefined;
    const io = new IntersectionObserver(([e]) => setInView(e.isIntersecting), { threshold: 0.3 });
    io.observe(el);
    return () => io.disconnect();
  }, [!!visual]);

  return (
    <div className="aus-ex max-w-none w-full p-4 sm:p-5">
      <div
        ref={medRef}
        className="med"
        aria-hidden="true"
        style={visual ? { background: "var(--brand-muted)", height: 120 } : undefined}
      >
        {visual ? React.cloneElement(visual, { active: inView }) : <span />}
      </div>

      <div className="flex flex-col gap-1.5">
        <span className="eyebrow">{eyebrow}</span>
        <div className="flex flex-wrap items-start justify-between gap-2">
          <h3>{name}</h3>
          {badge}
        </div>
        {description && (
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{description}</p>
        )}
      </div>

      {meta.length > 0 && (
        <div className="meta">
          {meta.map((m) => (
            <span key={m.label}><b>{m.value}</b> {m.label}</span>
          ))}
        </div>
      )}

      {onAction && (
        <button type="button" className="aus-ex-action" onClick={onAction}>{actionLabel}</button>
      )}

      {children}
    </div>
  );
}