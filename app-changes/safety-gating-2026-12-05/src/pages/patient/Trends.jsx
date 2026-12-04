import React, { useCallback, useEffect, useMemo, useState } from "react";
import { Activity } from "lucide-react";
import { useAuth } from "@/lib/AuthContext";
import { useT } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import { withTimeout } from "@/lib/withTimeout";
// 5 Dec 2026 safety gating: only results a practitioner has reviewed.
import { visibleAnalyses } from "@/lib/reviewGate";
import { buildScoreSeries, summarizeScores, SCORE_RANGES } from "@/lib/healthScore";
import ScoreTrendChart from "@/components/patient/ScoreTrendChart";
import EmptyState from "@/components/EmptyState";
import PageLoader from "@/components/PageLoader";
import PageHeader from "@/components/brand/PageHeader";
import PageError from "@/components/brand/PageError";
import Disclaimer from "@/components/Disclaimer";

export default function Trends() {
  const { user } = useAuth();
  const t = useT();
  const [data, setData] = useState(null);
  const [days, setDays] = useState(30);
  const [error, setError] = useState(null);

  const load = useCallback(async () => {
    if (!user) return;
    setError(null);
    try {
      const [sessions, analyses] = await Promise.all([
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 500), "Recordings"),
        withTimeout(base44.entities.AIAnalysis.list("-created_date", 300), "Analyses"),
      ]);
      setData({ sessions, analyses: await visibleAnalyses(user, sessions, analyses) });
    } catch (e) {
      setError(e);
    }
  }, [user]);

  useEffect(() => {
    load();
  }, [load]);

  // Rebuilt from the records already loaded, so switching the range is instant.
  const rows = useMemo(
    () => (data ? buildScoreSeries(data.sessions, data.analyses, days) : null),
    [data, days],
  );
  const summary = useMemo(() => (rows ? summarizeScores(rows) : null), [rows]);

  const changeLabel =
    summary?.change === null || summary?.change === undefined
      ? "—"
      : `${summary.change > 0 ? "+" : ""}${summary.change}`;

  return (
    <div className="space-y-5 fade-in">
      <PageHeader title={t("trends.title")} subtitle={t("trends.subtitle")} />

      <div className="flex gap-2" role="group" aria-label={t("chart.range")}>
        {SCORE_RANGES.map((d) => (
          <button
            key={d}
            type="button"
            onClick={() => setDays(d)}
            aria-pressed={days === d}
            className="flex-1 py-2 rounded-full border font-bold text-xs transition-all"
            style={{
              background: days === d ? "var(--brand-primary)" : "var(--brand-surface)",
              borderColor: days === d ? "var(--brand-primary)" : "var(--brand-border)",
              color: days === d ? "var(--brand-on-primary)" : "var(--brand-text)",
            }}
          >
            {t("chart.days", { days: d })}
          </button>
        ))}
      </div>

      {error ? (
        <PageError onRetry={load} />
      ) : !rows ? (
        <PageLoader />
      ) : !summary ? (
        <EmptyState icon={Activity} title={t("trends.title")} description={t("trends.empty")} />
      ) : (
        <>
          <div className="grid grid-cols-3 gap-2">
            <StatTile label={t("trends.latest")} value={summary.latest} />
            <StatTile label={t("trends.average")} value={summary.average} />
            <StatTile label={t("trends.change")} value={changeLabel} hint={t(`trends.${summary.direction}`)} />
          </div>

          <ScoreTrendChart rows={rows} />

          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("trends.points", { count: summary.count, days })}
          </p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{t("trends.scale")}</p>
        </>
      )}

      <Disclaimer text={t("trends.disclaimer")} />
    </div>
  );
}

function StatTile({ label, value, hint }) {
  return (
    <div className="p-3 rounded-xl border text-center" style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)" }}>
      <p className="text-xl font-extrabold" style={{ color: "var(--brand-text)", fontFamily: "var(--brand-font-heading)" }}>{value}</p>
      <p className="text-xs font-bold mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{label}</p>
      {hint && (
        <p className="text-xs font-semibold mt-0.5" style={{ color: "var(--brand-primary)" }}>{hint}</p>
      )}
    </div>
  );
}