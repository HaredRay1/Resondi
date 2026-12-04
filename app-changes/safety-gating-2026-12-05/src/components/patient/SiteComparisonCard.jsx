import React, { useEffect, useState } from "react";
import { base44 } from "@/api/base44Client";
import { useT, useLanguage } from "@/lib/i18n";
import { useAuth } from "@/lib/AuthContext";
import { visibleAnalyses, gateText } from "@/lib/reviewGate";
import StatusBadge from "@/components/brand/StatusBadge";
import { withTimeout } from "@/lib/withTimeout";
import { GitCompare } from "lucide-react";

// The same anatomical site on its two most recent captures, side by side, so the
// change between exams is read directly rather than from memory.
// 5 Dec 2026 safety gating: a capture's result shows only after a practitioner
// has reviewed it; before that the column reads "Result after review".
export default function SiteComparisonCard({ session }) {
  const t = useT();
  const { user } = useAuth();
  const { lang } = useLanguage();
  const G = gateText(lang);
  const [rows, setRows] = useState(null);

  useEffect(() => {
    let alive = true;
    (async () => {
      try {
        const [sessions, analyses] = await Promise.all([
          withTimeout(
            base44.entities.AuscultationSession.filter(
              { patient_id: session.patient_id, body_location: session.body_location },
              "-created_date",
              20
            ),
            "Site history"
          ),
          withTimeout(base44.entities.AIAnalysis.list("-created_date", 200), "Analyses"),
        ]);
        const shown = await visibleAnalyses(user, sessions, analyses);
        const list = sessions
          .map((s) => {
            const analysis = shown.find((a) => a.session_id === s.id);
            return { session: s, analysis, hidden: !analysis && analyses.some((a) => a.session_id === s.id) };
          })
          .sort(
            (a, b) =>
              new Date(b.session.recording_date || b.session.created_date) -
              new Date(a.session.recording_date || a.session.created_date)
          )
          .slice(0, 2);
        if (alive) setRows(list);
      } catch (e) {
        if (alive) setRows([]);
      }
    })();
    return () => { alive = false; };
  }, [session.id, session.patient_id, session.body_location, user?.id]);

  if (!rows || rows.length < 2) return null;

  const [latest, earlier] = rows;
  const dayMs = 24 * 60 * 60 * 1000;
  const days = Math.max(
    1,
    Math.round(
      (new Date(latest.session.recording_date || latest.session.created_date) -
        new Date(earlier.session.recording_date || earlier.session.created_date)) / dayMs
    )
  );

  const column = (row, label) => (
    <div className="rounded-xl p-2.5 sm:p-3 space-y-1.5 min-w-0" style={{ background: "var(--brand-muted)" }}>
      <p className="text-xs font-bold uppercase tracking-wide" style={{ color: "var(--brand-muted-foreground)" }}>{label}</p>
      <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>
        {new Date(row.session.recording_date || row.session.created_date).toLocaleDateString()}
      </p>
      <p className="text-sm font-extrabold break-words" style={{ color: "var(--brand-text)" }}>
        {row.hidden ? G.short : t(`class.${row.analysis?.classification || "undetermined"}`)}
      </p>
      <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{row.session.duration_seconds || 0}s</p>
      <StatusBadge status={row.session.submission_status} />
    </div>
  );

  return (
    <div className="card-base card-static p-4 sm:p-5">
      <div className="flex items-center gap-2 mb-1">
        <GitCompare className="w-5 h-5 flex-shrink-0" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
        <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{t("compare.title")}</h3>
      </div>
      <p className="text-xs mb-3" style={{ color: "var(--brand-muted-foreground)" }}>
        {t(`loc.${session.body_location}`)} · {t("compare.days", { n: days })}
      </p>
      <div className="grid grid-cols-2 gap-2 sm:gap-3">
        {column(earlier, t("compare.previous"))}
        {column(latest, t("compare.latest"))}
      </div>
    </div>
  );
}