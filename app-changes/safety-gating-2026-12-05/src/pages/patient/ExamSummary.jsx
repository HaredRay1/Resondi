import React, { useEffect, useState, useCallback } from "react";
import { useParams, useNavigate, Link } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { useT, useLanguage } from "@/lib/i18n";
import { seesAllResults, reviewedSessionIds, isReviewed, wasReviewed, gateText } from "@/lib/reviewGate";
import { base44 } from "@/api/base44Client";
import StatusBadge from "@/components/brand/StatusBadge";
import ModeIdentity from "@/components/brand/ModeIdentity";
import HeartAnalysisCard from "@/components/patient/HeartAnalysisCard";
import ConfidenceDropdown from "@/components/patient/ConfidenceDropdown";
import { analyzeAudio, mapClassification, deriveSeverity, buildSummary, MODEL_VERSION } from "@/lib/lungClassifier";
import { hasAudio, resolveAudioSrc } from "@/lib/audioSource";
import { modeOf, practitionersForMode } from "@/lib/specialization";
import { sendForReview } from "@/lib/sendForReview";
import { ArrowLeft, Sparkles, Loader2, Send, ChevronRight, Activity, TrendingUp, Clock } from "lucide-react";
import PageLoader from "@/components/PageLoader";
import EmptyState from "@/components/EmptyState";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

const MODES = ["lung", "heart"];

// 5 Dec 2026 safety gating: each site's AI result shows only after a
// practitioner has reviewed that recording (src/lib/reviewGate.js); before
// that the site reads "Result after review". A site reviewed without an
// analysis is not analysed afterwards, so no unreviewed result appears.
// A site whose latest review is Requires Further Review stays hidden.

