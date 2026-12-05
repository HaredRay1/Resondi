import React, { useEffect, useState, useCallback } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { toDate } from "@/lib/dates";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import ExportPdfButton from "@/components/patient/ExportPdfButton";
import { ChevronRight, Mic, Trash2, TrendingUp } from "lucide-react";
import ModeAvatar from "@/components/brand/ModeAvatar";
import PageHeader from "@/components/brand/PageHeader";
import PageError from "@/components/brand/PageError";
import PageSkeleton from "@/components/brand/PageSkeleton";
import ConfirmDialog from "@/components/brand/ConfirmDialog";
import EmptyState from "@/components/EmptyState";
import { modeOf } from "@/lib/specialization";
import { withTimeout } from "@/lib/withTimeout";
import { reviewedSessionIds, isReviewed } from "@/lib/reviewGate";

// Deletes a recording together with its analysis, plan, reviews and
// submissions, so no practitioner queue is left pointing at a missing session.
async function deleteRecordingWithCase(sessionId) {
  const [analyses, recs, subs, heart] = await Promise.all([
    base44.entities.AIAnalysis.filter({ session_id: sessionId }),
    base44.entities.AIRecommendation.filter({ session_id: sessionId }),
    base44.entities.SessionSubmission.filter({ session_id: sessionId }),
    base44.entities.HeartAnalysis.filter({ session_id: sessionId }).catch(() => []),
  ]);
  for (const a of analyses) await base44.entities.AIAnalysis.delete(a.id);
  for (const h of heart) await base44.entities.HeartAnalysis.delete(h.id);
  for (const r of recs) {
    const reviews = await base44.entities.PractitionerReview.filter({ recommendation_id: r.id });
    for (const rv of reviews) await base44.entities.PractitionerReview.delete(rv.id);
    await base44.entities.AIRecommendation.delete(r.id);
  }
  for (const sub of subs) await base44.entities.SessionSubmission.delete(sub.id);
  await base44.entities.AuscultationSession.delete(sessionId);
}

// 1 Dec 2026: a Lung / Heart filter, recordings grouped by day, and a small
// export button instead of a full-width one on every approved recording.
const HT = {
  en: { all: "All", lung: "Lung", heart: "Heart", today: "Today", yesterday: "Yesterday", none: "No recordings in this mode yet." },
  fil: { all: "Lahat", lung: "Baga", heart: "Puso", today: "Ngayon", yesterday: "Kahapon", none: "Wala pang rekording sa mode na ito." },
};

function dayLabel(d, H, lang) {
  const today = new Date();
  const y = new Date(today); y.setDate(today.getDate() - 1);
  const same = (a, b) => a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate();
  if (same(d, today)) return H.today;
  if (same(d, y)) return H.yesterday;
  return d.toLocaleDateString(lang === "fil" ? "fil-PH" : undefined, { weekday: "short", month: "short", day: "numeric", year: d.getFullYear() === today.getFullYear() ? undefined : "numeric" });
}

