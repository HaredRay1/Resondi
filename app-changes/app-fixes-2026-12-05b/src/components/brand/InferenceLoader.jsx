import React from "react";
import { AudioLines, Check } from "lucide-react";
import { useT, useLanguage } from "@/lib/i18n";

// Mirrors the work the classifier actually performs, so the progress shown
// always corresponds to an operation that is genuinely running.
const STAGES = ["loading", "decoding", "classifying", "assessing"];

// 5 Dec 2026: the last step read "Assessing severity with AI...". It writes the
// AI flag and the AI notes, so it says that (text kept here, not in i18n.jsx).
const ASSESSING = {
  en: "Writing the AI flag and notes...",
  fil: "Isinusulat ang flag at mga tala ng AI...",
};

export default function InferenceLoader({ status, error }) {
  const t = useT();
  const { lang } = useLanguage();
  const current = STAGES.indexOf(status);
  const stageText = (stage) => (stage === "assessing" ? ASSESSING[lang] || ASSESSING.en : t(`ai.stage.${stage}`));

  return (
    <div className="text-center py-6" role="status" aria-live="polite" aria-busy="true">
      <span
        className="inline-flex items-center justify-center w-12 h-12 rounded-full mb-3"
        style={{ background: "var(--brand-muted)", color: "var(--brand-primary)" }}
      >
        <AudioLines className="w-6 h-6" strokeWidth={1.5} aria-hidden="true" />
      </span>

      <p className="text-sm font-semibold" style={{ color: "var(--brand-text)" }}>{t("ai.running")}</p>

      {/* Indeterminate: the real duration is unknown, so no false precision. */}
      <div
        className="h-1.5 rounded-full overflow-hidden my-3 mx-auto max-w-xs"
        style={{ background: "var(--brand-border)" }}
      >
        <div
          className="h-full rounded-full aus-sheen"
          style={{ width: "38%", background: "var(--brand-primary)" }}
        />
      </div>

      <ol className="inline-flex flex-col items-start gap-1.5 mt-1 text-left">
        {STAGES.map((stage, i) => {
          const done = current >= 0 && i < current;
          const active = i === current;
          return (
            <li
              key={stage}
              className="flex items-center gap-2 text-xs"
              style={{
                color: done || active ? "var(--brand-text)" : "var(--brand-muted-foreground)",
                fontWeight: done || active ? 600 : 400,
              }}
            >
              {done ? (
                <Check className="w-3.5 h-3.5 flex-shrink-0" style={{ color: "var(--brand-success)" }} aria-hidden="true" />
              ) : (
                <span
                  className="w-3.5 h-3.5 rounded-full flex-shrink-0"
                  style={{ border: `2px solid ${active ? "var(--brand-primary)" : "var(--brand-border)"}` }}
                  aria-hidden="true"
                />
              )}
              {stageText(stage)}
            </li>
          );
        })}
      </ol>

      {error && (
        <p className="text-xs mt-3 font-semibold" style={{ color: "var(--brand-destructive)" }}>{error}</p>
      )}
    </div>
  );
}
