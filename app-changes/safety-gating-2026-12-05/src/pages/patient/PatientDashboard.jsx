import React, { useEffect, useState, useCallback } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import Disclaimer from "@/components/Disclaimer";
import BreathingStatsCard from "@/components/patient/BreathingStatsCard";
import IncompleteSessionsBanner from "@/components/patient/IncompleteSessionsBanner";
import LongitudinalTrendCard from "@/components/patient/LongitudinalTrendCard";
import SoundHistoryChart from "@/components/patient/SoundHistoryChart";
import ProgressTrendChart from "@/components/patient/ProgressTrendChart";
import { ChevronRight, Activity, Send, Loader2, Clock, TrendingUp, Wind, HeartPulse } from "lucide-react";
import PlanCard from "@/components/patient/PlanCard";
import SummaryCard from "@/components/brand/SummaryCard";
import ModeIdentity from "@/components/brand/ModeIdentity";
import PageHeader from "@/components/brand/PageHeader";
import SectionHeader from "@/components/brand/SectionHeader";
import PageError from "@/components/brand/PageError";
import PageSkeleton from "@/components/brand/PageSkeleton";
import EmptyState from "@/components/EmptyState";
import AuscultationModeCards from "@/components/patient/AuscultationModeCards";
import FollowUpScheduler from "@/components/patient/FollowUpScheduler";
import { modeOf, practitionersForMode } from "@/lib/specialization";
import { sendForReview } from "@/lib/sendForReview";
import { withTimeout } from "@/lib/withTimeout";
import { seesAllResults, isReviewed, releasedIdsFrom, gateText } from "@/lib/reviewGate";

// 1 Dec 2026 redesign: the exercise plan comes first (it is the daily habit),
// recording is two compact buttons, the latest recording keeps its status and
// send action, and the empty "lung status" card shows only before any recording.
// 5 Dec 2026 safety gating: AI results and exercise plans of recordings that no
// practitioner has reviewed are not shown (src/lib/reviewGate.js).
const DASH = {
  en: { title: "Today", lung: "Record lungs", heart: "Record heart", lungSites: "7 sites", heartSites: "5 sites", guide: "Placement guide" },
  fil: { title: "Ngayon", lung: "I-record ang baga", heart: "I-record ang puso", lungSites: "7 site", heartSites: "5 site", guide: "Gabay sa paglalagay" },
};

function QuickRecord({ D, lang }) {
  const modes = [
    { to: "/patient/record", guide: "/patient/guide/lung", Icon: Wind, title: D.lung, sub: D.lungSites },
    { to: "/patient/record/heart", guide: "/patient/guide/heart", Icon: HeartPulse, title: D.heart, sub: D.heartSites },
  ];
  return (
    <section className="grid grid-cols-2 gap-3">
      {modes.map(({ to, guide, Icon, title, sub }) => (
        <div key={to} className="flex flex-col gap-1.5">
          <Link to={to} className="card-base card-tap p-4 flex flex-col gap-3 h-full">
            <span className="w-10 h-10 rounded-full flex items-center justify-center" style={{ background: "var(--brand-primary)", color: "var(--brand-on-primary)" }}>
              <Icon className="w-5 h-5" strokeWidth={1.8} aria-hidden="true" />
            </span>
            <span>
              <span className="block text-sm font-semibold" style={{ color: "var(--brand-text)" }}>{title}</span>
              <span className="block text-xs mt-0.5" style={{ color: "var(--brand-muted-foreground)" }}>{sub}</span>
            </span>
          </Link>
          <Link to={guide} className="btn-text is-sm justify-center">{D.guide}</Link>
        </div>
      ))}
    </section>
  );
}

