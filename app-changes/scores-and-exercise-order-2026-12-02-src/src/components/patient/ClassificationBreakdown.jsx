import React from "react";
import { useT } from "@/lib/i18n";
import { mapClassification } from "@/lib/lungClassifier";

const CATEGORIES = ["normal", "crackles", "wheezing", "wheezing_crackles"];

export default function ClassificationBreakdown({ results, fallbackClassification, fallbackConfidence }) {
  const t = useT();

  const totals = Object.fromEntries(CATEGORIES.map((c) => [c, 0]));
  if (results?.length) {
    results.forEach((r) => {
      const c = mapClassification(r.label);
      if (c in totals) totals[c] += r.value ?? 0;
    });
  } else if (fallbackClassification && fallbackClassification in totals) {
    totals[fallbackClassification] = (fallbackConfidence ?? 0) / 100;
  }

  const rows = CATEGORIES.map((c) => ({ key: c, pct: Math.min(99, Math.round(totals[c] * 100)) }))
    .sort((a, b) => b.pct - a.pct);
  const topKey = rows[0]?.pct > 0 ? rows[0].key : null;

  return (
    <div>
      <p className="text-xs font-bold uppercase mb-2" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.breakdown")}</p>
      <div className="space-y-2.5" role="group" aria-label={t("ai.breakdown")}>
        {rows.map((r) => {
          const isTop = r.key === topKey;
          return (
            <div key={r.key}>
              <div className="flex items-center justify-between mb-1">
                <span className="text-sm font-bold" style={{ color: isTop ? "var(--brand-text)" : "var(--brand-muted-foreground)" }}>{t(`class.${r.key}`)}</span>
                <span className="text-sm font-bold" style={{ color: isTop ? "var(--brand-primary)" : "var(--brand-muted-foreground)" }}>{r.pct}%</span>
              </div>
              {/* Decorative: the label and value beside each bar carry the same
                  information, so the bars are hidden from assistive tech. */}
              <div className="h-2 rounded-full overflow-hidden" style={{ background: "var(--brand-muted)" }} aria-hidden="true">
                <div
                  className="h-full rounded-full"
                  style={{
                    width: `${r.pct}%`,
                    background: isTop ? "var(--brand-primary)" : "var(--brand-secondary)",
                    transition: "width var(--motion-slow) var(--motion-ease-out)",
                  }}
                />
              </div>
            </div>
          );
        })}
      </div>
      {/* The four scores are the model's output for this recording, not how often it is right. */}
      <p className="text-xs mt-2" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.confidence")}</p>
    </div>
  );
}