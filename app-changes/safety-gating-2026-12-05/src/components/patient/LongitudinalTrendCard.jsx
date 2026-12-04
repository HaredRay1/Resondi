import React, { useEffect, useState, useCallback } from "react";
import { useT } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import { useAuth } from "@/lib/AuthContext";
import { TrendingUp, CheckCircle2, AlertTriangle, Check } from "lucide-react";
import { buildTrend } from "@/lib/trend";
import { withTimeout } from "@/lib/withTimeout";
// 5 Dec 2026 safety gating: only results a practitioner has reviewed.
import { visibleAnalyses } from "@/lib/reviewGate";

export default function LongitudinalTrendCard() {
  const t = useT();
  const { user } = useAuth();
  const [trend, setTrend] = useState(null);
  const [error, setError] = useState(null);

  const load = useCallback(async () => {
    if (!user) return;
    setError(null);
    try {
      const [sessions, analyses] = await Promise.all([
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 100), "Recordings"),
        withTimeout(base44.entities.AIAnalysis.list("-created_date", 300), "Analyses"),
      ]);
      setTrend(buildTrend(sessions, await visibleAnalyses(user, sessions, analyses)));
    } catch (e) {
      setError(e);
    }
  }, [user]);

  useEffect(() => { load(); }, [load]);

  if (error) {
    return (
      <div className="card-base card-static p-4 sm:p-5">
        <div className="flex flex-wrap items-center gap-3" role="alert">
          <p className="text-sm flex-1 min-w-0" style={{ color: "var(--brand-destructive)" }}>{t("common.error")}</p>
          <button type="button" onClick={load} className="btn-outline is-sm">{t("common.retry")}</button>
        </div>
      </div>
    );
  }

  if (!trend) return null;

  return (
    <div className="card-base card-static p-4 sm:p-5">
      <div className="flex items-center gap-2 mb-1">
        <TrendingUp className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
        <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{t("trend.title")}</h3>
      </div>

      {trend.total === 0 ? (
        <p className="text-sm mt-2" style={{ color: "var(--brand-muted-foreground)" }}>{t("trend.empty")}</p>
      ) : (
        <>
          <p className="text-xs mb-3" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("trend.count", { count: trend.total })}
          </p>

          <div className="grid grid-cols-2 gap-3 mb-4">
            <Tile icon={CheckCircle2} value={trend.normal} label={t("trend.normal")} color="var(--brand-success)" />
            <Tile icon={AlertTriangle} value={trend.abnormal} label={t("trend.abnormal")} color="var(--brand-destructive)" />
          </div>

          {/* Each day carries its state as a glyph as well as a colour, so the
              strip is readable without colour vision, not just to assistive tech. */}
          <div
            className="flex gap-1.5 mb-4"
            role="img"
            aria-label={trend.days
              .map((d) => {
                const state = d.state === "abnormal" ? t("trend.abnormal") : d.state === "normal" ? t("trend.normal") : t("trend.noRecord");
                return `${d.label}: ${state}`;
              })
              .join(", ")}
          >
            {trend.days.map((d) => (
              <div key={d.key} className="flex-1 text-center">
                <div
                  className="h-8 rounded-lg flex items-center justify-center"
                  aria-hidden="true"
                  style={{
                    background:
                      d.state === "abnormal" ? "var(--brand-destructive)"
                      : d.state === "normal" ? "var(--brand-success)"
                      : "var(--brand-muted)",
                    opacity: d.state === "none" ? 1 : 0.85,
                  }}
                >
                  {d.state === "abnormal" && <AlertTriangle className="w-3.5 h-3.5" strokeWidth={2.4} style={{ color: "var(--brand-on-primary)" }} />}
                  {d.state === "normal" && <Check className="w-3.5 h-3.5" strokeWidth={2.6} style={{ color: "var(--brand-on-primary)" }} />}
                </div>
                <span className="text-xs font-bold" aria-hidden="true" style={{ color: "var(--brand-muted-foreground)" }}>{d.label}</span>
              </div>
            ))}
          </div>

          <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{t("trend.recommendation")}</p>
          <p className="text-sm" style={{ color: "var(--brand-text)" }}>{t(`trend.advice.${trend.advice}`)}</p>
        </>
      )}
    </div>
  );
}

function Tile({ icon: Icon, value, label, color }) {
  return (
    <div className="flex items-center gap-2 p-3 rounded-xl border" style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)" }}>
      <Icon className="w-4 h-4" style={{ color }} strokeWidth={1.8} />
      <span className="text-lg font-extrabold" style={{ color: "var(--brand-text)", fontFamily: "var(--brand-font-heading)" }}>{value}</span>
      <span className="text-xs font-bold" style={{ color: "var(--brand-muted-foreground)" }}>{label}</span>
    </div>
  );
}