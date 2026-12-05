import React, { useState } from "react";
import { ChevronDown } from "lucide-react";
import { useT, useLanguage } from "@/lib/i18n";
import { SCORE_LABELS } from "@/components/patient/ConfidenceDropdown";
import { flagText } from "@/lib/screeningFlag";

// The design system's result pill only defines the healthy (green) tone. A
// clinical severity must never read as healthy, so the other severities keep the
// pill's exact structure and take the app's existing severity colours instead.
const SEVERITY_TONE = {
  normal: { bg: "var(--brand-success)", fg: "var(--brand-on-primary)" },
  mild: { bg: "var(--brand-accent)", fg: "var(--brand-secondary)" },
  moderate: { bg: "var(--brand-secondary)", fg: "var(--brand-on-primary)" },
  severe: { bg: "var(--brand-destructive)", fg: "var(--brand-on-primary)" },
};

const DETAILS_ID = "aus-result-details";

// 1 Dec 2026: the drop-down is labelled for what it holds, the score for each
// of the four sound patterns.
// 5 Dec 2026: the pill says "No abnormal sound flagged" or "AI flag · Low/Medium/High"
// instead of "Severity · Normal" (src/lib/screeningFlag.js).
export default function ResultCard({ classification, severity, summary, className = "", children }) {
  const t = useT();
  const { lang } = useLanguage();
  const L = SCORE_LABELS[lang] || SCORE_LABELS.en;
  const [open, setOpen] = useState(false);
  const tone = SEVERITY_TONE[severity];

  return (
    <div className={`aus-result max-w-none w-full ${className}`}>
      {tone && (
        <span className="sev" style={{ background: tone.bg, color: tone.fg }}>
          {flagText(severity, lang)}
        </span>
      )}

      <div className="flex flex-col gap-1.5">
        <span className="eyebrow">{t("ai.classification")}</span>
        <h3>{t(`class.${classification}`)}</h3>
      </div>

      {summary && <p>{summary}</p>}

      {children && (
        <>
          <button
            type="button"
            className="btn-text self-start"
            onClick={() => setOpen((o) => !o)}
            aria-expanded={open}
            aria-controls={DETAILS_ID}
          >
            {open ? L.hide : L.show}
            <ChevronDown
              className="w-4 h-4"
              style={{
                transform: open ? "rotate(180deg)" : "none",
                transition: "transform var(--motion-base) var(--motion-ease-out)",
              }}
              aria-hidden="true"
            />
          </button>
          <div id={DETAILS_ID} className={`aus-expand ${open ? "is-open" : ""}`}>
            <div className="aus-expand-inner">{children}</div>
          </div>
        </>
      )}
    </div>
  );
}
