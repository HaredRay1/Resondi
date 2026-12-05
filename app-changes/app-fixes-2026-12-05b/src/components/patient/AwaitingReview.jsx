import React from "react";
import { useLanguage } from "@/lib/i18n";
import { gateText } from "@/lib/reviewGate";
import { Clock } from "lucide-react";

// Shown to a patient in place of an AI result that no practitioner has
// reviewed yet (5 Dec 2026 safety gating, see src/lib/reviewGate.js).
// 5 Dec 2026, evening: with `held` (the practitioner asked for further review)
// it no longer says "sent for review, you will get a notification": it says the
// result is on hold, and the practitioner's note is shown further down the page.
export default function AwaitingReview({ sent = false, held = false, className = "" }) {
  const { lang } = useLanguage();
  const G = gateText(lang);
  return (
    <div className={`p-3 rounded-xl flex items-start gap-2.5 fade-in ${className}`} style={{ background: "var(--brand-muted)" }}>
      <Clock className="w-4 h-4 flex-shrink-0 mt-0.5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
      {held ? (
        <div className="min-w-0 space-y-1">
          <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{G.heldTitle}</p>
          <p className="text-sm" style={{ color: "var(--brand-text)" }}>{G.held}</p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{G.unwell}</p>
        </div>
      ) : (
        <div className="min-w-0 space-y-1">
          <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{G.saved}</p>
          <p className="text-sm" style={{ color: "var(--brand-text)" }}>{G.wait}</p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{sent ? G.sentHint : G.sendHint}</p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{G.unwell}</p>
        </div>
      )}
    </div>
  );
}