export default function RecordingHistory() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const H = HT[lang] || HT.en;
  const [filter, setFilter] = useState("all");
  const [sessions, setSessions] = useState([]);
  const [profile, setProfile] = useState(null);
  const [analyses, setAnalyses] = useState({});
  const [recommendations, setRecommendations] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [deleteError, setDeleteError] = useState("");
  const [deletingId, setDeletingId] = useState(null);
  // 5 Dec 2026: recordings reviewed and not on hold (src/lib/reviewGate.js). A recording that was approved and later
  // sent back for further review keeps the status "approved", so the status alone would let its PDF through.
  const [released, setReleased] = useState(() => new Set());

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const [s, profiles] = await Promise.all([
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 100), "Recordings"),
        withTimeout(base44.entities.PatientProfile.filter({ created_by_id: user.id }), "Profile"),
      ]);
      setSessions(s);
      setProfile(profiles[0] || null);
      // Only approved recordings offer a PDF, and only the PDF needs their
      // analysis and plan, so those are looked up for exactly those sessions.
      const ids = await reviewedSessionIds(user);
      setReleased(ids);
      const approved = s.filter((sess) => sess.submission_status === "approved" && isReviewed(sess, ids));
      if (approved.length) {
        const [aLists, rLists] = await Promise.all([
          withTimeout(Promise.all(approved.map((sess) => base44.entities.AIAnalysis.filter({ session_id: sess.id }, "-created_date", 1))), "Analyses"),
          withTimeout(Promise.all(approved.map((sess) => base44.entities.AIRecommendation.filter({ session_id: sess.id }, "-created_date", 1))), "Recommendations"),
        ]);
        const aMap = {}; const rMap = {};
        approved.forEach((sess, i) => {
          aMap[sess.id] = aLists[i]?.[0];
          rMap[sess.id] = rLists[i]?.[0];
        });
        setAnalyses(aMap); setRecommendations(rMap);
      }
    } catch (e) {
      setError(e);
    } finally { setLoading(false); }
  }, [user]);

  useEffect(() => { load(); }, [load]);

  const handleDelete = async (sessionId) => {
    setDeleteError("");
    setDeletingId(sessionId);
    try {
      await deleteRecordingWithCase(sessionId);
      setSessions((prev) => prev.filter((s) => s.id !== sessionId));
    } catch (err) {
      setDeleteError(t("common.error"));
    } finally { setDeletingId(null); }
  };

  const header = (
    <PageHeader
      title={t("nav.history")}
      subtitle={t("patient.viewHistory")}
      action={
        <Link to="/patient/trends" className="btn-text is-sm">
          <TrendingUp className="w-4 h-4" /> {t("patient.viewTrends")}
        </Link>
      }
    />
  );

  if (loading) {
    return (
      <div className="space-y-4 fade-in">
        {header}
        <PageSkeleton rows={4} />
      </div>
    );
  }

  // A failed or timed-out load shows the failure with a retry, never an empty
  // history that would read as "you have no recordings".
  if (error && !sessions.length) {
    return (
      <div className="space-y-4 fade-in">
        {header}
        <PageError onRetry={load} />
      </div>
    );
  }

  return (
    <div className="space-y-4 fade-in">
      {header}

      {deleteError && (
        <p className="text-sm font-semibold" role="alert" style={{ color: "var(--brand-destructive)" }}>{deleteError}</p>
      )}

      {sessions.length === 0 ? (
        <EmptyState
          icon={Mic}
          title={t("patient.noRecordings")}
          description={t("patient.noRecordingsDesc")}
          action={<Link to="/patient/record" className="btn-primary">{t("patient.startRecording")}</Link>}
        />
      ) : (
        <div className="space-y-4">
          <div className="inline-flex p-1 rounded-xl gap-1" role="tablist" aria-label={t("nav.history")} style={{ background: "var(--brand-muted)" }}>
            {["all", "lung", "heart"].map((f) => {
              const n = f === "all" ? sessions.length : sessions.filter((s) => modeOf(s) === f).length;
              const on = filter === f;
              return (
                <button
                  key={f}
                  role="tab"
                  aria-selected={on}
                  onClick={() => setFilter(f)}
                  className="px-3 py-1.5 rounded-lg text-sm font-medium tabular-nums"
                  style={{ background: on ? "var(--brand-surface)" : "transparent", color: on ? "var(--brand-text)" : "var(--brand-muted-foreground)", boxShadow: on ? "var(--brand-shadow-sm)" : "none" }}
                >
                  {H[f]} <span style={{ color: "var(--brand-muted-foreground)" }}>{n}</span>
                </button>
              );
            })}
          </div>
          {(() => {
            const shown = sessions.filter((s) => filter === "all" || modeOf(s) === filter);
            if (!shown.length) return <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{H.none}</p>;
            const groups = [];
            shown.forEach((s) => {
              const d = toDate(s.recording_date || s.created_date);
              const label = dayLabel(d, H, lang);
              const g = groups[groups.length - 1];
              if (g && g.label === label) g.items.push(s);
              else groups.push({ label, items: [s] });
            });
            return groups.map((g) => (
              <section key={g.label} className="space-y-2">
                <h2 className="text-xs font-semibold" style={{ color: "var(--brand-muted-foreground)" }}>{g.label}</h2>
                <div className="space-y-3">
          {g.items.map((s) => (
            <div key={s.id} className="card-base p-4 space-y-3">
            {/* The delete control sits outside the link: an interactive control
                must never be nested inside an anchor. */}
            {/* On a phone each entry stacks: the site and timestamp on one row with
                the delete control beside it, the review status on its own row
                underneath. Desktop keeps the single line. */}
            <div className="flex items-start sm:items-center gap-x-2 gap-y-2">
              <Link to={`/patient/session/${s.id}`} className="flex flex-col sm:flex-row sm:items-center gap-x-3 gap-y-2 flex-1 min-w-0">
                <div className="flex items-center gap-3 min-w-0 sm:flex-1">
                  <ModeAvatar mode={modeOf(s)} location={s.body_location} />
                  <div className="flex-1 min-w-0">
                    <p className="font-semibold text-sm break-words" style={{ color: "var(--brand-text)" }}>{t(`loc.${s.body_location}`)}</p>
                    <p className="text-xs leading-relaxed" style={{ color: "var(--brand-muted-foreground)" }}>
                      {modeOf(s) === "heart" ? H.heart : H.lung} · {toDate(s.recording_date || s.created_date).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" })}{s.duration_seconds > 0 ? ` · ${s.duration_seconds}s` : ""}
                    </p>
                  </div>
                </div>
                <StatusBadge status={s.submission_status} />
              </Link>
              <ConfirmDialog
                title={t("patient.deleteRecording")}
                description={t("patient.deleteConfirm")}
                confirmLabel={t("patient.deleteRecording")}
                onConfirm={() => handleDelete(s.id)}
                trigger={
                  <button disabled={deletingId === s.id} aria-label={t("patient.deleteRecording")} className="inline-flex items-center justify-center w-9 h-9 rounded-lg flex-shrink-0 transition-colors active:scale-95" style={{ color: "var(--brand-muted-foreground)", opacity: deletingId === s.id ? 0.5 : 1 }}>
                    <Trash2 className="w-4 h-4" strokeWidth={1.8} aria-hidden="true" />
                  </button>
                }
              />
              <ChevronRight className="hidden sm:block w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-muted-foreground)" }} aria-hidden="true" />
            </div>
            {s.submission_status === "approved" && isReviewed(s, released) && (
              <div className="flex justify-end">
                <ExportPdfButton
                  profile={profile}
                  sessions={[s]}
                  analyses={analyses}
                  recommendations={recommendations}
                  className="is-sm"
                />
              </div>
            )}
            </div>
          ))}
                </div>
              </section>
            ));
          })()}
        </div>
      )}
    </div>
  );
}
