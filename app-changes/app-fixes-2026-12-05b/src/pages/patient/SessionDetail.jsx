import React, { useEffect, useState, useCallback } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import Disclaimer from "@/components/Disclaimer";
import AudioPlayer from "@/components/AudioPlayer";
import { parseExercises } from "@/lib/exercises";
import { exerciseInfo, attachCardiacPlan, refreshCardiacPlan, patientAge } from "@/lib/exerciseSessions";
import { findExercise, exName, exText, planFor, figureFor, previewSegment } from "@/lib/exerciseLibrary";
import ExerciseFigure from "@/components/patient/ExerciseFigure";
import { stripHtml } from "@/lib/textUtils";
import { trHistory } from "@/lib/historyQa";
import { analyzeAudio, mapClassification, deriveSeverity, buildSummary, MODEL_VERSION } from "@/lib/lungClassifier";
import ExercisePlayer from "@/components/patient/ExercisePlayer";
import ExerciseGuideline from "@/components/patient/ExerciseGuideline";
import SubmissionPanel from "@/components/patient/SubmissionPanel";
import ClassificationBreakdown from "@/components/patient/ClassificationBreakdown";
import HeartAnalysisCard from "@/components/patient/HeartAnalysisCard";
import ResultCard from "@/components/brand/ResultCard";
import EarlierModelNote from "@/components/EarlierModelNote";
import ConfirmDialog from "@/components/brand/ConfirmDialog";
import ExerciseCard from "@/components/brand/ExerciseCard";
import PageLoader from "@/components/PageLoader";
import ReviewCard from "@/components/brand/ReviewCard";
import InferenceLoader from "@/components/brand/InferenceLoader";
import ModeIdentity from "@/components/brand/ModeIdentity";
import { ArrowLeft, Loader2, Sparkles, Clock, Check, X, Activity, Trash2, RotateCcw, HeartPulse } from "lucide-react";
import { audioFileName, hasAudio, resolveAudioSrc, useAudioSrc } from "@/lib/audioSource";
import { modeOf, practitionersForMode } from "@/lib/specialization";
import { sendForReview } from "@/lib/sendForReview";
import { seesAllResults, wasReviewed, heldFromReviews, latestReviewBatch, gateText } from "@/lib/reviewGate";
import AwaitingReview from "@/components/patient/AwaitingReview";
import { cleanReason } from "@/lib/screeningFlag";

// 28 Nov 2026 test fixes: heart recordings get heart headings; "1 Minute" in the
// singular; a practitioner's overall note shows once.
// 30 Nov 2026: exercises come from exerciseLibrary.js, each with its own timed
// program, animation and safety checks; heart plans follow the heart analysis.
// 5 Dec 2026 safety gating: the patient sees the AI result (lung pattern and
// scores, heart rate and murmur flag) and the suggested exercises only after a
// practitioner has reviewed this recording (src/lib/reviewGate.js). The
// recording itself (audio, site, date) stays visible. Admins see everything.
// 5 Dec 2026 needs-review hold: when the latest review asks for further
// review, the result and plan stay hidden and the patient sees only the
// practitioner's message.
// 5 Dec 2026: the AI-written paragraph is labelled as AI notes on the sound, not as
// medical observations (the wording rules are in base44/functions/assessSeverity).
const OBS_L = {
  en: { title: "AI notes on this recording", note: "Written by AI from the sound result only. It is not a diagnosis." },
  fil: { title: "Mga tala ng AI sa rekording na ito", note: "Isinulat ng AI batay lamang sa resulta ng tunog. Hindi ito diagnosis." },
};

const HEART_L = {
  en: { title: "Heart Sound Analysis", exercises: "Recommended Heart Exercises", note: "Practitioner's note", minute: "Minute", breath: "Breath", why: "Why this was suggested", rounds: "Jog rounds", round: "Jog round", reps: "Repetitions", step: (i, n) => `Exercise ${i} of ${n}`, order: "Do the exercises in order, one at a time.", locked: (x) => `Starts after: ${x}`, busy: "Finish or close the exercise that is running first.", doneToday: "Done today", again: "Do it again", next: "Next" },
  fil: { title: "Pagsusuri ng Tunog ng Puso", exercises: "Mga Inirerekomendang Ehersisyo para sa Puso", note: "Tala ng practitioner", minute: "Minuto", breath: "Paghinga", why: "Bakit ito iminungkahi", rounds: "Ikot ng jog", round: "Ikot ng jog", reps: "Ulit", step: (i, n) => `Ehersisyo ${i} sa ${n}`, order: "Gawin ang mga ehersisyo nang sunod-sunod, isa-isa.", locked: (x) => `Magsisimula pagkatapos ng: ${x}`, busy: "Tapusin o isara muna ang ehersisyong tumatakbo.", doneToday: "Tapos na ngayong araw", again: "Ulitin", next: "Susunod" },
};