export default function ExamSummary() {
  const { groupId } = useParams();
  const { user } = useAuth();
  const t = useT();
  const { lang } = useLanguage();
  const G = gateText(lang);
  const navigate = useNavigate();
  const [reviewedIds, setReviewedIds] = useState(new Set());
  const [sessions, setSessions] = useState([]);
  const [analyses, setAnalyses] = useState({});
  const [allPractitioners, setAllPractitioners] = useState([]);
  // One recipient per auscultation mode: lung sites go to a respiratory
  // reviewer and heart sites to a cardiac reviewer.
  const [selected, setSelected] = useState({ lung: "", heart: "" });
  const [sendingMode, setSendingMode] = useState(null);
  const [runningAll, setRunningAll] = useState(false);
  const [runningSite, setRunningSite] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const load = useCallback(async () => {
    try {
      const all = await base44.entities.AuscultationSession.filter({ patient_id: user.id }, "-created_date", 200);
      const examSessions = all
        .filter((s) => s.exam_group_id === groupId)
        .sort((a, b) => (a.exam_order ?? 0) - (b.exam_order ?? 0));
      setSessions(examSessions);
      // Looked up per session, not by scanning the newest analyses app-wide,
      // which stops finding older exams once enough records exist.
      const lungSessions = examSessions.filter((s) => modeOf(s) === "lung");
      const found = await Promise.all(
        lungSessions.map((s) => base44.entities.AIAnalysis.filter({ session_id: s.id }, "-created_date", 1))
      );
      const aMap = {};
      lungSessions.forEach((s, i) => { aMap[s.id] = found[i]?.[0]; });
      setAnalyses(aMap);
      setReviewedIds(await reviewedSessionIds(user));
      const pracs = await base44.entities.PractitionerProfile.filter({ verification_status: "verified" });
      setAllPractitioners(pracs);
    } catch (e) { setError(e?.message || t("common.error")); } finally { setLoading(false); }
  }, [groupId, user]);

  useEffect(() => { load(); }, [load]);

  const runClassification = async (session) => {
    // The classifier is a lung-sound model. It must never label a heart sound.
    if (modeOf(session) !== "lung") return;
    setRunningSite(session.id);
    setError("");
    try {
      const playableUrl = await resolveAudioSrc(session);
      if (!playableUrl) { setError(t("common.error")); return; }
      const { top, results } = await analyzeAudio(playableUrl);
      const confidence = Math.min(99, Math.round((top?.value ?? 0) * 100));
      const classification = mapClassification(top?.label || "");
      const existing = analyses[session.id];
      if (existing) await base44.entities.AIAnalysis.delete(existing.id);
      await base44.entities.AIAnalysis.create({
        session_id: session.id,
        // Carries the session's reviewers, so an analysis run after sending is
        // still visible to the practitioner who has the case.
        practitioner_ids: Array.isArray(session.practitioner_ids) ? session.practitioner_ids : [],
        classification,
        summary: buildSummary(classification),
        lung_status: classification === "normal" ? "Clear" : "Requires Review",
        confidence,
        severity: deriveSeverity(classification, confidence),
        all_results: results.map((r) => ({ label: r.label, value: r.value })),
        observations: results.map((r) => `${r.label}: ${(r.value * 100).toFixed(0)}%`).join("; "),
        model_version: MODEL_VERSION,
        generated_at: new Date().toISOString(),
      });
      await load();
    } catch (e) {
      setError(e?.message || t("common.error"));
    } finally { setRunningSite(null); }
  };

  const seesAll = seesAllResults(user);
  const showFor = (s) => seesAll || isReviewed(s, reviewedIds);
  // No new analysis after any review, including one on hold.
  const canRunFor = (s) => seesAll || (!wasReviewed(s) && !reviewedIds.has(s.id) && !reviewedIds.held?.has(s.id));

  const runAll = async () => {
    setRunningAll(true);
    for (const s of sessions) {
      if (modeOf(s) === "lung" && !analyses[s.id] && hasAudio(s) && canRunFor(s)) {
        await runClassification(s);
      }
    }
    setRunningAll(false);
  };

  const handleSend = async (mode) => {
    const practitionerId = selected[mode];
    const modeSessions = sessions.filter((s) => modeOf(s) === mode);
    if (!practitionerId || modeSessions.length === 0) return;
    setSendingMode(mode);
    setError("");
    try {
      const chosen = allPractitioners.find((p) => p.created_by_id === practitionerId);
      await sendForReview({
        sessions: modeSessions,
        practitionerId,
        practitionerName: chosen?.full_name,
        patientId: user.id,
        mode,
        relatedId: groupId,
      });
      setSelected((m) => ({ ...m, [mode]: "" }));
      await load();
    } catch (e) {
      setError(e?.message || t("common.error"));
    } finally { setSendingMode(null); }
  };

  if (loading) return <PageLoader />;

  const modesPresent = MODES.filter((m) => sessions.some((s) => modeOf(s) === m));
  const hasLung = modesPresent.includes("lung");
  const anyWaiting = sessions.some((s) => !showFor(s));

  return (
    <div className="space-y-5 fade-in">
      <button onClick={() => navigate("/patient/history")} className="btn-text">
        <ArrowLeft className="w-4 h-4" /> {t("common.back")}
      </button>

      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <h1 className="text-2xl font-extrabold" style={{ color: "var(--brand-text)" }}>{t("exam.summary")}</h1>
          <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{t("exam.summaryDesc")}</p>
        </div>
        <Link to="/patient/trends" className="btn-text is-sm flex-shrink-0">
          <TrendingUp className="w-4 h-4" /> {t("patient.viewTrends")}
        </Link>
      </div>

      {error && (
        <p className="text-sm font-semibold" role="alert" style={{ color: "var(--brand-destructive)" }}>{error}</p>
      )}

      {sessions.length === 0 ? (
        <EmptyState icon={Activity} description={t("exam.noSites")} />
      ) : (
        <>
          {hasLung && (
            <button onClick={runAll} disabled={runningAll} className="btn-primary w-full justify-center">
              {runningAll ? <><Loader2 className="w-4 h-4 animate-spin" /> {t("exam.runningAll")}</> : <><Sparkles className="w-4 h-4" /> {t("exam.runAll")}</>}
            </button>
          )}

          {anyWaiting && (
            <p className="text-xs flex items-start gap-1.5 px-1" style={{ color: "var(--brand-muted-foreground)" }}>
              <Clock className="w-3.5 h-3.5 flex-shrink-0 mt-0.5" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
              <span>{G.wait} {G.unwell}</span>
            </p>
          )}

          <div className="space-y-3">
            {sessions.map((s) => {
              const isHeart = modeOf(s) === "heart";
              const a = analyses[s.id];
              return (
                <div key={s.id} className="card-base p-4 space-y-3">
                  <div className="flex flex-wrap items-center gap-x-3 gap-y-2">
                    <span className="inline-flex items-center justify-center w-9 h-9 rounded-full text-xs font-bold flex-shrink-0" style={{ background: "var(--brand-muted)", color: "var(--brand-primary)" }}>
                      {(s.exam_order ?? 0) + 1}
                    </span>
                    <div className="flex-1 min-w-0">
                      <p className="font-bold text-sm" style={{ color: "var(--brand-text)" }}>{t(`loc.${s.body_location}`)}</p>
                      {s.duration_seconds > 0 && (
                        <p className="text-xs" style={{ color: "var(--brand-muted-foreground)" }}>{s.duration_seconds}s</p>
                      )}
                    </div>
                    <StatusBadge status={s.submission_status} />
                  </div>

                  {isHeart ? (
                    // Heart sites: heart rate and murmur screening from the heart-sound models.
                    <HeartAnalysisCard session={s} compact canRun={canRunFor(s)} hideResult={!showFor(s)} />
                  ) : a && !showFor(s) ? (
                    <div className="flex items-center gap-2 p-2.5 rounded-lg" style={{ background: "var(--brand-muted)" }}>
                      <Clock className="w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
                      <span className="text-xs italic flex-1" style={{ color: "var(--brand-muted-foreground)" }}>{G.short}</span>
                    </div>
                  ) : a ? (
                    <div className="p-2.5 rounded-lg" style={{ background: "var(--brand-muted)" }}>
                      <div className="flex items-center gap-2">
                        <Activity className="w-4 h-4 flex-shrink-0" style={{ color: "var(--brand-primary)" }} strokeWidth={1.8} />
                        <span className="text-sm font-bold flex-1" style={{ color: "var(--brand-text)" }}>{t(`class.${a.classification}`)}</span>
                        <span className="text-xs font-bold flex-shrink-0" style={{ color: "var(--brand-secondary)" }}>{a.confidence}%</span>
                      </div>
                      <ConfidenceDropdown analysis={a} className="mt-1" />
                    </div>
                  ) : !canRunFor(s) ? (
                    <span className="text-xs italic" style={{ color: "var(--brand-muted-foreground)" }}>{G.reviewedNoAnalysis}</span>
                  ) : (
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="text-xs italic" style={{ color: "var(--brand-muted-foreground)" }}>{t("exam.classificationPending")}</span>
                      <button onClick={() => runClassification(s)} disabled={runningSite === s.id || runningAll} className="btn-outline is-sm">
                        {runningSite === s.id ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Sparkles className="w-3.5 h-3.5" />} {t("ai.runAnalysis")}
                      </button>
                    </div>
                  )}

                  <Link to={`/patient/session/${s.id}`} className="btn-text">
                    {t("exam.viewSite")} <ChevronRight className="w-3.5 h-3.5" />
                  </Link>
                </div>
              );
            })}
          </div>

          {modesPresent.map((mode) => {
            const eligible = practitionersForMode(allPractitioners, mode);
            return (
              <div key={mode} className="card-base p-5 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <p className="font-bold text-sm" style={{ color: "var(--brand-text)" }}>{t("exam.sendExam")}</p>
                  {modesPresent.length > 1 && <ModeIdentity mode={mode} />}
                </div>
                {eligible.length === 0 ? (
                  <p className="text-sm" style={{ color: "var(--brand-muted-foreground)" }}>{t("patient.noPractitioners")}</p>
                ) : (
                  <>
                    <Select value={selected[mode]} onValueChange={(v) => setSelected((m) => ({ ...m, [mode]: v }))}>
                      <SelectTrigger className="h-12">
                        <SelectValue placeholder={t("patient.selectPractitioner")} />
                      </SelectTrigger>
                      <SelectContent>
                        {eligible.map((p) => (
                          <SelectItem key={p.created_by_id} value={p.created_by_id}>{p.full_name}</SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                    <button onClick={() => handleSend(mode)} disabled={!selected[mode] || sendingMode !== null} className="btn-primary w-full justify-center">
                      {sendingMode === mode ? <Loader2 className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />} {t("exam.sendExam")}
                    </button>
                  </>
                )}
              </div>
            );
          })}
        </>
      )}
    </div>
  );
}
