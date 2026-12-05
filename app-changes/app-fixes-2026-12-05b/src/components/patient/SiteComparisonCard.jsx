import React, { useEffect, useState } from "react";
import { base44 } from "@/api/base44Client";
import { useT, useLanguage } from "@/lib/i18n";
import { useAuth } from "@/lib/AuthContext";
import { visibleAnalyses, gateText, seesAllResults, reviewedSessionIds, isReviewed } from "@/lib/reviewGate";
import { modeOf } from "@/lib/specialization";
import StatusBadge from "@/components/brand/StatusBadge";
import { withTimeout } from "@/lib/withTimeout";
import { GitCompare } from "lucide-react";

// The same anatomical site on its two most recent captures, side by side, so the
// change between exams is read directly rather than from memory.
// 5 Dec 2026 safety gating: a capture's result shows only after a practitioner
// has reviewed it; before that the column reads "Result after review".
// 5 Dec 2026 heart sites: heart recordings read their HeartAnalysis (heart rate
// and murmur screening flag, worded as in HeartAnalysisCard), not the lung
// AIAnalysis, so they no longer read "Unable to determine". A released heart
// capture with no heart analysis reads "Not analysed". When both captures are
// shown, one line states the heart-rate difference and whether the murmur flag
// changed. Lung sites are unchanged.

// Heart wording, kept here in English and Filipino like HeartAnalysisCard (the
// murmur phrases are the short forms its compact view shows).
const HEART_TEXT = {
  en: {
    bpm: "BPM",
    noRate: "No regular heartbeat found",
    flag: "Possible murmur",
    noFlag: "No murmur flagged",
    notAnalysed: "Not analysed",
    rateUp: (n) => `Heart rate ${n} BPM higher than the previous capture.`,
    rateDown: (n) => `Heart rate ${n} BPM lower than the previous capture.`,
    rateSame: "Same heart rate as the previous capture.",
    murmurSame: "Murmur flag unchanged.",
    murmurNew: "Possible murmur now flagged: a practitioner should listen to this recording.",
    murmurGone: "Murmur no longer flagged. This does not rule out a murmur.",
  },
  fil: {
    bpm: "BPM",
    noRate: "Walang nakitang regular na tibok",
    flag: "Posibleng murmur",
    noFlag: "Walang na-flag na murmur",
    notAnalysed: "Hindi nasuri",
    rateUp: (n) => `Mas mataas nang ${n} BPM ang heart rate kaysa sa nakaraang kuha.`,
    rateDown: (n) => `Mas mababa nang ${n} BPM ang heart rate kaysa sa nakaraang kuha.`,
    rateSame: "Pareho ang heart rate sa nakaraang kuha.",
    murmurSame: "Walang pagbabago sa murmur flag.",
    murmurNew: "Na-flag na ngayon ang posibleng murmur: dapat itong pakinggan ng isang praktisyuner.",
    murmurGone: "Hindi na na-flag ang murmur. Hindi ito nangangahulugang walang murmur.",
  },
};

const byDateDesc = (a, b) =>
  new Date(b.session.recording_date || b.session.created_date) -
  new Date(a.session.recording_date || a.session.created_date);

export default function SiteComparisonCard({ session }) {
  const t = useT();
  const { user } = useAuth();
  const { lang } = useLanguage();
  const G = gateText(lang);
  const H = HEART_TEXT[lang] || HEART_TEXT.en;
  const isHeart = modeOf(session) === "heart";
  const [rows, setRows] = useState(null);

  useEffect(() => {
    let alive = true;
    (async () => {
      try {
        if (isHeart) {
          const sessions = await withTimeout(
            base44.entities.AuscultationSession.filter(
              { patient_id: session.patient_id, body_location: session.body_location },
              "-created_date",
              20
            ),
            "Site history"
          );
          // Heart and lung captures can share a body location; compare heart with heart.
          const recent = (sessions || [])
            .filter((s) => modeOf(s) === "heart")
            .map((s) => ({ session: s }))
            .sort(byDateDesc)
            .slice(0, 2);
          const seesAll = seesAllResults(user);
          const ids = seesAll ? null : await reviewedSessionIds(user);
          const list = await Promise.all(
            recent.map(async (row) => {
              // Released = an admin, or reviewed and not on hold (same rule as visibleAnalyses).
              const released = seesAll || isReviewed(row.session, ids);
              if (!released) return { ...row, released: false, heart: null };
              const found = await withTimeout(
                base44.entities.HeartAnalysis.filter({ session_id: row.session.id }, "-created_date", 1),
                "Heart analysis"
              );
              return { ...row, released: true, heart: (found || [])[0] || null };
            })
          );
          if (alive) setRows(list);
          return;
        }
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
          .sort(byDateDesc)
          .slice(0, 2);
        if (alive) setRows(list);
      } catch (e) {
        if (alive) setRows([]);
      }
    })();
    return () => { alive = false; };
  }, [session.id, session.patient_id, session.body_location, isHeart, user?.id]);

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

  const heartResult = (row) => {
    if (!row.released) {
      return (
        <p className="text-sm font-extrabold break-words" style={{ color: "var(--brand-text)" }}>{G.short}</p>
      );
    }
    if (!row.heart) {
      return (
        <p className="text-sm font-extrabold break-words" style={{ color: "var(--brand-text)" }}>{H.notAnalysed}</p>
      );
    }
    return (
      <>
        <p className="text-sm font-extrabold break-words" style={{ color: "var(--brand-text)" }}>
          {row.heart.heart_rate_bpm ? `${row.heart.heart_rate_bpm} ${H.bpm}` : H.noRate}
        </p>
        <p
          className="text-xs font-bold break-words"
          style={{ color: row.heart.murmur_flag ? "var(--brand-destructive)" : "var(--brand-secondary)" }}
        >
          {row.heart.murmur_flag ? H.flag : H.noFlag}
        </p>
      </>
    );
  };

  // Heart: what changed between the two captures, only when both results are shown.
  const heartChange = () => {
    if (!isHeart || !latest.heart || !earlier.heart) return null;
    const parts = [];
    const a = earlier.heart.heart_rate_bpm;
    const b = latest.heart.heart_rate_bpm;
    if (a && b) {
      const d = Math.round(b - a);
      parts.push(d > 0 ? H.rateUp(d) : d < 0 ? H.rateDown(-d) : H.rateSame);
    }
    const fa = !!earlier.heart.murmur_flag;
    const fb = !!latest.heart.murmur_flag;
    parts.push(fa === fb ? H.murmurSame : fb ? H.murmurNew : H.murmurGone);
    return parts.join(" ");
  };
  const change = heartChange();

  const column = (row, label) => (
    <div className="rounded-xl p-2.5 sm:p-3 space-y-1.5 min-w-0" style={{ background: "var(--brand-muted)" }}>
      <p className="text-xs font-bold uppercase tracking-wide" style={{ color: "var(--brand-muted-foreground)" }}>{label}</p>
      <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>
        {new Date(row.session.recording_date || row.session.created_date).toLocaleDateString()}
      </p>
      {isHeart ? (
        heartResult(row)
      ) : (
        <p className="text-sm font-extrabold break-words" style={{ color: "var(--brand-text)" }}>
          {row.hidden ? G.short : t(`class.${row.analysis?.classification || "undetermined"}`)}
        </p>
      )}
      {row.session.duration_seconds > 0 && <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{row.session.duration_seconds}s</p>}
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
      {change && (
        <p className="text-xs mt-3" style={{ color: "var(--brand-muted-foreground)" }}>{change}</p>
      )}
    </div>
  );
}
