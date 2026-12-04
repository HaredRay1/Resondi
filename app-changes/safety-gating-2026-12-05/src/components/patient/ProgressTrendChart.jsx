import React, { useCallback, useEffect, useMemo, useState } from "react";
import { Bar, CartesianGrid, ComposedChart, Line, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useAuth } from "@/lib/AuthContext";
import { useT } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import { buildProgressTrend } from "@/lib/progressTrend";
import { Activity } from "lucide-react";
import { withTimeout } from "@/lib/withTimeout";
// 5 Dec 2026 safety gating: only results a practitioner has reviewed.
import { visibleAnalyses } from "@/lib/reviewGate";

// SVG fills can't read a CSS variable, so brand tokens are resolved to
// concrete values once the chart renders.
const resolveTone = (value) => {
  if (typeof window === "undefined") return value;
  const name = value.slice(4, -1).trim();
  return window.getComputedStyle(document.documentElement).getPropertyValue(name).trim() || value;
};

const BAR_COLOR = "var(--brand-primary)";
const LINE_COLOR = "var(--brand-success)";

export default function ProgressTrendChart() {
  const { user } = useAuth();
  const t = useT();
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  const load = useCallback(async () => {
    if (!user) return;
    setError(null);
    try {
      const [exerciseSessions, sessions, analyses] = await Promise.all([
        withTimeout(base44.entities.ExerciseSession.filter({ created_by_id: user.id, status: "completed" }, "-created_date", 500), "Exercise sessions"),
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 500), "Recordings"),
        withTimeout(base44.entities.AIAnalysis.list("-created_date", 300), "Analyses"),
      ]);
      setData({ exerciseSessions, sessions, analyses: await visibleAnalyses(user, sessions, analyses) });
    } catch (e) {
      setError(e);
    }
  }, [user]);

  useEffect(() => { load(); }, [load]);

  const trend = useMemo(() => (data ? buildProgressTrend(data) : null), [data]);

  const barColor = resolveTone(BAR_COLOR);
  const lineColor = resolveTone(LINE_COLOR);
  const gridColor = resolveTone("var(--brand-border)");
  const mutedColor = resolveTone("var(--brand-muted-foreground)");

  const hasActivity = !!trend && (trend.completed > 0 || trend.analyzed > 0);

  return (
    <div className="card-base card-static p-4 sm:p-5">
      <div className="flex items-center gap-2 mb-1">
        <Activity className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
        <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{t("progress.title")}</h3>
      </div>
      <p className="text-xs mb-4" style={{ color: "var(--brand-muted-foreground)" }}>{t("progress.subtitle")}</p>

      {error ? (
        <div className="flex flex-wrap items-center gap-3 py-4" role="alert">
          <p className="text-sm flex-1 min-w-0" style={{ color: "var(--brand-destructive)" }}>{t("common.error")}</p>
          <button type="button" onClick={load} className="btn-outline is-sm">{t("common.retry")}</button>
        </div>
      ) : !trend ? (
        <div className="flex items-center justify-center gap-2 py-12" role="status" aria-live="polite" aria-busy="true">
          <span
            className="w-4 h-4 rounded-full animate-spin"
            style={{ border: "2px solid var(--brand-accent)", borderTopColor: "var(--brand-primary)" }}
            aria-hidden="true"
          />
          <span className="text-sm font-semibold" style={{ color: "var(--brand-muted-foreground)" }}>{t("common.loading")}</span>
        </div>
      ) : !hasActivity ? (
        <p className="text-sm py-2" style={{ color: "var(--brand-muted-foreground)" }}>{t("progress.empty")}</p>
      ) : (
        <>
          <div className="flex flex-wrap items-center gap-x-4 gap-y-2 mb-3">
            <SeriesKey color={barColor} label={t("progress.completed")} />
            <SeriesKey color={lineColor} label={t("progress.clearRate")} />
          </div>

          <div
            role="img"
            aria-label={`${t("progress.completed")}: ${trend.completed}. ${t("progress.clearRate")}: ${trend.analyzed > 0 ? Math.round((trend.clear / trend.analyzed) * 100) : 0}%.`}
          >
            <ResponsiveContainer width="100%" height={230}>
              <ComposedChart data={trend.rows} margin={{ top: 4, right: 0, left: -18, bottom: 0 }}>
                <CartesianGrid vertical={false} strokeDasharray="3 3" stroke={gridColor} />
                <XAxis dataKey="label" minTickGap={12} axisLine={false} tickLine={false} tick={{ fontSize: 11, fill: mutedColor }} />
                <YAxis
                  yAxisId="count"
                  allowDecimals={false}
                  width={30}
                  axisLine={false}
                  tickLine={false}
                  tick={{ fontSize: 11, fill: mutedColor }}
                />
                <YAxis
                  yAxisId="rate"
                  orientation="right"
                  domain={[0, 100]}
                  ticks={[0, 50, 100]}
                  width={38}
                  axisLine={false}
                  tickLine={false}
                  tickFormatter={(v) => `${v}%`}
                  tick={{ fontSize: 11, fill: mutedColor }}
                />
                <Tooltip cursor={{ fill: mutedColor, opacity: 0.25 }} content={<ProgressTooltip />} />
                <Bar yAxisId="count" dataKey="completed" fill={barColor} radius={[4, 4, 0, 0]} maxBarSize={38} />
                <Line
                  yAxisId="rate"
                  type="monotone"
                  dataKey="rate"
                  stroke={lineColor}
                  strokeWidth={2.5}
                  dot={{ r: 3, fill: lineColor, strokeWidth: 0 }}
                  activeDot={{ r: 5 }}
                />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <p className="text-xs mt-3" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("progress.summary", { sessions: trend.completed, analyzed: trend.analyzed })}
          </p>
        </>
      )}
    </div>
  );
}

function SeriesKey({ color, label }) {
  return (
    <span className="inline-flex items-center gap-1.5 text-xs font-bold" style={{ color: "var(--brand-text)" }}>
      <span className="w-2.5 h-2.5 rounded-full" style={{ background: color }} aria-hidden="true" />
      {label}
    </span>
  );
}

function ProgressTooltip({ active, payload, label }) {
  const t = useT();
  if (!active || !payload?.length) return null;

  const row = payload[0].payload;

  return (
    <div
      className="p-3 rounded-xl border"
      style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)", boxShadow: "var(--brand-shadow-md)" }}
    >
      <p className="text-xs font-bold mb-1" style={{ color: "var(--brand-text)" }}>{label}</p>
      <p className="text-xs font-semibold" style={{ color: resolveTone(BAR_COLOR) }}>
        {t("progress.completed")}: {row.completed}
      </p>
      <p className="text-xs font-semibold" style={{ color: resolveTone(LINE_COLOR) }}>
        {t("progress.clearRate")}: {row.rate === null ? "—" : `${row.rate}%`}
      </p>
    </div>
  );
}