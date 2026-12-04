import React, { useCallback, useEffect, useMemo, useState } from "react";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useAuth } from "@/lib/AuthContext";
import { useT } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import ModeIdentity, { MODE_TONE } from "@/components/brand/ModeIdentity";
import { buildSoundHistory } from "@/lib/soundHistory";
import { TrendingUp } from "lucide-react";
import { withTimeout } from "@/lib/withTimeout";
// 5 Dec 2026 safety gating: only results a practitioner has reviewed.
import { visibleAnalyses } from "@/lib/reviewGate";

// Series colours come from the same mode tokens the identity chips use,
// resolved to concrete values because SVG fills can't read a CSS variable.
const resolveTone = (value) => {
  if (typeof window === "undefined" || !value.startsWith("var(")) return value;
  const name = value.slice(4, -1).trim();
  return window.getComputedStyle(document.documentElement).getPropertyValue(name).trim() || value;
};

const RANGE_DAYS = [7, 30, 90];

export default function SoundHistoryChart() {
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

  useEffect(() => { load(); }, [load]);

  // Rebuilt from the records already loaded, so switching the range is instant.
  const history = useMemo(
    () => (data ? buildSoundHistory(data.sessions, data.analyses, days) : null),
    [data, days],
  );

  const lungColor = resolveTone(MODE_TONE.lung.color);
  const heartColor = resolveTone(MODE_TONE.heart.color);
  const gridColor = resolveTone("var(--brand-border)");
  const mutedColor = resolveTone("var(--brand-muted-foreground)");

  return (
    <div className="card-base card-static p-4 sm:p-5">
      <div className="flex items-center gap-2 mb-1">
        <TrendingUp className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
        <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{t("chart.title")}</h3>
      </div>
      <p className="text-xs mb-3" style={{ color: "var(--brand-muted-foreground)" }}>{t("chart.subtitle")}</p>

      <div className="flex gap-2 mb-4" role="group" aria-label={t("chart.range")}>
        {RANGE_DAYS.map((d) => (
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
        <div className="flex flex-wrap items-center gap-3 py-4" role="alert">
          <p className="text-sm flex-1 min-w-0" style={{ color: "var(--brand-destructive)" }}>{t("common.error")}</p>
          <button type="button" onClick={load} className="btn-outline is-sm">{t("common.retry")}</button>
        </div>
      ) : !history ? (
        <div className="flex items-center justify-center gap-2 py-12" role="status" aria-live="polite" aria-busy="true">
          <span
            className="w-4 h-4 rounded-full animate-spin"
            style={{ border: "2px solid var(--brand-accent)", borderTopColor: "var(--brand-primary)" }}
            aria-hidden="true"
          />
          <span className="text-sm font-semibold" style={{ color: "var(--brand-muted-foreground)" }}>{t("common.loading")}</span>
        </div>
      ) : history.total === 0 ? (
        <p className="text-sm py-2" style={{ color: "var(--brand-muted-foreground)" }}>{t("chart.empty", { days })}</p>
      ) : (
        <>
          <div className="flex flex-wrap items-center gap-2 mb-3">
            <ModeIdentity mode="lung" />
            <ModeIdentity mode="heart" />
          </div>

          <div
            role="img"
            aria-label={`${t("chart.summary", { total: history.total, days })}. ${t("mode.lung")}: ${history.lung}. ${t("mode.heart")}: ${history.heart}.`}
          >
            <ResponsiveContainer width="100%" height={220}>
              <BarChart
                data={history.rows}
                margin={{ top: 4, right: 4, left: -18, bottom: 0 }}
                barGap={1}
                barCategoryGap="20%"
              >
                <CartesianGrid vertical={false} strokeDasharray="3 3" stroke={gridColor} />
                <XAxis dataKey="label" minTickGap={24} axisLine={false} tickLine={false} tick={{ fontSize: 11, fill: mutedColor }} />
                <YAxis allowDecimals={false} width={30} axisLine={false} tickLine={false} tick={{ fontSize: 11, fill: mutedColor }} />
                <Tooltip cursor={{ fill: mutedColor, opacity: 0.25 }} content={<HistoryTooltip />} />
                <Bar dataKey="lung" fill={lungColor} radius={[4, 4, 0, 0]} maxBarSize={12} />
                <Bar dataKey="heart" fill={heartColor} radius={[4, 4, 0, 0]} maxBarSize={12} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <p className="text-xs mt-3" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("chart.summary", { total: history.total, days })}
            {history.clear + history.abnormal > 0
              && ` · ${t("chart.findings", { clear: history.clear, abnormal: history.abnormal })}`}
          </p>
        </>
      )}
    </div>
  );
}

function HistoryTooltip({ active, payload, label }) {
  const t = useT();
  if (!active || !payload?.length) return null;

  return (
    <div
      className="p-3 rounded-xl border"
      style={{ background: "var(--brand-surface)", borderColor: "var(--brand-border)", boxShadow: "var(--brand-shadow-md)" }}
    >
      <p className="text-xs font-bold mb-1" style={{ color: "var(--brand-text)" }}>{label}</p>
      {payload.map((entry) => (
        <p key={entry.dataKey} className="text-xs font-semibold" style={{ color: entry.color || entry.fill }}>
          {t(`mode.${entry.dataKey}`)}: {entry.value}
        </p>
      ))}
    </div>
  );
}