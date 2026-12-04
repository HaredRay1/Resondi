import React, { useEffect, useState, useCallback } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import Disclaimer from "@/components/Disclaimer";
import SessionReviewCard from "@/components/practitioner/SessionReviewCard";
import { parseExercises } from "@/lib/exercises";
import { isAuthorizedFor, modeOf } from "@/lib/specialization";
import { withTimeout } from "@/lib/withTimeout";
import HistoryAccordion from "@/components/practitioner/HistoryAccordion";
import PageLoader from "@/components/PageLoader";
import EmptyState from "@/components/EmptyState";
import StatusNotice from "@/components/brand/StatusNotice";
import { ArrowLeft, Play, Sparkles, ShieldCheck, Check, X, RotateCw, Loader2, AlertCircle, Activity, User as UserIcon } from "lucide-react";

export default function PractitionerPatientDetail() {
  const { id } = useParams();
  const { user } = useAuth();
  const t = useT();
  const navigate = useNavigate();
  const [profile, setProfile] = useState(null);
  const [sessions, setSessions] = useState([]);
  const [analyses, setAnalyses] = useState({});
  const [recs, setRecs] = useState({});
  const [reviews, setReviews] = useState({});
  const [submissions, setSubmissions] = useState({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(null);
  const [reviewError, setReviewError] = useState("");

  const load = useCallback(async () => {
    try {
      // The patient's history is only released because this practitioner holds a
      // case for them — the function re-checks that server-side.
      // A failed profile lookup must not blank the whole record: the recordings
      // still render below it.
      try {
        const profileRes = await withTimeout(
          base44.functions.invoke("getCasePatientProfiles", { patientIds: [id] }),
          "Patient profile",
          4000
        );
        setProfile(profileRes.data?.profiles?.[id] || null);
      } catch (e) {
        setProfile(null);
      }
      const [subs, myProfiles, raw] = await Promise.all([
        withTimeout(base44.entities.SessionSubmission.filter({ practitioner_id: user.id, patient_id: id }, "-created_date", 200), "Submissions"),
        withTimeout(base44.entities.PractitionerProfile.filter({ created_by_id: user.id }), "Practitioner"),
        withTimeout(base44.entities.AuscultationSession.filter({ patient_id: id }, "-created_date", 100), "Recordings"),
      ]);
      const subBySession = {};
      subs.forEach((sub) => { subBySession[sub.session_id] = sub; });
      setSubmissions(subBySession);
      const myProfile = myProfiles[0] || null;
      // Only sessions inside this practitioner's authorized specializations.
      const sess = raw.filter((s) => subBySession[s.id] && isAuthorizedFor(myProfile, modeOf(s)));
      setSessions(sess);
      const [allA, allR, allRv] = await Promise.all([
        withTimeout(base44.entities.AIAnalysis.list("-created_date", 200), "Analyses"),
        withTimeout(base44.entities.AIRecommendation.list("-created_date", 200), "Recommendations"),
        withTimeout(base44.entities.PractitionerReview.list("-created_date", 200), "Reviews"),
      ]);
      const aMap = {}; const rMap = {}; const rvMap = {};
      sess.forEach((s) => {
        aMap[s.id] = allA.find((a) => a.session_id === s.id);
        const r = allR.find((x) => x.session_id === s.id);
        rMap[s.id] = r;
        if (r) {
          // Map this practitioner's own reviews by exercise_index (reviews are private)
          const rvs = allRv.filter((rv) => rv.recommendation_id === r.id && rv.practitioner_id === user.id);
          const byIndex = {};
          rvs.forEach((rv) => { byIndex[rv.exercise_index ?? 0] = rv; });
          rvMap[s.id] = byIndex;
        }
      });
      setAnalyses(aMap); setRecs(rMap); setReviews(rvMap);
    } catch (e) {} finally { setLoading(false); }
  }, [id, user]);

  useEffect(() => { load(); }, [load]);

  const CATEGORIES = [
    { key: "pending", label: t("practitioner.categoryPending"), color: "var(--brand-primary)", badgeBg: "var(--brand-muted)", match: ["pending_review"] },
    { key: "approved", label: t("practitioner.categoryApproved"), color: "var(--brand-success)", badgeBg: "rgba(30,158,106,.12)", match: ["approved"] },
    { key: "disapproved", label: t("practitioner.categoryDisapproved"), color: "var(--brand-destructive)", badgeBg: "rgba(216,70,43,.12)", match: ["disapproved"] },
    { key: "needs_review", label: t("practitioner.categoryNeedsReview"), color: "#E8852E", badgeBg: "rgba(232,133,46,.12)", match: ["needs_review"] },
  ];

  const handleReview = async (sessionId, exerciseDecisions, overallComment) => {
    // 5 Dec 2026: no decisions means a recording with no exercises to decide
    // (a flagged murmur, an undetermined result, no plan record): it is marked
    // as reviewed with the practitioner's note, which releases the patient's result.
    if (!Array.isArray(exerciseDecisions)) return;
    const markReviewed = exerciseDecisions.length === 0;
    if (!markReviewed && !recs[sessionId]) return;
    setSubmitting(sessionId);
    setReviewError("");
    try {
      const rec = recs[sessionId];
      const exercises = parseExercises(rec);
      // Update each exercise's status on the recommendation
      const updatedExercises = exercises.map((ex) => {
        const dec = exerciseDecisions.find((d) => d.index === ex.index);
        return {
          name: ex.name,
          description: ex.description,
          status: dec ? dec.decision : ex.status,
        };
      });
      // The review is written server-side so the practitioner's specialty is
      // re-checked there and cannot be bypassed from the browser.
      await base44.functions.invoke("submitPractitionerReview", {
        sessionId,
        exerciseDecisions,
        overallComment: overallComment || "",
        updatedExercises,
        markReviewed,
      });
      load();
    } catch (e) {
      setReviewError(e?.response?.data?.error || t("spec.denied"));
    } finally { setSubmitting(null); }
  };

  if (loading) return <PageLoader />;

  return (
    <div className="space-y-5 fade-in">
      <button onClick={() => navigate("/practitioner/patients")} className="btn-text">
        <ArrowLeft className="w-4 h-4" /> {t("common.back")}
      </button>

      {/* Patient profile */}
      <div className="card-base card-static p-5">
        <div className="flex items-center gap-2 mb-4">
          <UserIcon className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
          <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{t("practitioner.patientProfile")}</h3>
        </div>
        <p className="text-base font-extrabold mb-2" style={{ color: "var(--brand-text)" }}>{profile?.full_name || sessions[0]?.patient_name || "Patient"}</p>
        <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm" style={{ color: "var(--brand-muted-foreground)" }}>
          {profile?.age != null && <span>{t("practitioner.age")}: {profile.age}</span>}
          {profile?.sex && <span>{t(`onboarding.sex${profile.sex === "prefer_not_to_say" ? "Prefer" : profile.sex.charAt(0).toUpperCase() + profile.sex.slice(1)}`)}</span>}
        </div>
        <HistoryAccordion
          medical={profile?.medical_history_answers || []}
          family={profile?.family_history_answers || []}
        />
      </div>

      {/* Recordings - categorized by review status */}
      <div>
        <h3 className="font-extrabold text-base mb-3" style={{ color: "var(--brand-text)" }}>{t("practitioner.recordings")}</h3>
        {reviewError && <StatusNotice tone="danger" description={reviewError} className="mb-3" />}
        {sessions.length === 0 ? (
          <EmptyState icon={Activity} title={t("practitioner.recordings")} description={t("practitioner.noRecordings")} />
        ) : (
          <div className="space-y-6">
            {CATEGORIES.map((cat) => {
              const catSessions = sessions.filter((s) => cat.match.includes(submissions[s.id]?.submission_status));
              if (catSessions.length === 0) return null;
              return (
                <div key={cat.key}>
                  <div className="flex items-center gap-2 mb-3">
                    <span className="w-2.5 h-2.5 rounded-full" style={{ background: cat.color }} />
                    <h4 className="font-bold text-sm uppercase tracking-wide" style={{ color: cat.color }}>{cat.label}</h4>
                    <span className="text-xs font-bold px-2 py-0.5 rounded-full" style={{ background: cat.badgeBg, color: cat.color }}>{catSessions.length}</span>
                  </div>
                  <div className="space-y-4">
                    {catSessions.map((s) => (
                      <SessionReviewCard
                        key={s.id}
                        session={s}
                        status={submissions[s.id]?.submission_status}
                        analysis={analyses[s.id]}
                        rec={recs[s.id]}
                        reviews={reviews[s.id]}
                        submitting={submitting === s.id}
                        onReview={handleReview}
                      />
                    ))}
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}