// Minutes stated in a plan line such as "5 minutes, conversational pace" or
// "3 rounds · 40 seconds each"; null when the line gives no time.
function planMinutes(text) {
  const s = String(text || "");
  let m = s.match(/(\d+)\s*(?:minutes?|mins?|minuto)\b/i);
  if (m) return Number(m[1]);
  m = s.match(/(\d+)\s*rounds?\D+(\d+)\s*(?:seconds?|s)\b/i);
  if (m) return Math.max(1, Math.round((Number(m[1]) * Number(m[2])) / 60));
  return null;
}
import SiteComparisonCard from "@/components/patient/SiteComparisonCard";
import { withTimeout } from "@/lib/withTimeout";

export default function SessionDetail() {
  const { id } = useParams();
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const navigate = useNavigate();
  const [session, setSession] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [rec, setRec] = useState(null);
  const [reviews, setReviews] = useState({});
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);
  const [practitioners, setPractitioners] = useState([]);
  const [submissions, setSubmissions] = useState([]);
  const [selectedPractitioner, setSelectedPractitioner] = useState("");
  const [deleting, setDeleting] = useState(false);
  const [analyzeStatus, setAnalyzeStatus] = useState("");
  const [error, setError] = useState("");
  // 1 Dec 2026: one player at a time (the index of the open exercise), and the
  // approved exercises unlock in plan order as each is completed today.
  const [activeEx, setActiveEx] = useState(null);
  const [doneSessions, setDoneSessions] = useState([]);
  const [finishedEx, setFinishedEx] = useState(null);
  // Practitioner reviews of this recording, for the safety gate.
  const [sessionReviews, setSessionReviews] = useState([]);
  const { src: audioSrc } = useAudioSrc(session);

  const reviewsFor = (recommendationId) =>
    base44.entities.PractitionerReview.filter({ recommendation_id: recommendationId }, "-created_date", 200);

  const load = useCallback(async () => {
    try {
      // Independent reads go out together, so the page resolves in one round
      // trip instead of a waterfall of five. Case records are looked up by this
      // session's id rather than by scanning the newest records app-wide, which
      // stops finding older sessions once enough records exist.
      const [s, analyses, recs, pracs, subs, hearts, sRevs] = await Promise.all([
        withTimeout(base44.entities.AuscultationSession.get(id), "Recording"),
        withTimeout(base44.entities.AIAnalysis.filter({ session_id: id }, "-created_date", 5), "Analyses"),
        withTimeout(base44.entities.AIRecommendation.filter({ session_id: id }, "-created_date", 5), "Recommendations"),
        withTimeout(base44.entities.PractitionerProfile.filter({ verification_status: "verified" }), "Practitioners"),
        withTimeout(base44.entities.SessionSubmission.filter({ session_id: id }, "-created_date", 50), "Submissions"),
        base44.entities.HeartAnalysis.filter({ session_id: id }, "-created_date", 1).catch(() => []),
        base44.entities.PractitionerReview.filter({ session_id: id }, "-created_date", 50).catch(() => []),
      ]);
      setSession(s);
      setSessionReviews(sRevs || []);
      const found = analyses[0] || null;
      setAnalysis(found);
      let r = recs[0] || null;
      // A heart recording's cardiac plan is attached on first view and still
      // waits for a cardiac practitioner. It carries the session's practitioners
      // so a reviewer who already has the case can see it.
      // The plan follows the heart analysis: light activity until it is run, and
      // no jogging when a murmur is flagged or the rate is unusual. An unreviewed
      // plan is rebuilt when the analysis changes; a reviewed one never is.
      // Never once the recording has been reviewed: a plan made after the
      // review would reach the patient unreviewed (5 Dec 2026).
      const reviewedNow = (sRevs || []).length > 0 || wasReviewed(s);
      if (modeOf(s) === "heart" && user?.id && s.created_by_id === user.id && !reviewedNow) {
        const heart = hearts[0] || null;
        try {
          if (!r && !found) {
            r = await attachCardiacPlan(id, s.practitioner_ids, heart, await patientAge(user.id));
          } else if (r) {
            const updated = await refreshCardiacPlan(r, heart, await patientAge(user.id));
            if (updated) r = { ...r, ...updated };
          }
        } catch (e) {}
      }
      setRec(r);
      if (user?.id) {
        try {
          const ex = await base44.entities.ExerciseSession.filter({ session_id: id, patient_id: user.id }, "-created_date", 100);
          setDoneSessions(ex.filter((x) => x.status === "completed"));
        } catch (e) { /* without it, every exercise counts as not done today */ }
      }
      setPractitioners(pracs);
      setSubmissions(subs);
      if (r) {
        const rvs = await withTimeout(reviewsFor(r.id), "Reviews");
        const byIndex = {};
        rvs.forEach((rv) => {
          const k = rv.exercise_index ?? 0;
          if (!byIndex[k]) byIndex[k] = [];
          byIndex[k].push(rv);
        });
        setReviews(byIndex);
      } else {
        setReviews({});
      }
    } catch (e) { setError(e?.message || ""); } finally { setLoading(false); }
  }, [id, user?.id]);

  useEffect(() => { load(); }, [load]);

  // A new heart analysis rebuilds the unreviewed heart plan (see load).
  useEffect(() => {
    if (modeOf(session) !== "heart") return undefined;
    let unsubscribe;
    try {
      unsubscribe = base44.entities.HeartAnalysis.subscribe((ev) => {
        const sid = ev?.data?.session_id;
        if (!sid || sid === id) load();
      });
    } catch (e) { /* live updates unavailable: the plan updates on the next visit */ }
    return () => { try { unsubscribe?.(); } catch (e) { /* ignore */ } };
  }, [session?.mode, id, load]);

  const clearAnalysis = async () => {
    if (analysis) await base44.entities.AIAnalysis.delete(analysis.id);
    if (rec) {
      for (const rv of await reviewsFor(rec.id)) {
        await base44.entities.PractitionerReview.delete(rv.id);
      }
      await base44.entities.AIRecommendation.delete(rec.id);
    }
    setAnalysis(null);
    setRec(null);
    setReviews({});
  };

  const handleRerun = async () => {
    setAnalyzing(true);
    try {
      await clearAnalysis();
    } catch (e) {}
    setAnalyzing(false);
    handleAnalyze();
  };

  const handleAnalyze = async () => {
    // The classifier is a lung-sound model. It must never label a heart sound.
    if (modeOf(session) !== "lung") return;
    if (!hasAudio(session)) { setError(t("common.error")); return; }
    setAnalyzing(true);
    setAnalyzeStatus("loading");
    setError("");
    try {
      const playableUrl = await resolveAudioSrc(session);
      if (!playableUrl) { setError(t("common.error")); return; }
      const { top, results } = await analyzeAudio(playableUrl, (s) => setAnalyzeStatus(s));
      const label = (top?.label || "").toLowerCase();
      // A whole-file average can never be a true 100% for one class — cap it.
      const confidence = Math.min(99, Math.round((top?.value ?? 0) * 100));
      const classification = mapClassification(label);

      // LLM-based severity + observations, with rule-based fallback
      let severity = deriveSeverity(classification, confidence);
      let obs = results.map((r) => `${r.label}: ${(r.value * 100).toFixed(0)}%`).join("; ");
      let ageForPlan = null;
      setAnalyzeStatus("assessing");
      try {
        const profiles = await base44.entities.PatientProfile.filter({ created_by_id: user.id });
        const profile = profiles[0];
        ageForPlan = profile?.age ?? null;
        const historyText = (answers) =>
          (answers || []).map((a) => `${trHistory(t, a.question)}: ${trHistory(t, a.answer)}`).join("; ");
        const res = await base44.functions.invoke("assessSeverity", {
          classification,
          confidence,
          symptoms: session.symptoms || "",
          age: profile?.age,
          sex: profile?.sex || "",
          medicalHistory: historyText(profile?.medical_history_answers),
          familyHistory: historyText(profile?.family_history_answers),
          language: lang,
        });
        if (res.data?.severity) severity = res.data.severity;
        if (res.data?.observations) obs = res.data.observations;
      } catch (e) {
        // fall back to rule-based severity and raw model output
      }
      const { recommendation, reason, exercises } = planFor({ mode: "lung", classification, severity, age: ageForPlan });
      // Records made after the recording was sent carry the same practitioners,
      // so a reviewer who already has the case can open them.
      const practitioner_ids = Array.isArray(session.practitioner_ids) ? session.practitioner_ids : [];
      await base44.entities.AIAnalysis.create({
        session_id: id,
        practitioner_ids,
        classification,
        summary: buildSummary(classification),
        lung_status: classification === "normal" ? "Clear" : "Requires Review",
        confidence,
        severity,
        all_results: results.map((r) => ({ label: r.label, value: r.value })),
        observations: obs,
        model_version: MODEL_VERSION,
        generated_at: new Date().toISOString(),
      });
      await base44.entities.AIRecommendation.create({
        session_id: id,
        practitioner_ids,
        recommendation,
        reason,
        status: "pending_review",
        exercises,
        // No plan suggested (e.g. an undetermined result): the practitioner decides.
        no_plan: exercises.length === 0,
        created_at: new Date().toISOString(),
      });
      load();
    } catch (e) {
      setError(e?.message || t("common.error"));
    } finally { setAnalyzing(false); setAnalyzeStatus(""); }
  };

  const handleSend = async () => {
    if (!selectedPractitioner) return;
    setSending(true);
    setError("");
    try {
      const chosen = eligiblePractitioners.find((p) => p.created_by_id === selectedPractitioner);
      await sendForReview({
        sessions: [session],
        practitionerId: selectedPractitioner,
        practitionerName: chosen?.full_name,
        patientId: session.patient_id || user.id,
        mode: modeOf(session),
      });
      setSelectedPractitioner("");
      load();
    } catch (e) { setError(e?.message || t("common.error")); } finally { setSending(false); }
  };

  const handleDelete = async () => {
    setDeleting(true);
    setError("");
    try {
      if (analysis) await base44.entities.AIAnalysis.delete(analysis.id);
      if (rec) {
        for (const rv of await reviewsFor(rec.id)) {
          await base44.entities.PractitionerReview.delete(rv.id);
        }
        await base44.entities.AIRecommendation.delete(rec.id);
      }
      for (const h of await base44.entities.HeartAnalysis.filter({ session_id: id }).catch(() => [])) {
        await base44.entities.HeartAnalysis.delete(h.id);
      }
      for (const sub of submissions) {
        await base44.entities.SessionSubmission.delete(sub.id);
      }
      await base44.entities.AuscultationSession.delete(id);
      navigate("/patient/history");
    } catch (e) { setError(e?.message || t("common.error")); } finally { setDeleting(false); }
  };


  if (loading) return <PageLoader />;
  if (!session) return <p className="text-center py-10" style={{ color: "var(--brand-muted-foreground)" }}>{t("common.error")}</p>;

  const isHeart = modeOf(session) === "heart";
  // Only practitioners authorized for this recording's auscultation mode.
  const eligiblePractitioners = practitionersForMode(practitioners, modeOf(session));
  // Safety gate: results and plans only after a practitioner's review.
  const G = gateText(lang);
  const seesAll = seesAllResults(user);
  const reviewed = sessionReviews.length > 0 || wasReviewed(session);
  // Requires Further Review: the result and plan stay hidden until a later
  // review releases them; the practitioner's message is shown instead.
  const held = !seesAll && heldFromReviews(sessionReviews);
  const showResults = seesAll || (reviewed && !held);
  // A new analysis after the review would show an unreviewed result, so it is
  // not offered then.
  const canAnalyze = seesAll || !reviewed;
  const sent = submissions.length > 0;
  // 5 Dec 2026: a review shows the name the admin verified. Reviews written before
  // 28 Nov carry the account's username, so the name is looked up from the profile.
  const nameOf = (rv) => practitioners.find((p) => p.created_by_id === rv?.practitioner_id)?.full_name || rv?.practitioner_name || "";

  return (
    <div className="space-y-4 sm:space-y-5 fade-in">
      <button onClick={() => navigate("/patient/history")} className="btn-text">
        <ArrowLeft className="w-4 h-4" /> {t("common.back")}
      </button>

      <div>
        <h1 className="text-xl sm:text-2xl font-extrabold break-words" style={{ color: "var(--brand-text)" }}>{t(`loc.${session.body_location}`)}</h1>
        <div className="mt-2">
          <ModeIdentity mode={modeOf(session)} />
        </div>
        <div className="flex flex-wrap items-center gap-x-3 gap-y-1 mt-2 text-sm" style={{ color: "var(--brand-muted-foreground)" }}>
          <span className="flex items-center gap-1 min-w-0 break-words"><Clock className="w-3.5 h-3.5 flex-shrink-0" /> {new Date(session.recording_date || session.created_date).toLocaleString()}</span>
          {session.duration_seconds > 0 && <span>· {session.duration_seconds}s</span>}
        </div>
      </div>

      {hasAudio(session) && (
        <div className="card-base p-4 sm:p-5">
          <p className="font-bold text-sm mb-1" style={{ color: "var(--brand-text)" }}>{t("practitioner.listen")}</p>
          <p className="text-xs mb-3 break-words" style={{ color: "var(--brand-muted-foreground)" }}>
            {t("record.fileName")}: <span className="font-mono">{audioFileName(session)}</span>
          </p>
          {audioSrc
            ? <AudioPlayer src={audioSrc} />
            : <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{t("audio.loading")}</p>}
        </div>
      )}

      {session.symptoms && (
        <div className="card-base p-4">
          <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{t("record.symptoms")}</p>
          <p className="text-sm whitespace-pre-wrap" style={{ color: "var(--brand-text)" }}>{stripHtml(session.symptoms)}</p>
        </div>
      )}

      {/* AI Analysis — lung recordings: the lung-sound classifier; heart recordings: the heart-sound models. */}
      <div className="card-base p-4 sm:p-5">
        <div className="flex items-center gap-2 mb-3">
          {isHeart
            ? <HeartPulse className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
            : <Sparkles className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />}
          <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{isHeart ? (HEART_L[lang] || HEART_L.en).title : t("ai.title")}</h3>
        </div>
        {isHeart ? (
          held ? <AwaitingReview held /> : <HeartAnalysisCard session={session} canRun={canAnalyze} canRerun={submissions.length === 0} hideResult={!showResults} sent={sent} />
        ) : analyzing ? (
          <InferenceLoader status={analyzeStatus} error={error} />
        ) : analysis && !showResults ? (
          <AwaitingReview sent={sent} held={held} />
        ) : analysis ? (
          <div className="space-y-3 fade-in">
            <ResultCard
              classification={analysis.classification}
              severity={analysis.severity}
              summary={analysis.summary}
            >
              <ClassificationBreakdown
                results={analysis.all_results}
                fallbackClassification={analysis.classification}
                fallbackConfidence={analysis.confidence}
              />
            </ResultCard>
            <EarlierModelNote analysis={analysis} />
            {analysis.observations && (
              <div>
                {/* 5 Dec 2026: was "Relevant Observations"; says plainly that AI wrote it */}
                <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{(OBS_L[lang] || OBS_L.en).title}</p>
                <p className="text-sm" style={{ color: "var(--brand-text)" }}>{analysis.observations}</p>
                <p className="text-xs italic mt-1" style={{ color: "var(--brand-muted-foreground)" }}>{(OBS_L[lang] || OBS_L.en).note}</p>
              </div>
            )}
            <div className="pt-2">
              {submissions.length > 0 ? (
                <p className="text-xs italic" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.rerunLocked")}</p>
              ) : (
                <ConfirmDialog
                  tone="primary"
                  icon={RotateCcw}
                  title={t("ai.rerun")}
                  description={t("ai.rerunConfirm")}
                  confirmLabel={t("ai.rerun")}
                  onConfirm={handleRerun}
                  trigger={
                    <button className="btn-outline">
                      <RotateCcw className="w-4 h-4" /> {t("ai.rerun")}
                    </button>
                  }
                />
              )}
            </div>
          </div>
        ) : !canAnalyze ? (
          <p className="text-sm text-center py-4" style={{ color: "var(--brand-muted-foreground)" }}>{G.reviewedNoAnalysis}</p>
        ) : (
          <div className="text-center py-6">
            <p className="text-sm font-bold mb-1" style={{ color: "var(--brand-text)" }}>{t("ai.pending")}</p>
            <p className="text-xs mb-4" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.pendingDesc")}</p>
            <button onClick={handleAnalyze} className="btn-primary">
              <Sparkles className="w-4 h-4" /> {t("ai.runAnalysis")}
            </button>
            {!showResults && (
              <p className="text-xs mt-3" style={{ color: "var(--brand-muted-foreground)" }}>{G.runNote}</p>
            )}
          </div>
        )}
        {/* A failure stays visible after the loader closes, so the user knows to retry. */}
        {error && !analyzing && !isHeart && (
          <p className="text-xs mt-3 font-semibold text-center" role="alert" style={{ color: "var(--brand-destructive)" }}>{error}</p>
        )}
      </div>

      {/* 5 Dec 2026: not on a recording held for further review, where it confused the page. */}
      {!held && <SiteComparisonCard session={session} />}

      <Disclaimer text={t("ai.disclaimer")} />

      {/* On hold (Requires Further Review): only the practitioner's message. */}
      {held && (() => {
        const notes = latestReviewBatch(sessionReviews)
          .filter((rv) => rv.review_comment && String(rv.review_comment).trim())
          .filter((rv, i, arr) => arr.findIndex((x) => x.review_comment === rv.review_comment && x.practitioner_id === rv.practitioner_id) === i);
        // The top card already says the result is on hold; this card carries only the note.
        if (notes.length === 0) return null;
        return (
          <div className="card-base p-4 sm:p-5">
            <div className="flex items-start gap-2.5">
              <Clock className="w-5 h-5 flex-shrink-0 mt-0.5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
              <div className="min-w-0 space-y-2">
                <p className="text-sm font-bold" style={{ color: "var(--brand-text)" }}>{G.heldNote}</p>
                {notes.slice(0, 3).map((rv) => (
                  <div key={`h-${rv.id}`} className="p-3 rounded-xl" style={{ background: "var(--brand-muted)" }}>
                    <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{nameOf(rv) || G.heldNote}</p>
                    <p className="text-sm italic whitespace-pre-wrap break-words" style={{ color: "var(--brand-text)" }}>"{rv.review_comment}"</p>
                  </div>
                ))}

              </div>
            </div>
          </div>
        );
      })()}

      {/* Before review: no exercise plan is suggested to the patient. */}
      {rec && !showResults && !held && (
        <div className="card-base p-4 sm:p-5">
          <div className="flex items-center gap-2 mb-2">
            <Activity className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
            <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{isHeart ? (HEART_L[lang] || HEART_L.en).exercises : t("ai.exercises")}</h3>
          </div>
          <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{G.plan}</p>
        </div>
      )}

      {/* Reviewed without an exercise plan record: the practitioner's note still reaches the patient. */}
      {!rec && showResults && sessionReviews.length > 0 && (() => {
        const unique = sessionReviews.filter((rv, i, arr) => arr.findIndex((x) => x.practitioner_id === rv.practitioner_id) === i);
        return unique.map((rv) => (
          <ReviewCard
            key={`s-${rv.id}`}
            reviewed
            practitionerName={nameOf(rv)}
            specialization={t(isHeart ? "spec.cardiac" : "spec.respiratory")}
            comment={rv.review_comment}
          />
        ));
      })()}

      {/* Recommended Exercises — per exercise (after review) */}
      {rec && showResults && (() => {
        const exercises = parseExercises(rec);
        const HLx = HEART_L[lang] || HEART_L.en;
        const statusOf = (ex) => {
          const rvs = reviews[ex.index] || [];
          if (rvs.length === 0) return ex.status;
          if (rvs.some((rv) => rv.decision === "disapproved")) return "disapproved";
          return rvs.some((rv) => rv.decision === "approved") ? "approved" : "needs_review";
        };
        const titleOf = (ex) => {
          const lib = findExercise(ex.key, ex.name);
          return lib && ex.key ? exName(lib, lang) : ex.name;
        };
        // Completed today, matched by the exercise's key or its saved name.
        const today = new Date().toDateString();
        const doneToday = (ex) => {
          const lib = findExercise(ex.key, ex.name);
          return doneSessions.some((x) =>
            new Date(x.completed_at || x.created_date).toDateString() === today &&
            ((ex.key && x.exercise_key === ex.key) || x.exercise_name === ex.name || (lib && x.exercise_name === lib.name?.en)));
        };
        const approved = exercises.filter((ex) => statusOf(ex) === "approved");
        const startEx = (index) => {
          setActiveEx(index);
          setFinishedEx(null);
          setTimeout(() => document.getElementById(`ex-card-${index}`)?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
        };
        return (
          <div className="space-y-3">
            <div className="card-base p-4 sm:p-5">
              <div className="flex items-center gap-2 mb-3">
                <Activity className="w-5 h-5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
                <h3 className="font-extrabold text-base" style={{ color: "var(--brand-text)" }}>{isHeart ? (HEART_L[lang] || HEART_L.en).exercises : t("ai.exercises")}</h3>
              </div>
              {rec.reason && (
                <>
                  <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.reason")}</p>
                  <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{cleanReason(rec.reason)}</p>
                </>
              )}
            </div>

            {approved.length > 1 && (
              <p className="text-xs px-1" style={{ color: "var(--brand-muted-foreground)" }}>{HLx.order}</p>
            )}

            {exercises.map((ex) => {
              const rvs = reviews[ex.index] || [];
              // A disapproval from any reviewer wins over an approval from another.
              const status = statusOf(ex);
              // Order: an approved exercise starts only when every approved one
              // before it is done today, and only while no other one is open.
              const pos = approved.findIndex((x) => x.index === ex.index);
              const blocker = pos > 0 ? approved.slice(0, pos).find((x) => !doneToday(x)) : null;
              const isDone = status === "approved" && doneToday(ex);
              const busy = activeEx !== null && activeEx !== ex.index;
              const nextEx = pos >= 0 ? approved[pos + 1] : null;
              const HL = HEART_L[lang] || HEART_L.en;
              const lib = findExercise(ex.key, ex.name);
              const info = lib ? exerciseInfo(ex.name, analysis?.classification, ex.key) : null;
              // An exercise the library does not know keeps the time written in its plan.
              const minutes = info ? info.minutes : planMinutes(ex.description);
              const unit = (n, one, many) => (n === 1 && lang !== "fil" ? one : many);
              const count = !info ? null
                : info.jogRounds ? { label: unit(info.jogRounds, HL.round, HL.rounds), value: info.jogRounds }
                : info.breaths ? { label: unit(info.breaths, HL.breath, t("breathing.reps")), value: info.breaths }
                : info.reps ? { label: HL.reps, value: info.reps }
                : null;
              const isOpen = activeEx === ex.index;
              const pv = previewSegment(lib);
              return (
                <div key={ex.index} id={`ex-card-${ex.index}`} style={{ scrollMarginTop: 16 }}>
                <ExerciseCard
                  eyebrow={pos >= 0 && approved.length > 1 ? HLx.step(pos + 1, approved.length) : t("ai.recommendation")}
                  name={lib && ex.key ? exName(lib, lang) : ex.name}
                  description={lib && ex.key ? exText(lib.dose, lang) : ex.description}
                  badge={<StatusBadge decision status={status} />}
                  visual={lib ? (
                    <ExerciseFigure
                      variant={figureFor(lib, pv)}
                      hands={lib.key === "diaphragmatic" ? "belly" : "lap"}
                      dir={pv?.dir}
                      travel={!!pv?.travel}
                      className="h-full w-auto"
                    />
                  ) : null}
                  meta={[
                    minutes != null && { label: unit(minutes, HL.minute, t("breathing.stats.minutes")), value: minutes },
                    count,
                  ].filter(Boolean)}
                  actionLabel={isDone ? HLx.again : t("ai.startExercise")}
                  onAction={status === "approved" && !isOpen && !busy && !blocker
                    ? () => startEx(ex.index)
                    : undefined}
                >
                  {status === "approved" && !isOpen && (isDone || blocker || busy) && (
                    <p className="text-xs flex items-center gap-1.5" style={{ color: isDone ? "var(--brand-success)" : "var(--brand-muted-foreground)" }}>
                      {isDone && <Check className="w-3.5 h-3.5" />}
                      {busy ? HLx.busy : blocker ? HLx.locked(titleOf(blocker)) : HLx.doneToday}
                    </p>
                  )}
                  {ex.why && (
                    <p className="text-xs" style={{ color: "var(--brand-secondary)" }}>
                      <span className="font-semibold">{HL.why}:</span> {ex.why}
                    </p>
                  )}

                  <ExerciseGuideline name={ex.name} exKey={ex.key} />

                  {status === "pending_review" && (
                    <p className="text-xs italic" style={{ color: "var(--brand-muted-foreground)" }}>{t("ai.exercisesNote")}</p>
                  )}

                  {rvs.map((rv) => (
                    <div key={rv.id} className="p-2.5 rounded-lg" style={{ background: rv.decision === "approved" ? "rgba(30,158,106,.08)" : rv.decision === "disapproved" ? "rgba(216,70,43,.08)" : "var(--brand-muted)" }}>
                      <p className="text-xs font-bold mb-1 flex items-center gap-1.5" style={{ color: rv.decision === "approved" ? "var(--brand-success)" : rv.decision === "disapproved" ? "var(--brand-destructive)" : "var(--brand-secondary)" }}>
                        {rv.decision === "approved" ? <Check className="w-3.5 h-3.5" /> : <X className="w-3.5 h-3.5" />}
                        {t(`status.${rv.decision === "approved" ? "approved" : rv.decision === "disapproved" ? "disapproved" : "needs_review"}`)}
                      </p>
                      {rv.comment && <p className="text-xs italic mb-1" style={{ color: "var(--brand-text)" }}>"{rv.comment}"</p>}
                      <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{nameOf(rv)} · {new Date(rv.reviewed_at).toLocaleString()}</p>
                    </div>
                  ))}

                  {status === "approved" && isOpen && (
                    <ExercisePlayer
                      onClose={() => setActiveEx(null)}
                      exKey={ex.key}
                      exerciseName={ex.name}
                      sessionId={id}
                      classification={isHeart ? "heart" : analysis?.classification}
                      onSaved={(saved) => { if (saved?.status === "completed") { setDoneSessions((d) => [saved, ...d]); setFinishedEx(ex.index); } }}
                    />
                  )}

                  {/* Once this one is done today, the next one in the plan is one tap away. */}
                  {status === "approved" && isOpen && finishedEx === ex.index && nextEx && (
                    <button onClick={() => startEx(nextEx.index)} className="btn-primary w-full justify-center">
                      {HLx.next}: {titleOf(nextEx)}
                    </button>
                  )}

                  {status === "disapproved" && (
                    <p className="text-xs" style={{ color: "var(--brand-destructive)" }}>{t("ai.exercisesDisapproved")}</p>
                  )}
                </ExerciseCard>
                </div>
              );
            })}

            {/* Practitioner decision — approvals use the branded review card */}
            {(() => {
              const unique = Object.values(reviews).flat().filter((rv, i, arr) => arr.findIndex((x) => x.practitioner_id === rv.practitioner_id) === i);
              const approved = unique.filter((rv) => rv.decision === "approved");
              const other = unique.filter((rv) => rv.decision !== "approved" && rv.review_comment);
              return (
                <>
                  {approved.map((rv) => (
                    <ReviewCard
                      key={rv.id}
                      className="mt-3"
                      reviewed={rv.exercise_index === -1}
                      practitionerName={nameOf(rv)}
                      specialization={t(isHeart ? "spec.cardiac" : "spec.respiratory")}
                      comment={rv.review_comment}
                    />
                  ))}
                  {other.slice(0, 3).map((rv) => (
                    <div key={`c-${rv.id}`} className="mt-3 p-3 rounded-xl" style={{ background: "var(--brand-muted)" }}>
                      <p className="text-xs font-bold uppercase mb-1" style={{ color: "var(--brand-muted-foreground)" }}>{(HEART_L[lang] || HEART_L.en).note} · {nameOf(rv)}</p>
                      <p className="text-sm italic" style={{ color: "var(--brand-text)" }}>"{rv.review_comment}"</p>
                    </div>
                  ))}
                </>
              );
            })()}
          </div>
        );
      })()}

      {/* Delete */}
      <ConfirmDialog
        title={t("patient.deleteRecording")}
        description={t("patient.deleteConfirm")}
        confirmLabel={t("patient.deleteRecording")}
        onConfirm={handleDelete}
        triggerClassName="w-full"
        trigger={
          <button disabled={deleting} className="btn-destructive w-full">
            {deleting ? <Loader2 className="w-4 h-4 animate-spin" /> : <><Trash2 className="w-4 h-4" /> {t("patient.deleteRecording")}</>}
          </button>
        }
      />

      {/* Send — a heart recording can be sent with or without its heart-sound analysis. */}
      <SubmissionPanel
        submissions={submissions}
        practitioners={eligiblePractitioners}
        analysisReady={!!analysis || isHeart}
        selected={selectedPractitioner}
        onSelect={setSelectedPractitioner}
        sending={sending}
        onSend={handleSend}
      />
    </div>
  );
}
