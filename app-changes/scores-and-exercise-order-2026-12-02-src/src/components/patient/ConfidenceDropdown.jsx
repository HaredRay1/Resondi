import React, { useId, useState } from "react";
import { ChevronDown } from "lucide-react";
import { useLanguage } from "@/lib/i18n";
import ClassificationBreakdown from "@/components/patient/ClassificationBreakdown";

// 1 Dec 2026: the model's score for each of the four sound patterns, behind a
// drop-down, wherever a lung result is shown (practitioner review, exam summary).
// The scores are the model's output, not accuracy; a caption under the bars says so.
export const SCORE_LABELS = {
  en: { show: "Show the score for each sound pattern", hide: "Hide the scores" },
  fil: { show: "Ipakita ang iskor ng bawat uri ng tunog", hide: "Itago ang mga iskor" },
};

export default function ConfidenceDropdown({ analysis, className = "" }) {
  const { lang } = useLanguage();
  const L = SCORE_LABELS[lang] || SCORE_LABELS.en;
  const [open, setOpen] = useState(false);
  const id = useId();
  if (!analysis) return null;
  return (
    <div className={className}>
      <button
        type="button"
        className="btn-text is-sm"
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        aria-controls={id}
      >
        {open ? L.hide : L.show}
        <ChevronDown
          className="w-4 h-4"
          style={{ transform: open ? "rotate(180deg)" : "none", transition: "transform var(--motion-base) var(--motion-ease-out)" }}
          aria-hidden="true"
        />
      </button>
      <div id={id} className={`aus-expand ${open ? "is-open" : ""}`}>
        <div className="aus-expand-inner">
          <div className="pt-2">
            <ClassificationBreakdown
              results={analysis.all_results}
              fallbackClassification={analysis.classification}
              fallbackConfidence={analysis.confidence}
            />
          </div>
        </div>
      </div>
    </div>
  );
}
