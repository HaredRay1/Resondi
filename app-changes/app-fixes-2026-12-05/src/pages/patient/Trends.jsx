import React, { useCallback, useEffect, useMemo, useState } from "react";
import { Activity } from "lucide-react";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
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

// 5 Dec 2026: the change tile read "+30 Improving". The score follows the model's
// sound classification, so a rise is not a sign that the lungs got better. The tile
// now says what moved: the score. Text kept here rather than in i18n.jsx.
const TREND_L = {
  en: {
    change: "Score change",
    improving: "Higher score",
    stable: "About the same",
    worsening: "Lower score",
    baseline: "Needs two exams",
    meaning: "A higher score means the model flagged less abnormal sound in those recordings. It does not show whether your lungs are better or worse.",
  },
  fil: {
    change: "Pagbabago ng iskor",
    improving: "Mas mataas na iskor",
    stable: "Halos pareho",
    worsening: "Mas mababang iskor",
    baseline: "Kailangan ng dalawang eksamen",
    meaning: "Ang mas mataas na iskor ay nangangahulugang mas kaunting abnormal na tunog ang natukoy ng modelo sa mga rekording na iyon. Hindi nito ipinapakita kung bumuti o lumala ang iyong baga.",
  },
};

export default function Trends() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const TL = TREND_L[lang] || TREND_L.en;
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
            <StatTile label={TL.change} value={changeLabel} hint={TL[summary.direction]} />
          </div>

          <ScoreTrendChart rows={rows} />

          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("trends.points", { count: summary.count, days })}
          </p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{t("trends.scale")}</p>
          <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{TL.meaning}</p>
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