export default function PatientDashboard() {
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const D = DASH[lang] || DASH.en;
  const [exerciseSessions, setExerciseSessions] = useState([]);
  const [profile, setProfile] = useState(null);
  const [sessions, setSessions] = useState([]);
  const [analyses, setAnalyses] = useState({});
  const [recommendations, setRecommendations] = useState({});
  const [reviews, setReviews] = useState({});
  const [reviewedIds, setReviewedIds] = useState(new Set());
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(null);
  const [error, setError] = useState(null);
  const [practitioners, setPractitioners] = useState([]);
  const [selectedPractitioner, setSelectedPractitioner] = useState("");

  const loadData = useCallback(async () => {
    if (!user) return;
    setError(null);
    try {
      // The three reads are independent, so they go out together and the page
      // waits for one round trip instead of a waterfall of them.
      const [profiles, sess, pracs, done] = await Promise.all([
        withTimeout(base44.entities.PatientProfile.filter({ created_by_id: user.id }), "Profile"),
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 50), "Recordings"),
        withTimeout(base44.entities.PractitionerProfile.filter({ verification_status: "verified" }), "Practitioners"),
        // Finished exercise sessions, for the plan's week strip; optional.
        base44.entities.ExerciseSession.filter({ created_by_id: user.id, status: "completed" }, "-created_date", 100).catch(() => []),
      ]);
      setExerciseSessions(done);
      setProfile(profiles[0] || null);
      setSessions(sess);
      setPractitioners(pracs);
      if (sess.length) {
        const [allAnalyses, allRecs, allReviews] = await Promise.all([
          withTimeout(base44.entities.AIAnalysis.list("-created_date", 200), "Analyses"),
          withTimeout(base44.entities.AIRecommendation.list("-created_date", 200), "Recommendations"),
          withTimeout(base44.entities.PractitionerReview.list("-created_date", 200), "Reviews"),
        ]);
        const aMap = {}; const rMap = {}; const rvMap = {};
        sess.forEach((s) => {
          aMap[s.id] = allAnalyses.find((a) => a.session_id === s.id);
          const rec = allRecs.find((r) => r.session_id === s.id);
          rMap[s.id] = rec;
          if (rec) rvMap[s.id] = allReviews.find((rv) => rv.recommendation_id === rec.id);
        });
        setAnalyses(aMap); setRecommendations(rMap); setReviews(rvMap);
        // Reviewed and not on hold (Requires Further Review keeps it hidden).
        setReviewedIds(releasedIdsFrom(allReviews));
      }
    } catch (e) {
      setError(e);
    } finally {
      setLoading(false);
    }
  }, [user]);

  useEffect(() => { loadData(); }, [loadData]);

  const handleSend = async (sessionId) => {
    if (!selectedPractitioner) return;
    setSending(sessionId);
    try {
      const session = sessions.find((s) => s.id === sessionId);
      if (!session) return;
      const chosen = practitioners.find((p) => p.created_by_id === selectedPractitioner);
      await sendForReview({
        sessions: [session],
        practitionerId: selectedPractitioner,
        practitionerName: chosen?.full_name,
        patientId: user.id,
        mode: modeOf(session),
      });
      loadData();
    } catch (e) {
      setError(e);
    } finally {
      setSending(null);
    }
  };

  // The greeting and the mode cards hold no record data, so they paint straight
  // away; only the sections below wait on the network.
  const header = (
    <PageHeader
      title={D.title}
      subtitle={new Date().toLocaleDateString(lang === "fil" ? "fil-PH" : undefined, { weekday: "long", month: "long", day: "numeric" })}
    />
  );

  if (loading) {
    return (
      <div className="space-y-4 sm:space-y-6 fade-in">
        {header}
        <AuscultationModeCards />
        <PageSkeleton rows={3} />
      </div>
    );
  }

  // A failed or timed-out load ends here with a retry, rather than falling
  // through to "no recordings" empty states that misstate the failure.
  if (error && !sessions.length) {
    return (
      <div className="space-y-4 sm:space-y-6 fade-in">
        {header}
        <PageError onRetry={loadData} />
        <AuscultationModeCards />
      </div>
    );
  }

  const latest = sessions[0];
  const G = gateText(lang);
  const showFor = (s) => !!s && (seesAllResults(user) || isReviewed(s, reviewedIds));
  // Only practitioners authorized for the latest recording's auscultation mode.
  const eligiblePractitioners = practitionersForMode(practitioners, modeOf(latest));
  const latestRawAnalysis = latest ? analyses[latest.id] : null;
  const latestAnalysis = latestRawAnalysis && showFor(latest) ? latestRawAnalysis : null;
  const latestRec = latest ? recommendations[latest.id] : null;
  const latestReview = latest ? reviews[latest.id] : null;
  // The plan shown first: the newest recording with an approved exercise, or
  // else the latest recording's plan while it waits for review.
  const planSession = sessions.find((s) => showFor(s) && (recommendations[s.id]?.exercises || []).some((e) => e.status === "approved"))
    || (latestRec && showFor(latest) ? latest : null);
  const planRec = planSession ? recommendations[planSession.id] : null;
  const planReview = planSession ? reviews[planSession.id] : null;

  return (
    <div className="space-y-4 sm:space-y-6 fade-in">
      {/* Greeting */}
      {header}

      {/* A failed load used to fall through to empty states, which read as "no
          data" instead of "could not load". The banner names the failure and
          offers the retry. */}
      {error && (
        <PageError onRetry={loadData} />
      )}

      {planRec && (
        <PlanCard
          sessionId={planSession.id}
          rec={planRec}
          note={planReview?.review_comment || planReview?.comment || ""}
          practitionerName={planReview?.practitioner_name}
          exerciseSessions={exerciseSessions}
        />
      )}

      <QuickRecord D={D} lang={lang} />

      {/* Lung status / AI summary; the empty state only before any recording */}
      {latestAnalysis ? (
        // The brand surface stays, capped: a saturated panel shouldn't span the
        // whole desktop column above the cards it summarises.
        <div className="max-w-2xl">
          <SummaryCard
            title={t("ai.summary")}
            summary={latestAnalysis.summary}
            foot={`${t("ai.generatedIn")} · ${latestReview ? t(`status.${latestRec?.status || "pending_review"}`) : t("ai.pendingReview")}`}
          />
        </div>
      ) : latestRawAnalysis ? (
        <div className="max-w-2xl">
          <SummaryCard
            title={t("ai.summary")}
            summary={G.wait}
            foot={t("ai.pendingReview")}
          />
        </div>
      ) : sessions.length === 0 ? (
        <EmptyState
          icon={Activity}
          title={t("patient.lungStatus")}
          description={t("patient.noRecordingsDesc")}
        />
      ) : null}

      <Disclaimer text={t("ai.disclaimer")} />

      {/* Latest recording detail — the patient's current status and the action on
          it. This sits with the summary, above the history, because it is what
          the page is opened for. */}
      {latest && (
        <div className="card-base card-static p-4 sm:p-5">
          <div className="flex items-center justify-between flex-wrap gap-x-2 gap-y-1 mb-3">
            <h3 className="font-extrabold text-base min-w-0" style={{ color: "var(--brand-text)" }}>{t("patient.lastRecording")}</h3>
            <Link to={`/patient/session/${latest.id}`} className="btn-text">{t("patient.viewHistory")} <ChevronRight className="w-3.5 h-3.5" /></Link>
          </div>
          <div className="flex items-center justify-between gap-2 text-sm mb-2">
            <span style={{ color: "var(--brand-muted-foreground)" }}>{t(`loc.${latest.body_location}`)}</span>
            <span className="flex-shrink-0" style={{ color: "var(--brand-muted-foreground)" }}>{new Date(latest.recording_date || latest.created_date).toLocaleDateString()}</span>
          </div>
          <div className="mb-3">
            <ModeIdentity mode={modeOf(latest)} />
          </div>
          {latestAnalysis && (
            <div className="flex items-center gap-2 mb-3">
              <span className="text-xs font-bold" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.classification")}:</span>
              <span className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{t(`class.${latestAnalysis.classification}`)}</span>
            </div>
          )}
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <StatusBadge status={latest.submission_status} />
            </div>
            {latest.submission_status === "not_sent" && (
              <div className="space-y-3">
                <div>
                  <label htmlFor="practitioner-select" className="block text-sm font-semibold mb-1.5" style={{ color: "var(--brand-muted-foreground)" }}>{t("patient.choosePractitioner")}</label>
                  {eligiblePractitioners.length === 0 ? (
                    <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{t("patient.noPractitioners")}</p>
                  ) : (
                    <select
                      id="practitioner-select"
                      value={selectedPractitioner}
                      onChange={(e) => setSelectedPractitioner(e.target.value)}
                      className="field"
                    >
                      <option value="">{t("patient.selectPractitioner")}</option>
                      {eligiblePractitioners.map((p) => (
                        <option key={p.id} value={p.created_by_id}>
                          {p.full_name}{p.specialization ? ` — ${p.specialization}` : ""}
                        </option>
                      ))}
                    </select>
                  )}
                </div>
                <button onClick={() => handleSend(latest.id)} disabled={sending === latest.id || !selectedPractitioner} className="btn-primary w-full">
                  {sending === latest.id ? <Loader2 className="w-4 h-4 animate-spin" /> : <><Send className="w-4 h-4" /> {t("patient.sendToPractitioner")}</>}
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      <IncompleteSessionsBanner />

      {/* First run: with no recordings yet, the three history surfaces would each
          render their own "nothing here yet" line — a stack of empty cards below
          the fold. One card explains what will fill this space instead, and they
          all return as soon as a first recording exists. */}
      {sessions.length === 0 ? (
        <EmptyState
          icon={TrendingUp}
          title={t("patient.trendsFirstTitle")}
          description={t("patient.trendsFirstDesc")}
        />
      ) : (
        <>
          <SectionHeader
            title={t("trends.title")}
            action={
              <Link to="/patient/trends" className="btn-text is-sm">
                {t("patient.viewTrends")} <ChevronRight className="w-3.5 h-3.5" />
              </Link>
            }
          />

          <LongitudinalTrendCard />

          <SoundHistoryChart />

          <ProgressTrendChart />
        </>
      )}

      <BreathingStatsCard />

      <FollowUpScheduler practitioners={practitioners} />

      {/* History link */}
      {sessions.length > 0 && (
        <Link to="/patient/history" className="btn-outline w-full justify-center">
          <Clock className="w-4 h-4" /> {t("patient.viewHistory")} ({sessions.length})
        </Link>
      )}
    </div>
  );
}
